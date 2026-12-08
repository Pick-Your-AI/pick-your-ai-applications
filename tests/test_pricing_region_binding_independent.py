"""Independent #175 intake regressions using the existing synthetic fixture."""
import copy
import datetime as dt
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/synthetic_checked.json"
AS_OF = dt.date(2026, 10, 22)
spec = importlib.util.spec_from_file_location("independent_pricing_validation", ROOT / "scripts/validate_applications.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class IndependentPricingRegionTests(unittest.TestCase):
    def setUp(self):
        self.fixture_bytes = FIXTURE.read_bytes()
        self.record = json.loads(self.fixture_bytes)
        self.record["entities"].append({
            "id": "offering:synthetic-standard", "entity_type": "application_offering",
            "name": "Synthetic Standard", "product_id": self.record["record_id"],
            "version": None, "url": None,
        })
        self.canonical = copy.deepcopy(self.record)
        claim = self.record["claims"][0]
        claim.update(
            id="claim:independent-price", field="pricing.standard", fact_type="pricing",
            subject={"id": "offering:synthetic-standard", "entity_type": "application_offering"},
        )
        claim["value"] = {
            "offering_id": "offering:synthetic-standard", "plan_name": "Synthetic Standard",
            "amount_status": "known", "amount": "0", "currency": "USD", "regions": ["US"],
            "billing_period": "month", "meter": "seat-month", "commitment": "monthly",
            "tax_treatment": "unknown", "minimum_seats": 1, "included_allowance": None,
            "overage_terms": None, "promotion_conditions": None, "effective_on": "2026-10-21",
        }
        self.record["rights_decisions"][0]["fields"] = ["pricing.standard"]
        self.record["publication"]["fields"][0]["claim_id"] = claim["id"]

    def intake_errors(self, standalone, region, unknown_regions=False):
        application = copy.deepcopy(self.record)
        application["claims"][0]["scope"]["region"] = region
        if unknown_regions:
            application["claims"][0]["value"].update(amount_status="unknown", amount=None, regions=[])
        applications = {self.canonical["record_id"]: copy.deepcopy(self.canonical)}
        price = {
            "schema_version": application["schema_version"],
            "record_id": "price:independent-region-observation", "entity_type": "application_price",
            "synthetic": True, "application_id": application["record_id"],
            "offering_id": "offering:synthetic-standard",
            "claim": copy.deepcopy(application["claims"][0]),
            "sources": copy.deepcopy(application["sources"]),
            "rights_decisions": copy.deepcopy(application["rights_decisions"]),
            "publication": copy.deepcopy(application["publication"]),
            "known_unknowns": copy.deepcopy(application["known_unknowns"]),
            "research_notes": ["Synthetic independent pricing-region test; no real product."],
        }
        inputs = [application, price, applications]
        before = json.dumps(inputs, ensure_ascii=False).encode("utf-8")
        if standalone:
            errors = validator.validate_pricing_record(price, applications, as_of=AS_OF, allow_synthetic=True)
        else:
            errors = validator.validate_record(application, as_of=AS_OF, allow_synthetic=True)
        self.assertEqual(json.dumps(inputs, ensure_ascii=False).encode("utf-8"), before)
        self.assertEqual(FIXTURE.read_bytes(), self.fixture_bytes)
        return errors

    def test_contradictory_explicit_region_is_rejected_without_echoing_values(self):
        for standalone in (False, True):
            with self.subTest(standalone=standalone):
                errors = self.intake_errors(standalone, "DE")
                self.assertTrue(errors, "contradictory explicit pricing region was accepted")
                self.assertTrue(any("region" in error.casefold() for error in errors), errors)
                diagnostic = "\n".join(errors)
                self.assertNotRegex(diagnostic, r"\b(?:DE|US)\b")

    def test_matching_and_unresolved_region_controls_remain_valid(self):
        for region, unknown_regions in (("US", False), (None, False), ("DE", True)):
            for standalone in (False, True):
                with self.subTest(region=region, unknown_regions=unknown_regions, standalone=standalone):
                    self.assertEqual(self.intake_errors(standalone, region, unknown_regions), [])
