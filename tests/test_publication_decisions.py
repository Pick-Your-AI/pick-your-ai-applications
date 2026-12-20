"""Synthetic offline checks; no factual, legal or consumer acceptance evidence."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_applications import load_json
from scripts.validate_publication import ROOT, claim_digest, target_of, validate_publication

FIXTURES = ROOT / 'tests/fixtures/publication_decisions'
_UNSET = object()


class PublicationDecisions(unittest.TestCase):
    def setUp(self):
        self.payload = load_json(FIXTURES / 'valid.json')

    def errors(self, payload=_UNSET):
        return validate_publication(self.payload if payload is _UNSET else payload, True)

    def rejected(self, fragment):
        errors = self.errors()
        self.assertTrue(any(fragment in error for error in errors), errors)

    def offering_withdrawal(self, subject_type='application_product', multiple_releases=False):
        candidate = copy.deepcopy(self.payload)
        binding = candidate['history'][0]['bindings'][0]
        if subject_type == 'application_feature':
            binding['target']['subject'] = {
                'id': 'feature:retired', 'entity_type': subject_type,
            }
        binding['target']['scope']['offering_id'] = 'offering:retired'
        candidate['projection']['withdrawals'][0].update(
            target_id='offering:retired', reason='retired', replacement_ids=[])
        event = candidate['events'][0]
        event.update(target_id='offering:retired',
                     reason='Synthetic offering retirement; historical scoped claim removed.')
        if multiple_releases:
            prior = copy.deepcopy(candidate['history'][0])
            prior['release_id'] = 'export:synthetic/0'
            prior['archive_url'] = 'https://archive.example.invalid/export/0'
            prior['consumers'].append({
                'id': 'consumer:prior-only',
                'repository_url': 'https://consumer.example.invalid/prior-only',
            })
            candidate['history'].insert(0, prior)
            candidate['history'][1]['consumers'].append({
                'id': 'consumer:recent-only',
                'repository_url': 'https://consumer.example.invalid/recent-only',
            })
            event['affected_release_ids'].insert(0, prior['release_id'])
            event['consumer_dispositions'].extend([
                {'consumer_id': ident, 'status': 'pending', 'receipt_url': None}
                for ident in ['consumer:prior-only', 'consumer:recent-only']
            ])
        return candidate

    def test_valid_and_all_standalone_negative_fixtures(self):
        self.assertEqual(self.errors(), [])
        expected = {
            'invalid-missing-rights': 'missing exact material/source/field/use',
            'invalid-attribution': 'obligations must be retained',
            'invalid-withdrawal': 'every affected historical projection',
            'invalid-history': 'removed claim',
            'invalid-type': 'not an allowed value',
            'invalid-reference': 'rights must cover',
            'invalid-revision': 'exact candidate input revision',
            'invalid-rights-state': 'active exact terms basis',
        }
        self.assertEqual({p.stem for p in FIXTURES.glob('invalid-*.json')}, set(expected))
        for name, fragment in expected.items():
            with self.subTest(fixture=name):
                errors = self.errors(load_json(FIXTURES / (name + '.json')))
                self.assertTrue(any(fragment in error for error in errors), errors)

    def test_export_evidence_rights_and_labels_are_delegated(self):
        for mutation, fragment in [
            (lambda p: p['claims'][0].update(evidence_state='withdrawn'), 'excluded'),
            (lambda p: p['claims'][0]['review'].update(status='pending'), 'non-author approved'),
            (lambda p: p['rights_decisions'][0].update(uses=['display']), 'missing exact field/source/export'),
            (lambda p: p['rights_decisions'][0].update(expires_on='2020-01-01'), 'expired'),
            (lambda p: p['fields'][0].update(display_verification_status='verified'), 'display labels'),
        ]:
            with self.subTest(fragment=fragment):
                candidate = copy.deepcopy(self.payload)
                mutation(candidate['projection'])
                errors = self.errors(candidate)
                self.assertTrue(any(error.startswith('projection.') and fragment in error for error in errors), errors)

    def test_decision_scope_content_and_use_cannot_drift(self):
        for mutation, fragment in [
            (lambda d: d['target']['scope'].update(region='unreviewed-region'), 'exact claim content'),
            (lambda d: d.update(claim_sha256='f' * 64), 'exact claim content'),
            (lambda d: d.update(input_revision='f' * 40), 'exact input revision'),
            (lambda d: d.update(use='api'), 'use must belong'),
            (lambda d: d.update(rights_decision_id='rights:missing'), 'resolve within'),
            (lambda d: d.update(material='logo'), 'material kind'),
            (lambda d: d.update(material_url='https://user:secret@example.invalid/private'), 'public HTTP'),
        ]:
            with self.subTest(fragment=fragment):
                candidate = copy.deepcopy(self.payload)
                mutation(candidate['decisions'][0])
                errors = self.errors(candidate)
                self.assertTrue(any(fragment in error for error in errors), errors)

    def test_pending_denied_unclear_and_withdrawn_remain_withheld(self):
        for state in ['denied', 'unknown', 'unclear', 'withdrawn']:
            with self.subTest(state=state):
                candidate = copy.deepcopy(self.payload)
                candidate['decisions'][-1]['decision'] = state
                self.assertEqual(self.errors(candidate), [])
        self.payload['decisions'][-1]['withheld_reason'] = ' '
        self.rejected('retained withheld reason')

    def test_a_denial_cannot_be_laundered_as_an_admission(self):
        decision = self.payload['decisions'][0]
        decision.update(decision='denied', rights_decision_id=None, withheld_reason='Synthetic denial.')
        self.rejected('never admitted')

    def test_mixed_source_claim_needs_every_source_decision(self):
        projection = self.payload['projection']
        new_source = copy.deepcopy(projection['sources'][0])
        new_source['id'] = 'source:second'
        new_right = copy.deepcopy(projection['rights_decisions'][0])
        new_right.update(id='rights:second', source_id=new_source['id'])
        projection['sources'].append(new_source)
        projection['rights_decisions'].append(new_right)
        projection['claims'][0]['source_ids'].append(new_source['id'])
        projection['fields'][0]['rights_decision_ids'].append(new_right['id'])
        for decision in self.payload['decisions'][:2]:
            decision['claim_sha256'] = claim_digest(projection['claims'][0])
        self.rejected('missing exact material/source/field/use')

    def test_all_recorded_notice_kinds_are_preserved_for_each_use(self):
        for kind in ['attribution', 'license', 'notice', 'link', 'modification']:
            with self.subTest(kind=kind):
                candidate = copy.deepcopy(self.payload)
                candidate['decisions'][0]['obligations'][0]['kind'] = kind
                candidate['decisions'][0]['retained_notices'] = copy.deepcopy(candidate['decisions'][0]['obligations'])
                self.assertEqual(self.errors(candidate), [])
                candidate['decisions'][1]['retained_notices'] = []
                self.assertTrue(self.errors(candidate))

    def test_terms_review_chronology_and_exact_rights_receipt(self):
        self.payload['decisions'][0]['review']['conditions'] = []
        self.rejected('preserve the linked rights receipt')
        self.setUp()
        self.payload['decisions'][0]['terms_basis']['checked_on'] = '2026-10-23'
        self.rejected('terms review predates')
        self.setUp()
        self.payload['decisions'][0]['review']['reviewer'] = 'synthetic-proposer'
        self.rejected('reviewer must differ')
        self.setUp()
        self.payload['decisions'][0]['terms_basis']['kind'] = 'unresolved'
        self.rejected('active exact terms basis')

    def test_history_removal_and_consumer_receipts_are_explicit(self):
        self.payload['events'][0]['consumer_dispositions'] = []
        self.rejected('every affected consumer')
        self.setUp()
        disposition = self.payload['events'][0]['consumer_dispositions'][0]
        disposition['status'] = 'acknowledged'
        self.rejected('receipt_url')
        disposition['receipt_url'] = 'https://consumer.example.invalid/receipt/1'
        self.assertEqual(self.errors(), [])
        disposition['status'] = 'pending'
        self.rejected('cannot imply acknowledgement')

    def test_previous_projection_and_unchanged_claim_history(self):
        self.payload['history'] = []
        self.rejected('retained archive manifest')
        self.setUp()
        claim = self.payload['projection']['claims'][0]
        binding = copy.deepcopy(self.payload['history'][0]['bindings'][0])
        binding.update(claim_id=claim['id'], claim_sha256='f' * 64, target=target_of(claim))
        self.payload['history'][0]['bindings'].append(binding)
        self.payload['history'][0]['bindings'].sort(key=lambda x: x['claim_id'])
        self.rejected('historical claim identity changed')

    def test_historical_source_dependencies_cannot_change_across_manifests(self):
        prior = copy.deepcopy(self.payload['history'][0])
        prior['release_id'] = 'export:synthetic/0'
        prior['bindings'][0]['source_ids'] = ['source:substituted']
        self.payload['history'].insert(0, prior)
        self.payload['events'][0]['affected_release_ids'].insert(0, prior['release_id'])
        self.rejected('historical claim identity changed across manifests')

    def test_retained_claim_history_cannot_substitute_source_dependencies(self):
        claim = self.payload['projection']['claims'][0]
        binding = copy.deepcopy(self.payload['history'][0]['bindings'][0])
        binding.update(claim_id=claim['id'], claim_sha256=claim_digest(claim),
                       target=target_of(claim), source_ids=['source:substituted'])
        self.payload['history'][0]['bindings'].append(binding)
        self.payload['history'][0]['bindings'].sort(key=lambda item: item['claim_id'])
        self.rejected('historical claim identity changed; use a new claim')

    def test_historical_rights_can_vary_without_changing_immutable_claim(self):
        prior = copy.deepcopy(self.payload['history'][0])
        prior['release_id'] = 'export:synthetic/0'
        prior['bindings'][0]['rights_decision_ids'] = ['rights:earlier-projection']
        self.payload['history'].insert(0, prior)
        self.payload['events'][0]['affected_release_ids'].insert(0, prior['release_id'])
        self.assertEqual(self.errors(), [])

    def test_historical_product_and_feature_offering_scope_can_be_retired(self):
        for subject_type in ['application_product', 'application_feature']:
            with self.subTest(subject_type=subject_type):
                candidate = self.offering_withdrawal(subject_type)
                reason = candidate['events'][0]['reason']
                self.assertEqual(self.errors(candidate), [])
                self.assertEqual(candidate['events'][0]['reason'], reason)
                candidate['events'][0]['reason'] = ' '
                errors = self.errors(candidate)
                self.assertTrue(any('reason: must not be blank' in error for error in errors), errors)

    def test_offering_scope_withdrawal_covers_all_releases_and_consumers(self):
        candidate = self.offering_withdrawal(multiple_releases=True)
        self.assertEqual(self.errors(candidate), [])

    def test_offering_scope_withdrawal_rejects_each_missing_affected_release(self):
        for index in [0, 1]:
            with self.subTest(index=index):
                candidate = self.offering_withdrawal(multiple_releases=True)
                candidate['events'][0]['affected_release_ids'].pop(index)
                errors = self.errors(candidate)
                self.assertTrue(any('every affected historical projection' in error
                                    for error in errors), errors)

    def test_offering_scope_withdrawal_rejects_each_missing_consumer(self):
        for index in [0, 1, 2]:
            with self.subTest(index=index):
                candidate = self.offering_withdrawal(multiple_releases=True)
                candidate['events'][0]['consumer_dispositions'].pop(index)
                errors = self.errors(candidate)
                self.assertTrue(any('every affected consumer' in error for error in errors), errors)

    def test_retired_release_needs_a_concrete_archived_version(self):
        target = self.payload['history'][0]['bindings'][0]['target']
        target['subject'] = {'id': 'release:retired', 'entity_type': 'application_release'}
        self.payload['projection']['withdrawals'][0]['target_id'] = 'release:retired'
        self.payload['events'][0]['target_id'] = 'release:retired'
        target['version'] = '1.0'
        self.assertEqual(self.errors(), [])
        for version in (None, ' ', '\u200b'):
            with self.subTest(version=version):
                target['version'] = version
                self.rejected('historical release requires a concrete version')

    def test_one_release_withdrawal_cannot_cover_conflicting_archived_versions(self):
        history = self.payload['history']
        target = history[0]['bindings'][0]['target']
        target.update(subject={'id': 'release:retired', 'entity_type': 'application_release'},
                      version='1.0')
        self.payload['projection']['withdrawals'][0]['target_id'] = 'release:retired'
        self.payload['events'][0]['target_id'] = 'release:retired'
        prior = copy.deepcopy(history[0])
        prior['release_id'] = 'export:synthetic/0'
        prior['bindings'][0].update(claim_id='claim:earlier', claim_sha256='f' * 64)
        history.insert(0, prior)
        self.payload['events'][0]['affected_release_ids'].insert(0, prior['release_id'])
        self.assertEqual(self.errors(), [])
        target['version'] = '2.0'
        self.rejected('conflicting versions for the same application release ID')

    def test_archived_version_must_match_a_retained_release_handle_exactly(self):
        target = self.payload['history'][0]['bindings'][0]['target']
        subject = {'id': 'release:retained', 'entity_type': 'application_release'}
        self.payload['projection']['entities'].append({
            **subject, 'product_id': target['subject']['id'], 'version': '版本 2.1',
        })
        target.update(subject=subject, version='版本 2.1')
        self.assertEqual(self.errors(), [])
        target['version'] = '版本 2.1 '
        self.assertEqual(self.errors(), [
            'claim:old-name.target.version: conflicting versions for the same application release ID',
        ])
        target['subject'] = dict(subject, id='release:other')
        self.assertEqual(self.errors(), [])

    def test_archived_offering_subject_must_match_explicit_scope(self):
        candidate = self.offering_withdrawal()
        target = candidate['history'][0]['bindings'][0]['target']
        target['subject'] = {'id': 'offering:retired', 'entity_type': 'application_offering'}
        self.assertEqual(self.errors(candidate), [])

        target['scope']['offering_id'] = 'offering:other'
        self.assertEqual(self.errors(candidate), [
            'claim:old-name.scope.offering_id: historical offering subject and scope must agree',
        ])

        target['scope']['offering_id'] = 'offering:retired'
        target['subject']['id'] = 'offering:other'
        errors = self.errors(candidate)
        for fragment in ('offering subject and scope must agree', 'removed claim claim:old-name',
                         'every affected historical projection', 'every affected consumer'):
            self.assertTrue(any(fragment in error for error in errors), errors)

        target['subject']['id'] = 'offering:retired'
        target['scope']['offering_id'] = None
        self.assertEqual(self.errors(candidate), [])

    def test_unrelated_offering_cannot_clear_removed_historical_claim(self):
        candidate = self.offering_withdrawal()
        candidate['projection']['withdrawals'][0]['target_id'] = 'offering:unrelated'
        candidate['events'][0]['target_id'] = 'offering:unrelated'
        errors = self.errors(candidate)
        self.assertTrue(any('removed claim claim:old-name' in error for error in errors), errors)
        self.assertTrue(any('every affected historical projection' in error for error in errors), errors)

    def test_wrong_offering_namespace_cannot_supply_a_withdrawal_dependency(self):
        for prefix in ['source:', 'claim:', 'app:', 'feature:', 'rights:']:
            with self.subTest(prefix=prefix):
                candidate = self.offering_withdrawal()
                unrelated = prefix + 'unrelated'
                candidate['history'][0]['bindings'][0]['target']['scope']['offering_id'] = unrelated
                candidate['projection']['withdrawals'][0]['target_id'] = unrelated
                candidate['events'][0]['target_id'] = unrelated
                errors = self.errors(candidate)
                for fragment in ['historical offering must use offering: namespace',
                                 'removed claim claim:old-name',
                                 'every affected historical projection',
                                 'every affected consumer']:
                    self.assertTrue(any(fragment in error for error in errors), errors)

    def test_wrong_offering_namespace_rejected_even_with_a_valid_claim_withdrawal(self):
        for prefix in ['source:', 'claim:', 'app:']:
            with self.subTest(prefix=prefix):
                candidate = copy.deepcopy(self.payload)
                candidate['history'][0]['bindings'][0]['target']['scope']['offering_id'] = prefix + 'unrelated'
                self.assertEqual(self.errors(candidate), [
                    'claim:old-name.scope.offering_id: historical offering must use offering: namespace',
                ])

    def test_null_offering_scope_does_not_add_an_affected_release_or_consumer(self):
        candidate = self.offering_withdrawal()
        claim = candidate['projection']['claims'][0]
        prior = copy.deepcopy(candidate['history'][0])
        prior['release_id'] = 'export:synthetic/0'
        prior['bindings'][0].update(claim_id=claim['id'], claim_sha256=claim_digest(claim),
                                    target=copy.deepcopy(target_of(claim)),
                                    source_ids=claim['source_ids'])
        prior['consumers'] = [{
            'id': 'consumer:unaffected',
            'repository_url': 'https://consumer.example.invalid/unaffected',
        }]
        candidate['history'].insert(0, prior)
        self.assertEqual(self.errors(candidate), [])

    def test_historical_feature_does_not_imply_an_unrecorded_parent_dependency(self):
        candidate = self.offering_withdrawal('application_feature')
        candidate['history'][0]['bindings'][0]['target']['subject']['id'] = 'feature:retired/feature'
        candidate['projection']['withdrawals'][0]['target_id'] = 'app:retired'
        candidate['events'][0]['target_id'] = 'app:retired'
        errors = self.errors(candidate)
        self.assertTrue(any('removed claim claim:old-name' in error for error in errors), errors)
        self.assertTrue(any('every affected historical projection' in error for error in errors), errors)

    def test_current_claim_cannot_retain_a_withdrawn_offering(self):
        for include_entity in [False, True]:
            with self.subTest(include_entity=include_entity):
                candidate = self.offering_withdrawal()
                projection = candidate['projection']
                claim = projection['claims'][0]
                claim['scope']['offering_id'] = 'offering:retired'
                for decision in candidate['decisions'][:2]:
                    decision.update(target=copy.deepcopy(target_of(claim)),
                                    claim_sha256=claim_digest(claim))
                if include_entity:
                    projection['entities'].append({
                        'id': 'offering:retired', 'entity_type': 'application_offering',
                        'product_id': claim['subject']['id'], 'version': None,
                    })
                errors = self.errors(candidate)
                fragment = ('withdrawn target must be excluded' if include_entity
                            else 'offering must resolve within the subject application')
                self.assertTrue(any(error.startswith('projection.') and fragment in error
                                    for error in errors), errors)

    def test_empty_historical_release_permits_next_nonempty_or_empty_release(self):
        self.payload['history'][0]['bindings'] = []
        self.payload['projection']['withdrawals'] = []
        self.payload['events'] = []
        self.assertEqual(self.errors(), [])
        for section in ['claims', 'sources', 'rights_decisions', 'fields']:
            self.payload['projection'][section] = []
        self.payload['decisions'] = self.payload['decisions'][-1:]
        self.assertEqual(self.errors(), [])
        self.payload['projection']['entities'] = []
        self.payload['projection']['withheld'] = []
        self.payload['decisions'] = []
        self.assertEqual(self.errors(), [])

    def test_empty_history_does_not_clear_dangling_event_or_incomplete_binding(self):
        self.payload['history'][0]['bindings'] = []
        self.rejected('every affected historical projection')
        self.setUp()
        self.payload['history'][0]['bindings'][0]['source_ids'] = []
        self.rejected('too few items')

    def test_initial_projection_needs_no_invented_history_or_event(self):
        projection = self.payload['projection']
        projection['release']['previous_release_id'] = None
        projection['withdrawals'] = []
        self.payload.update(history=[], events=[])
        self.assertEqual(self.errors(), [])

    def test_schema_copies_only_target_shape_without_export_semantics(self):
        schema = load_json(ROOT / 'schemas/publication-decision.schema.json')
        export = load_json(ROOT / 'schemas/application-export.schema.json')
        self.assertEqual(schema['$defs']['subject'], export['$defs']['subject'])
        for key in ('subject', 'field', 'version', 'scope'):
            self.assertEqual(schema['$defs']['target']['properties'][key], export['$defs']['withheld']['properties'][key])

    def test_bad_types_nonfinite_and_unknown_versions_fail_without_crashing(self):
        for payload in [None, True, [], {'synthetic': True}, float('nan')]:
            with self.subTest(payload=payload):
                self.assertTrue(self.errors(payload))
        for member in ['projection', 'decisions', 'history', 'events']:
            with self.subTest(member=member):
                candidate = copy.deepcopy(self.payload)
                candidate[member] = True
                self.assertTrue(self.errors(candidate))
        self.payload['schema_version'] = 'proposal-999'
        self.rejected('must equal')

    def test_cli_exit_codes_synthetic_path_and_strict_loader(self):
        command = [sys.executable, str(ROOT / 'scripts/validate_publication.py')]
        for name, opt_in, expected in [('valid', True, 0), ('valid', False, 1), ('invalid-attribution', True, 1)]:
            with self.subTest(name=name, opt_in=opt_in):
                args = command + [str(FIXTURES / (name + '.json'))] + (['--allow-synthetic'] if opt_in else [])
                result = subprocess.run(args, capture_output=True, text=True)
                self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'copied.json'
            path.write_text(json.dumps(self.payload))
            result = subprocess.run(command + [str(path), '--allow-synthetic'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('restricted to tests/fixtures', result.stderr)
            path.write_text('{"synthetic":true,"synthetic":false}')
            result = subprocess.run(command + [str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('duplicate JSON object key', result.stderr)


if __name__ == '__main__':
    unittest.main()
