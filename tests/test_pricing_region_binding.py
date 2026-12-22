"""Synthetic pricing-region consistency checks; no real price or region is verified."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from test_review_regressions import AS_OF, fixture, price_fixture, v

DIAGNOSTIC = 'pricing claim region must occur in the declared price regions'


class PricingRegionBindingTests(unittest.TestCase):
    def setUp(self):
        self.app, self.price = price_fixture()

    def check_both(self) -> tuple[list[str], list[str]]:
        original = json.dumps([self.app, self.price], ensure_ascii=False)
        embedded = v.validate_record(self.app, as_of=AS_OF, allow_synthetic=True)
        parent = copy.deepcopy(self.app)
        parent['claims'] = []
        parent['publication'].update(state='notes', fields=[])
        parent_before = json.dumps(parent, ensure_ascii=False)
        standalone = v.validate_pricing_record(self.price, {parent['record_id']: parent},
                                               as_of=AS_OF, allow_synthetic=True)
        self.assertEqual(original, json.dumps([self.app, self.price], ensure_ascii=False))
        self.assertEqual(parent_before, json.dumps(parent, ensure_ascii=False))
        return embedded, standalone

    def test_exact_regions_apply_to_each_amount_status_and_both_envelopes(self):
        for status in ('known', 'unknown', 'contact_sales', 'custom'):
            for scope, regions, valid in (
                ('DE', ['US'], False), ('us', ['US'], False), (' US', ['US'], False),
                ('US', ['US', 'DE'], True), ('global', ['global'], True),
                (None, ['global'], True), (None, ['US'], True),
                ('US', ['*'], False), ('US', ['global'], False), ('東京都', ['東京都'], True),
            ):
                with self.subTest(status=status, scope=scope, regions=regions):
                    self.app, self.price = price_fixture()
                    for claim in (self.app['claims'][0], self.price['claim']):
                        claim['scope']['region'] = scope
                        claim['value'].update(regions=list(regions), amount_status=status,
                                              amount='0' if status == 'known' else None)
                    for result in self.check_both():
                        self.assertEqual([] if valid else ['claims.claim:capability: ' + DIAGNOSTIC], result)

    def test_empty_regions_retain_existing_known_and_unknown_amount_rules(self):
        for status in ('known', 'unknown', 'contact_sales', 'custom'):
            for scope in (None, 'DE', 'global'):
                with self.subTest(status=status, scope=scope):
                    self.app, self.price = price_fixture()
                    for claim in (self.app['claims'][0], self.price['claim']):
                        claim['scope']['region'] = scope
                        claim['value'].update(regions=[], amount_status=status,
                                              amount='0' if status == 'known' else None)
                    for result in self.check_both():
                        if status == 'known':
                            self.assertTrue(any('known price needs currency, region' in error for error in result), result)
                            self.assertFalse(any(DIAGNOSTIC in error for error in result), result)
                        else:
                            self.assertEqual([], result)

    def test_known_price_requires_substantive_regions_meter_and_commitment(self):
        for blank in (' ', '\t', '\u00a0', '\u200b', '\ufeff', ' \u2060\t'):
            for patch in ({'regions': [blank]}, {'regions': ['US', blank]},
                          {'meter': blank}, {'commitment': blank}):
                with self.subTest(patch=patch):
                    self.app, self.price = price_fixture()
                    for claim in (self.app['claims'][0], self.price['claim']):
                        claim['value'].update(patch)
                    for errors in self.check_both():
                        self.assertTrue(any('known price needs currency, region' in e for e in errors), errors)

    def test_known_price_preserves_nonblank_terms(self):
        for claim in (self.app['claims'][0], self.price['claim']):
            claim['value'].update(regions=['US', 'CA'], meter=' seat-month ', commitment='monthly')
        self.assertEqual(([], []), self.check_both())

    def test_reserved_price_cannot_skip_validation_by_changing_fact_type(self):
        claim = self.app['claims'][0]
        claim['field'] = 'pricing.observation'
        self.app['rights_decisions'][0]['fields'] = [claim['field']]
        claim['scope']['offering_id'] = claim['subject']['id']
        self.assertEqual([], v.validate_record(self.app, as_of=AS_OF, allow_synthetic=True))
        claim['value'].update(amount_status='contact_sales', amount=None)
        self.assertEqual([], v.validate_record(self.app, as_of=AS_OF, allow_synthetic=True))

        claim['fact_type'] = 'identity'
        for amount in (None, '0'):
            with self.subTest(amount=amount):
                claim['value']['amount'] = amount
                errors = v.validate_record(self.app, as_of=AS_OF, allow_synthetic=True)
                self.assertTrue(any('pricing.observation requires pricing fact_type' in e for e in errors), errors)

    def test_explicit_negative_cannot_stand_in_for_a_price(self):
        for claim in (self.app['claims'][0], self.price['claim']):
            claim.update(value_status='unsupported', value=False, explicit_negative_evidence=True)
        for errors in self.check_both():
            self.assertTrue(any('.value: expected type object' in e for e in errors), errors)

    def test_unrelated_claim_values_do_not_gain_pricing_semantics(self):
        record = fixture()
        record['claims'][0]['scope']['region'] = 'DE'
        record['claims'][0]['value'] = {'regions': ['US']}
        self.assertEqual([], v.validate_record(record, as_of=AS_OF, allow_synthetic=True))

    def test_unknown_pricing_claim_values_remain_null(self):
        for claim in (self.app['claims'][0], self.price['claim']):
            claim.update(value_status='unknown', value=None)
            claim['scope']['region'] = 'DE'
        self.app['publication'].update(state='notes', fields=[])
        self.price['publication'].update(state='notes', fields=[])
        self.assertEqual(([], []), self.check_both())

    def test_invalid_region_shapes_reject_before_membership(self):
        for regions in (None, 'US', 42, ['US', None]):
            with self.subTest(regions=regions):
                self.app, self.price = price_fixture()
                for claim in (self.app['claims'][0], self.price['claim']):
                    claim['scope']['region'] = 'DE'
                    claim['value']['regions'] = regions
                for result in self.check_both():
                    self.assertTrue(any('.value.regions' in error for error in result), result)
                    self.assertFalse(any(DIAGNOSTIC in error for error in result), result)

    def test_diagnostic_does_not_echo_supplied_regions(self):
        for claim in (self.app['claims'][0], self.price['claim']):
            claim['scope']['region'] = 'SYNTHETIC_SCOPE_SENTINEL'
            claim['value']['regions'] = ['SYNTHETIC_LIST_SENTINEL']
        for result in self.check_both():
            self.assertEqual(['claims.claim:capability: ' + DIAGNOSTIC], result)

    def test_real_cli_checks_embedded_and_standalone_prices_without_mutating_inputs(self):
        for standalone in (False, True):
            with tempfile.TemporaryDirectory(prefix='pricing-region-cli-') as directory:
                root = Path(directory)
                applications, prices = root / 'applications', root / 'pricing'
                applications.mkdir()
                prices.mkdir()
                for scope in ('US', 'DE', None):
                    with self.subTest(standalone=standalone, scope=scope):
                        app, price = price_fixture(real_intake=True)
                        for claim in (app['claims'][0], price['claim']):
                            claim['scope']['region'] = scope
                        if standalone:
                            app['claims'] = []
                            app['publication'].update(state='notes', fields=[])
                            (prices / 'synthetic-price.json').write_text(json.dumps(price), encoding='utf-8')
                        (applications / 'synthetic-application.json').write_text(json.dumps(app), encoding='utf-8')
                        before = {path: path.read_bytes() for path in root.rglob('*.json')}
                        result = subprocess.run(
                            [sys.executable, str(ROOT / 'scripts/validate_applications.py'),
                             '--data-dir', str(applications), '--pricing-dir', str(prices), '--as-of', AS_OF.isoformat()],
                            capture_output=True, text=True, timeout=30,
                        )
                        self.assertEqual(1 if scope == 'DE' else 0, result.returncode, result.stdout + result.stderr)
                        if scope == 'DE':
                            self.assertIn(DIAGNOSTIC, result.stderr)
                        self.assertEqual(before, {path: path.read_bytes() for path in root.rglob('*.json')})
