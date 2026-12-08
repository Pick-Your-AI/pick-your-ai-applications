# Application export contract — proposal 0.1.0

Refs [#84](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/84),
[#128](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/128) and
[#129](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/129).
This is a concrete candidate interface for local review. It has no receiving
approval, production exporter, released catalog or website integration.
Research's frozen `contracts/v1` and local intake 0.1.0 remain unchanged.

The [wire schema](../../../schemas/application-export.schema.json) and
[offline validator](../../../scripts/validate_application_export.py) define a
complete candidate snapshot. The [consumer obligations](../../../docs/CONSUMER_CONTRACT.md)
are part of this proposal. Neither a schema pass nor the word `release` proves
release, truth, permission, reviewer authority or actual consumer delivery.

## Wire format and boundaries

| Field | Meaning and limits |
| --- | --- |
| `schema_version` | Exact export wire revision `0.1.0`, independently versioned from intake. Unknown revisions fail closed. |
| `synthetic` | Mandatory marker. `true` is accepted only through explicit test opt-in; fixtures never enter production or coverage. |
| `release` | Candidate identity `export:…`, pinned 40-character input commit, creation date, optional previous candidate ID and exact intended uses. This is metadata, not a signed/released receipt. |
| `entities` | ID, kind, parent product ID and version handles only. Names, aliases, URLs, categories and lifecycle are not silently copied from intake. A handle alone is never a displayable product fact. |
| `claims` | Only explicitly admitted facts, using the canonical intake 0.1.0 claim shape, including scope, dated evidence, grade, review and verification metadata. |
| `sources` | Only cited canonical source metadata; active public locators and sanitized original descriptions. Source access is not a reuse grant. |
| `rights_decisions` | Only referenced allowed canonical source/field/use decisions, with conditions and decision receipts. No whole-file clearance. |
| `fields` | Exactly one admission per exported claim. Displayed labels preserve the claim's actual grade/status; each field covers every declared intended use. |
| `withheld` | Subject/field/version/scope, reason and literal `null`; never the withheld research value. Not an admitted factual conclusion or source grant. |
| `withdrawals` | Value-free historical target IDs, reason, current replacement IDs, decision date and receipt. Targets are absent from the current projection. |

Research-only intake names, aliases, proposed classifications, discovery leads,
unchecked claims, disputed values, raw evidence, private reviewer information,
research notes and rights-pending values never become public facts through
projection. An identity name, alias or category needs its own admitted claim.
Public review/audit metadata must use already approved public handles and safe
receipts; its permissibility and notices also require manual review. No raw
third-party text or private evidence belongs in these fields or this repository.

## Identity, references and ordering

Product identity `app:` survives renames; newly reviewed name/alias claims replace
old claims without minting a duplicate product. Child `offering:`, `feature:` and
application `release:` IDs resolve to an `app:` parent. Releases require concrete
versions. `family:`, `vendor:`, `integration:` and `model:` are distinct handles;
external component references confer no compatibility assertion or ownership.
`claim:`, `source:`, `rights:` and `withdrawal:` have separate namespaces.
`export:` identifies a candidate snapshot, distinct from a product release.

IDs are globally unique within one snapshot, stable across candidates, never
recycled, and never based on a mutable display name alone. Changed claim values,
scope or evidence require a new claim ID and a reviewed correction; source and
rights revisions retain their evidence history. The validator cannot establish
cross-snapshot immutability. Intake IDs carry through; a producer must document
any migration rather than generate unrelated IDs from array position.

Sort entity/claim/source/rights/withdrawal arrays by `id`, fields by `claim_id`,
and set-like use/source/right/condition arrays lexicographically. Sort withheld
entries by Python `json.dumps([subject, field, version, scope], sort_keys=True)`
with its default separators and `ensure_ascii=True` (a comparison key only).
Object key order is immaterial. Claim values preserve meaningful sequence order;
producers must use a stable representation for set-valued facts. Canonical bytes
for a future integrity receipt are proposed as UTF-8 JSON with sorted keys,
compact separators, `ensure_ascii=False`, `allow_nan=False` and one final LF;
no hash/signature/receipt service is implemented here. Correct deterministic
serialization is separate from whether content is authorized and accurate.

## Evidence, Unknowns and rights

Only active, checked, approved `known` or explicit-negative `unsupported` facts
are admitted. A source check remains `unverified` unless the canonical independent
verification requirements are met. `primary_documentation`, `vendor_claim`,
`independent_measurement` and `estimate` remain distinct labels. Estimates and
measurements carry method/limitations. Dates are real, nonfuture calendar dates;
current-state `as_of` equals `checked_on`. There is no automatic evidence TTL.
Candidate chronology applies only to defined evidence/review/rights/withdrawal
dates and pricing `effective_on`, never arbitrary keys within claim values.
Verification `source_id` is null when unused; any supplied reference must resolve
to active evidence cited by that claim and cleared for its exact field and uses.
Release-subject versions must match the release handle in claims and withheld entries.

Unknown/disputed/not-disclosed facts stay outside admitted claims. `withheld`
uses `unknown`, `evidence_pending`, `rights_pending`, `conflict` or `withdrawn`;
its `value` is always null. A reviewed pricing observation may be known while
its numeric `amount_status` is `unknown`, `contact_sales` or `custom`: amount
remains null under the canonical pricing shape. Only a sourced known amount
may be `"0"`. Currency, region, meter, period, commitment, tax and limits retain
their conditions and Unknowns; no total-cost comparison is implied.
`pricing.observation` is reserved for `fact_type: pricing` and always requires the
pinned canonical pricing shape. Other pricing claims also require that shape.
An explicit claim region must occur in any nonempty price `regions` list (exact
identifier match); null claim region or empty price regions means Unknown, never
global availability. Nonempty regions must agree even when the amount is unknown.

Every cited source needs a nonexpired allowed decision for the exact claim
field and every intended use. The candidate must declare `export`, since the
wire is itself redistribution. Display-only permission cannot clear export,
API or commercial reuse. Mixed-source facts need every source cleared; preserve
all attribution and conditions. A repository MIT license, public URL or approved
review is not a source-use grant. Rights expiration is enforced separately
from evidence freshness. Structural receipts are not proof of legal permission.

## Corrections, removal and migration

An untriaged correction request does not withdraw a fact. Once reviewed evidence
moves to `recheck_required`, `withdrawn` or `superseded`, omit its value from the
next candidate and record the reviewed tombstone. Rights withdrawal similarly
excludes affected claims and their unused source/right metadata. Consumers must
invalidate affected cached/display/export values; history retains the decision
and old IDs without republishing withdrawn payloads. Where old values may be
retained privately is a separate rights/security decision.

Rebrands retain the product ID and publish reviewed name/alias claims. Merges
retire duplicate IDs with one successor; splits list multiple successors and
must not silently redirect to one. Replacement IDs resolve in the new snapshot;
old targets can refer to a prior snapshot and never reappear as current IDs.
Each target has one reconciled tombstone, even when multiple successors exist.
Full-snapshot replacement removes absent fields; absence supplies no false,
free or Unsupported conclusion. Authorized removal from an actual consumer
requires that consumer's implementation and acknowledgement, neither provided here.

All wire changes require a new schema revision and a migration note identifying
changed semantics, ID mappings, Unknown/default handling, withdrawal behavior,
rollback conditions and affected owners. Consumers pin an exact supported
revision; no silent upgrades or guessed defaults. No compatibility promise is
made across pre-1.0 revisions. Release integrity, actual retained-history
policy and version negotiation require receiving review before adoption.

## Offline checks

```sh
python scripts/validate_application_export.py tests/fixtures/application_export/valid.json --allow-synthetic
python -m unittest discover -s tests -p 'test_application_export.py' -v
```

Without `--allow-synthetic`, that fixture must fail with exit 1. CLI test opt-in
is restricted to `tests/fixtures`; the Python API's `allow_synthetic=True` is
for tests only. The valid fixture includes an unknown price, a rename with a
stable product ID and an excluded old name claim. Standalone invalid JSON fixtures
and unit-test mutations reject withdrawn values, unsupported versions, missing evidence, ambiguous
IDs, rights gaps and display-label upgrades. They prove only local behavior.
