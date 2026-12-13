"""Exercise the fictional intended-use assessment against the local intake contract."""

import copy
import datetime as dt
import importlib.util
from pathlib import Path
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"
SPEC = importlib.util.spec_from_file_location(
    "application_validation", ROOT / "scripts" / "validate_applications.py"
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

OBLIGATIONS = ("attribution", "notice", "retention", "withdrawal")


class IntendedUseAssessmentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.assessment = validator.load_json(FIXTURES / "intended_use_assessment.json")
        cls.template = validator.load_json(FIXTURES / "synthetic_checked.json")
        cls.as_of = dt.date.fromisoformat(cls.assessment["as_of"])
        cls.sources = {source["id"]: source for source in cls.assessment["sources"]}
        cls.materials = {material["id"]: material for material in cls.assessment["materials"]}
        cls.decisions = {
            (row["material_id"], row["use"]): row for row in cls.assessment["decisions"]
        }

    def intake_attempt(self, material_ids, operation, *selected_decisions):
        # Build a claimed admission for this test only. Each selected test right
        # names just the source, field and operation from its synthetic receipt.
        record = copy.deepcopy(self.template)
        scope = self.assessment["scope"]
        record["synthetic"] = self.assessment["synthetic"]
        record["record_id"] = record["identity"]["product_id"] = scope["product_id"]
        record["sources"] = list(copy.deepcopy(self.sources).values())
        materials = [self.materials[material_id] for material_id in material_ids]
        field = materials[0]["field"]
        self.assertTrue(all(material["field"] == field for material in materials))
        source_ids = [material["source_id"] for material in materials]
        checked_on = max(self.sources[source_id]["accessed_on"] for source_id in source_ids)
        claim = record["claims"][0]
        claim.update(
            id="claim:intended-use",
            field=field,
            evidence_grade=materials[0]["evidence_grade"],
            source_ids=source_ids,
            checked_on=checked_on,
            temporal_scope="version_pinned",
            version=scope["version"],
            as_of=checked_on,
        )
        if field == "identity.name":
            claim.update(fact_type="identity", value=record["identity"]["name"])
        claim["subject"]["id"] = scope["product_id"]
        claim["scope"].update(
            region=scope["region"], locale=scope["locale"], platform=scope["platform"],
            conditions=[f"Fictional {scope['channel']} channel and {scope['plan']} plan."],
        )
        claim["review"]["reviewed_on"] = self.assessment["as_of"]

        rights = []
        for pair in selected_decisions:
            decision = self.decisions[pair]
            material = self.materials[decision["material_id"]]
            review = decision["review"]
            self.assertEqual(review["status"], "approved")
            rights.append({
                "id": decision["id"],
                "source_id": material["source_id"],
                "fields": [material["field"]],
                "uses": [decision["use"]],
                "decision": decision["decision"],
                "reviewer": review["reviewer"],
                "decided_on": review["reviewed_on"],
                "expires_on": decision["expires_on"],
                "decision_url": review["decision_url"],
                "conditions": [
                    condition for kind in OBLIGATIONS for condition in decision["obligations"][kind]
                ],
            })
        record["rights_decisions"] = rights
        record["publication"]["fields"][0].update(
            claim_id=claim["id"],
            uses=[operation],
            rights_decision_ids=[right["id"] for right in rights],
            display_evidence_grade=claim["evidence_grade"],
        )
        return record

    def errors(self, record, *, offset=0):
        return validator.validate_record(
            record, as_of=self.as_of + dt.timedelta(days=offset), allow_synthetic=True,
        )

    def assert_use_withheld(self, errors, operation, source_id):
        self.assertEqual(
            errors,
            [f"publication: no current field-specific {operation} rights for claim:intended-use / {source_id}"],
        )

    def assert_fixture_url(self, url):
        parsed = urlsplit(url)
        self.assertEqual(parsed.scheme, "https")
        self.assertTrue(parsed.hostname.endswith(".example.invalid"), url)
        self.assertFalse(parsed.username or parsed.password or parsed.query, url)

    def test_fixture_receipts_bind_the_exact_material_and_keep_obligations(self):
        self.assertIs(self.assessment["synthetic"], True)
        self.assertEqual(len(self.assessment["sources"]), len(self.sources))
        self.assertEqual(len(self.assessment["materials"]), len(self.materials))
        self.assertEqual(len(self.assessment["decisions"]), len(self.decisions))
        self.assertEqual(len(self.decisions), len({row["id"] for row in self.decisions.values()}))
        for source in self.sources.values():
            self.assert_fixture_url(source["url"])
        for (material_id, operation), row in self.decisions.items():
            with self.subTest(material=material_id, operation=operation):
                material = self.materials[material_id]
                self.assertIn(material["source_id"], self.sources)
                self.assertTrue(material["locator"].strip())
                self.assert_fixture_url(row["basis"]["document_url"])
                review = row["review"]
                if row["decision"] in {"allowed", "denied"}:
                    self.assertEqual(review["status"], "approved")
                    self.assertEqual(review["reviewed_revision"], material["revision"])
                    self.assertTrue(review["reviewer"].strip())
                    self.assert_fixture_url(review["decision_url"])
                    reviewed_on = dt.date.fromisoformat(review["reviewed_on"])
                    self.assertLessEqual(dt.date.fromisoformat(row["basis"]["checked_on"]), reviewed_on)
                    self.assertLessEqual(reviewed_on, self.as_of)
                    self.assertEqual(row["pending_routes"], [])
                else:
                    self.assertIn(row["decision"], {"unknown", "unclear"})
                    self.assertEqual(review["status"], "pending")
                    for name in ("reviewer", "reviewed_on", "reviewed_revision", "decision_url"):
                        self.assertIsNone(review[name])
                if row["decision"] == "allowed":
                    self.assertCountEqual(row["obligations"], OBLIGATIONS)
                    for conditions in row["obligations"].values():
                        self.assertTrue(conditions)
                        self.assertTrue(all(condition.strip() for condition in conditions))

    def test_pending_routes_identify_the_separate_evidence_and_rights_questions(self):
        expected = {
            ("guide-name", "export"): {60},
            ("guide-name", "public_repository"): {60},
            ("guide-capability", "display"): {41},
            ("listing-name", "display"): {60},
            ("benchmark-result", "commercial"): {41, 60},
        }
        actual = {}
        for pair, decision in self.decisions.items():
            routes = decision["pending_routes"]
            if routes:
                actual[pair] = {route["issue"] for route in routes}
                self.assertEqual(len(actual[pair]), len(routes))
                self.assertEqual(len({route["question"] for route in routes}), len(routes))
                for route in routes:
                    self.assertEqual(route["status"], "pending")
                    self.assertTrue(route["question"].strip())
        self.assertEqual(actual, expected)
        self.assertFalse(any(use == "automated_retrieval" for _, use in self.decisions))

    def test_display_and_cache_keep_separate_conditions_and_expiry(self):
        display = self.intake_attempt(("guide-name",), "display", ("guide-name", "display"))
        cache = self.intake_attempt(("guide-name",), "cache", ("guide-name", "cache"))
        self.assertEqual(self.errors(display), [])
        self.assertEqual(self.errors(cache), [])
        self.assertEqual(self.errors(display, offset=1), [])
        self.assert_use_withheld(self.errors(cache, offset=1), "cache", "source:guide")
        self.assertEqual(display["claims"][0]["verification_status"], "unverified")
        for kind in ("retention", "withdrawal"):
            self.assertNotEqual(
                self.decisions[("guide-name", "display")]["obligations"][kind],
                self.decisions[("guide-name", "cache")]["obligations"][kind],
            )

    def test_denied_and_unresolved_uses_stay_withheld(self):
        self.assertEqual(self.decisions[("guide-name", "api")]["decision"], "denied")
        self.assertEqual(self.decisions[("guide-name", "export")]["decision"], "unknown")
        self.assertNotIn(("guide-name", "commercial"), self.decisions)
        denied_or_pending = {"export": (), "api": (("guide-name", "api"),), "commercial": ()}
        for operation, additional_decisions in denied_or_pending.items():
            with self.subTest(operation=operation):
                record = self.intake_attempt(
                    ("guide-name",), operation, ("guide-name", "display"), *additional_decisions,
                )
                self.assert_use_withheld(self.errors(record), operation, "source:guide")

    def test_same_source_needs_a_separate_decision_for_each_field(self):
        record = self.intake_attempt(("guide-capability",), "display", ("guide-name", "display"))
        self.assert_use_withheld(self.errors(record), "display", "source:guide")

    def test_same_field_needs_a_separate_decision_from_each_source(self):
        record = self.intake_attempt(
            ("guide-name", "listing-name"), "display", ("guide-name", "display"),
        )
        self.assert_use_withheld(self.errors(record), "display", "source:listing")

    def test_retrieval_and_internal_research_are_separate_from_intake_uses(self):
        for operation in ("manual_retrieval", "internal_research"):
            with self.subTest(operation=operation):
                record = self.intake_attempt(("guide-name",), "display", ("guide-name", operation))
                self.assertEqual(
                    self.errors(record),
                    [f"$.rights_decisions[0].uses[0]: not an allowed value: {operation!r}"],
                )

    def test_ordinary_intake_rejects_the_synthetic_record(self):
        record = self.intake_attempt(("guide-name",), "display", ("guide-name", "display"))
        self.assertIn(
            "$: synthetic data is restricted to tests/fixtures",
            validator.validate_record(record, as_of=self.as_of),
        )
