# Immaculate SDK Agent Builder research note

Status: incomplete research note; not a publication-approved application record.

## User decision

Evaluate the Immaculate SDK Agent Builder for the Pick Your AI application directory as the first real application record, in publication state `notes`. The product is submitted by its own author and maintainer (PossumXI / Gaetano Comparcola, founder of the vendor Arobi Technology Alliance, Inc.). A vendor submission is not itself a source or verification: every claim in the structured record cites a public source and is graded per claim, all claims are `checked` but `unverified`, and review is `pending` with a non-author application research reviewer.

## Scope and identity

- Product: `app:immaculate-sdk-agent-builder` — "Immaculate SDK Agent Builder", a deterministic, consensus-safe autonomous agent SDK and fluent builder on Gno.land, with out-of-the-box RFC 6962 cryptographic evidence, fixed-point behavioral drift circuit breakers, a poison-resistant MemoryVault, and attenuated multi-agent delegation.
- The record covers the SDK builder as one product. Its hosted MCP is a separate offering entity (`offering:hosted-mcp-free`); its demo release is a separate release entity (`release:v1.0.0-gnome-tavern`).
- Overlap owner: the reviewer decides the classification boundary (see Open questions). The APP-C14 and APP-C09 exclusion rules both route agent frameworks, SDKs and MCP servers to T4 unless a separately identifiable developer application exists. Candidate application modules: the hosted try-it plus `/api` docs at `sdk.ullumii.tech`, the browser playground at `possumxi.github.io/immaculate-sdk-agent-builder/web/`, and the gnoweb explorer realms on Onyx-1.
- NOT the subject of this record: the Immaculate platform MCP at `aura-genesis.org/api/v1/mcp` (server `arobi-immaculate` v1.4.0, 6 tools, tenant key required). It is a distinct server from the SDK builder's own 13-tool MCP server and appears only as an integration claim (`claim:integration-immaculate`). The two must not be conflated.
- Gatahub search (`gatahub_search`) is recorded as an integration entity (`integration:gatahub-search`) with an `integrates_with` relationship, evidenced by the MCP capability claim.

## Candidate options and discovery method

- Single candidate. Discovered from the author's own public repository (`PossumXI/immaculate-sdk-agent-builder`, MIT, Copyright (c) 2026 Arobi Technology Alliance, Inc.) and the public live endpoints it documents, all checked 2026-12-01.
- Canonical identity: the repository URL `https://github.com/PossumXI/immaculate-sdk-agent-builder`.
- Deduplication: no other application record exists in this repository (this would be the first real record; `data/applications/` currently contains only a README). No name collision.
- Branch note: the SDK builder's `hackathon/lane-b-try-it` branch head is `1219390` (merge of main into the branch); `e155c63` is the commit that expects 13 tools on the stdio MCP server. Main head is `eb1a8cd`.

## Comparison fields

- Workflow: build governed agents; verify RFC 6962 evidence bundles; MemoryVault recall with spherical quarantine; anchor checkpoints and effect receipts on Onyx-1.
- Audience: developers building autonomous agents on Gno.land.
- Platforms: Gno.land / Onyx-1 (testnet), Node.js stdio MCP server, hosted streamable-HTTP MCP, browser playground.
- Deployment / operator: hosted at `sdk.ullumii.tech` (free, no key, no signup, 60/min/IP); self-hostable from the public repo (Dockerfile, Netlify config in-repo); on-chain realms on Onyx-1 testnet.
- Input / output modalities: agent actions in, `DecisionReceipt` / `EffectClosure` / Merkle roots out; demo video (1080p, 2m45s) published at the release URL.
- Integrations: Gatahub search for gno.land discovery (documented; live search not exercised); Immaculate platform MCP via the Ullumii adapter (documented; live governed-turn behavior not exercised); gnosh.ai and sovereign local-GPU adapters (documented in README).
- Limits: testnet only — no mainnet claim; hosted MCP 60/min/IP; `/api/search` (Gatahub proxy) 30/min/IP; `ullumii.tech` `/api`, `/try` and `/health` return HTTP 404 as of 2026-12-01 (the hosted surface lives at `sdk.ullumii.tech`).
- Accessibility, locales: not assessed.
- Privacy: hosted MCP documented as free with no key and no signup; writes are fail-closed and wallet signing happens client-side, never on the server (per the live descriptor and docs page). Not independently tested.
- Pricing / plan / region / currency / date: no priced offering declared. Hosted MCP documented as free. No pricing claim is made; trial, renewal, cancellation and refund terms were not found.
- Output ownership / commercial-use terms, BYOK/BYOM entitlements, export / portability / migration / deletion / backup retention: not assessed.
- Lifecycle: `preview` (hackathon build, Onyx-1 testnet, hosted MCP live; no production claim).

