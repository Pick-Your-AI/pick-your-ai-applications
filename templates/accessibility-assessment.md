# Bounded accessibility and localization assessment — [task and environment]

Template for [APP-F05.03](../research/foundations/accessibility-localization.md).
This unfilled form is not product research, a WCAG audit, a conformance claim,
certification or publication approval. Do not convert placeholders into evidence.
Use synthetic content and authorized offline routes; collect no participant PII.

## Question and exact scope

- User's exact question and task completion goal: [specify]
- Product/canonical ID, feature, offering, release/build/channel: [evidenced or Unknown]
- Audience access needs and documented accommodations: [functional description only]
- Actual observation date; region/account entitlement: [date and scope or Unknown]
- Researcher public identity; material-affiliation disclosure: [per review policy]
- Selected tasks, start/end states, selection rationale: [specify]
- Omitted essential steps/tasks, platforms and locales; rationale: [specify]
- Authorization and isolation boundary; stop-before-action conditions: [specify]

## Source register and documentary claims

| ID | Exact public URL, publisher, title/version | Actual check date and access outcome | Narrow paraphrased claim, scope and exceptions | Evidence grade and verification/receipt |
| --- | --- | --- | --- | --- |
| [source] | [no credentials or signed URLs] | [inspected / gated / unavailable] | [Unknown until inspected] | [unverified by default] |

For each VPAT®, ACR or other report: [issuer/author, exact subject/build, evaluation
date, standards/edition, stated methods, exclusions, report locator and actual
inspection limits]. Vendor report statements remain separate from checks below.
No report existence or source reading earns certification or independent verification.

## Environment and repeatable manual run

- Run ID and immutable protocol revision: [only actual run identity]
- App build/web channel and observation timestamp: [Unknown if not disclosed]
- OS/version, browser/version, desktop/mobile device class and viewport: [specify]
- Keyboard/input device, assistive tool/version, speech/reader language/settings: [specify]
- UI/input/output/help language, script, direction and locale settings: [separate]
- Region, permissions and account conditions without identifiers: [specify]
- Connectivity configuration, cache state, offline/low-bandwidth simulation: [specify]
- Synthetic fixture description/revision; reset procedure: [no private content]
- Evidence manifest and permitted artifact references: [no raw restricted captures]

| Step | Exact keyboard/assistive actions and starting state | Expected observable task result | Actual result and run reference | Barrier, workaround and remaining unknown |
| --- | --- | --- | --- | --- |
| [step] | [include dialogs/errors/cancel paths] | [define before running] | [untested until run] | [impact and unresolved cause] |

Record keyboard-only and assistive routes independently. Stop before any external
send/publish/purchase/destructive action. Identify the untested final step; do not
call an incomplete route completed. Repeat each selected environment separately.

### Keyboard and screen-reader routes

