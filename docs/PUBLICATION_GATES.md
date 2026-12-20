# Proposed field-level publication and withdrawal gates

Refs #85, #130, #131. **Offline preparation, proposal 0.1.0.** This lane uses
the [export prototype #194](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/194),
whose original commit `89889a2ea7cd33bd74adf5587e2ec4377199ef95` is integrated on
`main`. Requalify this proposal on current `main` before its separate integration.
No real source-use permission, product evidence, release, consumer
acceptance, issue assignment or delivery is created here. The separate unmerged
source-policy lane is not adopted or made a dependency.

The [application contract](APPLICATION_CONTRACT.md), [admission policy](ADMISSION_POLICY.md),
[third-party rights](../THIRD_PARTY_RIGHTS.md), [review policy](REVIEW_POLICY.md),
[workflow](RESEARCH_WORKFLOW.md) and [ownership receipts](OWNERSHIP_HANDOFFS.md)
retain their boundaries. Research #41/#60 own canonical source-use decisions;
research #40 retains frozen shared-contract ownership. This proposal changes no
intake/export implementation, frozen contract, live ledger or receiving state.

## Proposed bundle and exact decision scope

The [schema](../schemas/publication-decision.schema.json) and
[validator](../scripts/validate_publication.py) describe a standalone JSON bundle.
`projection` is the existing candidate export, validated by **calling
`validate_export` unchanged**. Its supported wire revision, checked/active evidence,
non-author claim review, current/version scope, independent verification labels,
pricing, exact source/field/use rights, expiry, tombstones and ordering remain the
export validator's responsibility. Invalid export input stops this check. A bundle
pass cannot repair an invalid projection or convert an Unknown into a fact.

The outer bundle reuses the export prototype's JSON input boundary before shape
checks or claim digests: finite built-in JSON types, valid UTF-8, acyclic input and
the existing 100-container nesting bound. Parse/preflight diagnostics omit supplied
keys and values; shape diagnostics omit unrecognized labels. Semantic diagnostics
may identify claims/sources/rights and still require public-safe input metadata.
The CLI reuses the export-only lossless numeric round-trip loader; shared intake
parsing is unchanged. These are prototype checks, not a total-size/time quota or
proof of any source value, rights decision or receipt.

| Bundle section | Additional proposed gate |
| --- | --- |
| `schema_version`, `synthetic` | Exact `proposal-0.1.0`; marker agrees with the nested export. Synthetic opt-in is test-only. |
| `decisions` | One reconciled decision for each exact claim/source/intended-use combination. Each includes the readable subject/field/version/scope, candidate input commit, claim-content SHA-256, source ID, exact material locator/kind, terms basis, review and notices. |
| `history` | Value-free prior export manifests: release/input revision, permitted archive locator, exact historical claim digest/scope and source/right dependencies, affected consumer identities. This is an audit index, not a verified archive or permission to republish old values. |
| `events` | One reviewed event per export tombstone, with retained reason, every affected historical release and a disposition for every affected consumer. |

An `allowed` decision must resolve to an admitted claim and its cited source and
field-linked right. Its review retains the linked rights reviewer, date, receipt
and conditions, plus the exact input revision. Terms must have an active,
non-unresolved basis, stable public locator and real check date no later than the
review/candidate. The claim digest covers the entire claim, including value,
version, offering, region, locale, platform, conditions, source/evidence and review
metadata. Its encoding is UTF-8 JSON with sorted keys, compact separators,
`ensure_ascii=False`, `allow_nan=False`, **without** a final LF. This local binding
is not a transport signature, source authenticity proof or a consumer receipt.

`denied`, `unknown`, `unclear` and `withdrawn` decisions cannot admit a claim or
reference an admitted grant. They retain a nonblank explanation and resolve to an
exact null-valued export `withheld` scope. The export's coarse `rights_pending` or
`withdrawn` reason travels with that scope; the bundle preserves the more specific
rights explanation. Evidence-only Unknowns need no invented source or rights
decision. No undisclosed or restricted source value is copied to a decision.

When a nonallowed material/source/use decision is supplied, its exact withheld
scope must retain a rights-related coarse reason (rights_pending or withdrawn).
Do not substitute unknown, evidence_pending or conflict for a recorded rights
gate. Multiple source/use reasons can coexist; the separate decision records
retain each specific rationale. Evidence-only withheld scopes without such a
decision are unchanged.

## Material and intended-use boundaries

`ordinary_metadata`, `logo`, `screenshot`, `user_review` and `benchmark` are
separate material classes. Proposed reserved field families are `assets.logo…`,
`assets.screenshot…`, `reviews.…` and `benchmarks.…`; those families require their
matching class. Other fields use `ordinary_metadata`. These are validator
classification conventions, not new accepted application fields or publication
rights. Humans must confirm that the actual content matches its declared class;
a filename, source URL or MIT code license cannot clear an image, quote or review.

Display, cache, downloadable `export`, `api` and `commercial` uses require separate
decisions. The existing wire requires `export` because transferring its contents
is redistribution. A display grant alone cannot clear a downloadable/API bundle.
Use separate candidate projections when exact rights differ; every included field
must clear every intended use of that candidate. All cited sources need their own
decisions. The most permissive source cannot clear its mixed-source neighbors.

Each decision records `obligations` and exactly matching `retained_notices` for
attribution, licenses, notices, links and modifications. Kind, original safe notice
text and optional stable locator travel unchanged. An empty obligation list means
the reviewer recorded no notices for that exact material/use; it does not prove
none are legally required. The checker detects omitted recorded notices; actual
terms inspection, notice completeness and UI/download retention need human and
consumer acceptance. Review conditions are retained separately and unchanged.

## Corrections, withdrawals and historical audit

The prior release named by the candidate requires a `history` manifest. A retained
claim ID cannot change its claim digest, exact scope or source dependencies;
changed values or evidence use a new claim ID and the export's reviewed correction/tombstone. Source IDs must
also match a retained current claim. Projection-specific rights decisions may
differ across releases without changing the claim. A previous release with no
admitted claims has an empty `bindings` list; its archive manifest remains required.
Every historical claim omitted now needs an event targeting that claim or one of
its explicitly recorded dependencies: source IDs, rights decision IDs, subject ID
and non-null `target.scope.offering_id`. Historical subject IDs must use the
canonical namespace for their declared entity type. Each archived application
release subject needs a concrete version. Its exact version must match every
other binding for that release ID and the current release handle, if retained.
Historical offering scope must use the
canonical `offering:` namespace; another ID namespace is rejected and cannot
contribute an offering dependency. For an offering subject, a non-null scoped
offering ID must match the subject ID. Retiring a different offering cannot
account for that claim. The same dependency set determines both
removed-claim coverage and every affected historical projection. An offering
retirement can therefore account for an omitted product- or feature-subject claim
whose archived scope names that offering. Null offering scope adds no dependency;
parent product IDs are never inferred from historical handles or current entities.
Each event identifies exactly all historical projections whose bindings depend on
its target, with all consumers derived from those projections. The export already
excludes tombstone targets and resolves current replacement IDs; this wrapper
reuses those checks.

An event's review binds the current input commit, a non-author reviewer and the
export withdrawal's actual receipt/date. Its reason preserves the correction,
changed evidence, terms or rights rationale without exposing withdrawn content.
Consumers are derived from the affected historical manifests. Every consumer has
a `pending` disposition or a claimed `acknowledged` disposition with a safe receipt.
Pending is permitted to make incomplete work inspectable; it never establishes
propagation. Receipt authenticity and actual consumer authority require review.
No message, cache invalidation, takedown or external acknowledgement is performed.

The current consumer_id/status/receipt_url tuple does not prove correction of
every affected release or bind a receipt to a specific event and projection.
The [per-consumer receipt-scope extension](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/131#issuecomment-7130295608)
is a proposal for a separately reviewed manifest or versioned successor, not an
adopted schema here. That proposed extension would bind the consumer, event,
target, current release/input revision, exact permitted projection and that
consumer's affected historical releases/revisions, with authenticated authority;
its format and adoption still need the applicable owner decision.
Do not infer another consumer's scope or promote pending to acknowledged. Matching
IDs and a URL cannot establish archive completeness, propagation or cache removal;
H09/H10 and applicable source-use decisions remain separate.

History manifests must come from the complete permitted archive inventory. Omitted
or falsified history cannot be detected from an isolated bundle; these checks
establish consistency only for the supplied manifests. Prior values, original
source/check dates and prior rights/review receipts stay in the authorized archive,
subject to its separate retention/security permission. Digests do not prove that
archive exists or authorize preserving restricted/private evidence in public Git.
Consumers must independently accept atomic replacement, removal, rollback and
cache/export invalidation behavior before actual delivery can be claimed.

## Offline verification and remaining acceptance

```sh
python3 scripts/validate_publication.py tests/fixtures/publication_decisions/valid.json --allow-synthetic
python3 scripts/validate_publication.py tests/fixtures/publication_decisions/invalid-attribution.json --allow-synthetic
python3 scripts/validate_publication.py tests/fixtures/publication_decisions/valid.json
python3 -m unittest discover -s tests -p 'test_publication_decisions.py' -v
python3 scripts/validate_applications.py
python3 scripts/validate_planning.py
python3 -m unittest discover -s tests -v
git diff --check
```

The first command expects exit 0; invalid fixtures and the fixture without opt-in
expect exit 1. Other commands expect exit 0. CLI opt-in is restricted to resolved
paths inside `tests/fixtures`. Fixtures are original, visibly synthetic and use
reserved example hosts. They do not create permissions, research records or counts.

These fixtures do not consume or classify the current research corpus. Its records
and counters are unchanged. The executable result is offline synthetic behavior only. No real source access,
legal decision, publication eligibility, accepted handoff or runtime consumer test
is reported. Fresh factual/rights review remains necessary for every real field.

Before adoption, non-author maintainer and affected rights/contract owners review
this exact revision with the integrated export contract. APP-F03.01 actual source-use
decisions and relevant H06/H20 rights acceptance remain pending. H09 needs confirmed
pipeline responsibility and exact-revision receiving acceptance; affected website
requirements/delivery remain with #86/H10 and the website owner. Actual reviewed
revision, reviewer authority, scope, conditions, dates and receipts follow
OWNERSHIP_HANDOFFS. These decisions cannot be supplied by the synthetic reviews in
tests. Keep #85/#130/#131 open while scoped acceptance or receiving decisions are
missing. No permission grant, record generation, release or website implementation
is included in this lane.
