"""Regression tests for enterprise control-state contradictions at export."""
import copy
from pathlib import Path
import subprocess
import sys
import unittest

from scripts.validate_application_export import validate_export
from scripts.validate_applications import CONTROL_STATE_FIELDS, load_json

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/fixtures/application_export/valid.json'
ERROR_FRAGMENT = (
    'explicitly_unavailable cannot also carry configuration_status; '
    'omit configuration_status or record separately scoped claims'
)

FIELD_FACT_TYPES = {
    'product.enterprise.identity_access': 'security',
    'product.enterprise.tenancy': 'security',
    'product.data.retention': 'privacy',
    'product.data.training_use': 'privacy',
    'product.data.portability_deletion': 'terms',
    'product.data.residency': 'privacy',
    'product.support.sla': 'support',
    'product.security.byok_byom': 'security',
}


def export_with_claim(field, value, *, fact_type='security', value_status='known', explicit_negative_evidence=False):
    payload = load_json(FIXTURE)
    claim = payload['claims'][0]
    claim['field'] = field
    claim['fact_type'] = fact_type
    claim['value_status'] = value_status
    claim['value'] = value
    claim['explicit_negative_evidence'] = explicit_negative_evidence
    payload['rights_decisions'][0]['fields'] = sorted({field, 'identity.name', 'pricing.observation'})
    return payload


