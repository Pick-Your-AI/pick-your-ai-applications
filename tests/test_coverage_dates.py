"""Synthetic date-boundary regressions; no source checks or acceptance claims."""
import copy
import datetime as dt
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from coverage_dates import validate_coverage_dates, validate_sighting_date
from coverage_membership import COUNTERS, reconcile
from validate_planning import validate

AS_OF = dt.date(2026, 10, 22)


def date_ledger():
    return {
        "snapshot_date": "2026-10-22",
        "rows": [{"category_id": "APP-C01", "candidate_sightings_count": 1,
                  "survey_scope": {"cutoff_date": "2026-10-21"}}],
    }


class CoverageDateHelperTests(unittest.TestCase):
    def test_returns_dates_and_preserves_historical_snapshot(self):
        ledger = date_ledger()
        original = copy.deepcopy(ledger)
        self.assertEqual(
            (AS_OF, {"APP-C01": dt.date(2026, 10, 21)}),
            validate_coverage_dates(ledger, as_of=dt.date(2026, 11, 18)),
        )
        self.assertEqual(original, ledger)

    def test_default_uses_utc_current_date(self):
        today = dt.datetime.now(dt.timezone.utc).date()
        ledger = date_ledger()
        ledger["snapshot_date"] = today.isoformat()
        self.assertEqual(today, validate_coverage_dates(ledger)[0])

    def test_snapshot_is_required_real_canonical_and_nonfuture(self):
        for value in (None, "", "2026-99-99", "2026-02-30", "20261022",
                      "2026-W43-4", "2026-10-22T00:00:00", " 2026-10-22",
                      "2026-10-23", AS_OF, 20261022, True):
            with self.subTest(value=value):
                ledger = date_ledger()
                ledger["snapshot_date"] = value
                with self.assertRaisesRegex(ValueError, "coverage snapshot"):
                    validate_coverage_dates(ledger, as_of=AS_OF)
        ledger = date_ledger()
        del ledger["snapshot_date"]
        with self.assertRaisesRegex(ValueError, "coverage snapshot"):
            validate_coverage_dates(ledger, as_of=AS_OF)

    def test_cutoff_is_real_canonical_and_nonfuture_even_without_percentages(self):
        for value in ("", "2026-02-30", "20261021", "2026-10-21 ",
                      "2026-10-23", 20261021, True):
            with self.subTest(value=value):
                ledger = date_ledger()
                ledger["rows"][0]["survey_scope"]["cutoff_date"] = value
                with self.assertRaisesRegex(ValueError, "survey cutoff"):
                    validate_coverage_dates(ledger, as_of=AS_OF)

    def test_cutoff_cannot_exceed_historical_snapshot(self):
        ledger = date_ledger()
        ledger["snapshot_date"] = "2026-10-20"
        with self.assertRaisesRegex(ValueError, "cutoff exceeds snapshot"):
            validate_coverage_dates(ledger, as_of=AS_OF)

    def test_missing_and_null_cutoff_allowed_only_without_sightings(self):
        for scope in ({}, {"cutoff_date": None}):
            with self.subTest(scope=scope):
                ledger = date_ledger()
                row = ledger["rows"][0]
                row["survey_scope"] = scope
                with self.assertRaisesRegex(ValueError, "sightings require"):
                    validate_coverage_dates(ledger, as_of=AS_OF)
                row["candidate_sightings_count"] = 0
                self.assertEqual({"APP-C01": None},
                                 validate_coverage_dates(ledger, as_of=AS_OF)[1])

    def test_empty_rows_return_an_empty_map(self):
        ledger = date_ledger()
        ledger["rows"] = []
        self.assertEqual((AS_OF, {}), validate_coverage_dates(ledger, as_of=AS_OF))

    def test_malformed_ledger_rows_scope_and_duplicate_categories_are_clean_errors(self):
        malformed = [None, [], {"snapshot_date": "2026-10-22"},
                     {"snapshot_date": "2026-10-22", "rows": [None]}]
        for field, value in (("category_id", []), ("category_id", ""),
                             ("candidate_sightings_count", True),
                             ("candidate_sightings_count", -1),
                             ("survey_scope", None), ("survey_scope", [])):
            ledger = date_ledger()
            ledger["rows"][0][field] = value
            malformed.append(ledger)
        repeated = date_ledger()
        repeated["rows"].append(copy.deepcopy(repeated["rows"][0]))
        malformed.append(repeated)
        for ledger in malformed:
            with self.subTest(ledger=ledger), self.assertRaises(ValueError):
                validate_coverage_dates(ledger, as_of=AS_OF)

    def test_as_of_requires_exact_date_for_both_helpers(self):
        for value in (dt.datetime(2026, 10, 22), "2026-10-22", False, 0):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "as_of"):
                    validate_coverage_dates(date_ledger(), as_of=value)
                with self.assertRaisesRegex(ValueError, "as_of"):
                    validate_sighting_date("2026-10-21", cutoff=AS_OF, as_of=value)

    def test_access_on_or_before_cutoff_is_valid(self):
        for value in ("2026-10-20", "2026-10-21"):
            self.assertEqual(dt.date.fromisoformat(value), validate_sighting_date(
                value, cutoff=dt.date(2026, 10, 21), as_of=AS_OF))

    def test_access_after_cutoff_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "access exceeds survey cutoff"):
            validate_sighting_date("2026-10-22", cutoff=dt.date(2026, 10, 21),
                                   as_of=AS_OF)

    def test_actual_sighting_requires_cutoff_even_when_ledger_claims_zero(self):
        with self.assertRaisesRegex(ValueError, "sightings require"):
            validate_sighting_date("2026-10-21", cutoff=None, as_of=AS_OF)

    def test_sighting_access_and_cutoff_types_are_checked(self):
        for value in (None, "2026-02-30", "20261021", "2026-10-23", True):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "candidate access"):
                validate_sighting_date(value, cutoff=AS_OF, as_of=AS_OF)
        for cutoff in ("2026-10-21", dt.datetime(2026, 10, 21), dt.date(2026, 10, 23)):
            with self.subTest(cutoff=cutoff), self.assertRaisesRegex(ValueError, "sighting cutoff"):
                validate_sighting_date("2026-10-21", cutoff=cutoff, as_of=AS_OF)


