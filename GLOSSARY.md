# Glossary: this repository's terms

Status: draft local foundation for the org vocabulary run
(Knowledge-Base#10; this repo: #184 glossary, #186 dictionary).
Terms are derived from this repo's own schemas and policy docs (see
[INDEX.md](INDEX.md)); no term here invents a meaning the repo does
not already use. Each term proposes a `term.*` ID and attaches to one
`upper.*` class from Knowledge-Base `dictionary/upper.json`. Existing
dictionary IDs are reused only where the meaning is the same; where
this repo's meaning differs, a new ID is proposed and the difference
is named. Nothing here is frozen yet: see the freeze proposal below.

## Entities (docs/APPLICATION_CONTRACT.md, schemas/application.schema.json)

| Proposed ID | Label | Meaning here | Upper | Not to confuse with |
| --- | --- | --- | --- | --- |
| `term.application.product` | application product (`app:`) | Durable end-user or enterprise software product with a recognizable workflow, across versions and plans. Not a model, weights, engine, hosting instance, library, hardware or endpoint. | `upper.Artifact` | `term.model.release`, `term.application.feature` |
| `term.application.family` | product family (`family:`) | Related products marketed together; not a duplicate product record. | `upper.Artifact` | `term.model.family` |
| `term.application.release` | application release (`release:`) | A specific, explicitly pinned version of an application. | `upper.Artifact` | `term.model.release` |
| `term.application.offering` | application offering (`offering:`) | Separately purchasable or available plan, distribution or regional offering of a product. | `upper.Offering` | a provider/hosting route in the model repos |
| `term.application.feature` | application feature (`feature:`) | A feature within a product; not automatically an independent application. | `upper.Artifact` | `term.application.product` |
| `term.application.integration` | integration (`integration:`) | Linked adapter or interoperability entity owned by the relevant research stream. | `upper.Artifact` | the `integration` claim `fact_type`; the `integrates_with` relation |
| `term.application.model_link` | model link (`model:`) | Informational relationship to underlying model research. Not a compatibility assertion. | `upper.Artifact` | `term.model.family`, `term.model.release`, `term.model.artifact` (existing dictionary IDs, different meaning) |
| `term.application.vendor` | vendor (`vendor:`) | Publisher or responsible business identity. | `upper.Agent` | "provider" (inference route) in the model repos; `sold_by` relation |
| `term.application.entity_type` | entity_type | Claim-subject discriminator over the eight entity classes above. Application intake records use `application_product` at the top level. | `upper.Classification` | Project Work Type (planning) |
| `term.application.record_id` | record_id / product_id | Namespaced ID `prefix:slug`. Retired IDs are never reused. Aliases stay on the canonical identity. | `upper.Identifier` | a display name or label |
| `term.application.identity_decision` | identity decision | Reviewed outcome: `distinct_products`, `merged` or `split` (schemas/application-identity.schema.json). | `upper.Activity` | an unreviewed deduplication guess |

## Claims, evidence and status axes (schemas/claim.schema.json, docs/APPLICATION_CONTRACT.md)

These axes are deliberately separate. Do not collapse them into one
"status": each row is one named, closed scheme on one axis.