class ExportControlStateTests(unittest.TestCase):
    def test_field_map_covers_all_intake_control_state_fields(self):
        self.assertEqual(set(FIELD_FACT_TYPES), CONTROL_STATE_FIELDS)

    def test_contradictory_control_state_rejected_for_every_control_field(self):
        for field in sorted(CONTROL_STATE_FIELDS):
            fact_type = FIELD_FACT_TYPES[field]
            for status in ('enabled', 'disabled', 'included_by_default', None, False, ''):
                with self.subTest(field=field, configuration_status=status):
                    payload = export_with_claim(
                        field,
                        {
                            'state': {
                                'documented_status': 'explicitly_unavailable',
                                'configuration_status': status,
                                'exercised_status': 'documented_only',
                            }
                        },
                        fact_type=fact_type,
                    )
                    errors = validate_export(payload, allow_synthetic=True)
                    expected = f"claim:aliases.value.state: {ERROR_FRAGMENT}"
                    self.assertEqual([expected], errors)

    def test_valid_control_states_pass_export(self):
        valid_states = (
            {'documented_status': 'explicitly_unavailable', 'exercised_status': 'documented_only'},
            {'documented_status': 'documented', 'entitlement_scope': 'not_entitled', 'exercised_status': 'documented_only'},
            {'documented_status': 'documented', 'configuration_status': 'enabled', 'exercised_status': 'documented_only'},
            {'documented_status': 'documented', 'configuration_status': 'disabled', 'exercised_status': 'documented_only'},
            {'documented_status': 'documented_with_conditions', 'configuration_status': 'disabled', 'exercised_status': 'documented_only'},
        )
        for field in sorted(CONTROL_STATE_FIELDS):
            fact_type = FIELD_FACT_TYPES[field]
            for state in valid_states:
                with self.subTest(field=field, state=state):
                    payload = export_with_claim(field, {'state': copy.deepcopy(state)}, fact_type=fact_type)
                    self.assertEqual([], validate_export(payload, allow_synthetic=True))

    def test_multiple_contradictory_control_claims_reported_together(self):
        payload = load_json(FIXTURE)
        valid_control_claim = copy.deepcopy(payload['claims'][0])
        valid_control_claim.update(
            id='claim:tenancy',
            field='product.enterprise.tenancy',
            fact_type='security',
            value={
                'state': {
                    'documented_status': 'explicitly_unavailable',
                    'exercised_status': 'documented_only',
                }
            },
        )
        payload['claims'][0].update(
            field='product.enterprise.identity_access',
            fact_type='security',
            value={
                'state': {
                    'documented_status': 'explicitly_unavailable',
                    'configuration_status': 'included_by_default',
                    'exercised_status': 'documented_only',
                }
            },
        )
        payload['claims'][1].update(
            field='product.data.retention',
            fact_type='privacy',
            value={
                'state': {
                    'documented_status': 'explicitly_unavailable',
                    'configuration_status': 'enabled',
                    'exercised_status': 'documented_only',
                }
            },
        )
        payload['claims'].append(valid_control_claim)
        valid_control_field = copy.deepcopy(payload['fields'][0])
        valid_control_field['claim_id'] = 'claim:tenancy'
        payload['fields'].append(valid_control_field)
        payload['rights_decisions'][0]['fields'] = sorted(
            {
                'pricing.observation',
                'product.data.retention',
                'product.enterprise.identity_access',
                'product.enterprise.tenancy',
            }
        )
        errors = validate_export(payload, allow_synthetic=True)
        self.assertEqual(
            [
                f"claim:aliases.value.state: {ERROR_FRAGMENT}",
                f"claim:name.value.state: {ERROR_FRAGMENT}",
            ],
            errors,
        )

    def test_unsupported_control_field_envelope_bypasses_known_object_check(self):
        valid_unsupported = export_with_claim(
            'product.enterprise.identity_access',
            False,
            fact_type='security',
            value_status='unsupported',
            explicit_negative_evidence=True,
        )
        self.assertEqual([], validate_export(valid_unsupported, allow_synthetic=True))

        contradictory_value = {
            'state': {
                'documented_status': 'explicitly_unavailable',
                'configuration_status': 'included_by_default',
                'exercised_status': 'documented_only',
            }
        }
        unsupported_object = export_with_claim(
            'product.enterprise.identity_access',
            copy.deepcopy(contradictory_value),
            fact_type='security',
            value_status='unsupported',
            explicit_negative_evidence=True,
        )
        self.assertEqual(
            ['claim:aliases: unsupported requires explicit negative evidence and literal false'],
            validate_export(unsupported_object, allow_synthetic=True),
        )

        unknown_object = export_with_claim(
            'product.enterprise.identity_access',
            copy.deepcopy(contradictory_value),
            fact_type='security',
            value_status='unknown',
            explicit_negative_evidence=False,
        )
        self.assertEqual(
            ['claim:aliases: only known/unsupported admitted facts; unknowns belong in withheld'],
            validate_export(unknown_object, allow_synthetic=True),
        )

    def test_unrelated_fields_and_non_dict_shapes_remain_unaffected(self):
        contradictory = {
            'documented_status': 'explicitly_unavailable',
            'configuration_status': 'included_by_default',
            'exercised_status': 'documented_only',
        }
        for unrelated_field, value in (
            ('security.other_documented_state', {'state': contradictory}),
            ('security.other_direct_state', contradictory),
        ):
            with self.subTest(field=unrelated_field):
                payload = export_with_claim(unrelated_field, copy.deepcopy(value), fact_type='security')
                self.assertEqual([], validate_export(payload, allow_synthetic=True))

        for non_nested in ('plain string', ['list'], {'state': None}, {'state': 'not-a-dict'}, contradictory):
            with self.subTest(non_nested=non_nested):
                payload = export_with_claim('product.enterprise.identity_access', copy.deepcopy(non_nested), fact_type='security')
                self.assertEqual([], validate_export(payload, allow_synthetic=True))

    def test_fact_type_cannot_bypass_control_state_check(self):
        payload = export_with_claim(
            'product.enterprise.identity_access',
            {'state': {'documented_status': 'explicitly_unavailable', 'configuration_status': 'enabled'}},
            fact_type='capability',
        )
        errors = validate_export(payload, allow_synthetic=True)
        self.assertEqual([f"claim:aliases.value.state: {ERROR_FRAGMENT}"], errors)

    def test_script_entrypoint_import_path_enforces_control_state_check(self):
        snippet = (
            "import json, sys; "
            f"sys.path.insert(0, {str(ROOT / 'scripts')!r}); "
            "import validate_application_export as mod; "
            f"payload = json.loads(open({str(FIXTURE)!r}, encoding='utf-8').read()); "
            "payload['claims'][0].update(field='product.enterprise.identity_access', fact_type='security', "
            "value={'state': {'documented_status': 'explicitly_unavailable', 'configuration_status': 'included_by_default'}}); "
            "payload['rights_decisions'][0]['fields'] = ['identity.name', 'pricing.observation', 'product.enterprise.identity_access']; "
            "errors = mod.validate_export(payload, allow_synthetic=True); "
            "print('\\n'.join(errors)); "
            "sys.exit(0 if any('explicitly_unavailable cannot also carry configuration_status' in e for e in errors) else 1)"
        )
        result = subprocess.run([sys.executable, '-c', snippet], capture_output=True, text=True, check=False)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()
