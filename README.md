<!-- showcase:banner:start -->
<p align="center">
  <img src="docs/images/banner.png" alt="pick-your-ai-applications by Pick Your AI" width="100%">
</p>
<!-- showcase:banner:end -->

<!-- showcase:nav:start -->
**Pick Your AI** · [All repositories](https://github.com/Pick-Your-AI) · [Docs](docs/) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)
<!-- showcase:nav:end -->

<div align="center">

# Pick Your AI Applications

<!-- showcase:badges:start -->
![Language Python](https://img.shields.io/badge/language-Python-115E59)
![Type Workspace](https://img.shields.io/badge/type-Workspace-0F766E)
![License MIT](https://img.shields.io/badge/license-MIT-115E59)
<!-- showcase:badges:end -->

<!-- showcase:tagline:start -->
**Coordinate source-linked research and schemas for an evidence-backed directory of AI applications, tools and services.**
<!-- showcase:tagline:end -->

</div>

---

## About

Research, schemas, validators, and delivery planning for an evidence-backed Pick Your AI directory of end-user and enterprise AI applications, products, and software services.

> [!NOTE]
> **Status: research and schema development (no verified or published product records yet).** One structured notes-state candidate record ([`immaculate-sdk-agent-builder.json`](data/applications/immaculate-sdk-agent-builder.json)) is staged for review, alongside category briefs, foundation syntheses, and an offline export contract proposal. There are no publication-approved product records in this repository, and taxonomy coverage describes planned research areas rather than a census of AI software.

- **Parent program:** [Pick-Your-AI research #509, G12](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509) · [Program #1](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/1)
- **GitHub Project:** [Pick Your AI — Research — AI Applications (#10)](https://github.com/orgs/Pick-Your-AI/projects/10)
- **Recorded establishment checkpoint (2026-10-23):** [planning/ESTABLISHMENT_STATUS.md](planning/ESTABLISHMENT_STATUS.md) verifies all 135 planned issues, 134 internal parent relationships, Project #10 population and fields, and the Program #1 link to research #509. This is a dated observation, not a live inventory; check the default branch for current CI state. The scaffold merged through [PR #136](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/136) on 2026-11-04; subsequent PRs added category briefs, foundation syntheses, negative entitlement/configuration checks, the proposed export contract v0.1.0, and the bounded pilot protocol.

## Install

Clone the repository locally. Validation uses Python 3.12 and the standard library only (no package installation required):

```bash
git clone https://github.com/Pick-Your-AI/pick-your-ai-applications.git
cd pick-your-ai-applications
```

## Quick Start

Use Python 3.12 from the repository root (standard library only; no package installation required):

```bash
python3 scripts/validate_applications.py
python3 scripts/validate_planning.py
python3 -m unittest discover -s tests -v
```

Validation checks schema structure, canonical locators, coverage date bounds, pricing region binding, release-claim version binding, and evidence prerequisites. Passing validation does not prove source truth, independent reproduction, legal permission, product quality, or live website delivery. Synthetic examples live strictly under `tests/fixtures/` and never count as researched applications.

## Usage

### Repository Layout

| Path | Purpose |
| --- | --- |
| `taxonomy/` | Domains, categories, subcategories, facets, and global exclusions ([`taxonomy/README.md`](taxonomy/README.md)) |
| `schemas/` | Ten JSON schemas covering intake, identity, claims, observations, pricing, profiles, sources, coverage, and export |
| `contracts/applications/v0/` | Proposed standalone application export wire contract `0.1.0` ([`README.md`](contracts/applications/v0/README.md)); leaves research's frozen `contracts/v1` unchanged |
| `data/` | Structured application and pricing records (`data/applications/`, `data/pricing/`); currently 1 notes-state candidate record pending review |
| `research/` | Foundation syntheses (`foundations/`), 30 category briefs (`categories/`), domain syntheses (`domains/`), candidate sightings (`candidates/`), research notes (`notes/`), and the bounded acceptance pilot protocol ([`research/pilot/README.md`](research/pilot/README.md)) |
| `coverage/` | Coverage ledger with explicit denominators, overlap, unknowns, and zero-start counters ([`coverage/README.md`](coverage/README.md)) |
| `planning/` | Authored delivery plan ([`BACKLOG.md`](planning/BACKLOG.md)), native issue-ID map ([`LIVE_BACKLOG.md`](planning/LIVE_BACKLOG.md)), establishment receipt, and 135 issue bodies |
| `docs/` | Policies, contracts, consumer obligations ([`CONSUMER_CONTRACT.md`](docs/CONSUMER_CONTRACT.md)), handoffs ([`HANDOFFS.md`](docs/HANDOFFS.md)), validation hardening, and provisioning guides |
| `scripts/` & `tests/` | Offline validators (`validate_applications.py`, `validate_planning.py`, `validate_application_export.py`, `validate_publication.py`), coverage helpers, and unit tests |

### Start Here

- [Taxonomy](taxonomy/README.md): domains, categories, subcategories, facets, and exclusions.
- [Live backlog](planning/LIVE_BACKLOG.md) and [authored delivery plan](planning/BACKLOG.md): program, epics, work packages, and verified issue-ID mapping.
- [Organization alignment](docs/ORGANIZATION_ALIGNMENT.md) and [handoffs](docs/HANDOFFS.md): inspected policies, ownership, and cross-repo handoffs.
- [Research workflow](docs/RESEARCH_WORKFLOW.md) and [validation hardening](docs/VALIDATION_HARDENING.md): candidate discovery through reviewed evidence and separate publication decisions.
- [Application contract](docs/APPLICATION_CONTRACT.md), [proposed export contract v0.1.0](contracts/applications/v0/README.md), and [consumer contract](docs/CONSUMER_CONTRACT.md).
- [Bounded pilot protocol](research/pilot/README.md) and [coverage ledger](coverage/README.md).
- [Resumable setup](docs/PROVISIONING.md) and [establishment receipt](planning/ESTABLISHMENT_STATUS.md).

## Notes

### Scope

Research software that people or organizations use to accomplish a task: assistants, coding products, creative tools, business software, research applications, industry products, automation services, and complete self-hosted applications. Include predictive, classification, perception, recommendation, and optimization applications alongside generative products. Identifiable software-delivered services, including human-assisted operational services with a distinct software workflow, are in scope; generic consulting or implementation agencies without that workflow stay outside application counts. Include hosted, local, open-source, proprietary, mobile, desktop, web, and hybrid delivery when supported by evidence. Record AI-enabled features within broader products without treating every feature as a new product.

Model families, checkpoints, inference engines, hardware, framework libraries, stand-alone MCP components, and builder compatibility remain with [pick-your-ai-research](https://github.com/Pick-Your-AI/pick-your-ai-research). Link those records when their relationship to an application is disclosed. Dataset and literature directories are tracked separately in [pick-your-ai-datasets](https://github.com/Pick-Your-AI/pick-your-ai-datasets) and [pick-your-ai-papers](https://github.com/Pick-Your-AI/pick-your-ai-papers). Implementation of the public directory remains with [pick-your-ai-website](https://github.com/Pick-Your-AI/pick-your-ai-website).

### Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md), the assigned issue, and the organization policy. Use native sub-issues for independently reviewable deliverables, and keep small steps as task or subtask checklists. Live issue assignees determine ownership; a planning entry does not assign a person or establish their approval.

### Evidence and Rights

Unknown is different from Unsupported. Reading a primary source establishes a dated source check, not independently verified behavior. Scope every claim by relevant product, feature, release, plan, platform, geography, and date. Separate claimed capability, documented availability, exercised behavior, independent evidence, price, and publication eligibility.

### Contributor routing

For a blocked decision, use [the repository routing procedure](CONTRIBUTING.md#routing-decisions).
Start with the existing issue and its accepted owner; preserve its scope and evidence requirements.

## License

Original repository code and documentation are licensed under the [MIT License](LICENSE), following the research repository. That license does not relicense third-party text, screenshots, logos, reviews, source databases, or other evidence; see [THIRD_PARTY_RIGHTS.md](THIRD_PARTY_RIGHTS.md).
