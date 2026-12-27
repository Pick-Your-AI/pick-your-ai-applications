#!/usr/bin/env python3
"""Offline proposed publication gates; no source retrieval, grants or delivery."""
# noqa: SIZE_OK - Preserve the recovered gate structure; shared input checks stay in the export dependency.
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

try:
    from .validate_application_export import validate_export, json_value_errors
    from .application_export_json import load_export_json, schema_errors
    from .validate_applications import (PREFIXES, check_schema_vocabulary, date_value,
        load_json, normalize_identity, url_errors)
except ImportError:
    from validate_application_export import validate_export, json_value_errors
    from application_export_json import load_export_json, schema_errors
    from validate_applications import (PREFIXES, check_schema_vocabulary, date_value,
        load_json, normalize_identity, url_errors)

ROOT = Path(__file__).resolve().parents[1]


def canonical(value):
    """Local digest encoding, not a transport signature or trusted archive proof."""
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False,
                      allow_nan=False)


def claim_digest(claim):
    return hashlib.sha256(canonical(claim).encode('utf-8')).hexdigest()


def target_of(claim):
    return {key: claim[key] for key in ('subject', 'field', 'version', 'scope')}


def historical_binding_dependencies(binding):
    """Explicit archived dependencies only; historical parent handles are unknown."""
    dependencies = {binding['claim_id'], *binding['source_ids'],
                    *binding['rights_decision_ids'], binding['target']['subject']['id']}
    offering_id = binding['target']['scope']['offering_id']
    # An offering subject already supplies its only possible offering dependency.
    if (binding['target']['subject']['entity_type'] != 'application_offering' and
            offering_id is not None and offering_id.startswith(PREFIXES['application_offering'])):
        dependencies.add(offering_id)
    return dependencies


