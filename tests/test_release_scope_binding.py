"""Synthetic release consistency checks; no product or receipt is authenticated."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from test_review_regressions import AS_OF, fixture, intake_fixture, v

DIAGNOSTIC = 'release-subject claim version must exactly match the registered release version'


class ReleaseScopeBindingTests(unittest.TestCase):
    def setUp(self):
        self.record = fixture()
        self.record['entities'].append({
            'id': 'release:synthetic-v1', 'entity_type': 'application_release',
            'name': 'Synthetic release', 'product_id': self.record['record_id'],
            'version': '版本 2.1', 'url': None,
        })
        self.record['claims'][0].update(
            subject={'id': 'release:synthetic-v1', 'entity_type': 'application_release'},
            version='版本 2.1',
        )

    def test_binding_applies_to_every_publication_and_temporal_state(self):
        for state in ('notes', 'proposed', 'eligible', 'published'):
            for temporal in ('current_state', 'version_pinned'):
                for version in ('版本 2.1', '版本 2.2', '版本 2.1 ', None):
                    with self.subTest(state=state, temporal=temporal, version=version):
                        record = copy.deepcopy(self.record)
                        record['claims'][0].update(temporal_scope=temporal, version=version)
                        record['publication'].update(
                            state=state, release_url='https://release.example.invalid/synthetic',
                            consumer_acceptance_url='https://review.example.invalid/synthetic',
                        )
                        if state in ('notes', 'proposed'):
                            record['publication']['fields'] = []
                        before = json.dumps(record, ensure_ascii=False)
                        result = v.validate_record(record, as_of=AS_OF, allow_synthetic=True)
                        self.assertEqual(version != '版本 2.1', any(DIAGNOSTIC in error for error in result), result)
                        if version == '版本 2.1':
                            self.assertEqual([], result)
                        self.assertEqual(before, json.dumps(record, ensure_ascii=False))

    def test_exact_unicode_and_padded_release_labels_remain_valid(self):
        for version in ('1.0', '版本 2.1', 'café', 'cafe\u0301', ' 版本 2.1 '):
            with self.subTest(version=version):
                record = copy.deepcopy(self.record)
                record['entities'][0]['version'] = version
                record['claims'][0]['version'] = version
                before = json.dumps(record, ensure_ascii=False)
                result = v.validate_record(record, as_of=AS_OF, allow_synthetic=True)
                self.assertEqual([], result)
                self.assertEqual(before, json.dumps(record, ensure_ascii=False))

    def test_canonically_equivalent_unicode_versions_are_not_substituted(self):
        self.record['entities'][0]['version'] = 'café'
        self.record['claims'][0]['version'] = 'cafe\u0301'
        result = v.validate_record(self.record, as_of=AS_OF, allow_synthetic=True)
        self.assertEqual(['claims.claim:capability: ' + DIAGNOSTIC], result)

    def test_value_status_does_not_bypass_release_scope(self):
        for state in ('unknown', 'not_disclosed', 'not_applicable', 'disputed', 'unsupported'):
            for version in ('版本 2.1', 'other-version'):
                with self.subTest(state=state, version=version):
                    record = copy.deepcopy(self.record)
                    record['publication'].update(state='notes', fields=[])
                    record['claims'][0].update(
                        value_status=state, value=False if state == 'unsupported' else None,
                        explicit_negative_evidence=state == 'unsupported', version=version,
                    )
                    result = v.validate_record(record, as_of=AS_OF, allow_synthetic=True)
                    self.assertEqual(version != '版本 2.1', any(DIAGNOSTIC in error for error in result), result)
                    if version == '版本 2.1':
                        self.assertEqual([], result)

    def test_product_pins_do_not_require_registered_releases(self):
        for temporal, version in (('current_state', None), ('version_pinned', '版本 3.0')):
            with self.subTest(temporal=temporal):
                record = fixture()
                record['claims'][0].update(temporal_scope=temporal, version=version)
                self.assertEqual([], v.validate_record(record, as_of=AS_OF, allow_synthetic=True))

    def test_existing_subject_resolution_and_duplicate_guards_remain(self):
        for subject, duplicate in (
            ({'id': 'release:missing', 'entity_type': 'application_release'}, False),
            ({'id': 'release:synthetic-v1', 'entity_type': 'vendor'}, False),
            ({'id': 'release:synthetic-v1', 'entity_type': 'application_release'}, True),
        ):
            with self.subTest(subject=subject, duplicate=duplicate):
                record = copy.deepcopy(self.record)
                record['claims'][0]['subject'] = subject
                if duplicate:
                    record['entities'].append({**record['entities'][0], 'name': 'Second synthetic name for same ID'})
                result = v.validate_record(record, as_of=AS_OF, allow_synthetic=True)
                fragment = 'duplicate or ambiguous entity identity' if duplicate else 'claim subject must resolve'
                self.assertTrue(any(fragment in error for error in result), result)

    def test_diagnostic_does_not_echo_supplied_version(self):
        self.record['claims'][0]['version'] = 'SYNTHETIC_UNRELATED_VERSION_SENTINEL'
        result = v.validate_record(self.record, as_of=AS_OF, allow_synthetic=True)
        self.assertEqual(['claims.claim:capability: ' + DIAGNOSTIC], result)

    def test_directory_rejects_mismatch_without_rewriting_files(self):
        # The existing intake fixture exercises non-synthetic admission only in an owned temporary directory.
        with tempfile.TemporaryDirectory(prefix='application-release-scope-') as directory:
            root = Path(directory)
            data = root / 'applications'
            data.mkdir()
            path = data / 'synthetic-test-only.json'
            for version in ('版本 2.1', '版本 2.2', None):
                with self.subTest(version=version):
                    record = intake_fixture()
                    record['entities'] = copy.deepcopy(self.record['entities'])
                    record['claims'][0].update(subject=copy.deepcopy(self.record['claims'][0]['subject']), version=version)
                    path.write_text(json.dumps(record, ensure_ascii=False), encoding='utf-8')
                    before = path.read_bytes()
                    files, errors = v.validate_directory(data, as_of=AS_OF)
                    self.assertEqual([path], files)
                    self.assertEqual(version != '版本 2.1', any(DIAGNOSTIC in error for error in errors), errors)
                    if version == '版本 2.1':
                        self.assertEqual([], errors)
                    self.assertEqual(before, path.read_bytes())

    def test_cli_rejects_mismatch_without_rewriting_files(self):
        with tempfile.TemporaryDirectory(prefix='application-release-cli-') as directory:
            root = Path(directory)
            data = root / 'applications'
            prices = root / 'pricing'
            data.mkdir()
            prices.mkdir()
            path = data / 'synthetic-test-only.json'
            for version in ('版本 2.1', '版本 2.2', None):
                with self.subTest(version=version):
                    record = intake_fixture()
                    record['entities'] = copy.deepcopy(self.record['entities'])
                    record['claims'][0].update(subject=copy.deepcopy(self.record['claims'][0]['subject']), version=version)
                    path.write_text(json.dumps(record, ensure_ascii=False), encoding='utf-8')
                    before = path.read_bytes()
                    result = subprocess.run(
                        [sys.executable, str(ROOT / 'scripts/validate_applications.py'), '--data-dir', str(data),
                         '--pricing-dir', str(prices), '--as-of', AS_OF.isoformat()],
                        capture_output=True, text=True, timeout=30,
                    )
                    self.assertEqual(0 if version == '版本 2.1' else 1, result.returncode, result.stdout + result.stderr)
                    if version != '版本 2.1':
                        self.assertIn(DIAGNOSTIC, result.stderr)
                    self.assertEqual(before, path.read_bytes())
