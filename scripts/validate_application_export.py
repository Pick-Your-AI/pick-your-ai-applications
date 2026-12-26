#!/usr/bin/env python3
"""Offline candidate-projection checks; no exporter, network or receiving approval."""
# noqa: SIZE_OK - Retain the recovered wire validator for review traceability; input checks are separate.
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

try:
    from .validate_applications import (CONTROL_STATE_FIELDS, PREFIXES, check_schema_vocabulary, cited_primary_urls, date_value,
        has_known_price_context, load_json, normalize_identity, url_errors)
    from .application_export_json import json_value_errors, load_export_json, schema_errors
except ImportError:
    from validate_applications import (CONTROL_STATE_FIELDS, PREFIXES, check_schema_vocabulary, cited_primary_urls, date_value,
        has_known_price_context, load_json, normalize_identity, url_errors)
    from application_export_json import json_value_errors, load_export_json, schema_errors

ROOT = Path(__file__).resolve().parents[1]


def validate_export(payload, allow_synthetic=False) -> list[str]:
    """Return sorted, unique errors. Validity does not certify facts, rights or release."""
    schema = load_json(ROOT / 'schemas/application-export.schema.json')
    errors = json_value_errors(payload)
    if errors:
        return errors
    today = dt.datetime.now(dt.timezone.utc).date()
    created = None
    def fail(path, message):
        errors.append(f'{path}: {message}')
    def date(value, path, nullable=False):
        parsed = date_value(value, path, errors, today, nullable=nullable)
        if created and parsed and parsed > created:
            fail('release.created_on', 'predates candidate evidence or decision metadata')
        return parsed
    def url(value, path):
        url_errors(value, path, errors, synthetic)
    errors.extend(check_schema_vocabulary(schema))
    errors.extend(schema_errors(payload, schema))
    if errors:
        return sorted(set(errors))
    synthetic = payload['synthetic']
    if synthetic and not allow_synthetic:
        fail('$', 'synthetic exports are restricted to tests/fixtures; opt-in is test-only')
    def ordered(values, path, key=lambda x: x):
        keys = [key(v) for v in values]
        if keys != sorted(keys):
            fail(path, 'must be in ascending deterministic order')
    release = payload['release']
    if not release['id'].startswith('export:'):
        fail('release.id', 'must use export: namespace, distinct from application release:')
    if release['previous_release_id'] == release['id']:
        fail('release.previous_release_id', 'cannot refer to itself')
    if release['previous_release_id'] and not release['previous_release_id'].startswith('export:'):
        fail('release.previous_release_id', 'must use export: namespace')
    created = date(release['created_on'], 'release.created_on')
    ordered(release['intended_uses'], 'release.intended_uses')
    if 'export' not in release['intended_uses']:
        fail('release.intended_uses', 'wire redistribution requires explicit export use')
    maps = {}
    all_ids = {release['id']}
    for name, prefix in [('entities', None), ('claims', 'claim:'), ('sources', 'source:'),
                         ('rights_decisions', 'rights:'), ('withdrawals', 'withdrawal:')]:
        ordered(payload[name], name, lambda x: x['id'])
        maps[name] = {}
        for item in payload[name]:
            ident = item['id']
            if ident in all_ids:
                fail(name, f'duplicate global ID {ident}')
            all_ids.add(ident)
            maps[name][ident] = item
            if prefix and not ident.startswith(prefix):
                fail(name, f'{ident} must use {prefix} namespace')
    entities, claims, sources, rights = [maps[k] for k in ['entities','claims','sources','rights_decisions']]
    for ident, entity in entities.items():
        kind = entity['entity_type']
        if not ident.startswith(PREFIXES[kind]):
            fail(ident, 'entity namespace must match kind')
        parent = entities.get(entity['product_id'])
        if kind == 'application_product':
            if entity['product_id'] != ident:
                fail(ident, 'application product must own its own handle')
        elif kind in {'application_release','application_offering','application_feature'}:
            if not parent or parent['entity_type'] != 'application_product':
                fail(ident, 'child must resolve to an application product')
        elif entity['product_id'] is not None:
            fail(ident, 'external/family/vendor handles must have null product_id')
        if kind == 'application_release' and not normalize_identity(entity['version']):
            fail(ident, 'application release needs a concrete version')
    def subject_ok(subject, path):
        if entities.get(subject['id'], {}).get('entity_type') != subject['entity_type']:
            fail(path, 'subject must resolve to the exact entity kind')
    def scope_ok(claim, path):
        subject_ok(claim['subject'], path)
        subject_node = entities.get(claim['subject']['id'], {})
        if subject_node.get('entity_type') == 'application_release' and claim['version'] != subject_node['version']:
            fail(path, 'claim version must match the application release')
        offering = claim['scope']['offering_id']
        if offering:
            node = entities.get(offering, {})
            if node.get('entity_type') != 'application_offering' or node.get('product_id') != subject_node.get('product_id'):
                fail(path, 'offering must resolve within the subject application')
            if claim['subject']['entity_type'] == 'application_offering' and offering != claim['subject']['id']:
                fail(path, 'offering subject and scope must agree')
        ordered(claim['scope']['conditions'], path + '.scope.conditions')
    used_sources, used_rights = set(), set()
    scopes = set()
    def scope_key(c):
        return json.dumps([c['subject'], c['field'], c['version'], c['scope']], sort_keys=True)
    for cid, claim in claims.items():
        scope_ok(claim, cid)
        key = scope_key(claim)
        if key in scopes:
            fail(cid, 'conflicting duplicate field/version/scope requires reconciliation')
        scopes.add(key)
        if claim['value_status'] not in {'known','unsupported'} or claim['value'] is None:
            fail(cid, 'only known/unsupported admitted facts; unknowns belong in withheld')
        if claim['source_status'] != 'checked' or not claim['source_ids']:
            fail(cid, 'admitted facts require checked evidence')
        if claim['evidence_state'] != 'active':
            fail(cid, 'withdrawn, superseded or recheck-required claims are excluded')
        if claim['value_status'] == 'unsupported' and (claim['value'] is not False or not claim['explicit_negative_evidence']):
            fail(cid, 'unsupported requires explicit negative evidence and literal false')
        ordered(claim['source_ids'], cid + '.source_ids')
        used_sources.update(claim['source_ids'])
        checked = date(claim['checked_on'], cid + '.checked_on')
        date(claim['as_of'], cid + '.as_of', True)
        if claim['temporal_scope'] == 'current_state' and claim['as_of'] != claim['checked_on']:
            fail(cid, 'current-state as_of must equal checked_on')
        if claim['temporal_scope'] == 'version_pinned' and not normalize_identity(claim['version']):
            fail(cid, 'version-pinned claim requires version')
        review = claim['review']
        reviewed = date(review['reviewed_on'], cid + '.review.reviewed_on')
        if review['status'] != 'approved' or not normalize_identity(review['reviewer']) or normalize_identity(review['reviewer']) == normalize_identity(claim['researcher']):
            fail(cid, 'admitted facts require a non-author approved review')
        if not normalize_identity(claim['researcher']):
            fail(cid, 'researcher must not be blank')
        url(review['decision_url'], cid + '.review.decision_url')
        if checked and reviewed and reviewed < checked:
            fail(cid, 'review predates source check')
        if not any(sources.get(s, {}).get('authority') == 'primary' for s in claim['source_ids']):
            fail(cid, 'checked evidence requires a primary source')
        for sid in claim['source_ids']:
            source = sources.get(sid)
            if not source or source['state'] != 'active':
                fail(cid, f'missing or inactive evidence source {sid}')
            elif checked and source['accessed_on'] > checked.isoformat():
                fail(cid, 'source access is later than source check')
        verification = claim['verification']
        if claim['verification_status'] == 'verified':
            if not verification or not verification['independent']:
                fail(cid, 'verified needs independent verification evidence')
            else:
                verified = date(verification['verified_on'], cid + '.verification.verified_on')
                url(verification['receipt_url'], cid + '.verification.receipt_url')
                primary_publishers = {normalize_identity(sources[s]['publisher']) for s in claim['source_ids'] if s in sources and sources[s]['authority'] == 'primary'}
                if normalize_identity(verification['verifier']) in primary_publishers | {normalize_identity(claim['researcher']), ''}:
                    fail(cid, 'verifier must be independent of researcher and primary publisher')
                if checked and verified and verified < checked:
                    fail(cid, 'verification predates source check')
                if not normalize_identity(verification['limitations']):
                    fail(cid, 'verification requires limitations')
                if verification['method'] == 'reproduced_test' and not normalize_identity(verification['protocol_version']):
                    fail(cid, 'reproduced test requires a pinned protocol')
                sid = verification['source_id']
                if sid is not None and (sid not in claim['source_ids'] or sources.get(sid, {}).get('state') != 'active'):
                    fail(cid, 'verification source must resolve to active cited evidence with field/use rights')
                if verification['method'] == 'independent_second_source':
                    sid = verification['source_id']
                    if sid not in claim['source_ids'] or sources.get(sid, {}).get('authority') != 'independent' or normalize_identity(sources.get(sid, {}).get('publisher')) in primary_publishers:
                        fail(cid, 'second-source verification requires a cited independent publisher')
                    elif sources[sid]['url'] in cited_primary_urls(claim, sources):
                        fail(cid, 'independent second source must not reuse a cited primary source URL')
        elif verification is not None:
            fail(cid, 'unverified must not carry a verification receipt')
        if claim['evidence_grade'] == 'independent_measurement' and claim['verification_status'] != 'verified':
            fail(cid, 'independent_measurement requires verified evidence')
        if claim['evidence_grade'] in {'estimate','independent_measurement'} and not normalize_identity(claim['method_and_limitations']):
            fail(cid, 'grade requires method and limitations')
        reserved_price = claim['field'] == 'pricing.observation'
        if reserved_price and claim['fact_type'] != 'pricing':
            fail(cid, 'pricing.observation requires pricing fact_type')
        if claim['fact_type'] == 'pricing' or reserved_price:
            price = claim['value']
            price_errors = schema_errors(price, schema['$defs']['pricing'], cid + '.value')
            errors.extend(price_errors)
            if not price_errors:
                date(price['effective_on'], cid + '.value.effective_on')
                if claim['subject']['id'] != price['offering_id'] or claim['scope']['offering_id'] != price['offering_id'] or entities.get(price['offering_id'], {}).get('entity_type') != 'application_offering':
                    fail(cid, 'price requires its exact offering subject and scope')
                if claim['temporal_scope'] != 'current_state':
                    fail(cid, 'pricing must be current-state')
                region = claim['scope']['region']
                if region is not None and price['regions'] and region not in price['regions']:
                    fail(cid, 'explicit claim region contradicts the price regions')
                if price['amount_status'] == 'known':
                    if price['amount'] is None or not has_known_price_context(price):
                        fail(cid, 'known price requires decimal amount, currency, region, period, meter and commitment')
                elif price['amount'] is not None:
                    fail(cid, 'unknown/custom/contact-sales amount must remain null')
        if (
            claim['field'] in CONTROL_STATE_FIELDS
            and claim['value_status'] == 'known'
            and isinstance(claim['value'], dict)
            and isinstance(claim['value'].get('state'), dict)
        ):
            control_state = claim['value']['state']
            if control_state.get('documented_status') == 'explicitly_unavailable' and 'configuration_status' in control_state:
                fail(cid + '.value.state', 'explicitly_unavailable cannot also carry configuration_status; omit configuration_status or record separately scoped claims')
    for sid, source in sources.items():
        if not normalize_identity(source['publisher']):
            fail(sid + '.publisher', 'publisher must not be blank')
        date(source['accessed_on'], sid + '.accessed_on')
        url(source['url'], sid + '.url')
    for rid, right in rights.items():
        if right['source_id'] not in sources:
            fail(rid, 'rights source does not resolve')
        date(right['decided_on'], rid + '.decided_on')
        if right['expires_on'] is not None:
            try:
                expires = dt.date.fromisoformat(right['expires_on'])
                if expires.isoformat() != right['expires_on'] or expires < today:
                    fail(rid, 'rights have expired or expiry is noncanonical')
            except ValueError:
                fail(rid, 'expiry must be a real date')
        if right['decision'] != 'allowed' or not normalize_identity(right['reviewer']):
            fail(rid, 'projection requires allowed rights with recorded reviewer')
        url(right['decision_url'], rid + '.decision_url')
        for key in ['fields','uses','conditions']:
            ordered(right[key], rid + '.' + key)
    ordered(payload['fields'], 'fields', lambda x: x['claim_id'])
    field_ids = set()
    for field in payload['fields']:
        cid = field['claim_id']
        if cid in field_ids:
            fail('fields', f'duplicate admitted claim {cid}')
        field_ids.add(cid)
        claim = claims.get(cid)
        if not claim:
            fail('fields', f'unresolved claim {cid}')
            continue
        if field['display_verification_status'] != claim['verification_status'] or field['display_evidence_grade'] != claim['evidence_grade']:
            fail(cid, 'display labels must exactly preserve evidence grade/status')
        if set(field['uses']) != set(release['intended_uses']):
            fail(cid, 'field uses must cover exactly this candidate intended uses')
        for key in ['uses','rights_decision_ids']:
            ordered(field[key], cid + '.' + key)
        used_rights.update(field['rights_decision_ids'])
        for rid in field['rights_decision_ids']:
            if rid not in rights:
                fail(cid, f'unresolved rights decision {rid}')
        for sid in claim['source_ids']:
            for use in release['intended_uses']:
                if not any(rights.get(rid, {}).get('source_id') == sid and claim['field'] in rights[rid]['fields'] and use in rights[rid]['uses'] for rid in field['rights_decision_ids'] if rid in rights):
                    fail(cid, f'missing exact field/source/{use} rights for {sid}')
    if field_ids != set(claims):
        fail('fields', 'must admit every and only exported claim; no research-only claim values')
    if used_sources != set(sources) or used_rights != set(rights):
        fail('$', 'only referenced evidence and rights may enter the projection')
    ordered(payload['withheld'], 'withheld', scope_key)
    withheld_keys = set()
    for item in payload['withheld']:
        scope_ok(item, 'withheld')
        key = scope_key(item)
        if key in scopes or key in withheld_keys:
            fail('withheld', 'must not duplicate an admitted or withheld exact scope')
        withheld_keys.add(key)
    withdrawn_targets = set()
    for withdrawal in payload['withdrawals']:
        wid = withdrawal['id']
        target = withdrawal['target_id']
        if target in withdrawn_targets:
            fail(wid, 'target must have exactly one reconciled withdrawal')
        withdrawn_targets.add(target)
        if target in all_ids:
            fail(wid, 'withdrawn target must be excluded from the current projection')
        if not target.startswith(tuple(PREFIXES.values()) + ('claim:','source:','rights:')):
            fail(wid, 'withdrawal target must be an entity/claim/source/rights identity')
        date(withdrawal['decided_on'], wid + '.decided_on')
        url(withdrawal['decision_url'], wid + '.decision_url')
        ordered(withdrawal['replacement_ids'], wid + '.replacement_ids')
        if any(r not in entities and r not in claims for r in withdrawal['replacement_ids']):
            fail(wid, 'replacement must resolve to a current entity or claim')
    return sorted(set(errors))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('payload', type=Path)
    parser.add_argument('--allow-synthetic', action='store_true', help='test-only fixture opt-in')
    args = parser.parse_args(argv)
    try:
        if args.allow_synthetic and (ROOT / 'tests/fixtures').resolve() not in args.payload.resolve().parents:
            raise ValueError('synthetic CLI opt-in is restricted to tests/fixtures')
        errors = validate_export(load_export_json(args.payload), args.allow_synthetic)
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        reasons = {'duplicate JSON object key', 'non-finite JSON number', 'JSON number would lose precision',
                   'synthetic CLI opt-in is restricted to tests/fixtures'}
        reason = str(exc) if str(exc) in reasons else 'unreadable or unsupported JSON input'
        print(f'Invalid export input: {reason}', file=sys.stderr)
        return 1
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print('Candidate projection structurally valid; facts, rights, release and consumer acceptance unverified.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
