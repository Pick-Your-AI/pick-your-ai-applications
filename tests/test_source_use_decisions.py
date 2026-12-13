"""Exercise exact public source and use boundaries with fictional data."""

import datetime as dt
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "synthetic_source_use_decisions.json"
AS_OF = dt.date(2026, 10, 22)

spec = importlib.util.spec_from_file_location(
    "application_validation", ROOT / "scripts" / "validate_applications.py"
)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class SourceUseDecisionsTests(unittest.TestCase):
    def setUp(self):
        self.record = validator.load_json(FIXTURE)
        self.claim = self.record["claims"][0]
        self.admission = self.record["publication"]["fields"][0]

    def errors(self, *, as_of=AS_OF):
        return validator.validate_record(self.record, as_of=as_of, allow_synthetic=True)

    def test_exact_display_use_preserves_attribution_and_evidence_grade(self):
        self.assertEqual([], self.errors())
        self.assertEqual(["source:guide-heading"], self.claim["source_ids"])
        self.assertEqual(["display"], self.admission["uses"])
        self.assertEqual(["rights:guide-display"], self.admission["rights_decision_ids"])
        self.assertEqual("primary_documentation", self.admission["display_evidence_grade"])
        self.assertEqual("unverified", self.admission["display_verification_status"])

    def test_public_attribution_requires_a_stable_locator(self):
        source = self.record["sources"][0]
        source["url"] = source["url"].split("#")[0] + "?view=summary"
        errors = self.errors()
        self.assertTrue(
            any(
                error.startswith("sources.source:guide-heading.url: needs a stable public HTTP(S) URL")
                for error in errors
            ),
            errors,
        )

    def test_display_grant_and_pending_export_do_not_admit_export(self):
        self.admission["uses"].append("export")
        self.admission["rights_decision_ids"].append("rights:guide-export")
        self.assertIn(
            "publication: no current field-specific export rights for claim:display-name / source:guide-heading",
            self.errors(),
        )

    def test_second_public_source_needs_its_own_decision(self):
        self.claim["source_ids"].append("source:listing-title")
        self.admission["rights_decision_ids"].append("rights:listing-display")
        self.assertIn(
            "publication: no current field-specific display rights for claim:display-name / source:listing-title",
            self.errors(),
        )

    def test_display_grant_applies_only_to_the_recorded_field(self):
        self.claim["field"] = "identity.publisher"
        self.assertIn(
            "publication: no current field-specific display rights for claim:display-name / source:guide-heading",
            self.errors(),
        )

    def test_display_grant_expires_after_the_recorded_day(self):
        self.assertIn(
            "publication: no current field-specific display rights for claim:display-name / source:guide-heading",
            self.errors(as_of=AS_OF + dt.timedelta(days=1)),
        )

    def test_ordinary_intake_rejects_the_fixture(self):
        errors = validator.validate_record(self.record, as_of=AS_OF)
        self.assertTrue(any("synthetic data" in error for error in errors), errors)
