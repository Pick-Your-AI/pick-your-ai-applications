"""Exercise the issue 98 scenario as synthetic data, never as corpus evidence."""
import copy
import datetime as dt
import unittest
from collections import defaultdict

from test_coverage_membership import ROOT, empty_ledger
from coverage_membership import reconcile
from validate_applications import load_json, validate_record


class SyntheticCategoryCoverage98Tests(unittest.TestCase):
    def test_fixture_and_repository_reconciliation(self):
        scenario = load_json(ROOT / 'tests/fixtures/synthetic_category_coverage_98.json')
        taxonomy = load_json(ROOT / scenario['basis']['taxonomy'])
        self.assertIs(scenario['synthetic'], True)
        candidates = {c['id']: c for c in scenario['candidates']}
        self.assertEqual(len(candidates), len(scenario['candidates']))
        categories = {c['id'] for c in taxonomy['categories']}
        records = []
        for cid, candidate in candidates.items():
            if not candidate['included']:
                continue
            labels = [candidate['primary_category'], *candidate['secondary_categories']]
            self.assertEqual(len(labels), len(set(labels)))
            self.assertTrue(set(labels) <= categories)
            for facet, value in candidate['facets'].items():
                self.assertIn(value, taxonomy['facets'][facet])
            record = load_json(ROOT / 'tests/fixtures/synthetic_checked.json')
            record['record_id'] = 'app:fixture-' + cid.lower()
            record['identity']['product_id'] = record['record_id']
            for existing_claim in record['claims']:
                existing_claim['subject']['id'] = record['record_id']
            record['classification']['category_ids'] = labels
            claim = copy.deepcopy(record['claims'][0])
            claim.update(id='claim:classification', field='classification.category_ids',
                         fact_type='classification', value=labels)
            record['claims'].append(claim)
            record['classification']['classification_claim_ids'] = [claim['id']]
            self.assertEqual([], validate_record(record, taxonomy=taxonomy, as_of=dt.date(2026, 10, 22), allow_synthetic=True))
            records.append(record)

        groups = defaultdict(set)
        surveys = defaultdict(list)
        ids = set()
        excluded = 0
        for sighting in scenario['sightings']:
            self.assertNotIn(sighting['id'], ids)
            ids.add(sighting['id'])
            candidate = candidates[sighting['candidate']]
            category = sighting['category']
            self.assertIn(category, categories)
            included = candidate['included']
            if included:
                self.assertIn(category, [candidate['primary_category'], *candidate['secondary_categories']])
                groups[category].add(candidate['id'])
            else:
                excluded += 1
            surveys[category].append({'id': 'sighting:' + sighting['id'],
                'source_url': 'https://docs.example.invalid/lead', 'accessed_on': '2026-10-21',
                'product_id': 'app:fixture-' + candidate['id'].lower() if included else None,
                'disposition': 'included' if included else 'excluded',
                'reason': 'Invented fixture only.', 'synthetic': True})
        expected = scenario['expected']
        self.assertEqual(expected['sightings'], len(ids))
        self.assertEqual(expected['excluded_sightings'], excluded)
        self.assertEqual({k: set(v) for k, v in expected['admitted_products_by_category'].items()}, dict(groups))
        self.assertEqual(expected['category_memberships'], sum(map(len, groups.values())))
        self.assertEqual(set(expected['distinct_admitted_products']), set().union(*groups.values()))
        self.assertEqual(0, expected['offerings_established'])

        ledger = empty_ledger()
        ledger['rows'] = [row for row in ledger['rows'] if row['category_id'] in surveys]
        for row in ledger['rows']:
            category = row['category_id']
            row['research_status'] = 'in_progress'
            row['survey_scope']['cutoff_date'] = '2026-10-22'
            row['candidate_sightings_count'] = len(surveys[category])
            for counter in ('deduplicated_product_count', 'primary_sourced_product_count',
                            'reviewed_product_count', 'publication_eligible_product_count'):
                row[counter] = len(groups[category])
        result = reconcile(ledger, records, [{'schema_version': '0.1.0', 'category_id': k, 'sightings': v}
                                             for k, v in surveys.items()], taxonomy=taxonomy,
                           as_of=dt.date(2026, 10, 22), allow_synthetic=True)
        self.assertEqual(expected['sightings'], result['candidate_sightings_count'])
        self.assertEqual(len(expected['distinct_admitted_products']), result['deduplicated_product_count'])
        self.assertEqual(expected['offerings_established'], result['offering_count'])


if __name__ == '__main__':
    unittest.main()
