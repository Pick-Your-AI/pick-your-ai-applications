"""Regression tests for canonical URL matching in second-source verification.

All records and URLs here are synthetic fixtures; no network retrieval or
evidence verification is performed.
"""
import copy
import datetime as dt
from pathlib import Path
import unittest

from scripts.validate_application_export import validate_export
from scripts import validate_applications as va

ROOT = Path(__file__).resolve().parents[1]
INTAKE_FIXTURE = ROOT / 'tests/fixtures/synthetic_checked.json'
EXPORT_FIXTURE = ROOT / 'tests/fixtures/application_export/valid.json'
AS_OF = dt.date(2026, 10, 22)
REUSE_ERROR = 'independent second source must not reuse a cited primary source URL'


def intake_second_source(primary_url, second_url):
    record = va.load_json(INTAKE_FIXTURE)
    record['sources'][0]['url'] = primary_url
    second = copy.deepcopy(record['sources'][0])
    second.update(
        id='source:lab',
        authority='independent',
        publisher='Synthetic Independent Lab',
        url=second_url,
    )
    record['sources'].append(second)
    claim = record['claims'][0]
    claim['source_ids'].append(second['id'])
    claim['verification_status'] = 'verified'
    claim['verification'] = {
        'method': 'independent_second_source',
        'independent': True,
        'verifier': 'synthetic-verifier',
        'verified_on': '2026-10-22',
        'protocol_version': None,
        'receipt_url': 'https://review.example.invalid/test/1',
        'source_id': second['id'],
        'limitations': 'Synthetic second-source check only.',
    }
    record['publication'].update(state='notes', fields=[])
    return record


def export_second_source(primary_url, second_url):
    payload = va.load_json(EXPORT_FIXTURE)
    payload['sources'][0]['url'] = primary_url
    second = dict(
        payload['sources'][0],
        id='source:lab',
        authority='independent',
        publisher='Synthetic Independent Lab',
        url=second_url,
    )
    payload['sources'].append(second)
    claim = payload['claims'][0]
    field = payload['fields'][0]
    claim['source_ids'].append(second['id'])
    claim['verification_status'] = field['display_verification_status'] = 'verified'
    claim['verification'] = {
        'method': 'independent_second_source',
        'independent': True,
        'verifier': 'synthetic-verifier',
        'verified_on': '2026-10-22',
        'protocol_version': None,
        'receipt_url': 'https://review.example.invalid/test/1',
        'source_id': second['id'],
        'limitations': 'Synthetic second-source check only.',
    }
    payload['rights_decisions'].append(
        dict(payload['rights_decisions'][0], id='rights:lab', source_id=second['id'])
    )
    field['rights_decision_ids'].append('rights:lab')
    return payload


