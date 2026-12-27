"""Benign synthetic publication-boundary checks; no rights or delivery is approved."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_applications import load_json
from scripts.validate_publication import claim_digest, validate_publication

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/fixtures/publication_decisions/valid.json'


class PublicationBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.payload = load_json(FIXTURE)

    def test_nonallowed_decision_preserves_rights_reason(self):
        for state in ('denied', 'unknown', 'unclear', 'withdrawn'):
            for reason in ('unknown', 'evidence_pending', 'conflict', 'rights_pending', 'withdrawn'):
                with self.subTest(state=state, reason=reason):
                    candidate = copy.deepcopy(self.payload)
                    candidate['decisions'][-1]['decision'] = state
                    candidate['projection']['withheld'][0]['reason'] = reason
                    before = json.dumps(candidate)
                    errors = validate_publication(candidate, allow_synthetic=True)
                    if reason in ('rights_pending', 'withdrawn'):
                        self.assertEqual([], errors)
                    else:
                        self.assertTrue(any('nonallowed decision requires rights_pending' in e for e in errors), errors)
                    self.assertEqual(before, json.dumps(candidate))

    def test_evidence_only_withheld_needs_no_rights_decision(self):
        candidate = copy.deepcopy(self.payload)
        candidate['decisions'].pop()
        for reason in ('unknown', 'evidence_pending', 'conflict'):
            with self.subTest(reason=reason):
                candidate['projection']['withheld'][0]['reason'] = reason
                self.assertEqual([], validate_publication(candidate, allow_synthetic=True))

    def test_archived_subject_namespace_must_match_entity_type(self):
        self.assertEqual([], validate_publication(self.payload, allow_synthetic=True))
        binding = self.payload['history'][0]['bindings'][0]
        binding['target']['subject']['id'] = 'vendor:synthetic-placeholder'
        self.assertIn(
            "claim:old-name.target.subject.id: historical subject namespace must match entity type",
            validate_publication(self.payload, allow_synthetic=True),
        )

    def test_outer_bundle_preflight_is_private_and_preserves_inputs(self):
        for invalid in ('text', 'number'):
            with self.subTest(invalid=invalid):
                candidate = copy.deepcopy(self.payload)
                if invalid == 'text':
                    candidate['decisions'][-1]['withheld_reason'] = '\ud800'
                else:
                    candidate['synthetic_placeholder'] = float('nan')
                before = json.dumps(candidate)
                errors = validate_publication(candidate, allow_synthetic=True)
                self.assertTrue(errors)
                diagnostic = '\n'.join(errors)
                diagnostic.encode('utf-8')
                self.assertNotIn('synthetic_placeholder', diagnostic)
                self.assertEqual(before, json.dumps(candidate))

    def test_shape_diagnostics_omit_unrecognized_labels(self):
        for kind in ('extra', 'enum'):
            with self.subTest(kind=kind):
                candidate = copy.deepcopy(self.payload)
                if kind == 'extra':
                    candidate['synthetic_placeholder'] = 'synthetic value'
                else:
                    candidate['decisions'][0]['decision'] = 'synthetic_placeholder'
                errors = validate_publication(candidate, allow_synthetic=True)
                self.assertTrue(errors)
                self.assertNotIn('synthetic_placeholder', '\n'.join(errors))

    def test_cli_parse_failures_do_not_echo_placeholder_keys(self):
        with tempfile.TemporaryDirectory(prefix='publication-input-') as directory:
            path = Path(directory) / 'synthetic.json'
            path.write_text('{"synthetic_placeholder":1,"synthetic_placeholder":2}', encoding='utf-8')
            before = path.read_bytes()
            result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_publication.py'), str(path)],
                                    capture_output=True, text=True, timeout=30)
            self.assertEqual(1, result.returncode)
            self.assertIn('duplicate JSON object key', result.stderr)
            self.assertNotIn('synthetic_placeholder', result.stderr)
            self.assertNotIn('Traceback', result.stderr)
            self.assertEqual(before, path.read_bytes())

    def test_nonallowed_withheld_reason_rejects_invisible_unicode_and_whitespace(self):
        for state in ('denied', 'unknown', 'unclear', 'withdrawn'):
            for reason in (None, ' ', '\t\n', '\u200b', '\ufeff', '\u00ad', '\u2060', ' \u200b '):
                with self.subTest(state=state, reason=reason):
                    candidate = copy.deepcopy(self.payload)
                    candidate['decisions'][-1]['decision'] = state
                    candidate['decisions'][-1]['withheld_reason'] = reason
                    before = json.dumps(candidate)
                    errors = validate_publication(candidate, allow_synthetic=True)
                    self.assertEqual(
                        ['publication:security-display: nonallowed decision requires a retained withheld reason'],
                        errors,
                    )
                    self.assertEqual(before, json.dumps(candidate))
        candidate = copy.deepcopy(self.payload)
        candidate['decisions'][-1]['withheld_reason'] = '等待权限审核'
        self.assertEqual([], validate_publication(candidate, allow_synthetic=True))

    def test_historical_non_release_version_rejects_blank_and_invisible_unicode(self):
        for valid_version in (None, '1.0', '版本 2.1'):
            with self.subTest(valid_version=valid_version):
                candidate = copy.deepcopy(self.payload)
                candidate['history'][0]['bindings'][0]['target']['version'] = valid_version
                self.assertEqual([], validate_publication(candidate, allow_synthetic=True))
        for invalid_version in (' ', '\t', '\u200b', '\ufeff', '\u00ad', '\u2060', ' \u200b '):
            with self.subTest(invalid_version=invalid_version):
                candidate = copy.deepcopy(self.payload)
                candidate['history'][0]['bindings'][0]['target']['version'] = invalid_version
                before = json.dumps(candidate)
                errors = validate_publication(candidate, allow_synthetic=True)
                self.assertEqual(['claim:old-name.target.version: must not be blank'], errors)
                self.assertEqual(before, json.dumps(candidate))
        # application_release continues to report only the release-specific version error.
        candidate = copy.deepcopy(self.payload)
        target = candidate['history'][0]['bindings'][0]['target']
        target['subject'] = {'id': 'release:retired', 'entity_type': 'application_release'}
        candidate['projection']['withdrawals'][0]['target_id'] = 'release:retired'
        candidate['events'][0]['target_id'] = 'release:retired'
        target['version'] = '\u200b'
        self.assertEqual(
            ['claim:old-name.target.version: historical release requires a concrete version'],
            validate_publication(candidate, allow_synthetic=True),
        )

    def test_historical_scope_fields_reject_blank_and_invisible_unicode(self):
        candidate = copy.deepcopy(self.payload)
        candidate['history'][0]['bindings'][0]['target']['scope'].update(
            region='US', locale='en-US', platform='desktop', conditions=['Synthetic condition.'],
        )
        self.assertEqual([], validate_publication(candidate, allow_synthetic=True))
        for field in ('region', 'locale', 'platform'):
            for invalid in (' ', '\u200b', '\ufeff', '\u00ad', '\u2060', ' \u200b '):
                with self.subTest(field=field, invalid=invalid):
                    candidate = copy.deepcopy(self.payload)
                    candidate['history'][0]['bindings'][0]['target']['scope'][field] = invalid
                    before = json.dumps(candidate)
                    errors = validate_publication(candidate, allow_synthetic=True)
                    self.assertEqual([f'claim:old-name.scope.{field}: must not be blank'], errors)
                    self.assertEqual(before, json.dumps(candidate))
        for conditions in ([' '], ['\u200b'], ['\ufeff'], ['Synthetic condition.', '\u200b']):
            with self.subTest(conditions=conditions):
                candidate = copy.deepcopy(self.payload)
                candidate['history'][0]['bindings'][0]['target']['scope']['conditions'] = conditions
                before = json.dumps(candidate)
                errors = validate_publication(candidate, allow_synthetic=True)
                self.assertEqual(['claim:old-name.scope.conditions: must not be blank'], errors)
                self.assertEqual(before, json.dumps(candidate))

    def test_decision_target_fields_reject_blank_and_invisible_unicode(self):
        # Direct decision target checks stay active with a valid projection.
        for index, decision_id in ((0, 'publication:name-display'), (-1, 'publication:security-display')):
            for field, expected_suffix in (
                ('version', '.target.version: must not be blank'),
                ('region', '.scope.region: must not be blank'),
                ('locale', '.scope.locale: must not be blank'),
                ('platform', '.scope.platform: must not be blank'),
                ('conditions', '.scope.conditions: must not be blank'),
            ):
                for invalid in (' ', '\u200b'):
                    with self.subTest(decision=decision_id, field=field, invalid=invalid):
                        candidate = copy.deepcopy(self.payload)
                        target = candidate['decisions'][index]['target']
                        if field == 'version':
                            target['version'] = invalid
                        elif field == 'conditions':
                            target['scope']['conditions'] = [invalid]
                        else:
                            target['scope'][field] = invalid
                        errors = validate_publication(candidate, allow_synthetic=True)
                        self.assertIn(decision_id + expected_suffix, errors)
        # Matching blank/invisible target fields in projection and decisions are still rejected.
        allowed_bundle = copy.deepcopy(self.payload)
        allowed_bundle['projection']['claims'][0]['version'] = '\u200b'
        allowed_bundle['projection']['claims'][0]['scope']['region'] = '\u200b'
        allowed_bundle['projection']['claims'][0]['scope']['conditions'] = ['\u200b']
        for decision in allowed_bundle['decisions'][:2]:
            decision['target']['version'] = '\u200b'
            decision['target']['scope']['region'] = '\u200b'
            decision['target']['scope']['conditions'] = ['\u200b']
            decision['claim_sha256'] = claim_digest(allowed_bundle['projection']['claims'][0])
        self.assertEqual(
            [f'publication:{name}.{field}: must not be blank' for name in ('name-display', 'name-export')
             for field in ('scope.conditions', 'scope.region', 'target.version')],
            validate_publication(allowed_bundle, allow_synthetic=True),
        )

        withheld_bundle = copy.deepcopy(self.payload)
        withheld_bundle['projection']['withheld'][0]['scope']['region'] = '\u200b'
        withheld_bundle['projection']['withheld'][0]['scope']['conditions'] = ['\u200b']
        withheld_bundle['decisions'][-1]['target']['scope']['region'] = '\u200b'
        withheld_bundle['decisions'][-1]['target']['scope']['conditions'] = ['\u200b']
        self.assertEqual(
            ['publication:security-display.scope.conditions: must not be blank',
             'publication:security-display.scope.region: must not be blank'],
            validate_publication(withheld_bundle, allow_synthetic=True),
        )
