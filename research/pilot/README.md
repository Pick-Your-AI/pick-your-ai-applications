# Bounded application acceptance pilot — proposed protocol

## Recovery boundary — 2026-12-08

This restores the [published historical packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/134#issuecomment-6962540750)
for review. The matrix's preparation dates, corpus observation, issue readback and
offline results describe the original November revision, not today's default.
The [separately dated current structural observation](validation.md#current-structural-observation-2026-12-08)
records present files and missing prerequisites. A missing rights register is not
a verified empty register. No real products are selected, and no owner, artifact
or receipt slot is filled by this restoration.

## Historical preparation context — 2026-11-17

Refs #87, #134, #135 (APP-F06.04). Prepared 2026-11-17. This is local
preparation on combined revision `7761ff612be585e23cfe0329eb14853d9096bec4`;
the stacked source-use, admission, taxonomy, export and other proposals are not
merged or adopted by this contribution. Main at preparation was
`89e663afad0e112e060402a21e8cdaa5591e22ac`. Privacy-preserving commit transport
and real receiving inputs remain blocked. No remote write is part of this work.

The question is whether a small eligible application subset can travel from
real source research to an accepted consumer artifact. **No real pilot has run.**
The [matrix](acceptance-matrix.json) has `selected_products: []`: the repository
has zero real application/pricing records, an empty source-use register, and 12
D01 sightings with unresolved disposition and null product IDs. Those sightings
are discovery leads, not deduplicated, reviewed or rights-cleared pilot products.
No fixture, generated receipt, empty projection or passing test fills that gap.

## Bound and selection order

Propose at most three distinct real products: one hosted, one enterprise and one
open-source application. These are sampling strata, not mutually exclusive
product facts; assign each selected product to one stratum with an explicit
reason and never count one ID twice. Use an application experience, not a model,
feature, integration component or consulting agency. The denominator is the
actual selected product IDs, currently zero. No coverage percentage is meaningful
at zero; three successful cases would still establish no near-exhaustive coverage.

1. An accepted pilot coordinator first confirms scope, live issue ownership,
   receiving venues and accountable roles. The live #87/#134/#135 readback on
   2026-11-17 found all open, unassigned and without comments. Roles below describe
   responsibility needed; they assign nobody. Preserve subsequent live decisions.
2. Before selection, identify each prospective source, exact material/revision,
   literal field paths and every proposed operation. Require independently
   reviewed, in-scope permission for the operations actually needed: manual
   retrieval, internal research and public repository publication as applicable,
   then export, display, caching, redistribution, API and commercial contexts as
   applicable. Unneeded operations must be expressly out of scope. Do not acquire
   material through an unapproved method while investigating its permission.
3. Apply the proposed source-use policy (`research/foundations/source-policy.md`,
   a missing prerequisite on current main that must be restored and reviewed)
   separately to each
   source/material/field/use tuple, including upstream dependencies and public
   provenance/review metadata. Retain basis, exact terms/license revision, actual
   inspection date, independent reviewer/authority, real decision receipt,
   obligations, expiry and withdrawal conditions. A public URL, software MIT
   license or another source's permission clears none of these automatically.
   Unknown, unclear, denied, expired or withdrawn tuples block that field/use.
4. From permission-screened prospects, select at most one per stratum in stable
   canonical-product-ID order after resolving identity. Record each considered
   prospect's disposition and evidence without copying restricted material. Do
   not select a lead merely to fill a slot. If any stratum lacks an eligible
   product, retain the gap; completing a smaller scope needs an explicit reviewed
   scope disposition. Do not waive rights or fabricate a replacement.
5. Freeze the selected IDs, inclusion reasons, exact fields/uses and producer
   commit before executing the pilot. A later replacement, changed source or
   wider use starts a new scoped review, with the earlier decision retained.

Permission screening and identity work can be documented without admission. A
selected product still needs complete real records and factual review before
projection. This protocol selects nothing from the current unresolved corpus.

### Proposed joint assignment for overlapping strata

The [selection refinement](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/134#issuecomment-7143803434)
specifies step 4 for coordinator and independent review; it is not an accepted
selection or permission decision. After identity reconciliation and the existing
source/material/literal-field/intended-use screen, build a finite mapping of
canonical product IDs to only their independently supported, permission-screened
strata for the frozen proposed fields/uses. Exclude unresolved identities and
unreviewed, denied, expired, withdrawn or incomplete permission tuples. A cleared
product/stratum pair does not clear another pair; retain permitted exclusion
dispositions and unknowns.

Propose an injective assignment: at most one product per stratum and one stratum
per product. First maximize filled strata, at most three. Break ties by exact
canonical-ID strings in fixed order hosted, enterprise, open_source, with missing
after any present ID; do not use locale folding or treat this as a quality rank.
A synthetic example illustrates why independent greedy picks are insufficient:
A qualifies hosted/enterprise, B hosted only, and C open_source only. The joint
B/A/C assignment fills three strata; hosted-first A can leave an avoidable gap.
These letters are not actual candidates or a permission-screened input set.

Record the reviewed eligible pair set, exact input revision, proposed assignment,
fields/uses and any genuinely unfilled-stratum disposition. Re-run after material
scope, identity or permission changes while preserving prior history. Freeze only
after the actual coordinator and required reviewer accept the selection. The
matrix retains its original preparation wording and empty selected_products;
this proposed refinement changes no denominator, percentage or actual stage.

## Research and factual review

The researcher records dated primary evidence for product/operator identity,
aliases, offering, release/channel, platform, geography, locale and entitlement
conditions; scope every comparison field accordingly. Resolve product/module/
offering collisions and link T1/T4 only for disclosed relationships. Preserve
unknowns rather than inventing a universal version, zero price or global region.
Store complete proposals under the existing intake contract; incomplete material
stays in notes. Keep original source dates and failed/partial access outcomes.

A non-author application research reviewer assesses the exact commit, source
accuracy, identity, evidence grade, source dates, conflicting evidence and each
scope. Capture their actual public decision, authority, date, retained conditions
and affiliation disclosure/recusal. Source checked remains unverified unless
separate qualifying independent evidence supports the specific claim. Vendor
claims, primary documentation, estimates and measurements retain their labels.
Independent verification is not a universal eligibility prerequisite; never
claim exercised behavior or verified performance without its actual receipt.

## Exact artifact and receiving chain

The matrix lists required artifact slots; all actual paths, commits and digests
remain null until artifacts exist. Each future slot must identify repository,
literal path(s), exact 40-character producer commit and a digest of actual bytes
where relevant. No wildcard path, mutable branch or expected filename is evidence.

| Slot | Required content before acceptance |
| --- | --- |
| `selection` | Actual selected IDs/strata, eligibility decisions, inclusion/exclusion reasons, bounded denominator, source access outcomes and approved fields/uses |
| `research` | Real intake/pricing paths, identity reconciliation, claim/source IDs, exact factual-review receipts and preserved Unknowns |
| `rights` | Actual source/material/field/use decisions, all upstream inputs, notices, public audit-metadata permission, obligations and withheld reasons; explicit reviewed mapping from the standalone register to canonical intake rights |
| `projection` | A real `synthetic: false` export 0.1.0 snapshot, pinned input commit, admitted claims only, exact intended uses including export, withheld nulls and reviewed tombstones; versioned schema and taxonomy |
| `projection_audit` | Claim-to-source/right mapping, exact paths/commits and byte digests, deterministic serialization, prior-snapshot/identity comparison or honest first-snapshot limit, and safe provenance/notice review |
| `H09` | Actual catalog-pipeline receiving decision on ingestion/release, exact projection/schema revision, authority, tests and retained conditions |
| `H10` | Separate actual website receiving decision on the public-directory requirements and projection, exact reviewed revisions, authority, tests and retained conditions |
| `delivery` | Only if subsequently authorized: actual release identity and consumer-side observation/acknowledgement at exact revisions; website visibility needs its own observed evidence |

There is no production exporter in this repository. Real projection construction
requires a reviewed mapping/producer and receiving protocol; do not rename
`tests/fixtures/application_export/valid.json`, edit its `synthetic` flag or treat
its invented review/rights URLs as real receipts. The existing
[wire proposal](https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/89889a2ea7cd33bd74adf5587e2ec4377199ef95/contracts/applications/v0/README.md) and
[consumer proposal](https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/89889a2ea7cd33bd74adf5587e2ec4377199ef95/docs/CONSUMER_CONTRACT.md) in #194 make local shape review
possible, not release or consumer delivery.

These are future execution references, not integration dependencies for this
documentation-only restoration. #194 is the export prototype at
`89889a2ea7cd33bd74adf5587e2ec4377199ef95`; #195 is the separate publication-gate
prototype at `9de7f3f3c9422fc931da883ef64ebff91a64e234`. Neither is consumed or
executed by this three-file change. Before an actual pilot, integrate/requalify
the required source-use/mapping, export and publication artifacts and obtain the
actual rights and receiving decisions. A PR or synthetic check supplies none.

H09 belongs to #84: the ledger's catalog-pipeline repository/issue is a candidate
whose receiving responsibility remains unresolved. H10 belongs to #86: the
website venue is historically confirmed, with reviewer and acceptance still
pending. The ledger's 2026-11-03 consumer readbacks are historical, not refreshed
consumer ownership. Confirm actual authority and venue before relying on either.
H10 never substitutes for H09. Shared semantics also retain applicable H04,
H05/H06/H20 and other affected-owner decisions; local stacking grants none.

Each receiving receipt must follow [ownership rules](../../docs/OWNERSHIP_HANDOFFS.md):
producer artifact/commit, contract/taxonomy versions, exact fields/uses and rights
IDs, evidence conditions, consumer repository/issue and applicable consumer
commit, actual non-author reviewer and authority, dated decision URL,
accepted/rejected/pending disposition, retained conditions, correction/withdrawal/
rollback behavior and accountable follow-ups. A receipt alone grants no rights.
Retain rejections and conditions; no silence, proposed owner or test output is
acceptance. No messages, deployments, live paid APIs or real host changes are
authorized here.

## Stop conditions and completion

Stop the affected stage for unresolved permission, incomplete identity, missing
facts, conflicts, rejected review, unsupported contract version, unavailable
receiving authority or withdrawal. Preserve the value/history only where its
retention is permitted; withheld payloads never enter public artifacts. Recheck
changed current-state evidence with actual dates, not an invented universal TTL.

Resume only after the missing input and exact-revision review are recorded.
The matrix distinguishes blocked/not-run real stages from completed offline
checks in [validation.md](validation.md). Required missing items and accountable
roles remain explicit with actual people unknown. Issues #87/#134/#135 stay open
until their full scoped acceptance, required independent review, merge/adoption
and actual receiving decisions are satisfied. This local preparation establishes
no source-to-consumer pilot success, released catalog or website delivery.