def validate_publication(payload, allow_synthetic=False):
    """Return recorded-structure errors; an empty list never approves publication."""
    errors = json_value_errors(payload)
    if errors:
        return errors
    def fail(path, message):
        errors.append(f'{path}: {message}')
    schema = load_json(ROOT / 'schemas/publication-decision.schema.json')
    errors.extend(check_schema_vocabulary(schema))
    errors.extend(schema_errors(payload, schema))
    if errors:
        return sorted(set(errors))
    projection = payload['projection']
    errors.extend('projection.' + error for error in validate_export(projection, allow_synthetic))
    if errors:
        return sorted(set(errors))
    if payload['synthetic'] != projection['synthetic']:
        fail('synthetic', 'bundle and projection must agree')
    synthetic = payload['synthetic']
    release = projection['release']
    revision = release['input_revision']
    today = dt.datetime.now(dt.timezone.utc).date()
    created = dt.date.fromisoformat(release['created_on'])
    def date(value, path, nullable=False):
        parsed = date_value(value, path, errors, today, nullable=nullable)
        if parsed and parsed > created:
            fail(path, 'postdates candidate creation')
        return parsed
    def url(value, path):
        url_errors(value, path, errors, synthetic)
    def text(value, path):
        if not normalize_identity(value):
            fail(path, 'must not be blank')
    def target_text(target, path, check_version=True):
        if check_version and target['version'] is not None:
            text(target['version'], path + '.target.version')
        scope = target['scope']
        for key in ('region', 'locale', 'platform'):
            if scope[key] is not None:
                text(scope[key], f'{path}.scope.{key}')
        for condition in scope['conditions']:
            text(condition, path + '.scope.conditions')
    def ordered(items, path, key=lambda item: item):
        values = [key(item) for item in items]
        if values != sorted(values):
            fail(path, 'must be in ascending deterministic order')
    def unique(items, key, path):
        result = {}
        for item in items:
            ident = item[key]
            if ident in result:
                fail(path, f'duplicate identity {ident}')
            result[ident] = item
        ordered(items, path, lambda item: item[key])
        return result
    def review(item, proposer, path, required=False):
        if item['input_revision'] != revision:
            fail(path, 'review must bind the exact candidate input revision')
        ordered(item['conditions'], path + '.conditions')
        for condition in item['conditions']:
            text(condition, path + '.conditions')
        if required and item['status'] != 'approved':
            fail(path, 'requires approved exact-revision review')
        if item['status'] != 'pending':
            text(item['reviewer'], path + '.reviewer')
            if normalize_identity(item['reviewer']) == normalize_identity(proposer):
                fail(path, 'reviewer must differ from proposer')
            reviewed = date(item['reviewed_on'], path + '.reviewed_on')
            url(item['decision_url'], path + '.decision_url')
            return reviewed
        if any(item[key] is not None for key in ('reviewer', 'reviewed_on', 'decision_url')):
            fail(path, 'pending review must not imply a reviewer receipt')
        return None
    claims = {item['id']: item for item in projection['claims']}
    rights = {item['id']: item for item in projection['rights_decisions']}
    fields = {item['claim_id']: item for item in projection['fields']}
    withheld = {canonical(target_of(item)): item for item in projection['withheld']}
    decisions = unique(payload['decisions'], 'id', 'decisions')
    covered = set()
    for ident, decision in decisions.items():
        path = ident
        if not ident.startswith('publication:'):
            fail(path, 'must use publication: namespace')
        if not decision['claim_id'].startswith('claim:') or not decision['source_id'].startswith('source:'):
            fail(path, 'claim/source namespaces must match their roles')
        text(decision['proposer'], path + '.proposer')
        if decision['input_revision'] != revision:
            fail(path, 'decision must bind the exact input revision')
        if decision['use'] not in release['intended_uses']:
            fail(path, 'use must belong to this projection')
        key = (decision['claim_id'], decision['source_id'], decision['use'])
        if key in covered:
            fail(path, 'duplicate source/claim/use decision; reconcile history separately')
        covered.add(key)
        target = decision['target']
        target_text(target, path)
        expected_material = 'ordinary_metadata'
        for prefix, material in [('assets.logo', 'logo'), ('assets.screenshot', 'screenshot'),
                                 ('reviews.', 'user_review'), ('benchmarks.', 'benchmark')]:
            if target['field'].startswith(prefix):
                expected_material = material
        if decision['material'] != expected_material:
            fail(path, 'material kind must match the reserved field family')
        url(decision['material_url'], path + '.material_url')
        basis = decision['terms_basis']
        text(basis['description'], path + '.terms_basis.description')
        checked = date(basis['checked_on'], path + '.terms_basis.checked_on', True)
        if basis['url'] is not None:
            url(basis['url'], path + '.terms_basis.url')
        allowed = decision['decision'] == 'allowed'
        reviewed = review(decision['review'], decision['proposer'], path + '.review', allowed)
        if checked and reviewed and checked > reviewed:
            fail(path, 'terms review predates terms check')
        for group in ('obligations', 'retained_notices'):
            ordered(decision[group], path + '.' + group, canonical)
            for notice in decision[group]:
                text(notice['text'], path + '.' + group)
                if notice['url'] is not None:
                    url(notice['url'], path + '.' + group + '.url')
        if allowed:
            if decision['withheld_reason'] is not None:
                fail(path, 'allowed admission cannot also be withheld')
            if basis['kind'] == 'unresolved' or basis['state'] != 'active' or not checked or not basis['url']:
                fail(path, 'allowed admission needs active exact terms basis and check date')
            if decision['obligations'] != decision['retained_notices']:
                fail(path, 'all attribution and other obligations must be retained exactly')
            claim = claims.get(decision['claim_id'])
            if not claim:
                fail(path, 'allowed decision must resolve to an admitted claim')
                continue
            if target != target_of(claim) or decision['claim_sha256'] != claim_digest(claim):
                fail(path, 'decision must bind exact claim content, scope and version')
            if decision['source_id'] not in claim['source_ids']:
                fail(path, 'source must be cited by this exact claim')
            # A material locator can identify an asset under the cited source; it
            # is not inferred from that source's code license or public URL.
            right = rights.get(decision['rights_decision_id'])
            if not right or decision['rights_decision_id'] not in fields[claim['id']]['rights_decision_ids']:
                fail(path, 'rights decision must resolve within this admitted field')
            elif (right['source_id'] != decision['source_id'] or claim['field'] not in right['fields']
                  or decision['use'] not in right['uses']):
                fail(path, 'rights must cover the exact source/field/use')
            elif (decision['review']['reviewer'] != right['reviewer'] or
                  decision['review']['reviewed_on'] != right['decided_on'] or
                  decision['review']['decision_url'] != right['decision_url'] or
                  decision['review']['conditions'] != right['conditions']):
                fail(path, 'exact terms review must preserve the linked rights receipt and conditions')
        else:
            if not normalize_identity(decision['withheld_reason']):
                fail(path, 'nonallowed decision requires a retained withheld reason')
            if decision['rights_decision_id'] is not None:
                fail(path, 'nonallowed decisions must not reference an admitted grant')
            if decision['claim_id'] in claims or canonical(target) not in withheld:
                fail(path, 'denied/unknown/withdrawn scope must be withheld, never admitted')
            elif withheld[canonical(target)]['reason'] not in ('rights_pending', 'withdrawn'):
                fail(path, 'nonallowed decision requires rights_pending or withdrawn projection reason')
    expected = {(claim['id'], sid, use) for claim in claims.values()
                for sid in claim['source_ids'] for use in release['intended_uses']}
    if not expected.issubset(covered):
        fail('decisions', 'missing exact material/source/field/use publication decision')
    history = unique(payload['history'], 'release_id', 'history')
    if release['previous_release_id'] and release['previous_release_id'] not in history:
        fail('history', 'previous projection requires a retained archive manifest')
    affected = {}
    historical_claims = []
    historical_identities = {}
    release_versions = {item['id']: item['version'] for item in projection['entities']
                        if item['entity_type'] == 'application_release'}
    consumer_identities = {}
    for rid, entry in history.items():
        if not rid.startswith('export:') or rid == release['id']:
            fail('history', 'must identify a distinct historical export')
        url(entry['archive_url'], rid + '.archive_url')
        bindings = unique(entry['bindings'], 'claim_id', rid + '.bindings')
        consumers = unique(entry['consumers'], 'id', rid + '.consumers')
        for consumer in consumers.values():
            if consumer['id'] in consumer_identities and consumer_identities[consumer['id']] != consumer['repository_url']:
                fail(rid, 'historical consumer identity changed across manifests')
            consumer_identities[consumer['id']] = consumer['repository_url']
            if not consumer['id'].startswith('consumer:'):
                fail(rid, 'consumer must use consumer: namespace')
            url(consumer['repository_url'], rid + '.consumer.repository_url')
        for cid, binding in bindings.items():
            if not cid.startswith('claim:'):
                fail(rid, 'historical claim must use claim: namespace')
            for member, prefix in [('source_ids', 'source:'), ('rights_decision_ids', 'rights:')]:
                ordered(binding[member], rid + '.' + member)
                if any(not value.startswith(prefix) for value in binding[member]):
                    fail(rid, 'historical dependency namespace does not match role')
            target = binding['target']
            subject = target['subject']
            if not subject['id'].startswith(PREFIXES[subject['entity_type']]):
                fail(cid + '.target.subject.id', 'historical subject namespace must match entity type')
                continue
            if subject['entity_type'] == 'application_release':
                version = target['version']
                if not normalize_identity(version):
                    fail(cid + '.target.version', 'historical release requires a concrete version')
                elif release_versions.setdefault(subject['id'], version) != version:
                    fail(cid + '.target.version', 'conflicting versions for the same application release ID')
            target_text(target, cid, check_version=subject['entity_type'] != 'application_release')
            offering_id = target['scope']['offering_id']
            if offering_id is not None and not offering_id.startswith(PREFIXES['application_offering']):
                fail(cid + '.scope.offering_id', 'historical offering must use offering: namespace')
            elif (subject['entity_type'] == 'application_offering' and
                  offering_id is not None and offering_id != subject['id']):
                fail(cid + '.scope.offering_id', 'historical offering subject and scope must agree')
            historical_claims.append(binding)
            # Source dependencies are inside the digested claim, so they cannot
            # vary for an immutable claim. Rights grants belong to a projection
            # and may legitimately differ across historical releases.
            identity = (binding['claim_sha256'], canonical(target),
                        tuple(binding['source_ids']))
            if cid in historical_identities and historical_identities[cid] != identity:
                fail(cid, 'historical claim identity changed across manifests')
            historical_identities[cid] = identity
            if cid in claims and (binding['claim_sha256'] != claim_digest(claims[cid]) or
                                  target != target_of(claims[cid]) or
                                  binding['source_ids'] != claims[cid]['source_ids']):
                fail(cid, 'historical claim identity changed; use a new claim and correction event')
            for target_id in historical_binding_dependencies(binding):
                affected.setdefault(target_id, set()).add(rid)
    events = unique(payload['events'], 'withdrawal_id', 'events')
    withdrawals = {item['id']: item for item in projection['withdrawals']}
    if set(events) != set(withdrawals):
        fail('events', 'must account for every and only projection withdrawal')
    targets = set()
    for wid, event in events.items():
        withdrawal = withdrawals.get(wid)
        if not withdrawal:
            continue
        target_id = event['target_id']
        targets.add(target_id)
        text(event['reason'], wid + '.reason')
        text(event['proposer'], wid + '.proposer')
        review(event['review'], event['proposer'], wid + '.review', True)
        if target_id != withdrawal['target_id']:
            fail(wid, 'event target must equal its projection tombstone')
        if (event['review']['decision_url'] != withdrawal['decision_url'] or
                event['review']['reviewed_on'] != withdrawal['decided_on']):
            fail(wid, 'event review must preserve withdrawal receipt and date')
        expected_releases = affected.get(target_id, set())
        if not expected_releases or set(event['affected_release_ids']) != expected_releases:
            fail(wid, 'must identify every affected historical projection')
        ordered(event['affected_release_ids'], wid + '.affected_release_ids')
        expected_consumers = {consumer['id'] for rid in expected_releases
                              for consumer in history[rid]['consumers']}
        dispositions = unique(event['consumer_dispositions'], 'consumer_id', wid + '.consumer_dispositions')
        if set(dispositions) != expected_consumers:
            fail(wid, 'must retain disposition for every affected consumer')
        for disposition in dispositions.values():
            receipt = disposition['receipt_url']
            if disposition['status'] == 'acknowledged':
                url(receipt, wid + '.consumer_dispositions.receipt_url')
            elif receipt is not None:
                fail(wid, 'pending consumer disposition cannot imply acknowledgement')
    for binding in historical_claims:
        if binding['claim_id'] not in claims:
            candidates = historical_binding_dependencies(binding)
            if not candidates.intersection(targets):
                fail('history', f"removed claim {binding['claim_id']} needs a retained withdrawal reason")
    return sorted(set(errors))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('payload', type=Path)
    parser.add_argument('--allow-synthetic', action='store_true', help='test-only fixture opt-in')
    args = parser.parse_args(argv)
    try:
        if args.allow_synthetic and (ROOT / 'tests/fixtures').resolve() not in args.payload.resolve().parents:
            raise ValueError('synthetic CLI opt-in is restricted to tests/fixtures')
        errors = validate_publication(load_export_json(args.payload), args.allow_synthetic)
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        reasons = {'duplicate JSON object key', 'non-finite JSON number', 'JSON number would lose precision',
                   'synthetic CLI opt-in is restricted to tests/fixtures'}
        reason = str(exc) if str(exc) in reasons else 'unreadable or unsupported JSON input'
        print(f'Invalid publication input: {reason}', file=sys.stderr)
        return 1
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print('Offline publication proposal structurally valid; permission, truth, release and consumer delivery unverified.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
