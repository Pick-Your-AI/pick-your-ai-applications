# Application directory receiving requirements

Version 0.1 proposal · Refs #86, #132, #133 · Machine-readable cases: [consumer-requirements.json](../planning/consumer-requirements.json).

These are outcomes and acceptance cases for the website owner. No frontend, search index, deployment, API service or consumer test has been implemented or run by this change. Every case starts `not_run`; H10 receiving acceptance remains pending.

## Existing owner and contract boundary

[Website #15](https://github.com/Pick-Your-AI/pick-your-ai-website/issues/15) was read on 2026-11-17 and is open. It describes the existing catalog/pricebook integration and retains separate artifact, receiving-checklist, operations and provenance requirements. It does not accept this application-directory expansion. Do not map an application export into its existing component endpoints or alter frozen research `contracts/v1` without a reviewed versioned decision.

The application export interface is proposed under #84; exact application/export/taxonomy versions and producer revisions must be pinned in the receiving packet. A local prototype or reviewed proposal is not an adopted consumer contract. [OWNERSHIP_HANDOFFS.md](OWNERSHIP_HANDOFFS.md) governs authority, field/use scope and receipts; H10 gates #86, while H09 separately governs the catalog-pipeline export delivery. Confirm the current receiving owner and venue when requesting acceptance. This document records no individual as assigned or having accepted.

## Information architecture and user decisions

| Surface | User decision and required information | Semantic boundary |
| --- | --- | --- |
| Browse | Find applications by the 48 workflow categories and eight domains, with scoped facet filters | A product in several categories has one canonical identity. Set-union totals are distinct from category membership counts; subcategories are research territories |
| Search | Find a known name, dated alias, task or evidenced feature | Only fields eligible for indexing/display are indexed. Match or popularity is not evidence of quality. A hidden restricted field cannot appear in a snippet |
| Facet filters | Narrow by audience, workflow, platform/access surface, operating mode, language/region or other evidenced dimensions | Preserve each facet's scope and Unknown/not-applicable state. Legacy `multiple`, `multimodal` and `mixed` values do not imply a particular atomic capability |
| Application detail | Understand product/module/operator identity, offerings, releases, claim conditions and relationships | Do not infer backend models, available account entitlements or legal operators from branding. Show unresolved identities without inventing a product record |
| Offer/cost detail | Understand the selected plan, effective period, currency, billing/usage basis and limits | Missing price stays Unknown. No region/currency fallback or zero-cost inference; any derived cost exposes its permitted inputs and assumptions |
| Evidence view | Inspect the source, evidence class, exact claim scope, actual check date, review and verification receipt where applicable | Source checked, reviewed, independently verified and publication eligible are separate labels |
| Comparison | Decide between a bounded eligible set under matched conditions and disclosed criteria | Do not derive a security/quality score from marketing completeness; no per-candidate missing-data normalization or hidden sponsorship ordering |
| Correction/history | Identify a specific claim/revision and understand changes, aliases, retirement or withdrawal | Keep stable identity and evidence history. A user report starts triage; it does not automatically overwrite a record |

The current contract does not encode an ordered primary category. Do not interpret the first `category_ids` element as primary. Labels, sorting and stable URLs may be localized, but canonical IDs and evidence relationships stay unchanged. A readable URL should resolve by stable identity even after a display-name change; exact routing and redirect behavior are for the receiving implementation to propose and test.

### Conjunctive filters and count semantics

A combined filter for a single usable workflow must match a compatible evidenced
subject and condition tuple, not independently matched product-level tags. For
example, an offering with a documented mobile workflow and a different offering
with a documented language must not imply the combined mobile-language workflow.
Do not treat null/Unknown scope as a wildcard or join unrelated releases or
platforms; require evidence of co-applicability. Separate any explicitly labeled
product-level discovery search from a same-workflow availability filter.

Count canonical product IDs after applying the eligible predicate; label counts
as matches within the selected artifact and filter state, not market totals.
Distinguish membership counts from distinct-product counts and state whether
facet counts describe the current result set or a prospective filter change.
No restricted claim, withheld value or unapproved derived use may influence
public counts, zero-result explanations, sorting or autocomplete. An empty
eligible result is not proof that no product supports the requested workflow.

## Claim display and omission

Show scope, evidence class and actual source/as-of date adjacent to each displayed claim. A vendor statement remains a vendor statement after review. Exercised refers only to the recorded authorized task; it is not a whole-product guarantee. Keep Unknown, not disclosed, not applicable, disputed and Unsupported distinct. Unsupported needs scoped negative evidence; a failed read or absent documentation is not enough.

Do not expose values or copied material whose intended-use rights are unknown, withdrawn or narrower than the requested display/index/cache/export. A public source link is not a universal copying grant. Show a safe withheld reason only when that reason is itself permitted for public metadata. Preserve required attribution and notices for the exact field/source/use, including mixed-source fields. Do not infer that permission for a page permits search indexing, caching, API export or commercial use.

Every rendered result retains its selected artifact revision and relevant source date. A newer available snapshot is not proof that the selected snapshot is false. A material source correction, withdrawn right or changed claim must invalidate affected current views according to the accepted versioned handoff; do not invent a universal TTL. Historical records remain distinguishable from the current eligible projection.

## Acceptance cases and safe test conditions

The machine-readable file enumerates deterministic given/expected cases for identity, overlap, facets, evidence, prices, ranking, rights, revisions, retirement, withdrawals, corrections, accessible navigation, localization and unsupported revisions. They are proposed test inputs, not execution evidence. Any concrete fixture used by a consumer must be explicitly synthetic, use reserved example hosts, remain outside real catalog data, and never receive a real-publication label.

For accessibility, require a documented keyboard path through search, filters, detail, evidence and correction links; visible focus; meaningful names/roles and status announcements; non-color evidence labels; reflow/zoom and text alternatives where relevant. Record actual browser, platform, assistive technology, versions and selected locale in the consumer's evidence. Task checks are bounded observations and cannot establish whole-product WCAG conformance. [WCAG 2.2](https://www.w3.org/TR/2024/REC-WCAG22-20241212/) is a pinned reference for criterion selection, inspected 2026-11-17; this proposal selects no untested conformance outcome.

Exercise dynamic transitions as well as initial renders. A verified rename does not grant
continued display rights to every alias; if an alias is ambiguous or its identity is
unresolved, show a permitted disambiguation or no resolution rather than redirecting to
an inferred successor. Retirement applies to the scoped product/offer and effective date.

After a withdrawal, replay an older permitted test artifact and exercise stale search,
detail, comparison and navigation state. The accepted correction semantics must prevent
an older artifact from re-exposing a now-withdrawn field in an affected current view.
If revision ordering or the current decision is unresolved, withhold the affected use.
Historical presentation requires its own current rights decision; do not erase history.

For keyboard and assistive navigation, include asynchronous result changes, empty/error
states and removal of a focused element. Keep a meaningful reachable focus destination
when the focused element disappears, announce relevant status changes without disclosing
restricted data, and verify the next task step. Check the accessible name and evidence
state after updates as well as initial rendering. These are proposed task observations,
not conformance results or implementation claims.

Localization separates UI, input, output and documentation languages. Test the selected language/script/direction and formatting conditions rather than infer translation quality or regional availability from a locale switch. Keep original evidence accessible with any translated label and distinguish an unverified translation from a reviewed one.

Security and privacy cases require treating source strings as data, safely handling public URLs, and avoiding personal data, token-bearing URLs or private evidence in rendered pages, logs and correction submissions. This is a consumer requirement, not proof that sanitization or access controls have been implemented. No live accounts, network service mutation, credentialed product API, paid service or third-party message is authorized by this specification.

### Synthetic acceptance examples for #133

The `synthetic_examples` in the case file use the [local export fixture](../tests/fixtures/application_export/valid.json)
for stable IDs, names and evidence metadata. Retirement, withdrawal and focus
changes are hypothetical test setup. Each example lists steps and expected
observations. The case status stays `not_run` until the website owner records
observations at the accepted consumer revision.

| Case | What to observe in the synthetic consumer test |
| --- | --- |
| `APP-WEB-013` · Rename and retirement | Open the same stable identity before and after a rename and count one application. Check active discovery and permitted history immediately before and on the synthetic retirement date. If the retirement is scoped to one offering, the otherwise eligible application stays active. |
| `APP-WEB-012` · Withdrawal and replay | Withdraw the alias field, replay the older candidate and check every affected surface, including the index and cache where separately permitted by the test setup. The current name and stable identity stay available. |
| `APP-WEB-015` · Evidence and focus | Check that the source class, checked date, review and verification status are visible as text and available to assistive technology. After a focused evidence row is removed, check that the next task step is reachable and that any announcement uses permitted text. |

## Receiving packet and decision

Provide the actual reviewer with producer repository/commit, application/export/taxonomy versions, exact allowed fields and uses, evidence conditions, unresolved rights and withheld reasons, correction semantics, all proposed case IDs, and the consumer revision to be assessed. Link the applicable rights decisions rather than copy restricted source material into the packet.

The receiving owner may accept the complete scope, accept a specified subset with conditions, reject it with reasons, or leave it pending. A narrowed decision identifies accepted and deferred case IDs; unimplemented required outcomes remain open, not silently marked passed. Record the actual reviewer and authority, producer/consumer commits, decision URL/date, scope, conditions and follow-ups under H10. The case file's empty decision fields are intentionally pending.

No command in this repository can manufacture a receiving decision. The consumer owner identifies the exact test command for its accepted implementation and returns observed results at its pinned revision. Do not present website #15's existing component-provider test commands as application-directory tests without that reviewed mapping. Release and visible website behavior need their own evidence after contract acceptance.

## Scoped completion

- #132 defines the browse/search/detail and evidence information requirements in this document and the corresponding case IDs.
- #133 defines lifecycle, accessible-navigation and claim-state acceptance cases. All remain unrun until the actual consumer executes them.
- #86 requires the website owner's actual acceptance or narrowing at an exact revision. A merged specification or green local test suite cannot close this gate by itself.

Inputs at base `89e663afad0e112e060402a21e8cdaa5591e22ac`: taxonomy 0.1.0, [application contract](APPLICATION_CONTRACT.md), [research method](RESEARCH_METHOD.md), [review policy](REVIEW_POLICY.md), [admission policy](ADMISSION_POLICY.md), [ownership/receipts](OWNERSHIP_HANDOFFS.md), and the live #86/#132/#133 issue scopes. This proposal does not mutate those contracts or assert completed product research.
