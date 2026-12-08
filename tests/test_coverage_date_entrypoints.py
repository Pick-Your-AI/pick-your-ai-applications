"""Synthetic CLI and single-clock coverage checks; no source dates are rewritten."""
import contextlib
import datetime as dt
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import coverage_dates
from coverage_membership import reconcile, reconcile_repository
import validate_planning
from test_coverage_membership import AS_OF, empty_ledger


class CoverageDateEntrypointTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='coverage-date-cli-')
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for directory in ('scripts', 'schemas', 'taxonomy', 'planning'):
            shutil.copytree(ROOT / directory, self.root / directory, ignore=shutil.ignore_patterns('__pycache__'))
        (self.root / 'coverage').mkdir()
        (self.root / 'data/applications').mkdir(parents=True)
        (self.root / 'research/candidates').mkdir(parents=True)
        self.ledger = empty_ledger()
        self.path = self.root / 'coverage/ledger.json'
        self.path.write_text(json.dumps(self.ledger), encoding='utf-8')
        self.taxonomy, self.plan, self.project = [json.loads((ROOT / path).read_text()) for path in (
            'taxonomy/taxonomy.json', 'planning/backlog.json', 'planning/project-config.json')]

    def test_public_entrypoints_reject_non_date_as_of_without_truthiness_coercion(self):
        for value in (False, 0, '2026-10-22', dt.datetime(2026, 10, 22)):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, 'as_of'):
                    validate_planning.validate(self.taxonomy, self.ledger, self.plan, self.project, as_of=value)
                with self.assertRaisesRegex(ValueError, 'as_of'):
                    reconcile(self.ledger, [], as_of=value, taxonomy=self.taxonomy)
                with self.assertRaisesRegex(ValueError, 'as_of'):
                    reconcile_repository(self.root, self.ledger, self.taxonomy, as_of=value)

    def test_repository_reconciliation_selects_utc_clock_once(self):
        moment = dt.datetime(2026, 10, 22, 23, 59, tzinfo=dt.timezone.utc)
        with patch.object(coverage_dates.dt, 'datetime') as clock:
            clock.now.return_value = moment
            result = reconcile_repository(self.root, self.ledger, self.taxonomy)
        clock.now.assert_called_once_with(dt.timezone.utc)
        self.assertTrue(all(count == 0 for count in result.values()))

    def test_planning_cli_selects_one_clock_for_plan_and_corpus(self):
        moment = dt.datetime(2026, 10, 22, 23, 59, tzinfo=dt.timezone.utc)
        output = io.StringIO()
        with patch.object(validate_planning, 'ROOT', self.root), \
                patch.object(coverage_dates.dt, 'datetime') as clock, contextlib.redirect_stdout(output):
            clock.now.return_value = moment
            validate_planning.main([])
        clock.now.assert_called_once_with(dt.timezone.utc)
        self.assertEqual('passed', json.loads(output.getvalue())['validation'])

    def test_real_cli_historical_clock_and_invalid_snapshot_preserve_files(self):
        for snapshot, expected in (('2026-10-22', 0), ('2026-10-23', 1), ('2026-99-99', 1)):
            with self.subTest(snapshot=snapshot):
                self.ledger['snapshot_date'] = snapshot
                self.path.write_text(json.dumps(self.ledger), encoding='utf-8')
                before = self.path.read_bytes()
                result = subprocess.run(
                    [sys.executable, str(self.root / 'scripts/validate_planning.py'), '--as-of', AS_OF.isoformat()],
                    capture_output=True, text=True, timeout=30,
                )
                self.assertEqual(expected, result.returncode, result.stdout + result.stderr)
                if expected:
                    self.assertIn('coverage snapshot', result.stderr)
                else:
                    self.assertEqual('passed', json.loads(result.stdout)['validation'])
                self.assertEqual(before, self.path.read_bytes())
