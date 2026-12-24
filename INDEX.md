# Index: where this repository's vocabulary lives

Status: draft local foundation for the org vocabulary run
(Knowledge-Base#10 roadmap; this repo: #183 index, #184 glossary,
#185 CODEOWNERS, #186 dictionary, #187 llms.txt). This file lists the
files that define this repo's terms. A future agent should find where a
term is defined here before it uses the term. Definitions are in
[GLOSSARY.md](GLOSSARY.md); milestones are in [ROADMAP.md](ROADMAP.md);
the agent entry point is [llms.txt](llms.txt).

Checked against `main` on 2026-12-11 and against the agent-extracted
vocabulary report for this repo (Knowledge-Base#5). Corrections to that
report found while checking: `contracts/applications/v0/` now exists,
and `data/applications/` holds one notes-state record (not a published
record); the pricing directory still holds no records.

## Schemas (field names and enums are terms)

| Path | What it defines |
| --- | --- |
| `schemas/application.schema.json` | Application research record 0.1.0: `record_id`, `entity_type`, identity, classification, entities, sources, claims, rights decisions, relationships, publication |
| `schemas/claim.schema.json` | Standalone claim shape: `fact_type`, `value_status`, `source_status`, `verification_status`, `evidence_grade`, `temporal_scope` |
| `schemas/source.schema.json` | Standalone source shape: `authority` (primary/independent/secondary), `state` |
| `schemas/observation.schema.json` | Proposed observation sidecar (not an admitted record): outcome, `evidence_state`, scope |
| `schemas/application-identity.schema.json` | Identity decisions: distinct_products / merged / split, `normalized_name` |
| `schemas/pricing.schema.json` | Dated offering pricing observation: `amount_status`, `billing_period`, `meter`, `tax_treatment` |
| `schemas/pricing-record.schema.json` | Standalone pricing observation record envelope |
| `schemas/product-profile.schema.json` | Product comparison field values (proposal 0.1.0): platform, distribution, entitlement, enterprise, privacy, support, BYOK enums |
| `schemas/coverage-ledger.schema.json` | Coverage counter envelope; membership requires semantic validation |
| `schemas/application-export.schema.json` | Proposed eligible application projection 0.1.0 (export shape) |

## Taxonomy and coverage

| Path | What it defines |
| --- | --- |
| `taxonomy/taxonomy.json` | Proposed research scope (`status: proposed_research_scope`): 8 groups, 48 categories (`APP-C01`-`APP-C48`), subcategories, 15 facets, exclusions, boundary cases |
| `taxonomy/README.md` | How groups, categories, subcategories and facets are used |
| `docs/TAXONOMY_AND_COVERAGE.md` | Taxonomy and coverage method |
| `docs/COVERAGE.md` | Coverage from actual record membership |
| `coverage/ledger.json` | Per-category research status and counters; zero means zero recorded, not zero existing |
| `coverage/README.md` | Coverage ledger reading rules |

## Contracts and policy prose

| Path | What it defines |
| --- | --- |
| `docs/APPLICATION_CONTRACT.md` | Application research contract, proposal 0.1.0: entity namespaces (`app:`, `family:`, `release:`, `offering:`, `feature:`, `integration:`, `model:`, `vendor:`), claim semantics, dates, pricing, source use, publication |
| `contracts/applications/v0/README.md` | Application export contract, proposal 0.1.0 |
| `docs/CONSUMER_CONTRACT.md` | Proposed application consumer contract |
| `docs/ADMISSION_POLICY.md` | Admission and publication policy; source-checked vs reviewed vs verified vs eligible vs published |
| `docs/SCOPE.md` | Application scope: what counts as an application product |
| `docs/RESEARCH_METHOD.md`, `docs/RESEARCH_WORKFLOW.md`, `docs/DISCOVERY_PLAYBOOK.md` | Research method, workflow, discovery/deduplication playbook |
| `docs/REVIEW_POLICY.md` | Review and conflict policy; who reviews what |
| `docs/HANDOFFS.md`, `docs/OWNERSHIP_HANDOFFS.md`, `docs/WEBSITE_HANDOFF.md` | Ownership, receiving handoffs and receipts, website receiving requirements |
| `docs/ORGANIZATION_ALIGNMENT.md` | Organization and research alignment; ownership and existing handoffs |
| `docs/VALIDATION_HARDENING.md` | Research-integrity validation hardening |
| `docs/PROVISIONING.md` | Resumable GitHub bootstrap (dry-run first) |
| `AGENTS.md`, `CONTRIBUTING.md`, `README.md` | Contributor rules, branch/review routing, repo status and scope summary |
| `THIRD_PARTY_RIGHTS.md`, `SECURITY.md`, `SUPPORT.md` | Rights, security and support boundaries |

## Data, research and planning records

| Path | What it defines |
| --- | --- |
| `data/applications/` | Application intake records (JSON). The current notes-state record contains unverified claims. |
| `data/pricing/` | Standalone pricing observation records; currently none |
| `research/foundations/` | Decision records: application identity, scope, pricing, claim attribution, provenance, trust evidence, product field guide |
| `research/candidates/` | Candidate sightings (discovery leads, not product records) |
| `research/notes/`, `research/pilot/` | Research notes and pilot acceptance/validation material |
| `planning/BACKLOG.md`, `planning/LIVE_BACKLOG.md` | Authored delivery plan (program, epics `APP-D01`-`APP-D08`, `APP-F01`-`APP-F06`, categories) and live issue mapping |
| `planning/project-config.json` | GitHub Project field vocabulary (Status, Priority, Readiness, Workstream, Work Type, Research Confidence, Dependency Status) - planning states, not product states |
| `planning/handoffs.json`, `planning/consumer-requirements.json` | Consumer handoff entries, receipt fields, consumer requirements |
| `planning/backlog.json`, `planning/foundation-backlog.json`, `planning/issue-bodies/` | Machine-readable backlog and authored issue bodies |
| `evidence/` | Validation receipt and source/taxonomy inspection manifests |

## Templates, validators and tests

| Path | What it defines |
| --- | --- |
| `templates/` | Conflict record, discovery log, research note, trust assessment templates |
| `.github/ISSUE_TEMPLATE/` | Application candidate, correction and research issue forms |
| `docs/CONTRIBUTOR_INTAKE.md` | Which form to use for nominations, evidence and corrections, and what each one needs |
| `.github/pull_request_template.md` | Pull request checklist |
| `scripts/validate_applications.py`, `scripts/validate_planning.py`, `scripts/validate_application_export.py` | Validators that enforce the schema/policy vocabulary |
| `scripts/coverage_membership.py`, `scripts/coverage_dates.py`, `scripts/application_export_json.py`, `scripts/render_backlog.py`, `scripts/provision_github.py` | Coverage, export, backlog rendering and provisioning helpers |
| `tests/`, `tests/fixtures/` | Regression tests; synthetic fixtures only (`synthetic: true`, reserved example hosts), never real records |
| `.github/workflows/validate.yml` | CI: application validation, planning/coverage validation, unit tests |
| `.github/CODEOWNERS` | Vocabulary review routing (see #185) and the brand-check exception rule |

## Not defined here

Model families, checkpoints, inference engines, hardware, framework
libraries and builder compatibility belong to pick-your-ai-research
(frozen `contracts/v1`); dataset and literature directories have
separate ownership; public directory implementation belongs to
pick-your-ai-website. This repo links those records; it does not
redefine their terms. The org-wide frozen dictionary, when cut, lives
in Knowledge-Base (`dictionary/`), not here.
