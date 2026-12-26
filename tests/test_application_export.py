"""Synthetic wire-contract fixtures; no research or receiving-system evidence."""
import copy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_application_export import validate_export
from scripts.validate_applications import check_schema_vocabulary, load_json

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/fixtures/application_export/valid.json'


class ApplicationExportTests(unittest.TestCase):
    def setUp(self):
        self.payload = load_json(FIXTURE)

    def errors(self):
        return validate_export(self.payload, allow_synthetic=True)

    def rejected(self, fragment):
        errors = self.errors()
        self.assertTrue(any(fragment in error for error in errors), errors)
        self.assertEqual(errors, sorted(set(errors)))

    def test_valid_synthetic_candidate_and_default_rejection(self):
        self.assertEqual([], self.errors())
        self.assertTrue(any('synthetic' in e for e in validate_export(self.payload)))

    def test_unknown_amount_is_not_free_and_unknown_fact_is_withheld(self):
        price = self.payload['claims'][2]['value']
        self.assertIsNone(price['amount'])
        self.assertIsNone(self.payload['withheld'][0]['value'])
        price['amount'] = '0'
        self.rejected('amount must remain null')

    def test_unknown_fact_never_becomes_false(self):
        self.payload['withheld'][0]['value'] = False
        self.rejected('expected type null')

    def test_claim_unknown_does_not_enter_projection(self):
        self.payload['claims'][0].update(value_status='unknown', value=None)
        self.rejected('unknowns belong in withheld')

    def test_rename_retains_product_id_and_historical_alias(self):
        product = self.payload['entities'][0]['id']
        self.assertEqual(product, self.payload['claims'][0]['subject']['id'])
        self.assertEqual(product, self.payload['claims'][1]['subject']['id'])
        self.assertEqual(['Synthetic Old Name'], self.payload['claims'][0]['value'])
        self.assertEqual([], self.errors())

    def test_withdrawal_excludes_old_value_and_resolves_new_claim(self):
        self.assertNotIn('claim:old-name', [c['id'] for c in self.payload['claims']])
        self.assertEqual(['claim:name'], self.payload['withdrawals'][0]['replacement_ids'])
        self.payload['withdrawals'][0]['target_id'] = 'claim:name'
        self.rejected('withdrawn target must be excluded')

    def test_inactive_claims_cannot_leak(self):
        for state in ['withdrawn','superseded','recheck_required']:
            with self.subTest(state=state):
                self.payload['claims'][0]['evidence_state'] = state
                self.rejected('claims are excluded')

    def test_schema_version_and_research_fields_fail_closed(self):
        self.payload['schema_version'] = '0.2.0'
        self.rejected('must equal')
        self.payload['schema_version'] = '0.1.0'
        self.payload['research_notes'] = ['Must not leave intake']
        self.rejected('unknown property research_notes')

    def test_missing_evidence_and_unchecked_are_rejected(self):
        self.payload['sources'] = []
        self.rejected('missing or inactive evidence')
        self.payload = load_json(FIXTURE)
        self.payload['claims'][0]['source_ids'] = []
        self.rejected('require checked evidence')

    def test_duplicate_entity_and_claim_ids_are_rejected(self):
        for name in ['entities','claims','sources','rights_decisions','withdrawals']:
            with self.subTest(name=name):
                self.payload = load_json(FIXTURE)
                duplicate = copy.deepcopy(self.payload[name][0])
                if name == 'entities':
                    duplicate['version'] = 'ambiguous'
                elif name == 'claims':
                    duplicate['value'] = 'Ambiguous'
                else:
                    duplicate['id'] = self.payload[name][0]['id']
                self.payload[name].append(duplicate)
                self.assertTrue(self.errors())

    def test_scope_and_subject_references_are_exact(self):
        self.payload['claims'][2]['scope']['offering_id'] = 'offering:missing'
        self.rejected('offering must resolve')
        self.payload = load_json(FIXTURE)
        self.payload['claims'][0]['subject']['entity_type'] = 'vendor'
        self.rejected('exact entity kind')

    def test_export_permission_and_mixed_source_clearance(self):
        self.payload['rights_decisions'][0]['uses'] = ['display']
        self.rejected('field/source/export rights')
        self.payload = load_json(FIXTURE)
        extra = copy.deepcopy(self.payload['sources'][0])
        extra['id'] = 'source:restricted'
        self.payload['sources'].append(extra)
        self.payload['claims'][0]['source_ids'].append(extra['id'])
        self.rejected('rights for source:restricted')

    def test_rights_unknown_expired_or_wrong_field_cannot_clear(self):
        right = self.payload['rights_decisions'][0]
        right['decision'] = 'unknown'
        self.rejected('allowed rights')
        right['decision'] = 'allowed'
        right['expires_on'] = '2026-01-01'
        self.rejected('rights have expired')
        right['expires_on'] = None
        right['fields'] = ['*']
        self.rejected('exact field/source')

    def test_review_and_evidence_labels_are_not_upgraded(self):
        self.payload['claims'][0]['review']['reviewer'] = 'synthetic-researcher'
        self.rejected('non-author approved review')
        self.payload = load_json(FIXTURE)
        self.payload['fields'][0]['display_verification_status'] = 'verified'
        self.rejected('display labels')
        self.payload = load_json(FIXTURE)
        self.payload['claims'][0]['verification_status'] = 'verified'
        self.rejected('independent verification evidence')

    def test_ordering_and_conflict_detection(self):
        self.payload['claims'].reverse()
        self.rejected('ascending deterministic order')
        self.payload = load_json(FIXTURE)
        self.payload['claims'][0]['field'] = self.payload['claims'][1]['field']
        self.rejected('conflicting duplicate field')

    def test_no_hidden_claims_or_unreferenced_rights(self):
        self.payload['fields'].pop()
        self.rejected('every and only exported claim')
        self.payload = load_json(FIXTURE)
        self.payload['rights_decisions'][0]['id'] = 'rights:unreferenced'
        self.rejected('only referenced evidence and rights')

    def test_dates_urls_nonfinite_and_malformed_input(self):
        self.payload['sources'][0]['accessed_on'] = '2026-02-30'
        self.rejected('real ISO')
        self.payload = load_json(FIXTURE)
        self.payload['sources'][0]['url'] += '?secret=forbidden'
        self.rejected('stable public HTTP')
        self.payload = load_json(FIXTURE)
        self.payload['claims'][0]['value'] = float('nan')
        self.rejected('non-finite')
        for malformed in [None, [], {}, {'schema_version':'0.1.0'}]:
            self.assertTrue(validate_export(malformed))

    def test_application_release_version_is_distinct_from_export_revision(self):
        self.payload['release']['id'] = 'release:synthetic/1'
        self.rejected('export: namespace')
        self.payload = load_json(FIXTURE)
        self.payload['entities'][2]['version'] = None
        self.rejected('concrete version')

    def test_canonical_schema_copies_and_supported_vocabulary(self):
        schema = load_json(ROOT / 'schemas/application-export.schema.json')
        self.assertEqual([], check_schema_vocabulary(schema))
        for name in ['claim','source','pricing']:
            canonical = load_json(ROOT / f'schemas/{name}.schema.json')
            shape = {k:v for k,v in canonical.items() if k not in ['$schema','$id','$defs','title','description']}
            self.assertEqual(shape, schema['$defs'][name])
        canonical_claim = load_json(ROOT / 'schemas/claim.schema.json')
        for name, shape in canonical_claim['$defs'].items():
            self.assertEqual(shape, schema['$defs'][name])
        app = load_json(ROOT / 'schemas/application.schema.json')
        self.assertEqual(app['$defs']['right'], schema['$defs']['right'])
        self.assertEqual(app['$defs']['publication_field'], schema['$defs']['field'])

    def test_fixture_cannot_be_relabelled_as_real(self):
        self.payload['synthetic'] = False
        self.assertTrue(any('fixture URLs are test-only' in e for e in validate_export(self.payload)))

    def test_python_api_rejects_nested_non_json_values(self):
        for invalid in [{1: 'bad key'}, {'bad': {1, 2}}]:
            with self.subTest(invalid=invalid):
                self.payload['claims'][0]['value'] = invalid
                self.assertTrue(self.errors())

    def test_standalone_invalid_wire_fixtures(self):
        cases = {'invalid-version.json': 'must equal',
                 'invalid-missing-evidence.json': 'missing or inactive evidence',
                 'invalid-withdrawn-claim.json': 'claims are excluded'}
        for name, fragment in cases.items():
            with self.subTest(name=name):
                self.payload = load_json(FIXTURE.parent / name)
                self.rejected(fragment)

    def test_boolean_and_numeric_values_are_distinct(self):
        cases = [(('synthetic',), 1), (('synthetic',), 0),
                 (('claims', 0, 'explicit_negative_evidence'), 1),
                 (('claims', 2, 'value', 'minimum_seats'), True),
                 (('claims', 2, 'value', 'amount'), False)]
        for path, value in cases:
            with self.subTest(path=path, value=value):
                self.payload = load_json(FIXTURE)
                node = self.payload
                for key in path[:-1]:
                    node = node[key]
                node[path[-1]] = value
                self.rejected('expected type')
        self.payload = load_json(FIXTURE)
        self.payload['claims'][2]['value']['minimum_seats'] = 0
        self.assertEqual([], self.errors())
        claim = self.payload['claims'][0]
        claim.update(value_status='unsupported', value=False, explicit_negative_evidence=True)
        self.assertEqual([], self.errors())
        claim['value'] = 0
        self.rejected('literal false')

    def test_wrong_container_shapes_fail_closed_without_exceptions(self):
        paths = [('release',), ('entities',), ('claims',), ('sources',),
                 ('rights_decisions',), ('fields',), ('withheld',), ('withdrawals',),
                 ('entities', 0), ('claims', 0), ('claims', 0, 'subject'),
                 ('claims', 0, 'scope'), ('claims', 0, 'review'),
                 ('claims', 0, 'source_ids'), ('claims', 0, 'verification'),
                 ('rights_decisions', 0, 'fields'), ('fields', 0, 'rights_decision_ids'),
                 ('claims', 2, 'value'), ('withdrawals', 0, 'replacement_ids')]
        for path in paths:
            for value in [True, 1, 'wrong shape', [], {}]:
                with self.subTest(path=path, value=value):
                    self.payload = load_json(FIXTURE)
                    node = self.payload
                    for key in path[:-1]:
                        node = node[key]
                    original = node[path[-1]]
                    if type(original) is type(value):
                        continue
                    node[path[-1]] = value
                    self.assertTrue(self.errors())

    def test_one_reconciled_tombstone_per_target(self):
        extra = copy.deepcopy(self.payload['withdrawals'][0])
        extra['id'] = 'withdrawal:old-name-again'
        extra['replacement_ids'] = []
        self.payload['withdrawals'].append(extra)
        self.rejected('one reconciled withdrawal')

    def test_verified_receipt_and_literal_boolean_independence(self):
        claim = self.payload['claims'][0]
        claim['verification_status'] = 'verified'
        self.payload['fields'][0]['display_verification_status'] = 'verified'
        claim['verification'] = dict(method='reproduced_test', independent=True,
            verifier='synthetic-independent-verifier', verified_on='2026-10-22',
            receipt_url='https://review.example.invalid/test/1', protocol_version='synthetic-v1',
            source_id=None, limitations='Synthetic receipt, no real experiment.')
        self.assertEqual([], self.errors())
        claim['verification']['independent'] = 1
        self.rejected('verification: does not satisfy any allowed shape')
        claim['verification']['independent'] = True
        claim['verification']['protocol_version'] = None
        self.rejected('pinned protocol')

    def test_cli_rejects_ambiguous_json_and_external_test_opt_in(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'ambiguous.json'
            path.write_text('{"synthetic":true,"synthetic":false}', encoding='utf-8')
            command = [sys.executable, str(ROOT / 'scripts/validate_application_export.py'), str(path)]
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            self.assertEqual(1, result.returncode)
            self.assertIn('duplicate JSON object key', result.stderr)
            result = subprocess.run(command + ['--allow-synthetic'], capture_output=True, text=True, check=False)
            self.assertEqual(1, result.returncode)
            self.assertIn('restricted to tests/fixtures', result.stderr)

    def test_cli_default_rejects_and_test_opt_in_passes(self):
        command = [sys.executable, str(ROOT / 'scripts/validate_application_export.py'), str(FIXTURE)]
        rejected = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual(1, rejected.returncode)
        self.assertIn('synthetic exports', rejected.stderr)
        allowed = subprocess.run(command + ['--allow-synthetic'], capture_output=True, text=True, check=False)
        self.assertEqual(0, allowed.returncode, allowed.stderr)
        self.assertIn('consumer acceptance unverified', allowed.stdout)

    def test_arbitrary_structured_fact_keys_have_no_date_semantics(self):
        self.payload['claims'][1]['value'] = {
            'switch_on': 'press the button',
            'nested': [{'created_on': 'not decision metadata', 'expires_on': 'unknown'}]}
        self.assertEqual([], self.errors())

    def test_defined_evidence_and_pricing_dates_cannot_follow_candidate(self):
        paths = [('sources', 0, 'accessed_on'), ('claims', 0, 'checked_on'),
                 ('claims', 0, 'as_of'), ('claims', 0, 'review', 'reviewed_on'),
                 ('rights_decisions', 0, 'decided_on'), ('withdrawals', 0, 'decided_on'),
                 ('claims', 2, 'value', 'effective_on')]
        for path in paths:
            with self.subTest(path=path):
                self.payload = load_json(FIXTURE)
                node = self.payload
                for key in path[:-1]:
                    node = node[key]
                node[path[-1]] = '2026-10-23'
                self.rejected('predates candidate evidence or decision metadata')

    def test_reproduced_test_source_requires_active_citation_and_rights(self):
        claim = self.payload['claims'][0]
        claim['verification_status'] = 'verified'
        self.payload['fields'][0]['display_verification_status'] = 'verified'
        claim['verification'] = dict(method='reproduced_test', independent=True,
            verifier='synthetic-independent-verifier', verified_on='2026-10-22',
            receipt_url='https://review.example.invalid/test/1', protocol_version='synthetic-v1',
            source_id=None, limitations='Synthetic receipt, no real experiment.')
        self.assertEqual([], self.errors())
        claim['verification']['source_id'] = 'source:missing'
        self.rejected('verification source must resolve')
        claim['verification']['source_id'] = 'source:documentation'
        self.assertEqual([], self.errors())
        self.payload['sources'][0]['state'] = 'withdrawn'
        self.rejected('verification source must resolve')
        self.payload['sources'][0]['state'] = 'active'
        extra = copy.deepcopy(self.payload['sources'][0])
        extra['id'] = 'source:test-artifact'
        self.payload['sources'].append(extra)
        claim['verification']['source_id'] = extra['id']
        self.rejected('verification source must resolve')
        claim['source_ids'].append(extra['id'])
        self.rejected('rights for source:test-artifact')
        right = copy.deepcopy(self.payload['rights_decisions'][0])
        right.update(id='rights:test-artifact', source_id=extra['id'])
        self.payload['rights_decisions'].append(right)
        self.payload['fields'][0]['rights_decision_ids'].append(right['id'])
        self.assertEqual([], self.errors())
        claim['verification']['verified_on'] = '2026-10-23'
        self.rejected('predates candidate evidence or decision metadata')

    def test_second_source_cannot_reuse_a_primary_url(self):
        claim = self.payload['claims'][0]
        field = self.payload['fields'][0]
        second = dict(self.payload['sources'][0], id='source:lab', authority='independent',
                      publisher='Synthetic Independent Lab')
        self.payload['sources'].append(second)
        claim['source_ids'].append(second['id'])
        claim['verification_status'] = field['display_verification_status'] = 'verified'
        claim['verification'] = dict(method='independent_second_source', independent=True,
            verifier='synthetic-verifier', verified_on='2026-10-22', protocol_version=None,
            receipt_url='https://review.example.invalid/test/1', source_id=second['id'],
            limitations='Synthetic check only.')
        self.payload['rights_decisions'].append(dict(self.payload['rights_decisions'][0],
                                                    id='rights:lab', source_id=second['id']))
        field['rights_decision_ids'].append('rights:lab')
        self.rejected('must not reuse a cited primary source URL')
        second['url'] = 'https://lab.example.invalid/report'
        self.assertEqual([], self.errors())
        for publisher in (' ', '\u200b', '@'):
            with self.subTest(publisher=repr(publisher)):
                second['publisher'] = publisher
                self.rejected('source:lab.publisher: publisher must not be blank')

    def test_pricing_field_cannot_be_retyped_or_replaced_with_scalar(self):
        for fact_type in ['pricing', 'identity']:
            for value in [0, False, None, [], {'amount': '0'}]:
                with self.subTest(fact_type=fact_type, value=value):
                    self.payload = load_json(FIXTURE)
                    self.payload['claims'][2].update(fact_type=fact_type, value=value)
                    self.assertTrue(self.errors())
        self.payload = load_json(FIXTURE)
        self.payload['claims'][2]['fact_type'] = 'identity'
        self.rejected('pricing.observation requires pricing fact_type')

    def test_known_export_price_rejects_blank_context(self):
        claim = self.payload['claims'][2]
        price = dict(claim['value'], amount_status='known', amount='0', currency='EUR',
                     regions=['DE'], billing_period='month', meter='seat', commitment='monthly')
        for patch in ({'regions': ['DE', '\u200b']}, {'meter': ' '}, {'commitment': '\ufeff'}):
            with self.subTest(patch=patch):
                claim['value'] = {**price, **patch}
                self.rejected('known price requires decimal amount')

    def test_explicit_price_regions_cannot_contradict_claim_scope(self):
        claim = self.payload['claims'][2]
        claim['value'].update(amount_status='known', amount='0', currency='EUR', regions=['DE'],
            billing_period='month', meter='seat', commitment='monthly')
        self.assertEqual([], self.errors())  # Null claim scope remains unknown.
        claim['scope']['region'] = 'DE'
        self.assertEqual([], self.errors())
        claim['scope']['region'] = 'US'
        self.rejected('explicit claim region contradicts')
        claim['value']['regions'].append('US')
        self.assertEqual([], self.errors())
        claim['value'].update(amount_status='unknown', amount=None, regions=[])
        self.assertEqual([], self.errors())  # Empty price regions remain unknown.
        claim['value']['regions'] = ['DE']
        self.rejected('explicit claim region contradicts')

    def test_withheld_release_version_must_match_handle(self):
        item = self.payload['withheld'][0]
        item['subject'] = {'id': 'release:synthetic/1', 'entity_type': 'application_release'}
        item['version'] = '999'
        self.rejected('claim version must match the application release')
        item['version'] = '1'
        self.assertEqual([], self.errors())


if __name__ == '__main__':
    unittest.main()
