# Roadmap: pick-your-ai-applications

Status: draft local foundation for the org vocabulary run
(Knowledge-Base#10). This file rolls up milestones already recorded
in this repo (`README.md`, `planning/BACKLOG.md`,
`planning/LIVE_BACKLOG.md`, `planning/ESTABLISHMENT_STATUS.md`); it
does not invent dates or commitments. The authored delivery plan
remains [planning/BACKLOG.md](planning/BACKLOG.md). It defines 1 program,
14 epics, 72 work packages (48 for categories) and 48 standalone task
issues. GitHub tracks live issue state.

## Where the repo stands

- Repository establishment and research backlog. Per `README.md`,
  product research has not started at scale, and there are no
  verified or publication-approved product records in the scaffold.
  Taxonomy coverage describes planned research areas, not a census.
- Establishment checkpoint (2026-10-23, recorded in
  `planning/ESTABLISHMENT_STATUS.md`): planned issues, parent
  relationships, Project population/fields and the program link to
  research #509 verified as a dated observation.
- Scaffold merged through PR #136 (2026-11-04). Intake, contract,
  taxonomy, coverage ledger and validators are in place; the first
  notes-state intake record exists under `data/applications/`.

## Milestones

| Milestone | Status | Source |
| --- | --- | --- |
| Establishment: backlog, Project, program link | done (dated checkpoint) | `planning/ESTABLISHMENT_STATUS.md` |
| Local vocabulary foundation: INDEX.md, GLOSSARY.md, ROADMAP.md, llms.txt and CODEOWNERS review routing | in progress (this change; #183-#187) | Knowledge-Base#10, #183-#187 |
| Knowledge-Base hand-back: `vocab/pick-your-ai-applications.yaml` with `local_docs`, `index`, `terms`, `roadmap`, `freeze_request`, `codeowners`, `llms`, `agents_md` | planned, after the local foundation merges | Knowledge-Base#10 stage 2 |
| Dictionary freeze decision for the proposed core terms | planned, human lead decision | #186, GLOSSARY.md freeze proposal |
| Governance, scope and review foundations (`APP-F01`) | planned | `planning/BACKLOG.md` |
| Identity and application data contracts (`APP-F02`), incl. shared-schema and consuming-owner review of contract proposal 0.1.0 | planned | `planning/BACKLOG.md`, `docs/APPLICATION_CONTRACT.md` |
| Source rights, commercial terms and trust evidence (`APP-F03`) | planned | `planning/BACKLOG.md` |
| Coverage, discovery and maintenance (`APP-F04`) | planned | `planning/BACKLOG.md` |
| Comparison, evaluation and user suitability (`APP-F05`) | planned | `planning/BACKLOG.md` |
| Consumer contracts and publication handoff (`APP-F06`): eligible/published manifests, release receipt, consumer acceptance | planned | `planning/BACKLOG.md`, `docs/CONSUMER_CONTRACT.md` |
| Category research across the 8 domain epics (`APP-D01`-`APP-D08`, categories `APP-C01`-`APP-C48`) | planned | `planning/BACKLOG.md`, `taxonomy/taxonomy.json` |
| Post-consolidation `AGENTS.md` referencing the Knowledge-Base single source of truth, with llms.txt and inoculation | planned, after Knowledge-Base consolidation/freeze | Knowledge-Base#10 stage 6, #11 |

## Rules that do not change along the way

- Unknown is not false, free, unsupported or safe. Source-checked is
  not independently verified. Review, rights approval, release and
  website delivery are separate states (see GLOSSARY.md).
- Applications stay distinct from model/runtime/hardware components;
  research's frozen `contracts/v1` is never edited from here.
- No milestone above is a date commitment. Estimates and deadlines
  belong to the live issues and Project fields, not this file.
