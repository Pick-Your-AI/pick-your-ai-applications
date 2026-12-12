"""Benign synthetic publication-boundary checks; no rights or delivery is approved."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_applications import load_json
from scripts.validate_publication import validate_publication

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