| Proposed ID | Label | Meaning here | Upper | Not to confuse with |
| --- | --- | --- | --- | --- |
| `term.application.claim` | claim | One scoped assertion: subject + field path + value status + scope + sources + dates + grade + review + limitations. | `upper.Claim` | a product fact (only manifest-admitted claims render as facts) |
| `term.application.fact_type` | fact_type | Claim topic: identity, classification, capability, availability, pricing, privacy, security, compliance, accessibility, terms, support, integration, performance, lifecycle. | `upper.Classification` | taxonomy category |
| `term.application.value_status` | value_status | `known`, `unknown`, `not_disclosed`, `not_applicable`, `disputed`, `unsupported`. `unknown`, `not_disclosed`, `not_applicable` and `disputed` use JSON `null`. `unsupported` uses JSON `false` and requires checked, explicit negative evidence. | `upper.Status` | `source_status`, `verification_status` |
| `term.application.source_status` | source_status | `unchecked` or `checked`. Checked means a researcher inspected eligible primary evidence on the stated date. | `upper.Status` | verified; reviewed |
| `term.application.verification_status` | verification_status | `unverified` or `verified`. Verified requires checked provenance and an independent verifier’s receipt. The verifier records either a pinned reproducible-test protocol or a cited second source with `authority: independent`. | `upper.Status` | source-checked; reviewed; CI passing |
| `term.application.evidence_grade` | evidence_grade | `primary_documentation`, `vendor_claim`, `independent_measurement`, `estimate`. | `upper.Evidence` | `evidence_state`; source authority |
| `term.application.evidence_state` | evidence_state | `active`, `recheck_required`, `withdrawn`, `superseded`. | `upper.Status` | `evidence_grade` |
| `term.application.review` | review | `pending`, `approved`, `rejected`; approval needs a named reviewer other than the researcher, a date and a receipt. | `upper.Activity` | Project Status "In Review"; identity reviewer |
| `term.application.source` | source | Public HTTP(S) locator with authority (`primary`/`independent`/`secondary`), publisher, access date and state (`active`/`withdrawn`/`superseded`/`unavailable`). An accessible source is not a reuse license. | `upper.Evidence` | "source-available", `source_build`, source rights |
| `term.application.observation` | observation | Dated record of a source check; outcome `checked` or `failed_access`, with its own `evidence_state` (`active`, `disputed`, `superseded`, `withdrawn`). | `upper.Evidence` | a claim; a pricing observation record |
| `term.application.rights_decision` | rights decision | Decision for one source, exact field paths and intended uses (`display`, `cache`, `export`, `api`, `commercial`). The value is `allowed`, `denied`, `unknown` or `unclear`. An allowance needs a reviewer, a linked receipt and conditions. Known expiry limits the grant. | `upper.Rule` | public availability; the repo MIT license |
| `term.application.publication_state` | publication state | `notes`, `proposed`, `eligible`, `published`. Not auto-advanced; `published` additionally needs a release receipt and a consumer acceptance receipt. | `upper.Status` | rights `display` permission; website delivery; merging a record |
| `term.application.temporal_scope` | temporal_scope | `current_state` (carries `as_of`) or `version_pinned` (needs exact version). No automatic TTL. | `upper.Scope` | a freshness guarantee |
| `term.application.lifecycle` | lifecycle | Product life state: `unknown`, `active`, `preview`, `waitlist`, `deprecated`, `discontinued`, `acquired`. | `upper.Status` | publication state; Project Status |
| `term.application.relation` | relation | Entity links: `renamed_from`, `replaces`, `replaced_by`, `fork_of`, `member_of`, `sold_by`, `integrates_with`, `uses_model`, `discontinued_successor`. | `upper.Classification` | a compatibility assertion |

## Taxonomy, pricing and profile (taxonomy/taxonomy.json, schemas/pricing.schema.json, schemas/product-profile.schema.json)

| Proposed ID | Label | Meaning here | Upper | Not to confuse with |
| --- | --- | --- | --- | --- |
| `term.application.category` | category (`APP-C01`-`APP-C48`) | One of 48 user-workflow categories in 8 groups; membership is many-to-many (one primary plus secondary). Proposed research scope, not a census. | `upper.Classification` | claim `fact_type: classification` |
| `term.application.subcategory` | subcategory | Research territory under a category; not a claim a product covers it. | `upper.Classification` | a product feature |
| `term.application.facet` | facet | Cross-cutting orthogonal attribute (15 facets: audience, product_form, access_surface, deployment, ai_role, modalities, action_scope, distribution_rights, availability, commercial_model, and structured language/geography/accessibility/enterprise controls), scoped to one evidenced offering or claim. | `upper.Classification` | a category |
| `term.application.pricing_observation` | pricing observation | Dated price for one exact offering, own schema; explicitly separate from component Pricebook v1 and its units. Amount is a decimal string; `amount_status` is `known`/`unknown`/`contact_sales`/`custom`; undisclosed amounts stay `null`. | `upper.Offering` | Pricebook rate/meter |
| `term.application.product_profile` | product profile | Structured claim-value shapes: platform, install, runtime, entitlement, enterprise, privacy, support, BYOK (proposal 0.1.0). | `upper.Document` | a marketing profile |
| `term.application.client_platform` | client platform | Operating system or client (`windows`, `macos`, `linux`, `ios`, `ipados`, `android`, `chromeos`, `web_browser`, `other`). | `upper.Scope` | a claim scope key named platform; "platform" in product names |
| `term.application.architecture` | architecture | CPU architecture (`x86_64`, `arm64`, `other`) in product-profile. | `upper.Classification` | system architecture |
| `term.application.coverage` | coverage | Ledger research coverage per category (`coverage/ledger.json`); zero means zero recorded. | `upper.Status` | test coverage; market census |
| `term.application.candidate_sighting` | candidate sighting | Discovery lead with disposition and reason (`research/candidates/`). Not a product record. | `upper.Evidence` | an admitted application record |
| `term.application.synthetic` | synthetic | `true` only for test fixtures under `tests/fixtures/`; ordinary intake rejects it. | `upper.Status` | synthetic data in the model sense |
| `term.application.handoff_receipt` | handoff / receipt | Per-consumer acceptance entry (`planning/handoffs.json`); pending until recorded. | `upper.Document` | a merge; a CI pass |

