"""Regression tests for Pullfrog final merge review check attestation."""
import importlib.util
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / '.github' / 'scripts'


def load_pullfrog_final(env):
    """Load pullfrog_final with controlled environment and script path."""
    with mock.patch.dict(os.environ, env, clear=False):
        sys.path.insert(0, str(SCRIPTS_DIR))
        try:
            spec = importlib.util.spec_from_file_location('pullfrog_final_test_mod', SCRIPTS_DIR / 'pullfrog_final.py')
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module
        finally:
            if sys.path and sys.path[0] == str(SCRIPTS_DIR):
                sys.path.pop(0)


class PullfrogFinalCanonicalUrlTests(unittest.TestCase):
    def setUp(self):
        self.base_env = {
            'REPO': 'Pick-Your-AI/pick-your-ai-applications',
            'PR': '268',
            'GITHUB_RUN_ID': '50975318190',
            'GITHUB_RUN_ATTEMPT': '1',
            'CHECK_ID': '123456',
            'EXPECTED_HEAD': 'a' * 40,
            'EXPECTED_BASE': 'b' * 40,
            'MODEL_JOBS_OK': 'true',
            'PULLFROG_REVIEW_FOCUS': 'Verify contract invariants.',
        }

    def test_publish_step_passes_pullfrog_review_focus(self):
        workflow = (ROOT / '.github' / 'workflows' / 'pullfrog-final.yml').read_text(encoding='utf-8')
        publish_section = workflow.split('Publish the verdict for the exact candidate', 1)[1]
        self.assertIn('PULLFROG_REVIEW_FOCUS: ${{ vars.PULLFROG_REVIEW_FOCUS }}', publish_section)

    def test_finish_accepts_canonical_check_url_with_matching_focus_log_and_rejects_mismatch(self):
        pf = load_pullfrog_final(self.base_env)
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            review_dir = tmp_path / 'review'
            review_dir.mkdir()
            ctx = {
                'repository': self.base_env['REPO'],
                'pr': 268,
                'head_sha': self.base_env['EXPECTED_HEAD'],
                'base_sha': self.base_env['EXPECTED_BASE'],
                'file_inventory': [],
            }
            (review_dir / 'context.json').write_text(json.dumps(ctx), encoding='utf-8')
            old_cwd = Path.cwd()
            try:
                os.chdir(tmp_path)
                pf.CONTEXT = Path('review/context.json')
                digest = pf.packet_digest()
                lead_report = {
                    'role': 'lead',
                    'model': 'deepseek/deepseek-flash',
                    'packet_digest': digest,
                    'result': {
                        'head_sha': self.base_env['EXPECTED_HEAD'],
                        'base_sha': self.base_env['EXPECTED_BASE'],
                        'verdict': 'clear',
                        'summary': 'All checks verified.',
                        'assessments': [],
                        'additional_blockers': [],
                    },
                }
                astra_report = {
                    'role': 'astra',
                    'model': 'openai/gpt-5-astra',
                    'packet_digest': digest,
                    'result': {
                        'head_sha': self.base_env['EXPECTED_HEAD'],
                        'base_sha': self.base_env['EXPECTED_BASE'],
                        'verdict': 'clear',
                        'summary': 'No issues found.',
                        'findings': [],
                    },
                }
                opus_report = {
                    'role': 'opus',
                    'model': 'anthropic/claude-opus-4-5',
                    'packet_digest': digest,
                    'result': {
                        'head_sha': self.base_env['EXPECTED_HEAD'],
                        'base_sha': self.base_env['EXPECTED_BASE'],
                        'verdict': 'clear',
                        'summary': 'No issues found.',
                        'findings': [],
                    },
                }

                sys.path.insert(0, str(SCRIPTS_DIR))
                try:
                    import pullfrog_context
                    focus_id = pullfrog_context.focus_digest(self.base_env['PULLFROG_REVIEW_FOCUS'])
                finally:
                    if sys.path and sys.path[0] == str(SCRIPTS_DIR):
                        sys.path.pop(0)

                ext = pf.check_key({'pr': 268, 'base_sha': self.base_env['EXPECTED_BASE'],
                                    'head_sha': self.base_env['EXPECTED_HEAD']})
                check_record = {
                    'id': 123456,
                    'app': {'id': pf.ACTIONS_APP_ID},
                    'name': pf.CHECK_NAME,
                    'head_sha': self.base_env['EXPECTED_HEAD'],
                    'external_id': ext,
                    'details_url': 'https://github.com/Pick-Your-AI/pick-your-ai-applications/runs/123456',
                    'output': {'text': f'Workflow run: {pf.RUN_URL}'},
                }
                log_bytes = (
                    f'2026-12-22T00:00:01Z Repository review focus ID: {focus_id}\n'
                    f'2026-12-22T00:00:02Z Final candidate evidence: 123456 {ext}\n'
                ).encode('utf-8')

                patched = []

                def fake_request(method, path, body=None):
                    if method == 'GET' and path == 'check-runs/123456':
                        return check_record
                    if method == 'GET' and path.startswith('actions/runs/'):
                        return {'jobs': [{'id': 999, 'name': 'Register final review', 'conclusion': 'success'}]}
                    if method == 'PATCH':
                        patched.append(body)
                        return {}
                    raise AssertionError(f'Unexpected request: {method} {path}')

                env_run = {
                    **self.base_env,
                    'EXPECTED_PACKET': digest,
                    'ASTRA_RESULT': json.dumps(astra_report),
                    'OPUS_RESULT': json.dumps(opus_report),
                    'LEAD_RESULT': json.dumps(lead_report),
                    'GITHUB_STEP_SUMMARY': str(tmp_path / 'summary.md'),
                }
                with mock.patch.dict(os.environ, env_run, clear=False), \
                     mock.patch.object(pf, 'request', side_effect=fake_request), \
                     mock.patch.object(pf, 'verify_current'), \
                     mock.patch.object(pf.subprocess, 'run',
                                       return_value=mock.Mock(returncode=0, stdout=log_bytes)):
                    sys.path.insert(0, str(SCRIPTS_DIR))
                    try:
                        pf.finish()
                    finally:
                        if sys.path and sys.path[0] == str(SCRIPTS_DIR):
                            sys.path.pop(0)
                self.assertEqual(len(patched), 1)
                self.assertEqual(patched[0]['conclusion'], 'success')

                # Missing PULLFROG_REVIEW_FOCUS in finish env must reject attestation.
                with mock.patch.dict(os.environ, {**env_run, 'PULLFROG_REVIEW_FOCUS': ''}, clear=False), \
                     mock.patch.object(pf, 'request', side_effect=fake_request), \
                     mock.patch.object(pf, 'verify_current'), \
                     mock.patch.object(pf.subprocess, 'run',
                                       return_value=mock.Mock(returncode=0, stdout=log_bytes)):
                    sys.path.insert(0, str(SCRIPTS_DIR))
                    try:
                        with self.assertRaises(ValueError):
                            pf.finish()
                    finally:
                        if sys.path and sys.path[0] == str(SCRIPTS_DIR):
                            sys.path.pop(0)
            finally:
                os.chdir(old_cwd)


if __name__ == '__main__':
    unittest.main()
