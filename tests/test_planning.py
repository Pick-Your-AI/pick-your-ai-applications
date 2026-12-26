"""Failure cases for graph integrity, truthful coverage and Project alignment."""
import copy
import datetime as dt
import importlib.util
import json
import unittest
import tempfile
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
spec=importlib.util.spec_from_file_location('planning_validator',ROOT/'scripts/validate_planning.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
render_spec=importlib.util.spec_from_file_location('backlog_renderer',ROOT/'scripts/render_backlog.py')
renderer=importlib.util.module_from_spec(render_spec); render_spec.loader.exec_module(renderer)

AS_OF = dt.date(2026, 12, 26)
SNAPSHOT = '2026-12-12'
COMMIT_A = 'a' * 40
COMMIT_B = 'b' * 40


class PlanningTests(unittest.TestCase):
    def setUp(self):
        self.args=[json.loads((ROOT/p).read_text()) for p in ['taxonomy/taxonomy.json','coverage/ledger.json','planning/backlog.json','planning/project-config.json']]

    def reject(self, fragment):
        with self.assertRaisesRegex(ValueError,fragment): mod.validate(*self.args)

    def test_authored_plan_has_complete_distinct_hierarchy(self):
        self.assertEqual(mod.validate(*self.args)['native_relationships_internal'],134)

    def test_orphan_issue_rejected(self):
        self.args[2]['nodes'][-1]['parent_id']='APP-NOPE'; self.reject('orphan')

    def test_parent_cycle_rejected(self):
        nodes=self.args[2]['nodes']; task=next(n for n in nodes if n['kind']=='task'); parent=next(n for n in nodes if n['id']==task['parent_id']); parent['parent_id']=task['id']; self.reject('cyclic')

    def test_duplicate_checklist_identity_rejected(self):
        task=next(n for n in self.args[2]['nodes'] if n['kind']=='task'); task['subtasks'][0]['id']='APP-PROGRAM'; self.reject('duplicate delivery')

    def test_published_counts_need_prerequisites(self):
        self.args[1]['rows'][0]['published_product_count']=1; self.reject('prerequisites')

    def test_unknown_denominator_cannot_become_percentage(self):
        self.args[1]['rows'][0]['coverage_percent']=100; self.reject('without denominator')

    def test_unprovisioned_plan_cannot_claim_github_success(self):
        self.args[2]['nodes'][0]['github']['native_parent_verified']=True; self.reject('asserts live')

    def test_project_value_must_exist(self):
        self.args[2]['nodes'][0]['status']='Complete'; self.reject('Project options')

    def test_coverage_boolean_is_not_numeric_count(self):
        self.args[1]['rows'][0]['candidate_sightings_count']=True; self.reject('nonnegative integers')

    def test_unsafe_deliverable_path_rejected(self):
        self.args[2]['nodes'][0]['deliverable_paths']=['../secret']; self.reject('unsafe')

    def test_taxonomy_orphan_rejected(self):
        self.args[0]['categories'][0]['group_id']='missing'; self.reject('orphan category')

    def test_regeneration_preserves_partial_provisioning(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); (root/'.bootstrap-state.json').write_text('{}')
            with self.assertRaisesRegex(ValueError,'provisioning state exists'): renderer.guard_regeneration(root)

    def test_regeneration_preserves_live_issue_identifiers(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); (root/'planning').mkdir()
            self.args[2]['nodes'][0]['github']['number']=1
            (root/'planning/backlog.json').write_text(json.dumps(self.args[2]))
            with self.assertRaisesRegex(ValueError,'live GitHub state exists'): renderer.guard_regeneration(root)


class CoverageReceiptValidationTests(unittest.TestCase):
    def setUp(self):
        self.base_args = [
            json.loads((ROOT / p).read_text(encoding='utf-8'))
            for p in (
                'taxonomy/taxonomy.json',
                'coverage/ledger.json',
                'planning/backlog.json',
                'planning/project-config.json',
            )
        ]

    def receipt(self, **overrides):
        item = {
            'receipt_url': 'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1',
            'artifact_commit': COMMIT_A,
            'consumer_commit': COMMIT_B,
            'product_ids': ['app:synthetic-one'],
            'category_id': 'APP-C01',
            'reviewer': 'synthetic-reviewer',
            'accepted_on': SNAPSHOT,
        }
        item.update(overrides)
        return item

    def published_args(self, receipts, *, snapshot_date=SNAPSHOT, cutoff_date='2026-12-01'):
        args = copy.deepcopy(self.base_args)
        ledger = args[1]
        ledger['snapshot_date'] = snapshot_date
        row = ledger['rows'][0]
        row['research_status'] = 'in_progress'
        row['survey_scope']['cutoff_date'] = cutoff_date
        distinct = len({pid for receipt in receipts for pid in receipt['product_ids']})
        for key in (
            'candidate_sightings_count',
            'deduplicated_product_count',
            'offering_count',
            'primary_sourced_product_count',
            'reviewed_product_count',
            'publication_eligible_product_count',
            'published_product_count',
        ):
            row[key] = distinct
        row['acceptance_receipts'] = receipts
        return args

    def test_valid_receipt_controls_pass(self):
        valid_urls = (
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1',
            'https://github.com/Pick-Your-AI/synthetic-test-only/issues/509',
            'https://github.com/Pick-Your-AI/synthetic-test-only/issues/509#issuecomment-7014669653',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#issuecomment-7014669653',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#pullrequestreview-12345',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#discussion_r12345',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipts/app-c01.json',
            f'https://github.com/Pick-Your-AI/.github/blob/{COMMIT_A}/receipt.json',
        )
        for url in valid_urls:
            with self.subTest(url=url):
                args = self.published_args([self.receipt(receipt_url=url)])
                self.assertEqual(134, mod.validate(*args, as_of=AS_OF)['native_relationships_internal'])

        # Distinct comment decisions on the same tracking issue stay valid.
        args = self.published_args([
            self.receipt(
                receipt_url='https://github.com/Pick-Your-AI/synthetic-test-only/issues/509#issuecomment-100',
                product_ids=['app:synthetic-one'],
            ),
            self.receipt(
                receipt_url='https://github.com/Pick-Your-AI/synthetic-test-only/issues/509#issuecomment-200',
                product_ids=['app:synthetic-two'],
            ),
        ])
        self.assertEqual(134, mod.validate(*args, as_of=AS_OF)['native_relationships_internal'])

        # Acceptance after cutoff_date and on or before snapshot_date stays valid.
        for accepted_on in ('2026-12-01', '2026-12-10', SNAPSHOT):
            with self.subTest(accepted_on=accepted_on):
                args = self.published_args([self.receipt(accepted_on=accepted_on)], cutoff_date='2026-12-01')
                self.assertEqual(134, mod.validate(*args, as_of=AS_OF)['native_relationships_internal'])

        # Substantive reviewer names across scripts and handle spellings stay valid.
        for reviewer in ('synthetic-reviewer', '@synthetic-reviewer', '  Synthetic Reviewer ', '審査者', 'A\u200dB'):
            with self.subTest(reviewer=repr(reviewer)):
                args = self.published_args([self.receipt(reviewer=reviewer)])
                self.assertEqual(134, mod.validate(*args, as_of=AS_OF)['native_relationships_internal'])

    def test_receipt_accepted_after_snapshot_date_rejected(self):
        for accepted_on in ('2026-12-13', '2026-12-25', '2026-12-26'):
            with self.subTest(accepted_on=accepted_on):
                args = self.published_args([self.receipt(accepted_on=accepted_on)], snapshot_date=SNAPSHOT)
                with self.assertRaisesRegex(ValueError, 'exceeds snapshot date'):
                    mod.validate(*args, as_of=AS_OF)

        row = self.published_args([self.receipt(accepted_on='2026-12-13')], snapshot_date=SNAPSHOT)[1]['rows'][0]
        with self.assertRaisesRegex(ValueError, 'exceeds snapshot date'):
            mod.validate_coverage_receipts(row, AS_OF, snapshot=dt.date(2026, 12, 12))

        future_args = self.published_args([self.receipt(accepted_on='2026-12-27')], snapshot_date=SNAPSHOT)
        with self.assertRaisesRegex(ValueError, 'nonfuture canonical acceptance date'):
            mod.validate(*future_args, as_of=AS_OF)

        for bad_snapshot in ('2026-12-12', dt.datetime(2026, 12, 12), dt.date(2026, 12, 27), True):
            with self.subTest(bad_snapshot=bad_snapshot):
                with self.assertRaisesRegex(ValueError, 'snapshot date'):
                    mod.validate_coverage_receipts(row, AS_OF, snapshot=bad_snapshot)

    def test_receipt_url_rejects_arbitrary_fragments_queries_and_noncanonical_delimiters(self):
        # Fragment-based duplicate bypass (#part1 / #part2) must fail.
        with self.subTest(case='fragment_duplicate_bypass'):
            args = self.published_args([
                self.receipt(
                    receipt_url='https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#part1',
                    product_ids=['app:synthetic-one'],
                ),
                self.receipt(
                    receipt_url='https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#part2',
                    product_ids=['app:synthetic-two'],
                ),
            ])
            with self.assertRaisesRegex(ValueError, 'canonical GitHub decision'):
                mod.validate(*args, as_of=AS_OF)

        bad_urls = (
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#part1',
            'https://github.com/Pick-Your-AI/synthetic-test-only/issues/1#section',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1?',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1?#issuecomment-123',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1?w=1',
            'https://github.com/Pick-Your-AI/synthetic-test-only/issues/1#pullrequestreview-123',
            'https://github.com/Pick-Your-AI/synthetic-test-only/issues/1#discussion_r123',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#issuecomment-0',
            'https://github.com/Pick-Your-AI/synthetic-test-only/pull/1#issuecomment-123#extra',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt.json#L1',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt.json#issuecomment-1',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt.json#',
            'HTTPS://github.com/Pick-Your-AI/synthetic-test-only/pull/1',
        )
        for url in bad_urls:
            with self.subTest(url=url):
                args = self.published_args([self.receipt(receipt_url=url)])
                with self.assertRaisesRegex(ValueError, 'canonical GitHub decision'):
                    mod.validate(*args, as_of=AS_OF)

        invisible_url = f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt\u200b.json'
        with self.assertRaisesRegex(ValueError, 'whitespace or controls'):
            mod.validate(*self.published_args([self.receipt(receipt_url=invisible_url)]), as_of=AS_OF)

    def test_receipt_url_rejects_dot_empty_and_encoded_traversal_segments(self):
        bad_urls = (
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/dir/../receipt.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/./receipt.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/..',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/.',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/dir//receipt.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt.json/',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/%2e%2e/receipt.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/%2e/receipt.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/a%2fb/receipt.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/a%5cb/receipt.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt%00.json',
            f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt%e2%80%8b.json',
            'https://github.com/./../pull/1',
            'https://github.com/Pick-Your-AI/../pull/1',
        )
        for url in bad_urls:
            with self.subTest(url=url):
                args = self.published_args([self.receipt(receipt_url=url)])
                with self.assertRaisesRegex(ValueError, 'canonical GitHub decision'):
                    mod.validate(*args, as_of=AS_OF)

    def test_duplicate_receipt_url_rejects_case_and_percent_encoding_variants(self):
        duplicate_pairs = (
            (
                'https://github.com/Pick-Your-AI/Synthetic-Test-Only/pull/1',
                'https://github.com/pick-your-ai/synthetic-test-only/pull/1',
            ),
            (
                'https://github.com/Pick-Your-AI/Synthetic-Test-Only/issues/509#issuecomment-123',
                'https://github.com/pick-your-ai/synthetic-test-only/issues/509#issuecomment-123',
            ),
            (
                f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt.json',
                f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/%72eceipt.json',
            ),
        )
        for first, second in duplicate_pairs:
            with self.subTest(first=first, second=second):
                args = self.published_args([
                    self.receipt(receipt_url=first, product_ids=['app:synthetic-one']),
                    self.receipt(receipt_url=second, product_ids=['app:synthetic-two']),
                ])
                with self.assertRaisesRegex(ValueError, 'duplicate coverage acceptance receipt'):
                    mod.validate(*args, as_of=AS_OF)

        # Git blob paths remain case-sensitive.
        distinct_blob_case = self.published_args([
            self.receipt(
                receipt_url=f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/receipt.json',
                product_ids=['app:synthetic-one'],
            ),
            self.receipt(
                receipt_url=f'https://github.com/Pick-Your-AI/synthetic-test-only/blob/{COMMIT_A}/Receipt.json',
                product_ids=['app:synthetic-two'],
            ),
        ])
        self.assertEqual(134, mod.validate(*distinct_blob_case, as_of=AS_OF)['native_relationships_internal'])

    def test_receipt_rejects_blank_zero_width_format_and_control_reviewers(self):
        bad_reviewers = (
            '',
            '   ',
            '\t',
            '\u3000',
            '\u200b',
            '\u200c',
            '\u200d',
            '\u2060',
            '\ufeff',
            '\u00ad',
            '@',
            ' @ ',
            '@\u200b',
            '\u200b@',
            '\x00',
            '\x07',
            '\x1b',
            '\x7f',
            'reviewer\nline2',
        )
        for reviewer in bad_reviewers:
            with self.subTest(reviewer=repr(reviewer)):
                args = self.published_args([self.receipt(reviewer=reviewer)])
                with self.assertRaisesRegex(ValueError, 'nonempty reviewer'):
                    mod.validate(*args, as_of=AS_OF)


if __name__=='__main__': unittest.main()
