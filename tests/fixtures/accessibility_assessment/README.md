# Inclusive comparison worked example

The fictional cases for issue #124 illustrate how to write scoped comparison rows. The paper walkthrough uses invented statements and simulated observations. Apply the application contract when assessing real evidence. [Issue #124](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/124), [Fixture](inclusive-comparison.json), [Application contract](../../../docs/APPLICATION_CONTRACT.md)

This example applies CompleteDotTech’s proposed method at the reviewed revision of PR #241. [PR #241](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/241), [Assessment method](https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/bafc2d37cab4a8ce367ce9ee968647d32c8990cb/research/foundations/accessibility-localization.md), [Assessment template](https://github.com/Pick-Your-AI/pick-your-ai-applications/blob/bafc2d37cab4a8ce367ce9ee968647d32c8990cb/templates/accessibility-assessment.md)

## Task and access routes

Open the prefilled local note, append `Café bleu`, save it and reopen it. Completion requires the reopened note to contain both the original text and the appended phrase. In the simulated keyboard route, Tab cannot reach Save. The fictional documentation describes a pointer route for saving and reopening the note. Record that accommodation separately and retain the keyboard barrier even when the pointer route completes.

Use one row per question, route and environment. Identify the release or channel, offering, region and account conditions, platform, device class, OS, browser, viewport, input and assistive settings, language and connectivity. Record any missing conditions as **Unknown** and limit the finding accordingly. The fixture uses fictional scope IDs in place of actual device and tool versions.

| Dimension | What to retain for the same task in each selected environment |
| --- | --- |
| Keyboard | Exact keys, focus order and visibility, dialog entry and exit, and the step where a barrier appears. |
| Screen reader and assistive integration | Tool/version and settings, reading order, names, roles and states, status and error announcements, and task outcome on that route. |
| Visual access | Zoom or text-size setting, reflow, obscured controls and the presence of a non-color cue for status. |
| Captions and transcripts | Synthetic media and playback settings, caption or transcript language, timing and any omissions. Record availability and accuracy separately where media takes part in the task. |
| Cognitive access | Instructions needed to proceed, time limits or interruptions, and the steps needed to cancel or recover from an error. |

## Keep each finding in scope

For each case, resolve its `scope_id` and read the referenced statements and observations before checking `expected_assessment`. An empty reference list identifies a gap for that evidence type.

| Case IDs | How to read the rows |
| --- | --- |
| `keyboard-documentation`, `keyboard-blocked-route`, `alternate-route` | Preserve the documented behavior, the blocked step and the completion of the documented alternate route in their respective rows. A completed alternate route leaves the original barrier recorded. |
| `ui-locale`, `input-acceptance`, `output-quality`, `documentation-language` | Track interface language and fallback, accepted input language, script and modality, quality of generated output on the exact task, and documentation and support language as four questions. Two French labels cover those controls only. The accepted French string and displayed title leave French output quality Unknown without a task-specific rubric and qualified language review. The English help page establishes the language of that page only. |
| `mobile-parity`, `assistive-route`, `region-availability` | A result applies to the platform and route recorded in its row. Repeat the task in each selected environment to assess parity. Scope availability to the offering, region, distribution channel and account conditions with its own evidence. The fictional notice explicitly excludes the sample offering in Fixture region B, supporting Unsupported within that narrow scope. |
| `cached-read`, `offline-cold-start`, `offline-edit`, `offline-sync` | Record launch from a cold start, reading preloaded content, editing while disconnected and syncing after reconnect as separate operations. The simulated warm-cache read leaves cold start, editing and sync Unknown. Retain the initial cache state and connectivity for each. |

## Read the evidence and decision separately

For real work, record each primary source's exact locator, issuer, title or version, actual inspection date, applicable release and exceptions. Attribute what the source states. On a separate observation row, record the run date, exact environment and route, expected and actual results, and limits. Preserve both entries when they differ. The fixture's expected states illustrate this distinction.

- **Documented** records a scoped primary statement.
- **Exercised** records an actual attempt and its route outcome. A blocked attempt identifies a barrier in that run.
- **Unknown** covers missing conditions, untested routes and insufficient evidence. Keep the missing information visible.
- **Unsupported** requires checked, explicit negative evidence for that scope. A blocked step or missing mention alone leaves the broader capability Unknown.

For actual findings, record a primary-source inspection as source checked. Independent verification requires the qualifying evidence and independent verifier specified by the application contract. Record non-author review of the exact revision, field- and use-specific rights, receiving-owner acceptance, and delivery as separate decisions.