Use the [route guidance](../research/foundations/accessibility-localization.md#keyboard-and-screen-reader-routes)
to fill the walk-through table and the run accounting below.

- Prefix each step with its route ID and identify the route as keyboard-only or
  screen reader. In the action column, record exact keys or gestures and any
  settings or assistive mode changes. Use the environment fields for the baseline.
- Before running, describe the expected task and semantic result. In the actual
  result column, separately record logical focus and the screen reader's reading
  cursor where applicable. For keyboard focus, record whether the indicator is
  visible and whether the focused item is partly or fully obscured.
- For dialogs, record how they open, where focus lands, how they dismiss, and
  where focus returns. For the screen-reader route, record the names, roles,
  states and values conveyed and the structure and order encountered when
  reading. For errors and status changes, record what is presented or announced
  and whether focus moves.
- Keep actual results **Untested** until the step is exercised. Use the readiness
  control below before the task and recheck it after a suspected environment
  failure. In the barrier column and stop record, use the control evidence to
  distinguish a product barrier from an environment stop. Record an unresolved
  cause when the evidence is insufficient. Reserve **Unsupported** for explicit
  negative evidence within the recorded scope.

### Predeclared run accounting
- Mandatory step IDs and observable completion predicate: [specify before attempt]
- Allowed accommodations/alternate route IDs: [separate; no substitution]
- Attempt and time limits, reset and environment-readiness control: [specify]
- Protocol revision and fixture hash or immutable reference: [no private content]
- Readiness check before task / recheck after suspected environment failure: [result or untested]
- Every attempted route ID and outcome: [completed / partial / blocked; reason]
- Unattempted route IDs: [not run; reason]
- Stopped steps and causes: [product barrier / authorization / environment / limit / unresolved]
- Planned / attempted / completed counts per fixed environment: [actual only]
- Revision changes or retries: [retain all prior attempts; no selective reporting]

### Sample and rule trace (only if applicable)
- Authorized view/state inventory and exclusions: [IDs and reason; do not erase gaps]
- Selection method and revision: [purposive/random; procedure and sample IDs]
- Default/critical alternate process sequences and omitted states: [separate]
- ACT rule ID/revision/format, mapped criterion and mapping type: [if used]
- Test target, method, tool/version, rule outcome and unresolved manual work: [actual only]
- Criterion-level finding and basis, separate from rule and task outcome: [Unknown until evidenced]
- Untested/uncertain/inapplicable distinction and rationale: [retain separately]
- Sample limits: [no conformance or product-wide score inferred]

## Scoped comparison matrix

Each answer starts Unknown until the actual evidence exists. An observed blocked
step does not by itself establish product-wide Unsupported.

| Dimension | Environment/task | Documentary statement and source | Actual observation/run or untested reason | State, limits and next check |
| --- | --- | --- | --- | --- |
| Keyboard navigation/focus/escape | [scope] | Unknown | Untested | [pending] |
| Reader labels/order/states/status/errors | [scope] | Unknown | Untested | [pending] |
| Assistive integration | [scope] | Unknown | Untested | [pending] |
| Visual settings/reflow/non-color cues | [scope] | Unknown | Untested | [pending] |
| Captions/transcripts/media alternatives | [scope] | Unknown | Untested | [pending] |
| Cognitive access/timing/error recovery | [scope] | Unknown | Untested | [pending] |
| UI localization and fallbacks | [scope] | Unknown | Untested | [pending] |
| Input language/script/modality | [scope] | Unknown | Untested | [pending] |
| Output-language quality and qualified rubric/review | [scope] | Unknown | Untested | [pending] |
| Documentation/support language and format | [scope] | Unknown | Untested | [pending] |
| Direction/mixed script and locale formats | [scope] | Unknown | Untested | [pending] |
| Web/mobile/desktop task parity | [scope] | Unknown | Untested | [pending] |
| Region/store/account availability | [scope] | Unknown | Untested | [pending] |
| Offline cold start/cache/edit/sync and low connectivity | [scope] | Unknown | Untested | [pending] |

Additional conditional dimensions (do not infer applicability from product category):

- Interface technology and platform accessibility services: [web/native/other; evidence]
- External assistive interoperability versus built-in alternative route: [separate results]
- Criterion-specific applicability, rationale and unresolved user need: [specify]
- Web-authoring interface access versus generated-content accessibility: [separate rows]
- Output format, synthetic artifact revision, generation/transformation path, accessibility
  information retained/lost, checking and repair support: [actual observation or Unknown]
- Reference guidance and edition: [WCAG / WCAG2ICT informative note / ATAG / other as applicable]

- Exact completed/partial/blocked task result, reproducibility and excluded steps: [specify]
- Unsupported finding, if proposed: [explicit scoped negative evidence or retain Unknown]
- Not-applicable decision, if proposed: [reason and exact excluded dimension]
- Conflicts: [both evidence positions, normalized scope and pending disposition]
- Proposed consumer sentence: [task, date, environment, result and limitations together]
- Unjustified generalization check: [no whole-product accessibility/WCAG/parity verdict]

## Independent decisions and follow-up

- Non-author reviewer, exact reviewed commit, decision URL/date: **pending**
- Independent verifier and qualifying protocol/second-source receipt: **unverified**
- Source/field/intended-use rights (display/cache/export/api/commercial): **pending**
- Affected receiving owner, authority, artifact commit, decision and conditions: **pending**
- Recheck trigger, accountable next action and unresolved conditions: [specify]

Use [ownership receipts](../docs/OWNERSHIP_HANDOFFS.md) and
[admission policy](../docs/ADMISSION_POLICY.md). Tests, file creation and a successful
task do not approve publication or close research issues.
