# Managed Chrome Auto Browse controls

**Status** Incomplete research note for [issue #35](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/35) and [APP-C20.01 and APP-C20.04](../../planning/issue-bodies/APP-C20.md).

## User decision

Can an organization keep Gemini in Chrome available on a managed profile while restricting its ability to act on websites?

## Scope and discovery

Auto Browse is the web-action feature of Google's Gemini integration in Chrome. The [earlier issue report](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/35#issuecomment-7010844361) covers consumer releases. This note covers the managed desktop offering and its policy controls.

The source set is limited to the linked English-language Google Help, Chrome Enterprise release notes and Chromium policy definitions, checked on **2026-12-12 UTC**. Google's release history places the start of managed Auto Browse availability at Chrome 147 on ChromeOS, macOS and Windows. The current managed Help article describes Auto Browse as off by default and lists qualifying Workspace editions, including Enterprise Standard and Enterprise Plus. Individual entitlement depends on rollout, edition, region, language and effective policy. [Enterprise release history](https://support.google.com/chrome/a/answer/10314655?hl=en), [Gemini in Chrome administrator help](https://support.google.com/chrome/a/answer/16291696?hl=en)

## Evidence

**Evidence class** Primary publisher documentation. **Comparison state** Documented. **Independent verification** Unknown.

- For an eligible managed profile with Gemini app access enabled, `GeminiSettings=0` permits the Chrome integration. Administrators can separately set `GeminiActOnWebSettings=1` to deny web actions on URLs that match neither site policy list. The sources disagree on the default. The managed Help article describes Auto Browse as off by default for managed users. The Google administrator policy guide says that once Gemini integrations are allowed, the Gemini app may act on web pages by default, and Chromium's web-action policy defines `0` or unset as allowed, with `default: 0`. The effective web-action default when `GeminiActOnWebSettings` is unset in a specific deployed release remains **Unknown**. Record integration access and default web-action permission separately when comparing managed browser agents. [Google administrator policy guide](https://support.google.com/chrome/a/answer/2657289?hl=en), [Chromium integration policy](https://chromium.googlesource.com/chromium/src/+/HEAD/components/policy/resources/templates/policy_definitions/GenerativeAI/GeminiSettings.yaml), [Chromium web-action policy](https://chromium.googlesource.com/chromium/src/+/HEAD/components/policy/resources/templates/policy_definitions/GenerativeAI/GeminiActOnWebSettings.yaml)
- The site controls are `GeminiActOnWebAllowedForURLs` and `GeminiActOnWebBlockedForURLs`. Google Help gives the allow list precedence when both lists match. Chromium's policy text gives the most specific match precedence and uses the allow list for ties. Effective precedence for overlapping rules in a specific deployed version remains **Unknown**. [Google administrator policy guide](https://support.google.com/chrome/a/answer/2657289?hl=en), [Chromium site policy](https://chromium.googlesource.com/chromium/src/+/HEAD/components/policy/resources/templates/policy_definitions/GenerativeAI/GeminiActOnWebBlockedForURLs.yaml)

The rendered Chromium pages showed Git blobs `63b6590ab4ca52f05f8d2daf3dc5855a79ddef52`, `7a96d438ac0a9aecd4b03ca906f9c62a8c014c1f` and `12f480226b4b6c3ebb8c269ba913c6ac56590da5` for the integration, web-action and blocked-URL definitions, respectively. Commit-specific views did not resolve during retrieval. The raw integration-policy fetch returned HTTP 403.

## Source use and follow-up

This note retains original factual summaries and links under the [research workflow](../../docs/RESEARCH_WORKFLOW.md). Google's U.S. terms effective July 30, 2026 were checked for retrieval and source-material restrictions. Permission for copying source material or projecting these fields into a catalog or export remains pending. [Google Terms of Service](https://policies.google.com/terms?hl=en-US)

Effective tenant settings, sensitive-action confirmations, credential and session behavior, audit and rollback, measured task reliability, accessibility and pricing remain **Unknown** in this review. Reconcile the policy documentation for the exact release before assigning either the default web-action claim when `GeminiActOnWebSettings` is unset or the precedence claim for overlapping URL lists. Repository review and any consumer acceptance are pending. Prepared with OpenAI model assistance. The default-conflict revision was assisted by Anthropic's Claude Opus 5.5; Anthropic has no product in this note.
