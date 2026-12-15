"""Exercise taxonomy boundaries with synthetic records and the checked-in vocabulary."""

import copy
import datetime as dt
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from coverage_membership import COUNTERS, reconcile
from validate_applications import load_json, validate_record

AS_OF = dt.date(2026, 10, 22)
TRANSLATION = "APP-C04"
VIDEO = "APP-C16"


class TaxonomyCaseTests(unittest.TestCase):
    def setUp(self):
        self.taxonomy = load_json(ROOT / "taxonomy" / "taxonomy.json")
        self.fixture = load_json(ROOT / "tests" / "fixtures" / "synthetic_checked.json")

    def product(self, slug, *categories):
        record = copy.deepcopy(self.fixture)
        product_id = f"app:synthetic-{slug}"
        record["record_id"] = product_id
        record["identity"].update(
            product_id=product_id,
            name=f"Synthetic {slug}",
            canonical_url=f"https://product.example.invalid/{slug}",
        )
        record["publication"].update(state="notes", fields=[])
        record["rights_decisions"] = []
        record["claims"] = []
        record["classification"].update(
            category_ids=list(categories), classification_claim_ids=[], facet_notes=[],
        )
        if categories:
            self.add_classification_claim(record, "classification.category_ids", list(categories))
        return record

    def add_classification_claim(self, record, field, value):
        claim = copy.deepcopy(self.fixture["claims"][0])
        claim.update(id=f"claim:{field}", field=field, fact_type="classification", value=value)
        claim["subject"]["id"] = record["record_id"]
        record["claims"].append(claim)
        record["classification"]["classification_claim_ids"].append(claim["id"])
        return claim

    def errors(self, record):
        return validate_record(record, as_of=AS_OF, allow_synthetic=True, taxonomy=self.taxonomy)

    def test_overlapping_workflows_count_distinct_products_globally(self):
        localizer = self.product("video-localizer", TRANSLATION, VIDEO)
        translator = self.product("document-translator", TRANSLATION)
        editor = self.product("clip-editor", VIDEO)
        self.add_classification_claim(localizer, "facets.access_surface", ["web", "desktop"])

        date = AS_OF.isoformat()
        ledger = {"snapshot_date": date, "rows": []}
        surveys = []
        category_products = (
            (TRANSLATION, (localizer, translator)),
            (VIDEO, (localizer, editor)),
        )
        for category, products in category_products:
            ledger["rows"].append({
                **dict.fromkeys(COUNTERS, 0),
                "category_id": category,
                "survey_scope": {"cutoff_date": date},
                "candidate_sightings_count": 2,
                "deduplicated_product_count": 2,
                "primary_sourced_product_count": 2,
                "reviewed_product_count": 2,
            })
            sightings = []
            for product in products:
                product_id = product["record_id"]
                key = f"{category.lower()}-{product_id.removeprefix('app:')}"
                sightings.append({
                    "id": f"sighting:{key}",
                    "source_url": f"https://docs.example.invalid/{key}",
                    "accessed_on": date,
                    "product_id": product_id,
                    "disposition": "included",
                    "reason": "Synthetic workflow example.",
                    "synthetic": True,
                })
            surveys.append({"schema_version": "0.1.0", "category_id": category, "sightings": sightings})

        totals = reconcile(ledger, [localizer, translator, editor], surveys, as_of=AS_OF,
                           taxonomy=self.taxonomy, allow_synthetic=True)
        self.assertEqual(4, totals["candidate_sightings_count"])
        self.assertEqual(3, totals["deduplicated_product_count"])

    def test_facets_alone_do_not_admit_a_product_to_coverage(self):
        record = self.product("unclassified-workflow")
        self.add_classification_claim(record, "facets.audience", "educator")
        self.add_classification_claim(record, "facets.access_surface", "web")
        language = self.add_classification_claim(record, "facets.language_coverage", None)
        language.update(
            value_status="unknown",
            source_status="unchecked",
            source_ids=[],
            checked_on=None,
            as_of=None,
            method_and_limitations="No source was checked for this synthetic language-coverage claim.",
        )
        language["scope"]["locale"] = "fr-CA"
        language["review"].update(
            status="pending", reviewer=None, reviewed_on=None, decision_url=None,
        )

        self.assertEqual([], self.errors(record))
        with self.assertRaisesRegex(ValueError, "unclassified admitted product"):
            reconcile({"snapshot_date": AS_OF.isoformat(), "rows": []}, [record], as_of=AS_OF,
                      taxonomy=self.taxonomy, allow_synthetic=True)

    def test_category_ids_and_facet_values_use_canonical_case(self):
        invalid_surface = "facet value is not in the current taxonomy: access_surface"
        cases = (
            ("app-c04", "web", "category ID is not in the current taxonomy: app-c04"),
            (TRANSLATION, "Web", invalid_surface),
            (TRANSLATION, ["web", "Desktop"], invalid_surface),
        )
        for category, surface, message in cases:
            with self.subTest(category=category, surface=surface):
                record = self.product("document-translator", category)
                self.add_classification_claim(record, "facets.access_surface", surface)
                self.assertEqual([f"classification: {message}"], self.errors(record))

    def test_unknown_facet_values_still_require_canonical_facet_names(self):
        for field, expected in (
            ("facets.language_coverage", []),
            ("facets.language_coverag", [
                "classification: facet is not in the current taxonomy: language_coverag",
            ]),
        ):
            with self.subTest(field=field):
                record = self.product("video-localizer", TRANSLATION)
                claim = self.add_classification_claim(record, field, None)
                claim.update(value_status="unknown", source_status="unchecked",
                             source_ids=[], checked_on=None, as_of=None)
                claim["review"].update(status="pending", reviewer=None,
                                       reviewed_on=None, decision_url=None)
                self.assertEqual(expected, self.errors(record))