class SecondSourceUrlNormalizationTests(unittest.TestCase):
    EQUIVALENT_PAIRS = (
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/documentation'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/documentation/'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/documentation///'),
        ('https://docs.example.invalid/documentation', 'https://DOCS.EXAMPLE.INVALID/documentation'),
        ('https://docs.example.invalid/documentation', 'HTTPS://DOCS.EXAMPLE.INVALID/documentation'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid:443/documentation'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid:/documentation'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid./documentation'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/documentation#section'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/documentation#'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/documentation?'),
        ('https://docs.example.invalid/documentation', 'HTTPS://DOCS.EXAMPLE.INVALID.:443/documentation/#section'),
        ('https://docs.example.invalid/documentation#overview', 'https://docs.example.invalid/documentation#pricing'),
        ('HTTPS://DOCS.EXAMPLE.INVALID.:443/documentation/#intro', 'https://docs.example.invalid/documentation'),
        ('https://docs.example.invalid', 'https://docs.example.invalid/'),
        ('https://docs.example.invalid', 'HTTPS://DOCS.EXAMPLE.INVALID:443/#top'),
        ('http://docs.example.invalid/documentation', 'http://docs.example.invalid:80/documentation'),
        ('http://docs.example.invalid/documentation', 'HTTP://DOCS.EXAMPLE.INVALID.:80/documentation/#section'),
        ('https://bücher.example.invalid/documentation', 'https://xn--bcher-kva.example.invalid/documentation'),
        ('https://bücher.example.invalid/documentation', 'HTTPS://XN--BCHER-KVA.EXAMPLE.INVALID.:443/documentation/#s'),
        ('https://[2001:4860:abcd::1234]/documentation', 'https://[2001:4860:ABCD:0:0:0:0:1234]:443/documentation/#s'),
    )

    DISTINCT_PAIRS = (
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/other-report'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid/Documentation'),
        ('https://docs.example.invalid/documentation', 'https://lab.example.invalid/documentation'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid:8443/documentation'),
        ('https://docs.example.invalid/documentation', 'https://docs.example.invalid:80/documentation'),
        ('http://docs.example.invalid/documentation', 'http://docs.example.invalid:443/documentation'),
        ('https://docs.example.invalid/documentation', 'http://docs.example.invalid/documentation'),
        ('https://[2001:4860:abcd::1234]/documentation', 'https://[2001:4860:abcd::1235]/documentation'),
    )

    def test_equivalent_primary_and_second_source_urls_rejected_at_intake_and_export(self):
        for primary_url, second_url in self.EQUIVALENT_PAIRS:
            with self.subTest(stage='intake', primary_url=primary_url, second_url=second_url):
                intake = intake_second_source(primary_url, second_url)
                intake_before = copy.deepcopy(intake)
                intake_errors = va.validate_record(intake, as_of=AS_OF, allow_synthetic=True)
                self.assertTrue(any(REUSE_ERROR in e for e in intake_errors), intake_errors)
                self.assertEqual(intake_before, intake)

            with self.subTest(stage='export', primary_url=primary_url, second_url=second_url):
                export = export_second_source(primary_url, second_url)
                export_before = copy.deepcopy(export)
                export_errors = validate_export(export, allow_synthetic=True)
                self.assertTrue(any(REUSE_ERROR in e for e in export_errors), export_errors)
                self.assertEqual(export_before, export)

    def test_distinct_second_source_urls_still_pass_at_intake_and_export(self):
        for primary_url, second_url in self.DISTINCT_PAIRS:
            with self.subTest(stage='intake', primary_url=primary_url, second_url=second_url):
                intake = intake_second_source(primary_url, second_url)
                self.assertEqual([], va.validate_record(intake, as_of=AS_OF, allow_synthetic=True))

            with self.subTest(stage='export', primary_url=primary_url, second_url=second_url):
                export = export_second_source(primary_url, second_url)
                self.assertEqual([], validate_export(export, allow_synthetic=True))

    def test_second_primary_source_on_same_claim_is_also_normalized(self):
        primary_a = 'https://docs.example.invalid/overview'
        primary_b = 'https://docs.example.invalid/specs'
        second_variant = 'HTTPS://DOCS.EXAMPLE.INVALID.:443/specs/#details'

        with self.subTest(stage='intake'):
            intake = intake_second_source(primary_a, second_variant)
            extra_primary = dict(intake['sources'][0], id='source:primary-2', url=primary_b)
            intake['sources'].append(extra_primary)
            intake['claims'][0]['source_ids'].append(extra_primary['id'])
            intake_errors = va.validate_record(intake, as_of=AS_OF, allow_synthetic=True)
            self.assertTrue(any(REUSE_ERROR in e for e in intake_errors), intake_errors)

        with self.subTest(stage='export'):
            export = export_second_source(primary_a, second_variant)
            extra_export_primary = dict(export['sources'][0], id='source:primary-2', url=primary_b)
            export['sources'].append(extra_export_primary)
            export['sources'].sort(key=lambda item: item['id'])
            export['claims'][0]['source_ids'].append(extra_export_primary['id'])
            export['claims'][0]['source_ids'].sort()
            extra_right = dict(
                export['rights_decisions'][0],
                id='rights:primary-2',
                source_id=extra_export_primary['id'],
            )
            export['rights_decisions'].append(extra_right)
            export['rights_decisions'].sort(key=lambda item: item['id'])
            export['fields'][0]['rights_decision_ids'].append(extra_right['id'])
            export['fields'][0]['rights_decision_ids'].sort()
            export_errors = validate_export(export, allow_synthetic=True)
            self.assertTrue(any(REUSE_ERROR in e for e in export_errors), export_errors)

    def test_uncited_primary_source_does_not_block_second_source_at_intake_and_export(self):
        primary_url = 'https://docs.example.invalid/documentation'
        second_url = 'https://lab.example.invalid/report'
        uncited = {'id': 'source:uncited-primary', 'url': 'HTTPS://LAB.EXAMPLE.INVALID.:443/report/#summary'}

        with self.subTest(stage='intake'):
            intake = intake_second_source(primary_url, second_url)
            intake['sources'].append(dict(intake['sources'][0], **uncited))
            self.assertEqual([], va.validate_record(intake, as_of=AS_OF, allow_synthetic=True))

        with self.subTest(stage='export'):
            export = export_second_source(primary_url, second_url)
            export['sources'].append(dict(export['sources'][0], **uncited))
            # An export may only carry sources some claim cites, so a different claim cites this one.
            export['claims'][1]['source_ids'].append(uncited['id'])
            export['rights_decisions'].append(
                dict(export['rights_decisions'][0], id='rights:uncited-primary', source_id=uncited['id'])
            )
            export['fields'][1]['rights_decision_ids'].append('rights:uncited-primary')
            self.assertEqual([], validate_export(export, allow_synthetic=True))

    def test_primary_url_key_preserves_query_parameters_and_drops_fragments(self):
        self.assertEqual(
            va.primary_url_key('https://docs.example.invalid/documentation?v=1#a'),
            va.primary_url_key('HTTPS://DOCS.EXAMPLE.INVALID.:443/documentation/?v=1#b'),
        )
        self.assertNotEqual(
            va.primary_url_key('https://docs.example.invalid/documentation?v=1'),
            va.primary_url_key('https://docs.example.invalid/documentation?v=2'),
        )
        self.assertNotEqual(
            va.primary_url_key('https://docs.example.invalid/documentation?v=1'),
            va.primary_url_key('https://docs.example.invalid/documentation'),
        )
        # canonical_url_key still keeps fragments for identity canonical URL checks.
        self.assertNotEqual(
            va.canonical_url_key('https://docs.example.invalid/documentation#a'),
            va.canonical_url_key('https://docs.example.invalid/documentation#b'),
        )

    def test_malformed_source_urls_do_not_crash_second_source_comparison(self):
        malformed_urls = (
            'not-a-url',
            'https:///documentation',
            'https://docs.example.invalid:99999/documentation',
            'https://docs.example.invalid:abc/documentation',
            'https://[not-ipv6]/documentation',
            'https://bad..host/documentation',
            'https://' + 'a' * 70 + '.example.invalid/documentation',
            ' https://docs.example.invalid/documentation ',
        )
        for bad_url in malformed_urls:
            with self.subTest(bad_url=bad_url):
                for primary_url, second_url in (
                    ('https://docs.example.invalid/documentation', bad_url),
                    (bad_url, 'https://lab.example.invalid/report'),
                ):
                    intake = intake_second_source(primary_url, second_url)
                    intake_errors = va.validate_record(intake, as_of=AS_OF, allow_synthetic=True)
                    self.assertTrue(
                        any('needs a stable public HTTP(S) URL' in e for e in intake_errors),
                        intake_errors,
                    )

                    export = export_second_source(primary_url, second_url)
                    export_errors = validate_export(export, allow_synthetic=True)
                    self.assertTrue(
                        any('needs a stable public HTTP(S) URL' in e for e in export_errors),
                        export_errors,
                    )

        # Identical malformed URLs still report both invalid syntax and URL reuse.
        intake = intake_second_source('not-a-url', 'not-a-url')
        intake_errors = va.validate_record(intake, as_of=AS_OF, allow_synthetic=True)
        self.assertTrue(any('needs a stable public HTTP(S) URL' in e for e in intake_errors), intake_errors)
        self.assertTrue(any(REUSE_ERROR in e for e in intake_errors), intake_errors)

        export = export_second_source('not-a-url', 'not-a-url')
        export_errors = validate_export(export, allow_synthetic=True)
        self.assertTrue(any('needs a stable public HTTP(S) URL' in e for e in export_errors), export_errors)
        self.assertTrue(any(REUSE_ERROR in e for e in export_errors), export_errors)


if __name__ == '__main__':
    unittest.main()