class CoverageDateWiringTests(unittest.TestCase):
    """Fail on the pre-wiring base; pass once the two callers use the helpers."""

    def setUp(self):
        self.args = [json.loads((ROOT / path).read_text()) for path in (
            "taxonomy/taxonomy.json", "coverage/ledger.json",
            "planning/backlog.json", "planning/project-config.json")]
        ledger = self.args[1]
        ledger["snapshot_date"] = AS_OF.isoformat()
        for row in ledger["rows"]:
            row.update({counter: 0 for counter in COUNTERS})
            row["research_status"] = "not_started"
            row["acceptance_receipts"] = []
            row.pop("coverage_basis", None)
            row["survey_scope"] = {"cutoff_date": None}
        self.ledger = copy.deepcopy(ledger)
        self.ledger["rows"] = self.ledger["rows"][:1]
        row = self.ledger["rows"][0]
        row["candidate_sightings_count"] = 1
        row["research_status"] = "in_progress"
        row["survey_scope"]["cutoff_date"] = "2026-10-21"
        self.survey = {"schema_version": "0.1.0", "category_id": row["category_id"],
                       "sightings": [{"id": "sighting:date-fixture",
                           "source_url": "https://docs.example.invalid/lead",
                           "accessed_on": "2026-10-21", "product_id": None,
                           "disposition": "unresolved", "reason": "Synthetic date boundary only.",
                           "synthetic": True}]}

    def reconcile(self):
        return reconcile(self.ledger, [], [self.survey], as_of=AS_OF,
                         taxonomy=self.args[0], allow_synthetic=True)

    def test_valid_isolated_planning_and_sighting_baselines(self):
        self.assertEqual(134, validate(*self.args, as_of=AS_OF)["native_relationships_internal"])
        self.assertEqual(1, self.reconcile()["candidate_sightings_count"])

    def test_planning_rejects_malformed_snapshot_without_percentage(self):
        self.args[1]["snapshot_date"] = "2026-99-99"
        with self.assertRaisesRegex(ValueError, "coverage snapshot"):
            validate(*self.args, as_of=AS_OF)

    def test_planning_rejects_cutoff_after_snapshot_without_percentage(self):
        self.args[1]["rows"][0]["survey_scope"]["cutoff_date"] = "2026-10-22"
        self.args[1]["snapshot_date"] = "2026-10-21"
        with self.assertRaisesRegex(ValueError, "cutoff exceeds snapshot"):
            validate(*self.args, as_of=AS_OF)

    def test_reconcile_rejects_malformed_snapshot(self):
        self.ledger["snapshot_date"] = "2026-99-99"
        with self.assertRaisesRegex(ValueError, "coverage snapshot"):
            self.reconcile()

    def test_reconcile_rejects_sighting_after_declared_cutoff(self):
        self.survey["sightings"][0]["accessed_on"] = "2026-10-22"
        with self.assertRaisesRegex(ValueError, "access exceeds survey cutoff"):
            self.reconcile()

    def test_reconcile_rejects_actual_sighting_under_null_cutoff(self):
        self.ledger["rows"][0]["candidate_sightings_count"] = 0
        self.ledger["rows"][0]["survey_scope"]["cutoff_date"] = None
        with self.assertRaisesRegex(ValueError, "sightings require"):
            self.reconcile()


if __name__ == "__main__":
    unittest.main()
