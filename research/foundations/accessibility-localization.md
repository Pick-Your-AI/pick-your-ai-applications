# Accessibility, language and platform assessment — proposal

Refs #82, #124 and #125. The original proposal dates to 2026-11-17. This is a bounded
research method and [assessment template](../../templates/accessibility-assessment.md).
It assesses no product and changes no schema, coverage count or runtime.
Non-author review and affected receiving decisions remain pending.

CompleteDotTech proposed the original assessment and template. The archived
comments record the [original patch](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/124#issuecomment-6962532888),
[non-web and authoring additions](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/124#issuecomment-7122916328),
[route accounting](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/125#issuecomment-7123898652)
and [sampling and ACT additions](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/125#issuecomment-7145202678).

## User decision and evidence boundary

Can the intended audience complete a specified task in a specified environment,
and what remains untested? Apply the [application contract](../../docs/APPLICATION_CONTRACT.md),
[feature-matrix research method](../../docs/RESEARCH_METHOD.md#feature-matrix-states), [review policy](../../docs/REVIEW_POLICY.md)
and [source-use rules](../../THIRD_PARTY_RIGHTS.md). Product language ability,
UI localization and access to a task are separate claims. No task sample establishes
whole-product accessibility, general usability or WCAG conformance.

W3C WCAG 2.2 sections 5.2.1–5.2.5 set conformance requirements including full
pages and complete processes [A1]. A few successful tasks cannot meet that
assessment burden. This method uses selected criteria as question references;
it supplies neither a complete WCAG audit nor a legal compliance determination.
WCAG-EM 1.0 gives informative guidance on scope, sampling and reporting, and
warns against whole-site conformance claims from sampled pages alone [A2].
Its WCAG 2.0 context is retained; it is not presented as a new WCAG 2.2 requirement.

## Inclusive comparison fields — #124

Record one row per question and environment; separate documentation from
observations even when they agree. An unknown dimension never inherits a result
from a different platform, language, plan or version.

| Dimension | Documentary question | Task-scoped observation and retained limits |
| --- | --- | --- |
| Task and audience | What workflow and accommodations does the supplier document? | Define starting state, completion goal and excluded tasks; describe access needs without participant identities or disability histories |
| Keyboard | Which operations and shortcuts are documented? | Navigation, activation, focus order/visibility, dialogs, escape and task completion; record traps and workarounds (WCAG 2.1.1, 2.1.2, 2.4.3, 2.4.7) [A1] |
| Screen reader and assistive integration | Which named integrations are claimed? | Pin reader/assistive tool, browser/OS and versions; check labels, reading sequence, control states, output/status announcements and error recovery for the selected task (1.3.2, 4.1.2, 4.1.3) [A1] |
| Visual access | What settings or alternatives are documented? | Observe text enlargement, reflow, focus and non-color cues; save settings and barriers; no comprehensive contrast verdict from visual inspection alone |
| Audio/video | Are captions, transcripts or alternatives documented? | Use synthetic media; identify prerecorded/live case, language, synchronization and observed omissions; caption availability and caption accuracy remain separate |
| Cognitive access | Are plain instructions, timing controls and recoverable errors documented? | Record instruction clarity, interruptions, confirmation, cancellation and recovery on the task; no claim to represent all cognitive needs |
| UI localization | Which interface locales and fallback behavior are stated? | Inspect menus, dialogs, errors and account/help surfaces separately; mixed or fallback language is retained |
| Input language | Which text/speech scripts and languages are documented? | Pin synthetic input, script, language, modality and task; acceptance is separate from correct interpretation |
| Output quality | Which language performance is claimed, on what task? | Pin prompt/input and output, rubric, qualified language review and limitations; fluent-looking output alone establishes no quality finding |
| Documentation and support | Which languages and accessible formats are stated? | Inspect the actual help path used; UI locale supplies no documentation/support-language inference |
| Direction and locale | Which scripts, text direction and regional formats are stated? | Exercise right-to-left and mixed-direction text where selected, plus dates, numbers, decimal separators, time zone and currency formatting; language and script are separate [A3] |
| Platform parity | What web/mobile/desktop versions and features are documented? | Repeat the task per selected platform; record app build/channel, OS, browser, viewport, input method, permissions and assistive environment; no inherited parity |
| Region and connectivity | What country/account/store restrictions or offline functions are stated? | Record actual permitted region and simulated connectivity conditions; offline launch, cached reading, editing and sync are different tasks; unknown availability stays unknown |

For native software and other non-web surfaces, record the interface technology,
platform accessibility services, assistive-tool interoperability and any built-in
alternative route separately. WCAG2ICT is informative guidance, not a standalone
normative standard [A4]. Restricted external assistive access calls for
criterion-specific applicability and alternative-route investigation, not an
automatic pass or fail. Hardware compliance is outside this method.

For applications that author web content, distinguish author access to the
editing interface from support for creating and retaining accessible output
(ATAG 2.0 Parts A and B [A5]). A usable editor does not establish accessible
generated content. Record the artifact format, generation or transformation
route, accessibility metadata before and after, checking/repair support and
unresolved output defects. For non-web output, use appropriate format-specific
guidance instead of claiming ATAG web-content conformance.

These are note fields, not a new structured contract. Any later mapping to a
facet or export requires the contract owner's versioned decision.

## Bounded protocol — #125

1. **Define and authorize.** Name the user question, product/feature, offering,
   build or observed web channel, date, region, task entry/exit states and
   environment matrix. State why tasks were chosen and which essential process
   steps or environments are excluded. This proposal permits only offline manual
   scenarios and synthetic content. It grants no paid trials, live accounts,
   contacts, production testing or participant recruitment.
2. **Read documentary evidence.** Record exact source URL, publisher, title,
   document/version/date, actual access date and outcome. For a supplier VPAT®, ACR
   or accessibility statement, record its author/issuer, covered product/version,
   standards/edition, evaluation date, claimed methods, exceptions and exclusions.
   A report about another version is not current-version evidence. A report title
   or seal without inspected content leaves the substantive claims Unknown.
   A supplier's report remains attributed documentary evidence; an actual check
   needs its own protocol and result. Never turn its existence into certification.
3. **Pin the manual run.** Use the template's run ID, protocol revision, synthetic
   fixture description, reset state, exact keystrokes/actions, expected observable
   result and artifact manifest. Record tool versions and settings before starting.
   Reproduce the full selected route, including errors/recovery, when authorized.
   Stop at any step that would send, buy, publish, delete real data or otherwise
   cause an external action. Record it as untested, with the reason.
4. **Exercise separate routes.** Run keyboard-only navigation and the specified
   assistive route separately; assistive tools may alter keyboard behavior.
   Include navigation into/out of dialogs, input, output reading, status/error
   handling and cancellation. Capture barriers, partial completion and documented
   accommodations/workarounds. A workaround does not erase the original barrier.
5. **Vary only declared conditions.** Repeat selected locale/direction/platform
   cases with their own rows. Simulate low connectivity/offline only in an isolated
   authorized environment; record configuration, cache state and actual outcome.
   Never infer offline support from local installation or regional availability
   from a language option. Unavailable tools/regions remain untested.
6. **Report narrowly.** Record expected versus actual behavior, exact failed step,
   task impact, reproducibility and unresolved cause. Distinguish a barrier observed
   in the run from a product-wide unsupported feature. Preserve any contrary
   documentary evidence and normalize scope before declaring a conflict.
7. **Review and hand off.** A non-author checks the exact protocol/result revision,
   evidence grade, retained unknowns and proposed wording. Independent verification
   needs the contract's verifier/receipt evidence; ordinary exercise alone does not
   earn it. Rights, receiving acceptance and release remain separate gates.

### Keyboard and screen-reader routes

Use a versioned local synthetic fixture with a defined start state and reset.
For example, open a dialog for a fictional label, submit the empty field, correct
it to `Sample A`, then activate Preview and find its completion status. Include
cancel and reopen if dismissal is in scope. Before each route, declare the
mandatory steps, expected focus order and activation, expected meaning of error
and completion messages, and exact completion condition. Reset between routes.

- **Keyboard only.** Turn off the reader and use no pointer. Use Tab and
  Shift+Tab, plus Enter, Space or arrows as appropriate to each control. Record
  starting focus, actual focus order, indicator visibility, partial or full
  obscuration by author content, and activation. For a modal using the APG pattern, record initial
  focus, forward and reverse tabbing within the dialog, Escape dismissal, and
  focus return to the opener or a predeclared logical destination [A8]. Record
  traps, where errors appear, how focus reaches the correction and whether
  retry succeeds. Use selected criteria such as 2.4.7 and 2.4.11 as question
  references [A1].
- **Screen reader.** Record reading order and whether headings and landmarks
  lead to the task. For required controls, record the perceived name, role,
  and applicable state or value. Record how the dialog title, invalid field,
  correction instructions and completion status are conveyed. Note changes to
  keyboard focus and the reading cursor, including whether status is available
  without moving focus [A1]. Judge speech or braille by whether it conveys the
  expected meaning in time for the next action. Wording and verbosity may vary.

Verify input, output and navigation on a known synthetic local control before
the task. Record the command, expected name and state, and actual output.
A failed readiness check leaves the task untested in that environment. Record
task barriers after readiness is established and retain any unresolved cause.

| Example environment | Commands and settings to record |
| --- | --- |
| NVDA with a selected Windows browser | Record Windows build, browser and version, NVDA version, modifier, browse/focus settings, verbosity and output. With browse mode and single-letter navigation enabled, use `H` for the next heading and `D` for the next landmark. Use `NVDA+Space` to toggle browse/focus mode as needed and record the mode at each interaction [A9]. |
| VoiceOver with Safari on macOS | Record macOS build, Safari version, VoiceOver version if exposed, VO modifier, Quick Nav, web rotor categories, verbosity and output. Use `VO+U` to open the rotor, Left/Right to select enabled categories such as Headings, Up/Down to choose an item and Space to move the VoiceOver cursor to it. Verify category settings during readiness [A10]. |

Include mobile only when the task requires it. Give it a separate device,
build, reader and input or gesture route. Record task completion against the
declared condition. Criterion findings need their own applicable scope and
evidence. WCAG conformance needs a broader assessment [A1].

### Repeatability and stop-condition accounting — #125
Before attempting a route, record mandatory steps, exact completion predicate,
allowed accommodations, time/attempt limits and reset conditions. Keep alternate
assistive routes separate; never replace a failed planned route with a successful
workaround. Record tool readiness using a synthetic control before the task.
If that control fails, classify the intended task as untested for that environment,
not a product barrier. Recheck readiness after a suspected environment failure.
Do not change the protocol after observing an outcome; create a new revision and
retain all earlier attempts. For nondeterministic generation, record each
authorized attempt and its fixture revision; no cherry-picked success.
Separate step disposition from route outcome: an attempted step can succeed,
fail, or be inconclusive; an unattempted step is untested. Distinguish an observed
product barrier from an authorization stop, environment failure, or exhausted
time budget. A route is completed only when every mandatory step succeeds
and the predeclared completion predicate is observed. Otherwise report partial,
blocked, or not run with the reason; a stopped route earns no whole-task result.
Report planned versus attempted routes, completed routes and untested reasons
within each fixed environment. Do not combine differing routes or omit stopped
attempts to derive a comparative success rate. Counts describe the selected
sample, not a population estimate. No participant or live product tests authorized.

### Sampling and rule-level findings — #125
WCAG-EM 2.0 [A6] is a newer informative reference for digital-product
evaluation, not a replacement for WCAG or an assertion that this limited
protocol performs its complete methodology. Retain A2 for historical context.
Record the inventory of authorized views/states, selection rationale,
essential default and critical alternate routes, and omissions. Record
whether sampling was purposive or random and document the random selection
procedure when used. Retain inaccessible or unauthorized states in the
planned inventory. Report them separately from attempted states and leave
coverage of those states unresolved.

If an ACT-based check is used, record rule identifier and revision,
format version, mapped criterion and mapping type, target, tool/version,
manual or automated method and outcome [A7]. Distinguish an inapplicable
target from uncertain applicability or an untested target. A passing rule
does not necessarily establish criterion satisfaction. Use its specific
mapping; a secondary-requirement finding requires its own assessment.
Keep criterion findings, individual rule outcomes and task completion
separate. Zero reported automated failures is not evidence of whole-product
conformance. No automated score, conformance statement or product-wide
negative is derived from this bounded sample.

## Result vocabulary and privacy

| Result | Meaning and permitted scope |
| --- | --- |
| Documented | Inspected supplier material describes support for the offering, build, platform and conditions it covers. Retain attribution, date and exclusions. Verification needs qualifying independent evidence. |
| Exercised | The selected task was actually attempted with a pinned environment and receipt; record completed/partial/blocked and exact observations; no automatic verification upgrade |
| Unknown / untested | No qualifying answer, missing environment, failed source access, stopped side effect, regional restriction or omitted task; retain reason and next step |
| Unsupported | Inspected explicit negative evidence for the exact capability and conditions; absence from documentation or one blocked attempt is insufficient for a general negative |
| Disputed | Incompatible claims for the same normalized scope; preserve both sources/results pending review |
| Not applicable | A reasoned scope decision for a dimension that does not apply; never a convenient substitute for an unperformed check |

Do not collect names, disability details, participant recordings, account IDs or
other PII. Synthetic content and sanitized original observations suffice here.
Do not commit screenshots, audio or third-party report copies without their own
rights decision. Follow [SECURITY.md](../../SECURITY.md) for accidental sensitive
evidence. This protocol does not authorize collecting user research participants.

## Source register

Inspected 2026-11-17. Sources inform method only; no application was checked.
Original summaries and links are used; no source text or report forms are copied.

| ID | Primary source and precise locator | Inspected scope and limits |
| --- | --- | --- |
| A1 | W3C, WCAG 2.2, Recommendation 2024-12-12: https://www.w3.org/TR/2024/REC-WCAG22-20241212/ | Selected criterion references above and section 5.2; no assertion that a product meets them |
| A2 | W3C, WCAG-EM 1.0, Working Group Note 2014-07-10: https://www.w3.org/TR/2014/NOTE-WCAG-EM-20140710/ | Abstract, Relation to WCAG 2.0 Conformance Claims, Steps 1 and 5; informative historical method, not a claim to use the latest edition |
| A3 | W3C Internationalization, Languages using right-to-left scripts: https://www.w3.org/International/questions/qa-scripts | Opening explanation distinguishes directionality and script; demographic tables are not used |

Supplementary source checks, 2026-11-24 UTC:

| ID | Primary source and precise locator | Inspected scope and limits |
| --- | --- | --- |
| A4 | W3C, WCAG2ICT Group Note, 2025-12-11: https://www.w3.org/TR/2025/NOTE-wcag2ict-22-20251211/ | Status, introductory scope, closed functionality and Appendix A; informative application guidance for WCAG 2 A/AA in non-web software/documents, not certification or legal applicability |
| A5 | W3C, ATAG 2.0 Recommendation, 2015-09-24: https://www.w3.org/TR/ATAG20/ | Introduction, Parts A/B, B.1.1.2 and B.1.2.1; separate editor access, author assistance, generation and preservation of accessibility information; WCAG 2.0 references retained |

Further supplementary source checks, 2026-11-24 UTC:

| ID | Primary source and precise locator | Inspected scope and limits |
| --- | --- | --- |
| A6 | W3C, WCAG-EM 2.0 Group Note, 2026-07-23: https://www.w3.org/TR/2026/NOTE-wcag-em-2-20260723/ | Status, product enclosure, Steps 3 and 4 and reporting Step 5.1; informative method, not a conformance result |
| A7 | W3C, ACT Rules Format 1.1 Recommendation, 2026-02-05: https://www.w3.org/TR/2026/REC-act-rules-format-1.1-20260205/ | Sections 4.4, 4.10–4.11 and 9 (outcomes); rule format and outcome mapping, not a complete audit or proof of a tool's correctness |

Keyboard and screen-reader method sources checked on 2026-12-12 UTC.
The pinned WCAG 2.2 Recommendation [A1] was revisited for criteria and
conformance scope.

| ID | Primary source and precise locator | Inspected scope and limits |
| --- | --- | --- |
| A8 | [W3C APG Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | Keyboard interaction guidance for modal dialogs. |
| A9 | [NV Access NVDA 2026.3.2 User Guide](https://download.nvaccess.org/releases/2026.3.2/documentation/userGuide.html#BrowseMode) | Browse/focus toggle and single-letter heading and landmark navigation. |
| A10 | Apple, [Use the VoiceOver rotor on Mac, macOS 26](https://support.apple.com/guide/voiceover/voiceover-rotor-mchlp2719/10/mac/26) | Rotor menu commands and the effect of VoiceOver Utility settings on available categories. |

The current ITI VPAT page (https://www.itic.org/voluntary-product-accessibility-template-vpat/)
and portal (https://portal.itic.org/policy/accessibility/vpat) returned inaccessible
errors on direct opening on 2026-11-17. Indexed search text was available, but is
not relied on for substantive source-checked findings. No ITI form is reproduced.

## Manual method-design cases and pending decisions

The following were walked through against the policy/template on 2026-11-17.
They are hypothetical offline paper cases, not executed application tests.

| Case | Expected treatment | Walkthrough outcome |
| --- | --- | --- |
| Supplier ACR says supported; keyboard route is blocked | Keep documentary claim and exact observed barrier; compare version/scope; no conformance or universal negative | Separate rows and barrier/contradiction fields retain both |
| UI is localized; output lacks qualified review | UI documented/exercised only as evidenced; output quality Unknown | Four language dimensions prevent inheritance |
| Desktop route completes; mobile reader unavailable | Desktop task result scoped; mobile Unknown/untested with reason | Per-environment run rows prevent parity inference |
| Offline cold start not attempted; cached view worked | Record only the cached-view result; cold start and sync Unknown | Cache and task entry-state fields preserve the gap |
| End-to-end route would send a real message | Stop before send; selected route incomplete and final step untested | Stop rule and excluded-step fields retain incompleteness |

Non-author method review: **pending**. Application-task evaluation owner
(APP-F05.01/#80) and product-field owner (APP-F02.03/#70): compatibility decisions
pending; their issue links are informational, not newly declared native blockers.
Public-directory presentation affects the website owner via APP-F06.03/#86 and
the existing H10 receiving route; acceptance of wording and uncertainty display
is pending. No new receiving identity, owner or approval is assumed.
Use [ownership receipts](../../docs/OWNERSHIP_HANDOFFS.md) for exact revision,
reviewer authority, decision URL/date, fields/uses and retained conditions.
No structured interface or shared research calibration changes are proposed here;
H08 remains information-only. Keep #82/#124/#125 open until their scoped acceptance,
merge and applicable receiving gates are actually recorded.
