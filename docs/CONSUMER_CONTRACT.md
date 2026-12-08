# Proposed application consumer contract

Proposal 0.1.0 · Refs #84, #128, #129 · No receiving acceptance recorded here.
The [wire specification](../contracts/applications/v0/README.md) defines the
candidate shape. This proposal uses the repository's application 0.1.0 intake,
claim, source, rights, pricing and publication rules at base
`89e663afad0e112e060402a21e8cdaa5591e22ac`; it changes none of those contracts.

## Receiving sequence proposed for review

1. Pin the exact producer commit and supported wire revision. Obtain the complete
   artifact through an authorized channel; never treat the candidate input hash
   as proof of transport integrity, authorization or a released snapshot.
2. Reject synthetic candidates and unsupported versions before replacing the
   current snapshot. Run `validate_export(payload, allow_synthetic=False)` from
   `scripts/validate_application_export.py`; it returns sorted unique error
   strings or an empty list. The CLI rejects duplicate JSON keys and nonfinite
   numbers through its export-only strict JSON loader. Schema evaluation uses only
   the existing supported local-reference vocabulary, with no network access.
   The export-only input boundary rejects invalid UTF-8 strings/keys, non-JSON
   Python types, nonfinite numbers, cyclic containers and paths deeper than 100
   containers before schema comparison. Valid Unicode and shared acyclic values
   remain unchanged. This is a nesting bound, not a total-size or time quota.
   Preflight diagnostics use container positions; parse failures and shape errors
   omit submitted values and unrecognized property labels. Trusted local-schema
   field names remain available for diagnosis. Later semantic diagnostics can
   identify claims/sources/rights and still require already public-safe metadata.
   The CLI's existing integer/float representation must preserve each numeric
   token's JSON round-trip value; otherwise it rejects rather than rounding or
   underflowing silently. Equivalent spellings are allowed. Monetary amounts
   remain exact decimal strings. Already-parsed API floats cannot recover precision
   discarded upstream; shared intake parsing is unchanged by this prototype.
3. Independently review exact source/field/use permissions, attribution, terms,
   public audit metadata and actual evidence. Apply retained conditions to the
   intended delivery. An empty error list verifies recorded structure only.
4. Stage a complete replacement and apply tombstones/removed fields together.
   Never merge omitted research values back from a previous snapshot. Render
   factual identity/category fields only from admitted claims. Preserve evidence
   labels, date, version, offering, platform, region, locale and conditions.
5. Display `Unknown` for withheld/missing values with their allowed reason;
   preserve null prices and prevent sorting them as zero. A conflict is not a
   negative result. Show conditional prices with their full terms.
6. Record actual non-author receiving acceptance at the exact artifact/revision,
   scope, reviewer authority, decision date, receipt and retained conditions.
   Only a subsequent authorized release and observed delivery can demonstrate
   publication. Failed candidates leave the previously accepted state unchanged
   except for separately authorized urgent takedowns.

No receiving code is included. Atomic replacement, caches, rollback, integrity
checks, public rendering, actual deletion/invalidation and acknowledgements are
proposed obligations awaiting implementation and runtime evidence. Local
fixtures do not test any external consumer.

### Pending receiving transition observations

The valid producer fixture references a predecessor candidate; producer validation
alone does not prove consumer state transitions. Following the
[#129 receiving supplement](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/129#issuecomment-7142298631),
the receiving owner must provide a valid synthetic predecessor with matching stable
identity and old-name claim, then observe valid replacement, retained unknown/withheld
values, rejection of unsupported/missing-evidence/withdrawn candidates before replacement,
interruption/retry without partial state or resurrection, and ordinary rejection of
synthetic candidates. These are planned receiver checks, not implemented here.
Record exact producer/consumer revisions, input digests, initial/final state,
commands and outcomes separately from the actual H09 decision. No test-only
receipt substitutes for the receiving review; H10 remains a separate handoff.

## Review required beyond the validator

The validator checks supported schema/shape, dates, declared scopes, resolvable
IDs, duplicate/conflicting claims, active evidence, recorded non-author review,
verification metadata, canonical pricing, rights expiry and exact source/field/use
coverage, admitted-only claim values, tombstone exclusion and deterministic order.
It does not retrieve a source, confirm real permissions, inspect a receipt,
prove human independence/authority, enforce attribution in a UI, resolve external
component records, compare prior snapshots or verify input-commit contents.

A real producer still needs a reviewed intake-to-projection mapping, rights-safe
handling for provenance/review metadata, a non-recycling identity/history store,
explicit eligible-field selection, rights withdrawal propagation, release
integrity and a receiving test protocol. There is no production exporter here.
The canonical claim/source/right/pricing shapes are pinned copies in the export schema;
regression tests guard drift. Any intake update requires explicit export review
and version disposition, rather than silently changing the copied wire shape.

## Exact pending decisions

| Gate / owner boundary | Pending decision and evidence required |
| --- | --- |
| Local review | Non-author maintainer reviews this validator/tests and latest pushed commit; factual and rights review remains separate for future real records. |
| Shared contract / research #40 | Affected owner reviews exact export revision, identity mapping, copied canonical semantics and migration conditions. Closed historical research work is not acceptance of this proposal. |
| H09 / #84 | Confirm actual catalog-pipeline receiving responsibility and obtain its exact-revision acceptance for ingestion/release, with real reviewer, authority, scope, date, retained conditions and receipt. Current ledger decision remains pending. |
| Website visibility into #84 | The interface is available for review here; no actual reviewer receipt or implemented website handling has been supplied. |
| H10 / #86 | Separate public-directory requirements and website delivery acceptance. H10 belongs to #86 and does not substitute for H09 or imply that #84 is delivered. |
| Rights/publication owners | Exact field/use decisions, safe public provenance metadata, notices, withdrawals, retention and commercial/API/export eligibility for actual sources remain unapproved. |

The proposed interface makes local review possible. It does not establish that
actual pipeline/website reviewers received or accepted it. Issues #84/#128/#129
remain open until their entire scoped acceptance and actual required receiving
decisions are recorded at exact revisions. No ledger, Project or release state
is advanced by these documents, synthetic fixtures or passing tests.

## Repository policy context

This proposal follows [application contract](APPLICATION_CONTRACT.md),
[organization alignment](ORGANIZATION_ALIGNMENT.md),
[research workflow](RESEARCH_WORKFLOW.md) and
[ownership/handoffs](OWNERSHIP_HANDOFFS.md) at the base commit named above.
Those records preserve scoped source/use decisions, no blanket complete-artifact
grant and no automatic evidence TTL. They establish no receiving acceptance for
this proposal. No live policy, vendor-term or receiving-receipt inspection is
claimed by this contribution; current policy and real source eligibility still
need review before adoption.