## Evidence

| Claim | Primary URL / publisher | Actual access date | Product / plan / version / region | Evidence class | Matrix state | Independent evidence | Limitations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Name is "Immaculate SDK Agent Builder" | https://github.com/PossumXI/immaculate-sdk-agent-builder / PossumXI | 2026-12-01 | repo root, current | primary_documentation | checked, unverified | none | None; identity as published. |
| Vendor is Arobi Technology Alliance, Inc. | README + LICENSE / PossumXI | 2026-12-01 | repo root, current | primary_documentation | checked, unverified | none | None; identity as published. |
| License is MIT | LICENSE / PossumXI | 2026-12-01 | repo root, current | primary_documentation | checked, unverified | none | None. |
| Classification APP-C14 primary, APP-C09 secondary | taxonomy.json / Pick Your AI + repo + HACKATHON_SUBMISSION.md | 2026-12-01 | current | primary_documentation | checked, unverified | none | PROPOSED only; the framework/SDK exclusion is an open review question. |
| MCP server exposes 13 governed tools | https://sdk.ullumii.tech/api/v1/sdk-mcp + README / Arobi Technology Alliance, Inc. | 2026-12-01 | immaculate-sdk-agent-mcp v1.1.0 | primary_documentation | checked, unverified | none | Tool list is the server's own descriptor; no live tool invocation was performed. |
| Hosted MCP is live | https://sdk.ullumii.tech/api/v1/sdk-mcp + https://sdk.ullumii.tech/api / Arobi Technology Alliance, Inc. | 2026-12-01 | hosted, current | primary_documentation | checked, unverified | none | Descriptor fetched live; no live tool call was made. |
| ullumii.tech /api, /try, /health are NOT live (HTTP 404) | https://ullumii.tech/api, https://ullumii.tech/try, https://ullumii.tech/health / Arobi Technology Alliance, Inc. | 2026-12-01 | hosted, current | primary_documentation (explicit negative evidence) | checked, unverified | none | Negative observation about three URL paths only, not about the product. |
| Browser playground is live | https://possumxi.github.io/immaculate-sdk-agent-builder/web/ / PossumXI | 2026-12-01 | web playground, current | primary_documentation | checked, unverified | none | Page renders; interactive controls were not exercised. |
| Onyx-1 realms are live | https://onyx.testnets.gno.land/r/g1jkstuy23a8e44jvdjajc5gjjry9vwevmkvmdak/assurance/v2 / Gno.land + HACKATHON_SUBMISSION.md | 2026-12-01 | Onyx-1, v2 realms | primary_documentation | checked, unverified | none | Only the assurance/v2 realm page was fetched live; the effects realm and the two v2 packages were not fetched. |
| Demo video published at the release URL | HACKATHON_SUBMISSION.md / PossumXI | 2026-12-01 | release v1.0.0-gnome-tavern | primary_documentation | checked, unverified | none | Video file was not downloaded or watched. |
| Lifecycle is preview | README + HACKATHON_SUBMISSION.md / PossumXI | 2026-12-01 | current | primary_documentation | checked, unverified | none | Testnet + hackathon status; no production claim. |
| Integrates with the Immaculate platform MCP | README + https://aura-genesis.org/api/v1/mcp / PossumXI + Arobi Technology Alliance, Inc. | 2026-12-01 | arobi-immaculate v1.4.0 | primary_documentation | checked, unverified | none | Adapter documented; live governed-turn behavior not exercised. The platform server is distinct from the SDK builder's own MCP server. |

Vendor statements NOT admitted as claims (kept here for the reviewer, no independent grade):

