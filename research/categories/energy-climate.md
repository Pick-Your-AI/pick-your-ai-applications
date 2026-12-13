# APP-C41 · Energy, utilities, climate and environment

Status · Partial documentary research for [#56](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/56).

## User decision and scope

Before using an AI application for an energy or environmental decision, identify its output, the person authorized to act on it and the evidence for its operating limits. Include a named product, separately discoverable module or software-delivered service with a material AI-assisted user workflow. A photovoltaic forecast, a reviewed wildlife label and a measured environmental outcome answer different questions.

Weather and vision models, sensor hardware and source datasets are components. Track disclosed model and integration relationships with the existing [T1 model research](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/research/T1-model-selection/README.md) and [T4 integration research](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/research/T4-agents-integrations/README.md). Route distinct crop operations and spatial mapping workflows to [APP-C42](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/57) and [APP-C43](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/58) respectively. One product may support multiple workflows.

## Bounded survey

On 2026-12-12 UTC, rechecked two existing leads from #56 using the public English publisher documentation linked below. The sample covers the Open Climate Fix repository's UK model evaluation and Wildlife Insights' hosted camera-trap project documentation. The country availability of either offering and non-English workflows remain Unknown. Stop after the source reads for these two leads. An expansion should select a new territory and declare its source set and region before collecting leads. Earlier issue notes preserve additional sightings and failed reads at their original dates. [Reviewed survey packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/56#issuecomment-6964621862), [additional climate and conservation leads](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/56#issuecomment-7001679443).

| Territory | This source pass |
| --- | --- |
| APP-C41.01 Energy forecasting and operations | Quartz Solar Forecast, one-site generation forecast. |
| APP-C41.02 Grid and utility assistance | Unexamined. Utility entitlements, dispatch authority and operator overrides remain Unknown. |
| APP-C41.03 Resource efficiency applications | Unexamined. Building-control permissions and measured savings remain Unknown. |
| APP-C41.04 Climate and environmental analysis | Unexamined. Climate-risk horizons and regional model validation remain Unknown. |
| APP-C41.05 Emissions and impact estimation | Unexamined. Activity boundaries, emission factors and measurement baselines remain Unknown. |
| APP-C41.06 Conservation and ecosystem workflows | Wildlife Insights, project-level camera-trap image triage and review. |

## Source-checked findings

All observations below were checked on 2026-12-12 against the cited primary sources. Workflow and policy descriptions are publisher documentation. Evaluation results and model coverage figures are publisher-reported. Independent reproduction and product use were unperformed.

### Quartz Solar Forecast

- **Identity and scope.** The Open Climate Fix README at revision c07ad7402598979a7cd3c2eab7430098a3d56e78 describes a Python workflow that produces an estimated 0–48 hour photovoltaic power forecast in kW for one site and can write forecasts to CSV. The named weather inputs and forecasting models are components of this candidate. The README mentions hosted API access and a commercial forecast separately. Their deployed version, contractual entitlement and price remain Unknown. [Pinned README](https://github.com/openclimatefix/open-source-quartz-solar-forecast/blob/c07ad7402598979a7cd3c2eab7430098a3d56e78/README.md)
- **Provenance and outcomes.** The README documents weather inputs and UK-only training and testing. It reports the default gradient-boosting model's forecast error against a historical UK PV test set. The separate XGBoost option is limited to hourly predictions for timestamps within the preceding 90 days. Site-level uncertainty calibration, independent forecast accuracy, energy savings and avoided emissions remain Unknown. The CSV is a documented forecast output. Dispatch, write access and operator approval remain Unknown. [Known restrictions](https://github.com/openclimatefix/open-source-quartz-solar-forecast/blob/c07ad7402598979a7cd3c2eab7430098a3d56e78/README.md#known-restrictions), [publisher evaluation](https://github.com/openclimatefix/open-source-quartz-solar-forecast/blob/c07ad7402598979a7cd3c2eab7430098a3d56e78/README.md#evaluation)
- **Rights.** The MIT notice applies to the software and accompanying documentation at the pinned revision subject to its notice conditions. Rights for upstream weather data, forecast output, hosted service terms and directory export need separate decisions. [Pinned license](https://github.com/openclimatefix/open-source-quartz-solar-forecast/blob/c07ad7402598979a7cd3c2eab7430098a3d56e78/LICENSE)
- **Site data.** The README describes rounding coordinates in package usage logs and names an opt-out setting. That setting appears only in the README at the pinned revision. The pinned API code configures request- and response-body logging when optional monitoring is enabled. Actual log collection, deployment settings, retention, security and accessibility remain Unknown for a hosted offering. [Package logging documentation](https://github.com/openclimatefix/open-source-quartz-solar-forecast/blob/c07ad7402598979a7cd3c2eab7430098a3d56e78/README.md#logging), [pinned API monitoring configuration](https://github.com/openclimatefix/open-source-quartz-solar-forecast/blob/c07ad7402598979a7cd3c2eab7430098a3d56e78/api/v1/api.py#L99-L111)

### Wildlife Insights

- **Identity and scope.** One hosted platform lead. The project workspace and its Identify tab belong to that platform. Uploaded images, cameras and the classification model are separate components. The full terms revised 2025-11-16 name WildMon as the service operator on behalf of the core members. The undated, nonbinding terms summary names Friends of the North Carolina Museum of Natural Sciences in its description of contributor data licensing. Retain both source observations for this one service. The operator and data-license terms for a specific customer agreement remain Unknown. [Projects guide](https://www.wildlifeinsights.org/get-started/basics/projects), [full terms](https://app.wildlifeinsights.org/terms-of-service), [terms summary](https://www.wildlifeinsights.org/terms-use-summary)
- **Provenance and outcomes.** The AI documentation describes blank-image and taxonomic predictions. The AI page and general FAQ report different model species counts without a shared release pin. Keep deployed model revision, supported species by region, field accuracy and ecological outcomes Unknown. The displayed confidence is a model score. Its calibration in a given project remains Unknown. [AI documentation](https://www.wildlifeinsights.org/about-wildlife-insights-ai), [FAQ](https://www.wildlifeinsights.org/faq)
- **Control and rights.** The documented web workflow places AI predictions in Identify for user review. A project Tagger can edit identifications in Identify, while a project Viewer has read-only access under that role. The dated full terms assign confirmation or correction of sensitive-data identifications to the contributor before publication and apply the designated license to reuse of other users' data. Project-specific permissions, export entitlements, country availability, privacy and security implementation, accessibility and pricing remain Unknown for the checked offering. Directory display, caching and redistribution rights remain unresolved. [Projects guide](https://www.wildlifeinsights.org/get-started/basics/projects), [role documentation](https://www.wildlifeinsights.org/get-started/invite-team), [full terms §§6–7](https://app.wildlifeinsights.org/terms-of-service)

## Coverage, review and handoff

The two leads are the denominator for this documentary pass. Both remain outside canonical intake. This note supplies no product or offering count to the [coverage ledger](../../coverage/ledger.json). Reconcile the candidate manifest and ledger together after resolving the offer and operator scopes. Keep source-use decisions specific to each material, field and use. Only original summaries and links were retained.

This note has no export or consumer contract change. Full #56 acceptance still needs the reconciled candidate and ledger revisions, non-author review and any applicable receiving decisions at those revisions. [Application contract](../../docs/APPLICATION_CONTRACT.md), [review policy](../../docs/REVIEW_POLICY.md)

Research and drafting assisted by OpenAI Codex. Material affiliations for this contribution · none disclosed.
