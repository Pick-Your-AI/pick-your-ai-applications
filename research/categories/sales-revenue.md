# Sales, CRM and revenue operations

[APP-C21 / issue #36][issue] · Sources checked 2026-12-12 UTC

## User decision

A sales manager deciding whether to review a deal, revise a revenue estimate, or
submit a forecast needs to know what each number represents. The [November
forecasting survey][prior-forecast] documented Gong Forecast access and
submission roles. This note fills the APP-C21.06 gap on what goes into the
deal score and revenue projection, and what a user can inspect.

## Survey scope

The sample is one previously identified Gong.io offering, Gong Forecast, with
two named features, AI Deal Predictor and AI Revenue Predictor. The features
belong to one offering and each provides a material AI-assisted forecasting
workflow. Contact lists and enrichment data alone are source inputs outside the
application scope. The denominator is this one offering, with
eight public, English-language Gong Help pages and the linked terms as the
source frame. The cutoff is the source check date. Discovery stopped when
official pages covered score meaning, required CRM inputs, projection
components, and submission authority. The documented scope is Gong's hosted
Forecast interface with the eligible plan, seat, and permissions. Build,
country availability, and product-language coverage are Unknown. [Forecast
access][access]

| Territory | Evidence in this note |
| --- | --- |
| APP-C21.01 Prospecting and account research | Unexamined in this sample. [November prospecting and CRM survey][prior-crm] |
| APP-C21.02 Sales engagement assistance | Unexamined in this sample. [November prospecting and CRM survey][prior-crm] |
| APP-C21.03 CRM assistance and hygiene | The tracked fields below are inputs to forecasting. CRM hygiene workflows remain unexamined. |
| APP-C21.04 Conversation and deal intelligence | The relationship to a score is covered below. Conversation workflows and outcomes remain unexamined. [November forecasting survey][prior-forecast] |
| APP-C21.05 Proposal and sales enablement | Unexamined in this sample. [November proposal survey][prior-proposals] |
| APP-C21.06 Revenue forecasting and operations | Gong Forecast score, projection, and forecast submission documentation. |

## Forecast and scoring transparency

The following are primary documentation of Gong's published behavior, with
matrix state **Documented** and verification **unverified**.

- **AI Deal Predictor.** The score ranks the relative health of open deals
  within their expected closing period. An 80 puts a deal above 80% of the
  comparison set. A calibrated probability of winning from that score is
  Unknown. Gong says the interface shows contributing positive and negative
  signals and updates once daily, with the displayed date typically one to
  two days behind. Exact per-deal feature weights and independent score
  performance are Unknown. [AI Deal Predictor][deal-agent], [About deal
  likelihood scores][deal-scores], [Scoring model guide][deal-model]
- **Score bands are disputed.** Gong's AI Deal Predictor and About deal
  likelihood scores pages give low 1–29, fair 30–75, and high 76–99. Its
  separate model guide shows low 0–35%, fair 36–74%, and high 75–100%.
  The checked pages leave the version or configuration behind the difference
  Unknown. Keep the cutoffs disputed until Gong identifies the applicable
  scale. [AI Deal Predictor][deal-agent], [About deal likelihood
  scores][deal-scores], [Scoring model guide][deal-model]
- **AI Revenue Predictor.** For a month or quarter, Gong documents an
  estimate made up of qualifying closed-won sales, the open pipeline
  weighted by historical conversion at the same stage and point in the
  period, and an estimate from newly created or rescheduled deals expected
  to close. The projection applies to the selected forecast board, period,
  and team or rep. A user can change the historical comparison period and
  inspect the components in the projection panel. In its reliability
  guidance, Gong cites at least 400 created opportunities, including at
  least 150 closed-won deals, across four or more quarters. The minimum
  history needed to display a projection, whether the per-deal percentile
  feeds the estimate, the exact model revision, and independently measured
  forecast error remain Unknown. [AI Revenue Predictor][revenue-agent],
  [Projection calculation and breakdown][projection]
- **Forecast submission.** For manual board entry, Gong requires Forecast
  page access and permission to edit the relevant submissions. On
  configurable boards, business admins with board management permissions
  can set a column to submit a metric snapshot or a calculated quarterly
  total automatically. The auto-submitted number is read-only. The panel
  shows the last submission and its timestamp and lets users add a note.
  Whether the AI Revenue Predictor estimate can be selected for
  auto-submission is Unknown. [Forecast submission guide][submission],
  [Submission column setup][submission-config]

## Other comparison fields

- **CRM integration and data authority.** For deal scoring, Gong lists
  Salesforce, HubSpot, or Microsoft Dynamics and requires change history for
  close date, amount, and stage. The help page specifies at least 50 won
  and 150 lost deals over the previous two years, each lasting at least
  three days, plus the latest full quarter of history. Gong says Dynamics
  history starts accumulating when change tracking is enabled. Exact
  tenant permissions and CRM write authority from these predictors are
  Unknown. [About deal likelihood scores][deal-scores], [Forecast
  access][access]
- **Outbound action approval.** Outbound contact approval is Unknown for
  these two predictors. The permission evidence above concerns forecast
  board submissions. [Forecast submission guide][submission]
- **Source and contact provenance.** Gong cites CRM records, calls, emails,
  and conversation intelligence among deal-score inputs. Individual
  contact origin, consent, and source-to-score traceability are Unknown.
  [AI Deal Predictor][deal-agent], [Scoring model guide][deal-model]
- **Personal data, pricing, and usage.** Forecast needs an eligible plan
  and seat. Gong's general customer terms put fees on the order form.
  Forecast-specific rates, billing or usage allowances, retention for
  these inputs, data residency, accessibility, and tenant-specific security
  posture are Unknown. [Forecast access][access], [Gong customer terms][terms]

## Evidence status and source use

Publisher and document dates are below. All were accessible in the public
documentation frame at the stated check date. The scope is a reading of
documentation. Runtime behavior, forecast accuracy, and tenant controls
remain unverified.

| Gong source | Publisher's last update |
| --- | --- |
| [AI Deal Predictor][deal-agent] | 2025-07-16 |
| [About deal likelihood scores][deal-scores] | 2026-10-13 |
| [Scoring model guide][deal-model] | 2026-02-25 |
| [AI Revenue Predictor][revenue-agent] | 2025-07-16 |
| [Projection calculation and breakdown][projection] | 2026-06-25 |
| [Forecast access][access] | 2026-10-28 |
| [Forecast submission guide][submission] | 2026-11-25 |
| [Submission column setup][submission-config] | 2026-10-28 |
| [Gong customer terms][terms] | June 2026 |

This note uses original paraphrases and links to the public pages. The help
footer links terms for Gong customers. Rights to cache, display, redistribute,
or export source material remain Unknown under the [local rights
policy][rights]. The comparison remains a research note. Candidate and
coverage reconciliation, source-use review, and any receiving decision for a
future projection remain open. The artifact changes no consumer contract.

Research and writing used OpenAI assistance. No material Gong affiliation
was reported for this contribution. Review is recorded against the exact
revision in the pull request.

[issue]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/36
[prior-crm]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/36#issuecomment-6992035958
[prior-forecast]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/36#issuecomment-7026332516
[prior-proposals]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/36#issuecomment-7077242572
[deal-agent]: https://help.gong.io/docs/understanding-ai-deal-predictor
[deal-scores]: https://help.gong.io/docs/explainer-about-deal-likelihood-scores
[deal-model]: https://help.gong.io/docs/explainer-under-the-hood-of-deal-likelihood-scores
[revenue-agent]: https://help.gong.io/docs/understanding-ai-revenue-predictor
[projection]: https://help.gong.io/docs/analyze-see-forecast-projection
[access]: https://help.gong.io/docs/set-up-access-to-gong-forecast
[submission]: https://help.gong.io/docs/submit-your-forecast-number-on-a-forecast-board
[submission-config]: https://help.gong.io/docs/create-a-submission-column-for-a-forecast-board
[terms]: https://www.gong.io/legal/terms-and-conditions
[rights]: ../../THIRD_PARTY_RIGHTS.md
