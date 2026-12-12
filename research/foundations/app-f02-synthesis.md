# APP-F02 synthesis for identity and application data contracts

Readback on 2026-12-12 against `main` at
`9a1deaf3d2b14561979b129d72899b74f82024ed`. This updates the November 17
prepared synthesis with the current sources and remaining decisions.
[#11](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/11) ·
[Prepared synthesis](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/70#issuecomment-6964026588)

## Native work packages

| Work package | Current evidence | Remaining acceptance |
| --- | --- | --- |
| [#68](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/68) · Identity | The merged identity decisions separate product, publisher, module, offering and release. Renames keep the same `app:` ID. Scoped aliases and reviewed merges and splits retain identity history. [Decision record](application-identity.md) · [#155 review](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/155#pullrequestreview-5945316914) | [#96](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/96#issuecomment-6960378889) and [#97](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/97#issuecomment-6960380695) have bounded acceptance receipts. Review and integrate the #68 parent synthesis. Any consumer handling of retired or split IDs needs its own receiving decision. |
| [#69](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/69) · Taxonomy | Taxonomy `0.1.0` defines 8 domains, 48 categories, 288 subcategories and 15 facets. Facets allow multiple classifications while global product counts use unique identities. The compatibility and migration proposal is available in the historical patch. [Taxonomy](../../taxonomy/taxonomy.json) · [Coverage rules](../../docs/TAXONOMY_AND_COVERAGE.md) · [#98 patch](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/98#issuecomment-6962528329) | [#98](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/98) and [#99](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/99) remain open. Integrate and independently review the taxonomy decisions, including the stable IDs, membership counts and rename, move and retirement rules. |
| [#70](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/70) · Product fields | The field guide separates advertised availability, account eligibility and platform testing. Enterprise claims distinguish feature existence, plan entitlement, configured enforcement and independent exercise. The #167 correction and SLA bounds are present on `main`. [Field guide](product-field-guide.md) · [#176](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/176) · [#177](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/177) · [#188](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/188) | [#100](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/100#issuecomment-6962168495) has a bounded acceptance receipt. #101 still needs evidence for the S01/S02 criteria, including dated privacy, retention and regional-service sources, and qualified non-author assessment of the exact revision. The #70 parent synthesis needs its own review and integration. [Current #101 readback](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/101#issuecomment-7641608550) |
| [#71](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/71) · Claims and evidence | Separate claim and source schemas mirror the intake shapes. The proposed observation sidecar preserves the date, scope, source attempt and evidence history of a check. [Provenance contract](provenance-contract.md) · [#159](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/159) | [#102](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/102#issuecomment-6960382353) and [#103](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/103#issuecomment-6960383699) have bounded acceptance receipts. Review and integrate the #71 parent synthesis. Sidecar adoption needs a separate versioned decision. |

## Contract and evidence boundaries

The application intake uses `0.1.0`. Match claims to the exact product, feature,
offering or release and retain the applicable version, plan, platform, geography
and observation date. Keep Unknown values null and incomplete findings in
research notes. Use scoped store IDs as aliases and keep unresolved legal
operators explicit. An Unsupported claim uses JSON `false` with checked,
explicit negative evidence. A documented feature may be outside a plan's
entitlement or disabled for a tenant. Those known conditions are separate from
feature absence.
[Application contract](../../docs/APPLICATION_CONTRACT.md) · [Product field guide](product-field-guide.md)

Record primary documentation, vendor claims, independent measurements and
estimates as distinct evidence grades. Keep source checks, independent
verification, non-author review and source-use decisions as separate records.
Publication eligibility depends on the exact source, field and intended use.
[Provenance contract](provenance-contract.md) · [Research workflow](../../docs/RESEARCH_WORKFLOW.md)

The proposed `0.2.0` field bindings are a future application contract decision.
Research owns frozen `contracts/v1`, its T1 model/provider records, T4
integration records and the market research conclusions. Applications link
those records with evidence when relevant. Shared contract use needs the
affected research owner's review at the proposed revision. [Ownership matrix](../../docs/OWNERSHIP_HANDOFFS.md) ·
[Research #40](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/40) ·
[G12 scope](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509)

## Receiving decisions and epic acceptance

H02, H03, H04, H12 and H17 are information entries with empty `required_for`
lists. H17 supplies research context for runtime requirements. Any future
consumed binding, identity migration or presentation change needs a scoped
decision from the owner whose interface would change. [Handoff register](../../planning/handoffs.json)

H09 for catalog-pipeline ingestion and H10 for the directory remain pending
under APP-F06.01 [#84](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/84)
and APP-F06.03 [#86](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/86),
respectively. The export contract is a local proposal, and all 18 directory
receiving cases are `not_run`. An actual handoff needs a pinned producer
artifact, applicable consumer revision, reviewed fields and intended uses,
evidence and rights conditions, reviewer authority and a dated decision receipt.
Record delivery or deployment separately from the decision.
[Export proposal](../../contracts/applications/v0/README.md) ·
[Directory cases](../../planning/consumer-requirements.json) ·
[Receipt requirements](../../docs/OWNERSHIP_HANDOFFS.md#receiving-receipt-task-91)

All four native work packages remain open. For #11 acceptance, record each
package's accepted revision and independent review, retain the outstanding
unknowns and canonical owners, and link any required receiving decisions for
the affected scope. Then obtain independent review and integrate the final epic
revision through the protected contribution process. Offline validation covers
structure. Product evidence, rights decisions and observed consumer behavior
each require their own records. [Parent closure policy](../../docs/ADMISSION_POLICY.md#parent-closure-task-95)
