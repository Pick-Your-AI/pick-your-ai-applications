# Applications research contributor instructions

Read CONTRIBUTING.md, docs/ORGANIZATION_ALIGNMENT.md, docs/RESEARCH_WORKFLOW.md, the current issue and its comments before changing work. The user's requested scope controls the campaign; reading this repository does not invoke every backlog item.

- Preserve live issue assignees, accepted decisions, evidence histories and concurrent work. Inspect and read back GitHub mutations; do not invent issue numbers, Project IDs, owners, review approvals or completed research.
- Follow the [organization contribution policy](https://github.com/Pick-Your-AI/.github/blob/main/CONTRIBUTING.md). Use focused contributor branches and non-author review. Do not bypass approvals or alter organization access to make progress.
- Applications are distinct from model/runtime/hardware components. Link the existing T1/T4 and market evidence. Never edit or replace research's frozen `contracts/v1`.
- Use the separately versioned local application contract. Incomplete findings belong in research notes. Never fabricate facts, prices, dates, quantities, sources or empty substitutes to make a record pass validation.
- Unknown does not mean false, free, Unsupported or safe. Source checked does not mean independently verified. Human review, rights approval, release and website delivery are separate states.
- New product claims require actual primary-source research. Do not promote synthetic fixtures or discovery leads into real application records.
- Publication rights apply to exact fields and intended uses. Public availability, a repository MIT license or a permissive source elsewhere in a mixed record is not a universal reuse grant.
- No paid trials, scraping campaign, deployment, private/customer data collection or external messages are authorized merely by a research issue.
- Native parent relationships track independently reviewable outcomes. Small tasks/subtasks are checklists; never duplicate native child links in a checklist. Do not delete historical issues or close a parent before its scoped acceptance and consumer handoffs are complete.
- Project fields own status, priority and readiness; labels own type/topic. Do not invent estimates or deadlines. Missing prerequisites must have explicit rationale; keep informational links distinct from native blockers.
- Run the README validation commands and state what passed, what was inspected manually and what remains unverified. Automated validation never awards product verification.

## Decisions and escalation

For unresolved decisions, follow [CONTRIBUTING.md#routing-decisions](CONTRIBUTING.md#routing-decisions)
and the [canonical escalation guide](https://github.com/Pick-Your-AI/.github/blob/main/docs/governance/ESCALATION.md).
Refresh private routing evidence before choosing a recipient. Report unresolved
roles and failed or stale lookups explicitly; do not infer accepted ownership from
membership or access. Preserve the existing assignee, local gates and private-reporting
boundaries. The organization's escalation guide and routing policy are now published. A
successful private refresh remains required before choosing a recipient; no
automatic routing, permission change or recurring job is enabled by these instructions.

## Brand and styling

Pick Your AI's look is defined once, in the [brand kit](https://github.com/Pick-Your-AI/pick-your-ai-brand-kit). Follow it instead of inventing styles:

- **Colours:** use the kit's design tokens (`--color-*` from a vendored `tokens/tokens.css` that keeps its version header). Never add a colour that is not in the [palette](https://github.com/Pick-Your-AI/pick-your-ai-brand-kit/blob/main/colours.md); for a tint, `color-mix()` a token.
- **Type:** Space Grotesk, DM Sans and IBM Plex Mono through `--font-display`, `--font-body` and `--font-mono`, self-hosted. No Google Fonts or other font CDNs.
- **Logo and name:** copy logo files from the kit's [`logo/`](https://github.com/Pick-Your-AI/pick-your-ai-brand-kit/tree/main/logo) unchanged; never redraw, recolour or regenerate them. Write the name **Pick Your AI**, not "PickYour.AI" or "PickYourAI".
- **Accessibility:** light and dark themes, WCAG 2.2 AA contrast in both, a visible focus ring, and never colour alone for status.
- **Images:** follow the kit's [imagery rules](https://github.com/Pick-Your-AI/pick-your-ai-brand-kit/blob/main/imagery.md) and record provenance for every generated image.
- **Changes:** a new colour, font or logo variant starts as a Decision issue in the brand kit repository, not as a local edit. The `brand-check` CI job reports drift.