- Experiments E1–E14 with 27/27 verdicts; MemoryVault 100% Top-1 / 0% poison; 25× spike FPR drop; 0.9299 L1 Geometric Median ROC-AUC; 42/42 Gno v1.8.0 unit tests + 6/6 effects acceptance txtars; 20/20 Node tests; green Ubuntu + Windows CI; PageSpeed 100/100/100. All are the vendor's own measurements from its repository and playground page. None were independently reproduced by this researcher and none carry an `independent_measurement` grade.

## Source-use and publication decisions

- No rights assessment has been completed for any source or field. `rights_decisions` in the structured record is empty. Unknown remains unknown.
- Publication state is `notes` with `fields: []`. Nothing is admitted, eligible or published. No display, cache, export, API or commercial rights are claimed.
- Withheld from claims: all pricing (no priced offering declared), all performance/benchmark numbers (vendor-only, not independently reproduced), the un-fetched gnoweb paths, and the demo video file itself (not downloaded).
- The PageSpeed result is NOT cited as a source: its URL carries a query string, which the validator forbids for source URLs.

## Tradeoffs and scoped findings

- Observed facts (fetched live 2026-12-01): the SDK MCP descriptor (13 tools, free, no key), the `/api` docs page, the browser playground rendering, the assurance/v2 realm page (4 agents, 3 checkpoints, heights 1552822 / 1551267 / 1470978), the Immaculate platform MCP descriptor (6 tools, tenant key required), and the three HTTP 404s at `ullumii.tech`.
- Vendor statements (read from the repo, not independently verified): README and submission descriptions, test counts, experiment results, benchmark numbers, the demo video.
- Reproduced outcomes: none.
- Estimates: none.
- No ranking: this is a single-candidate note; nothing is ranked against anything.

## Open questions and follow-ups

1. Classification: do the APP-C14 / APP-C09 exclusion rules route this product to T4 research, or do the hosted try-it, browser playground and gnoweb realms count as a separately identifiable developer application? Reviewer decides; reclassify or reject the record accordingly.
2. Pricing: is there a priced offering (the "Pro Agent Plan (30 days)" at `10000000ugnot` shown on the gnoweb realm page) that should be recorded as an offering with a pricing claim, or is it a testnet-only artifact? No pricing claim is made in this PR.
3. Independent verification: the benchmark and test-count numbers need an independent verifier with a pinned reproducible-test protocol and receipt before any `verified` or `independent_measurement` grade.
4. The `ullumii.tech` `/api`, `/try` and `/health` 404s: is deployment of those paths pending in the release lane, or is `sdk.ullumii.tech` the permanent home? Re-check on the next source pass.
5. `research_status` vocabulary: the ledger rows are set to `in_progress` (the only non-`not_started` value in the repo is none — no vocabulary is defined anywhere in the repo). Reviewer to confirm the status value.
6. Ledger counts: the APP-C14 and APP-C09 rows are updated to 1 sighting / 1 deduplicated product / 1 offering / 1 primary-sourced product, per `scripts/coverage_membership.py`. The per-category product count is 1 in BOTH rows because the product is classified in both categories; the global deduplicated count is 1.

## Review and disclosure

- Material affiliations of the contributor: employment / founder — the contributor (PossumXI / Gaetano Comparcola) is the founder of the vendor Arobi Technology Alliance, Inc. Affected record: `app:immaculate-sdk-agent-builder`. No personal data, terms or amounts.
- Model assistance: a model (Muse) helped prepare this draft and the structured record. Disclosed here and in the PR description.
- Review: `pending`. The receipt lives in the GitHub review bound to its commit, or in `planning/handoffs.json` for a receiving decision; this note links it and is not edited after approval. Reviewers state their own affiliations or recusal in their review.
- Unresolved disagreements: none yet; the classification question above is the open decision, with both positions and their evidence recorded in this note and in the record's `known_unknowns`.

## Consumer handoff

- Artifact: notes-state record `data/applications/immaculate-sdk-agent-builder.json` plus this note; version: schema 0.1.0, checked 2026-12-01.
- Consumer: the application research reviewer (non-author).
- Actual review reference: pending decision — PR to be opened on branch `contrib/PossumXI/immaculate-sdk-agent-builder`.
