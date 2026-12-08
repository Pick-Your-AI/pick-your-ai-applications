"""Benign synthetic input-boundary checks; no network or consumer execution."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_application_export import validate_export
from scripts.validate_applications import load_json

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/fixtures/application_export/valid.json'


class ExportInputTests(unittest.TestCase):
    def test_invalid_text_rejects_without_echoing_placeholder_keys(self):
        for value in ('\ud800', {'synthetic_placeholder': '\udfff'}, {'\ud800': 'synthetic value'}):
            with self.subTest(value=repr(value)):
                payload = load_json(FIXTURE)
                payload['claims'][1]['value'] = value
                original = copy.deepcopy(payload)
                errors = validate_export(payload, allow_synthetic=True)
                self.assertTrue(errors)
                diagnostic = '\n'.join(errors)
                diagnostic.encode('utf-8')
                self.assertNotIn('synthetic_placeholder', diagnostic)
                self.assertEqual(original, payload)

    def test_wrong_shape_diagnostics_omit_unrecognized_labels(self):
        for field in ('extra', 'enum'):
            with self.subTest(field=field):
                payload = load_json(FIXTURE)
                if field == 'extra':
                    payload['synthetic_unrecognized_label'] = 'synthetic value'
                else:
                    payload['sources'][0]['authority'] = 'synthetic_unrecognized_label'
                errors = validate_export(payload, allow_synthetic=True)
                self.assertTrue(errors)
                self.assertNotIn('synthetic_unrecognized_label', '\n'.join(errors))

    def test_valid_unicode_and_shared_values_remain_unchanged(self):
        payload = load_json(FIXTURE)
        shared = {'説明': 'café e\u0301 😀'}
        payload['claims'][1]['value'] = [shared, shared]
        before = json.dumps(payload, ensure_ascii=False)
        self.assertEqual([], validate_export(payload, allow_synthetic=True))
        self.assertEqual(before, json.dumps(payload, ensure_ascii=False))

    def test_bounded_non_json_shapes_fail_cleanly(self):
        nested = 'synthetic leaf'
        for _ in range(101):
            nested = [nested]
        cycle = []
        cycle.append(cycle)
        for value in (nested, cycle, {'synthetic': {1, 2}}):
            with self.subTest(kind=type(value).__name__):
                payload = load_json(FIXTURE)
                payload['claims'][1]['value'] = value
                self.assertTrue(validate_export(payload, allow_synthetic=True))

    def test_cli_parse_diagnostics_omit_placeholder_keys_and_values(self):
        with tempfile.TemporaryDirectory(prefix='export-input-') as directory:
            path = Path(directory) / 'synthetic.json'
            for text, fragment in (
                ('{"synthetic_placeholder": 1, "synthetic_placeholder": 2}', 'duplicate JSON object key'),
                ('{"synthetic_placeholder": NaN}', 'non-finite JSON number'),
                ('{"synthetic_placeholder":', 'Invalid export input'),
            ):
                with self.subTest(fragment=fragment):
                    path.write_text(text, encoding='utf-8')
                    before = path.read_bytes()
                    result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_application_export.py'), str(path)],
                                            capture_output=True, text=True, timeout=30)
                    self.assertEqual(1, result.returncode)
                    self.assertIn(fragment, result.stderr)
                    self.assertNotIn('synthetic_placeholder', result.stderr)
                    self.assertNotIn('Traceback', result.stderr)
                    self.assertEqual(before, path.read_bytes())

    def test_cli_preserves_numeric_round_trips_or_rejects_loss(self):
        with tempfile.TemporaryDirectory(prefix='export-numbers-', dir=ROOT / 'tests/fixtures') as directory:
            path = Path(directory) / 'synthetic.json'
            payload = load_json(FIXTURE)
            payload['claims'][1]['value'] = 'SYNTHETIC_NUMBER'
            template = json.dumps(payload)
            for token, expected in (('0.1', 0), ('0.1000', 0), ('1e3', 0),
                                    ('0.10000000000000001', 1), ('1e-1000', 1), ('1e-9999999999999999999', 1)):
                with self.subTest(token=token):
                    path.write_text(template.replace('"SYNTHETIC_NUMBER"', token), encoding='utf-8')
                    before = path.read_bytes()
                    result = subprocess.run([sys.executable, str(ROOT / 'scripts/validate_application_export.py'),
                                             str(path), '--allow-synthetic'], capture_output=True, text=True, timeout=30)
                    self.assertEqual(expected, result.returncode, result.stdout + result.stderr)
                    if expected:
                        self.assertNotIn(token, result.stderr)
                        self.assertNotIn('Traceback', result.stderr)
                    self.assertEqual(before, path.read_bytes())
