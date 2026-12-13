# Government, civic and public-service applications

**APP-C37 · Partial category decision record · Cutoff 2026-12-12 UTC**

[Category issue #52](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52) · [APP-D06 parent #7](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/7) · [Research scope #509](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509)

## User decision

Identify software that assists a public-service task and the evidence a user or agency would need to evaluate it. The decision depends on who operates the software, which people and jurisdictions it serves, who can make or execute a decision, and what evidence supports the claimed workflow.

## Survey scope and method

Include a software product, identifiable module, or software-delivered service when primary documentation identifies an AI-assisted workflow for its end user. Treat a branded experience as a feature of its documented host until separate access and identity are evidenced. Route models and integration components to [the T1/T4 boundaries](../../docs/HANDOFFS.md), standalone datasets and policy documents to data or reference research, and any shared market claims to [market research #47](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/47).

This purposive English-language pass covers UK public services and civil-service workflows, US federal records and grants, one US vendor's nonprofit workflow, and one internationally described forecast interface checked against England's agency guidance. Discovery started from #52's earlier source locators and used publisher pages and site-restricted searches for `GOV.UK Chat app terms accessibility`, `DSIT Redbox algorithmic transparency`, `HHS FOIA AI redaction`, `Google Flood Hub official warnings`, `DSIT Consult register your interest`, and `Grantable terms Grants.gov Workspace`. The finite source families were public product/help pages, agency notices and use-case reports, governing terms, and one pinned software README. The pass stopped after one focal entry per territory and two official workflow comparators. Repeat with the same locators to check revisions. Expand only with a declared additional geography, language or workflow gap and applicable source-use terms.

The eight evidence units below are six focal entries and two routing comparators, England's Get flood warnings service and Grants.gov Workspace. A unit can be a feature, application, restricted service or unnamed pilot workflow. The denominator applies only to this note. Market totals and any coverage percentage are Unknown. Non-English sources and jurisdiction-specific service availability beyond the conditions below remain unexamined.

Unless a historical read is expressly attributed, links below were accessed **2026-12-12 UTC**. `Documented` describes what an operator's primary documentation states for the specified offering or revision. `Vendor claim` marks publisher statements about capability or performance and `Unknown` includes inaccessible or unexamined evidence. No independent product measurement, estimate or Exercised result was generated in this pass. Public research used official documentation and original summaries. Product sessions, case files, resident or nonprofit records, and source assets are outside this evidence set.

## Evidence and provisional identities

### APP-C37.01 Government service assistants

Include government information and routing assistants with a specific user-facing workflow. **GDS/DSIT → GOV.UK app → GOV.UK Chat** is a host and mobile feature relationship. The 2025 private-beta transparency record limits Chat's role to guidance and service navigation, with decisions and actions handled outside Chat. GDS announced formal launch in the mobile app on 2026-05-14. The app terms updated 2026-12-02 describe an experimental AI guidance feature, voluntary and free to use, inside the UK-targeted app for iOS 16+ and Android 10+. Its responses link to relevant official pages and the terms place verification with the user. The territorial scope is UK guidance. Any later integration for submitting applications, accessing individual cases or determining eligibility is Unknown. [2025 transparency record §3.1][chat-atrs], [GDS launch announcement][chat-launch], [December 2026 app terms][chat-terms].

The GDS privacy notice updated 2026-03-20 describes 12-month server retention for conversations and linked data, including after local history is cleared. The September 2026 accessibility statement still lists an Android external-keyboard link-selection problem in Chat. The stated target fix date supplies no confirmation of a fix. The notice's model and hosting dependencies route to T1/T4. Chat language availability, the fixed Android build and independent accessibility results are Unknown. [Chat privacy notice §§6.2, 7][chat-privacy], [app accessibility statement][chat-access].

### APP-C37.02 Policy research and administration

Include AI-assisted analysis, drafting and synthesis serving policy or administrative staff. **DSIT → Redbox** is the UK civil-service assistant described in its April 2025 Beta/Pilot transparency record. It uses staff-supplied material for drafting and summaries, with users responsible for checking what they use. Citation completeness, permission details for later deployments, multilingual quality and current entitlement are Unknown. The pinned i.AI README supplies historical implementation context and distinguishes the web application from its core library. The separate **Redbox@DBT** trial covered December 2024 to March 2025 and its departmental evaluation was published in September 2026. Treat it as related trial evidence with its own operator context. Current equivalence, version alignment and service-wide access are Unknown. [DSIT Redbox record][redbox-atrs], [pinned i.AI README][redbox-readme], [departmental trial evaluation summary][redbox-dbt].

### APP-C37.03 Public records and accessibility

Include assisted records discovery, disclosure review, redaction or production of accessible records when the AI workflow is documented. The **US HHS CMS disclosure-analysis proof of concept** is an identity hold. The HHS report describes a CMS internal development pilot to assist staff reviewing and redacting documents for US federal FOIA processing. HHS dates its last content review to 2026-09-16 and says qualified FOIA professionals will test and review AI outputs. The report lists a separate Office of the Secretary pilot and existing e-discovery systems. The CMS product name, edition, release route, rights or release-authority rules, and production deployment are Unknown. Agency-level reporting substantiates a pilot workflow with an unresolved software identity. [HHS Chief FOIA Officer Report, Section IV][hhs-foia].

No accessible-copy generation, screen-reader workflow, auditable release log, or language support was established for the CMS pilot. US municipal and state redaction are separate. The [2026-11-19 issue evidence for NextRequest Risk Module and JustFOIA/Veritone][history-redaction] remains useful for distinguishing a native feature from a third-party integration. Those products, their exact terms and software relationships were outside the December focal sample.

### APP-C37.04 Emergency planning and response support

Include forecasting and planning interfaces when the documented AI output can assist an identifiable user's work. **Google → Flood Hub** is the public forecast map described in Google Help. Forecast availability depends on covered locations and model type. Treat hydrology/inundation models as components and the separately scoped Flood Forecasting API as an integration surface. Google's documentation describes a pilot access route for the API. Its email help describes supplementary forecasts and directs users to official local information for emergency decisions. Coverage of a specific area, local accuracy and live performance are Unknown. [Flood Hub help][flood-hub], [forecast models][flood-models], [API pilot FAQ][flood-api], [forecast email help][flood-email].

The **Environment Agency → Get flood warnings** service is a routing comparator for England. Agency guidance updated 2026-09-24 identifies its warning service and covers professional users separately. The guidance establishes agency responsibility and a jurisdiction for the warning channel. AI involvement in that service is Unknown, so count it only as a comparator. Other warning jurisdictions, incident dispatch and emergency-system interoperability were unexamined. [Environment Agency guidance][ea-warnings].

### APP-C37.05 Civic participation and constituent service

Include software that assists the processing of civic feedback or constituent requests. **DSIT/i.AI → Consult** is a named service for staff analysis of consultation responses. The July 2026 notice describes AI-supported theme identification and matching, with a waitlist for UK civil servants and cross-government rollout planned for 2027. The 2025 transparency record describes topic mapping to source responses and analyst interpretation, with department-level data protection and agreement requirements for the deployments it describes. DSIT reports testing theme generation on synthetic data and comparing classifications with human labels on a subset of consultation responses. These are operator-run evaluations of those tasks. The record identifies ThemeFinder as a package supporting the workflow. Route that package to T4 as a component. Citizen submissions and government decisions sit with their respective official channels. Product version, onboarding timeline by department, public output traceability, accessibility and language-specific performance are Unknown. Civic participation tools for direct constituent intake and appeal pathways were unexamined. [Consult access notice][consult-access], [Consult transparency record §§3, 4.2.7 and 5][consult-atrs].

### APP-C37.06 Public-interest and nonprofit operations

Include AI-assisted grant discovery, drafting and operations for nonprofit staff. **Grantable, Inc. → Grantable workspace** is one vendor application with matching and drafting features described in its 2026-10-22 terms. The terms put output review with users and scope additional access and terms to the enterprise agreement where applicable. The software relationship establishes applicant-side assistance. Exact funder source lineage, nonprofit and jurisdiction eligibility, and a direct federal submission integration are Unknown. [Grantable terms §§4–10][grantable-terms].

**US Grants.gov → Workspace** is a federal submission comparator. The guides describe form collaboration. The submission help identifies Workspace participants with the Authorized Organization Representative role and lists active SAM registration among the submission conditions. AI involvement was unestablished for the workflow described, which keeps Workspace outside this AI sample's candidate set. Non-grant nonprofit operations and non-US funding workflows were unexamined. [Grants.gov Workspace overview][grants-overview], [official submission help][grants-submit].

## Comparison fields

| Focal offering and channel | Service and jurisdiction scope | Public record/source traceability | Accessibility and language support | Decision review and accountability | Privacy, procurement and access conditions |
| --- | --- | --- | --- | --- | --- |
| GOV.UK Chat, mobile feature | UK public guidance from selected GOV.UK content | Documented source links. Source recall and archival trail Unknown | Documented Android keyboard limitation. Language availability Unknown | Users check linked pages. The 2025 record limits Chat to guidance and navigation. Later service integrations Unknown | Terms describe free voluntary use. Privacy notice documents retention. Service-level controls unverified. [2025 record][chat-atrs], [terms][chat-terms], [privacy][chat-privacy], [accessibility][chat-access] |
| Redbox, DSIT historical beta/pilot | UK civil-service drafting and synthesis | Staff-supplied material in the record. Source locators and audit retention Unknown | Translation is a documented use. Supported languages and accessibility Unknown | Operator says staff check the output. Formal approval route Unknown | Staff-only scope in the 2025 record. Current entitlement, price and retention for other deployments Unknown. [Redbox record][redbox-atrs] |
| CMS, internal FOIA proof of concept | US federal FOIA disclosure review | Intended use in document review. Audit trail and record provenance controls Unknown | Unknown | HHS describes planned qualified human review. Exact operational workflow Unknown | Pilot stage. Product, access, procurement and retention Unknown. [HHS report][hhs-foia] |
| Flood Hub, public map | Vendor-described forecasting in covered locations | Links to model methods. Provenance for any specific forecast and archived records Unknown | Map accessibility and supported languages Unknown | Publisher alerts supply supplementary information. In England, the agency issues warnings and provides its own warning service | Google describes free public information. API entitlement, service terms, privacy and pricing unestablished for a specific access arrangement. [Help][flood-hub], [API FAQ][flood-api], [forecasts in email][flood-email], [agency guidance][ea-warnings] |
| Consult, department access | UK civil-service consultation analysis with waitlisted onboarding | Documented mapping of comments to themes. Published and exported audit trail Unknown | Accessibility and language coverage Unknown | Analysts interpret results in context. Formal release and appeals workflow Unknown | DSIT describes departmental assessment and agreements for covered deployments. Current per-department terms, retention and pricing Unknown. [Access notice][consult-access], [transparency record][consult-atrs] |
| Grantable, subscription workspace | Vendor-described grant assistance. Exact regional entitlements Unknown | Funding-source lineage and export completeness Unknown | Terms state a WCAG 2.1 AA target. The separate accessibility statement yielded no readable body on this pass. Conformance and language support Unknown | Terms place review with applicants. Funder and authorized submitter retain their roles | Terms give USD as the default fee currency and discuss trials and retention. Exact rates, plan limits and enterprise terms Unknown. No security or privacy behavior was independently audited. [Terms §§4–10 and 17][grantable-terms], [accessibility locator][grantable-access], [official submission help][grants-submit] |

## Source use, history and review

- For this note, use original findings and links to public pages. The GOV.UK site terms document conditional Open Government Licence coverage for eligible published material, with exemptions and third-party exceptions. The app terms distinguish eligible content from the app software and restrict collecting data from the app. App content, archived consultation records, vendor assets, map layers, forecast data, financial terms and any copied text or exported fields require their own material-and-use decision. [GOV.UK site terms][gov-terms], [GOV.UK app terms][chat-terms], [repository third-party rights policy](../../THIRD_PARTY_RIGHTS.md).
- The pinned Redbox README was readable and identifies an MIT license. The linked [pinned license file][redbox-license] yielded no usable body in the December pass. The earlier packet reports a historical license check. Keep the original status and determine the exact license artifact before retaining or reusing software. Flood Hub Help's shareability statement gives insufficient detail for map tiles, third-party inputs, caching, exports or API redistribution. Grantable's terms distinguish vendor material and user content and require prior written consent for automated access to its services. HHS and Grants.gov comparisons use guidance links and original descriptions only. Source-dependent public display, automated retrieval, caching, export and redistribution decisions remain pending. [Redbox packet][history-redbox], [Flood Hub Help][flood-hub], [Grantable terms §§5–11][grantable-terms].
- Preserve the November issue reports at their original dates. The 2026-11-18 reports describe CivicPlus Agent/Athena, GovWell, OpenGov, Polimorphic, Granicus/Indigov and Zencity. Their overlaps, entitlements and access holds remain unresolved. The recovery history retains different local sample boundaries. [Initial leads][history-leads], [supplemental leads][history-supplement], [terms and access holds][history-holds], [recovery history][history-recovery]. The [emergency][history-emergency], [flood][history-flood], [nonprofit][history-grants] and [GOV.UK Chat][history-chat] supplements remain source history. They contribute neither additional December units nor a change to existing membership.
- This pass admits zero products or price records. The [coverage ledger](../../coverage/ledger.json) reports actual membership. Completing the manifest and its matching ledger row requires a reconciled identity set, recorded gaps and a reviewed revision. A follow-up can test record conditions with synthetic fixtures and reconcile source-use decisions with [the rights and contract receiving roles](../../docs/HANDOFFS.md).
- PR #227 tracks documentary review and formal GitHub approval by commit. Affected receiving decisions are pending. There is no consumer projection in this revision. A catalog or website receiving packet needs its versioned artifact and consumer requirements, eligible fields, withheld reasons and actual receiving receipt. #52 remains open for these gates and the wider bounded research. [PR #227](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/227), [repository review policy](../../docs/REVIEW_POLICY.md).

[chat-launch]: https://gds.blog.gov.uk/2026/05/14/gov-uk-chat-launches/
[chat-atrs]: https://www.gov.uk/algorithmic-transparency-records/dsit-gov-dot-uk-chat
[chat-terms]: https://www.gov.uk/guidance/govuk-app-terms-and-conditions
[chat-privacy]: https://www.gov.uk/government/publications/govuk-chat-privacy-notice/govuk-chat-privacy-notice
[chat-access]: https://www.gov.uk/guidance/accessibility-statement-for-the-govuk-app
[redbox-atrs]: https://www.gov.uk/algorithmic-transparency-records/dsit-redbox
[redbox-readme]: https://github.com/i-dot-ai/redbox/blob/87aadc75cc27ff54720441fecf6f56d0d6eed5ef/README.md
[redbox-license]: https://github.com/i-dot-ai/redbox/blob/87aadc75cc27ff54720441fecf6f56d0d6eed5ef/LICENSE
[redbox-dbt]: https://www.gov.uk/government/publications/redboxdbt-trial-evaluation-report
[hhs-foia]: https://www.hhs.gov/foia/reports/chief-foia-officer-reports/2026-section-4/index.html
[flood-hub]: https://support.google.com/flood-hub/answer/15636593?hl=en
[flood-models]: https://sites.research.google/gr/floodforecasting/our-models/
[flood-api]: https://support.google.com/flood-hub/answer/16364606?hl=en
[flood-email]: https://support.google.com/flood-hub/answer/16499229?hl=en
[ea-warnings]: https://www.gov.uk/government/publications/get-flood-warnings
[consult-access]: https://www.gov.uk/government/publications/consult-register-your-interest/consult-ai-tool
[consult-atrs]: https://www.gov.uk/algorithmic-transparency-records/dsit-consult
[grantable-terms]: https://grantable.co/terms
[grantable-access]: https://grantable.co/accessibility
[grants-overview]: https://www.grants.gov/applicants/workspace-overview
[grants-submit]: https://www.grants.gov/help/manage-workspaces/submit-a-workspace-application
[gov-terms]: https://www.gov.uk/help/terms-conditions
[history-redbox]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-6964711220
[history-leads]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-6971136272
[history-supplement]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-6971170708
[history-holds]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-6980449546
[history-recovery]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-6985155892
[history-emergency]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-7011839503
[history-redaction]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-7018481754
[history-flood]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-7086959541
[history-grants]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-7106275214
[history-chat]: https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/52#issuecomment-7108761111