## Ambiguous labels, split on purpose

- **model** - here only `term.application.model_link`; the model
  itself is `term.model.family` / `term.model.release` /
  `term.model.artifact` in the existing dictionary.
- **source** - `term.application.source` (evidence locator) vs
  source-available / `source_build` (distribution) vs source rights
  (`term.application.rights_decision`) vs source-checked
  (`term.application.source_status`).
- **status / state** - at least eight separate axes above
  (value, source, verification, evidence, source state, publication,
  lifecycle, Project Status). Always name the axis.
- **verified / reviewed / checked** - source checking, human review
  and independent verification track distinct evidence. Independent
  verification requires checked provenance and an independent receipt.
- **published** - `term.application.publication_state` only;
  separate from rights approval, merging, and website delivery.
- **offering** - `term.application.offering` (plan/distribution/
  region) vs pricing `offering_id` scope vs a provider route.
- **vendor vs provider** - vendor publishes the application;
  provider (model repos) serves inference. Do not merge.
- **platform / architecture** - product profiles use the `client_platform`
  type for the client OS or browser and `architecture` for CPU architecture.
  A claim's `platform` scope key describes where the assertion applies.
- **tokens / memory** - `tokens` is a product-profile `limit.kind`.
  `limit.unit` is free text and `limit.per` has its own enum.
  The `runtime_requirements` fields `memory_gib` and `accelerator_memory_gib`
  record system and accelerator memory capacity.
- **agent** - an agent product (taxonomy `ai_role: agentic_action`,
  categories such as APP-C14/C20) vs a researcher/agent doing work.
- **coverage** - research coverage ledger, not test coverage.
- **context** - not used as a term here; scope and conditions carry
  that meaning. Do not import `term.context.*` meanings.

## Planning vocabulary (outside the domain ontology)

[Project configuration](planning/project-config.json) defines
`upper.WorkItem` metadata, including the Work Type options `Program`,
`Epic`, `Research` and `Task`. It lists the prepared issue labels
`type: program`, `type: epic`, `type: research` and `type: task`
separately. [Organization alignment](docs/ORGANIZATION_ALIGNMENT.md)
documents labels for application research and workstreams. Product
lifecycle and publication state use their own fields.

## Freeze proposal (#186) - proposal, not frozen

Proposed for freezing in the next dictionary version, pending lead
review and the Knowledge-Base hand-back: the eight entity terms
(`term.application.product`, `.family`, `.release`, `.offering`,
`.feature`, `.integration`, `.model_link`, `.vendor`), plus
`term.application.claim`, `.value_status`, `.source_status`,
`.verification_status`, `.evidence_grade`, `.rights_decision` and
`.publication_state`. Rationale: these are the load-bearing
distinctions the contract and validators already enforce, and the
ones other repos are most likely to misuse. Everything else stays
draft until the taxonomy and product-profile proposals are adopted.
Freezing is a human decision: this section proposes, it does not
freeze. After a freeze, changes happen only through deprecation with
`deprecated_by` under the Knowledge-Base `dictionary-gate`.
