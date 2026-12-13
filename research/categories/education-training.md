# APP-C32 — Education, tutoring and training

Partial category research for [issue #47](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/47). The [APP-C32 plan](../../planning/issue-bodies/APP-C32.md) defines the comparison fields and six territories.

## User decision

A school choosing an AI classroom tool needs to know which controls govern new activities, sessions already in progress, and student work visible to educators. Those controls affect different decisions about access and oversight.

## Bounded survey and identity

The sample covers two publisher families, Brisk Labs Corp. and MagicSchool, using the nine English-language public documents below. Read date and cutoff were 2026-12-12 UTC. The source frame is school and district use as described by the publishers. Country and language availability, district-specific contracts and deployed build numbers are Unknown. This pass stops at the listed publisher documents and the controls they describe. A next pass would extend the frame only where an unresolved control or unexamined territory changes the comparison.

| Publisher family | Product, feature and offering boundaries |
| --- | --- |
| Brisk Labs Corp. | Treat Brisk Teaching and its Brisk Boost activities as one family in this note. Keep the purchased **Boost Student Extension** and school-enabled **AI Enhancement** as separate access and feature conditions. The described entitlement applies to the student extension. Other bundles and build numbers are Unknown. [B1], [B3], [B5]. |
| MagicSchool | Treat **MagicStudent / Student Rooms** as a student-facing experience within MagicSchool. **Student Profiles** is an Enterprise district feature with separate setup and sign-in conditions. Separate commercial product identity and build numbers are Unknown. [M1], [M2], [M3]. |

### Territory coverage

| Territory | What this source frame covers |
| --- | --- |
| APP-C32.01 Tutoring and study assistance | Brisk’s classic editor lists a Tutor activity created and shared by an educator. Standalone tutoring offers remain unexamined. [B1]. |
| APP-C32.02 Lesson and course authoring | Brisk describes turning an existing classroom resource into an interactive activity. Full course authoring and curriculum mappings are unexamined. [B1]. |
| APP-C32.03 Assessment and feedback | Brisk documents rubric-guided activities and educator views of activity progress. MagicSchool describes a view that combines quizzes with Student Room activity. Scoring accuracy and suitability for high-stakes grading are Unknown. [B1], [B4], [M2]. |
| APP-C32.04 Language learning | Unexamined. Language selection in the Brisk activity editor leaves dedicated language-learning workflows and language coverage Unknown. [B1]. |
| APP-C32.05 Institutional administration | The sample covers district settings for these classroom tools. Standalone institutional administration workflows are unexamined. [B2], [B6], [M1], [M2]. |
| APP-C32.06 Professional and workplace training | Unexamined. AI-assisted workflows for workplace learners remain Unknown. |

A software product or identifiable module needs a documented AI-assisted end-user workflow to enter the survey. Route standalone learning models and datasets to their existing research owners under the [parent research scope](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509). Preserve the distinct sample and dates in the [November candidate packet](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/47#issuecomment-6969710544) and the [November governance comparison](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/47#issuecomment-7074294733) when reconciling candidates. This pass covers two publisher families and records zero product admissions or publication decisions.

## Comparison

| Required field | Documented distinction and remaining Unknowns |
| --- | --- |
| Learner/educator workflow and age scope | Brisk documents educators generating and sharing AI-assisted Boost activities. Its November notice describes consent or authorization conditions where under-13 access is offered. MagicSchool’s March policy describes school or educator provision for children through school-approved single sign-on or a school-shared room code. The notice covers U.S. users under 13 and extends protections to some users under 18 as required by law or contract. Ages actually served by an offering, local permissions and independent evidence of age suitability are Unknown. [B1], [B5], [M3]. |
| Curriculum and language coverage | Brisk’s activity editor documents grade, language and standards controls. Supported lists, localized curriculum mappings and output quality are Unknown for this sample. [B1]. |
| Assessment and feedback limitations | Brisk describes an educator dashboard for monitoring learner progress and managing Boost activities. MagicSchool’s December announcement describes quiz results and room activity in Student Profiles. For work to appear there, an Enterprise district admin enables both rostering and rostering visibility, and the student signs in with single sign-on. School-shared room code access is a separate path in the student policy. Grading validity, moderation accuracy and display of work created before setup are Unknown. [B4], [M2], [M3]. |
| Student-data and institutional controls | Brisk documents that a district can enforce available Boost activity types across its schools. Turning off a type removes it from future selection and leaves existing activities unaffected by that setting. Brisk describes separate controls for educators to pause an activity and for district admins to schedule Boost availability with School Hours. MagicSchool’s October release says a district daily pause window for Student Rooms also pauses sessions already underway. [B2], [B4], [B6], [M1]. |
| Accessibility and efficacy evidence | MagicSchool describes keyboard and screen-reader improvements in its document editor. Learner-facing accessibility, conformance by workflow and measured learning outcomes for either family are Unknown. [M1]. |

Brisk’s School Hours release says Boost activities automatically pause outside allowed hours for School and District users. How that transition treats a session already underway remains Unknown in the sources reviewed. [B6].

Brisk’s November notice scopes collection of third-party AI interaction data to an active AI Enhancement feature, school sign-in and supported third-party platforms. School reporting of aggregate usage requires separate enablement. MagicSchool’s March notice describes transient AI provider processing of materials supplied by children covered by the notice. The notice separately describes MagicSchool’s retention of those children’s personal information. Actual institution agreements, field-level retention, implementation and security assurance remain Unknown. [B5], [M3].

Brisk’s October help article ties the student extension to a school or district purchase. MagicSchool’s December announcement lists Student Profiles at no extra charge for Enterprise districts with the documented setup. Base prices, currency, billing intervals and regional contracts remain Unknown. [B3], [M2].

## Evidence and handoff

The original survey recorded source access on 2026-12-12 UTC. The dates below identify the publisher updates, policy editions and release entries used in that survey. Locate Brisk School Hours by its topic and 2026-01-09 date in the paginated release feed. [B6].

Publisher help and policy wording are `primary_documentation` for published instructions and stated terms. Statements about deployed product behavior, including release-note capabilities and described data handling, are `vendor_claim`. The workflow state for these described behaviors is **Documented**. Independent product verification, compliance assessment, accessibility testing and efficacy measurement remain outside the available evidence for this pass.

| ID | Primary source and visible document date | Scope |
| --- | --- | --- |
| B1 | 2026-11-07 update. [Brisk resource-to-activity help][B1]. | Brisk Boost creation in the new and classic educator interfaces |
| B2 | 2026-09-01 update. [Brisk activity-type controls][B2]. | School and district Boost settings and their effect on existing activities |
| B3 | 2026-10-01 update. [Brisk student extension setup][B3]. | Purchased Schools & Districts feature and IT-managed Chrome setup |
| B4 | 2026-11-30 update. [Brisk activity dashboard help][B4]. | Management and progress views for educators' Boost activities |
| B5 | Effective 2026-11-17. [Brisk service privacy notice][B5]. | Brisk services covered by the notice, sections on AI activity data and children |
| B6 | 2026-01-09 release note. [Brisk School Hours release][B6]. | Scheduled Boost availability for School and District users |
| M1 | 2026-10-27 release note. [MagicSchool October release][M1]. | District Student Room pause windows and MagicSchool document editor |
| M2 | 2026-12-08 release note. [MagicSchool December release][M2]. | Enterprise district Student Profiles, rostering visibility and learner sign-in |
| M3 | Effective 2026-03-09. [MagicSchool Student Data Policy][M3]. | School-directed access and stated platform and provider data practices for children covered by the notice |

The note contains original summaries and links. Source text, screenshots, marks and student content are outside this artifact. Reuse of source materials and projection of individual pricing, policy or capability fields require field- and use-specific review. Candidate reconciliation and a matching coverage-ledger revision remain pending. Any export, pipeline or website receipt needs a submitted artifact and a decision from the affected receiving owner. Material product affiliations for this contribution — none identified. Exact-revision review is recorded through repository review.

[B1]: https://help.briskteaching.com/hc/en-us/articles/39593000632852-How-do-I-boost-a-resource-to-students
[B2]: https://help.briskteaching.com/hc/en-us/articles/51483921458964-How-to-Manage-Boost-Student-Activity-Types
[B3]: https://help.briskteaching.com/hc/en-us/articles/47518702694420-How-to-set-up-the-Boost-Extension-for-Students
[B4]: https://help.briskteaching.com/hc/en-us/articles/39593002921236-How-can-I-manage-and-monitor-all-my-Boost-Activities
[B5]: https://www.briskteaching.com/privacy/privacy-notice
[B6]: https://www.briskteaching.com/whats-new?8f1fc7f5_page=3
[M1]: https://www.magicschool.ai/blog-posts/october-magicdrop-whats-new-in-magicschool
[M2]: https://www.magicschool.ai/blog-posts/whats-new-december-2026
[M3]: https://www.magicschool.ai/privacy-security/student-data-policy
