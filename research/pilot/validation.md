# Pilot validation evidence and remaining gaps

> Recovery boundary (2026-12-08): the November execution record below is preserved
> from the published donor. It was not rerun at that historical source pin during
> this restoration. Structural checks are separately dated below, most recently
> the 2026-12-17 boundary note. The 2026-12-08 section is a dated historical
> observation, not current state. No record here is real pilot, permission or
> consumer-acceptance evidence.

Refs #87, #134, #135. Actual offline execution on 2026-11-17, Python 3.12.14,
at clean code revision `7761ff612be585e23cfe0329eb14853d9096bec4`, before adding
these three documentation/matrix files. This is a local combined preparation
revision; it is not the adopted default branch or a real consumer revision.
The final documentation commit is identified by Git history rather than a
self-referential hash in this file. No code, tests, real records or schemas change.

## Commands actually run

All times are UTC on 2026-11-17. Outputs below are exact full stdout unless
explicitly identified as an excerpt; stderr was empty except as specified.

| Command | Started | Finished | Exit |
| --- | --- | --- | --- |
| `python scripts/validate_applications.py` | 21:29:34.574678 | 21:29:34.724117 | 0 |
| `python scripts/validate_taxonomy.py` | 21:29:34.724249 | 21:29:34.851292 | 0 |
| `python scripts/validate_planning.py` | 21:29:34.851398 | 21:29:34.972739 | 0 |
| `python -m unittest discover -s tests -v` | 21:29:34.972794 | 21:29:37.875417 | 0 |
| `python scripts/validate_application_export.py tests/fixtures/application_export/valid.json --allow-synthetic` | 21:29:37.877779 | 21:29:37.953467 | 0 |
| `python scripts/validate_application_export.py tests/fixtures/application_export/valid.json` | 21:29:37.953548 | 21:29:38.021208 | 1 (expected rejection) |

Application validator stdout:

```text
Application contract 0.1.0: 0 real application records and 0 pricing records structurally valid; no evidence, rights or capability verification performed.
No real product research has been admitted. Empty intake is valid scaffolding, not catalog coverage.
```

Taxonomy validator stdout:

```text
Taxonomy 0.1.0 structure valid: 8 domains, 48 categories, 288 subcategories, 15 facets.
Research scope proposal only; product facts and receiving decisions are not verified.
```

Planning validator stdout reported `"validation": "passed"` and
`"scope": "offline planning integrity, not GitHub creation or product verification"`.
Its count output was 48 categories, 288 subcategories, 1 program, 14 epics,
72 work packages, 48 tasks, 134 internal native relationships, 192 checklist
task groups and 768 small subtasks. `candidate_sightings_count` was 12;
deduplicated products, offerings, primary-sourced products, reviewed products,
independently measured products, publication-eligible products and published
products were each zero. This is a summarized JSON output, not a live board check.

Unit-test stderr summary excerpt (stdout empty):

```text
Ran 290 tests in 2.561s

OK
```

Synthetic opt-in stdout:

```text
Candidate projection structurally valid; facts, rights, release and consumer acceptance unverified.
```

Without synthetic opt-in, stdout was empty; stderr:

```text
$: synthetic exports are restricted to tests/fixtures; opt-in is test-only
```

The fixture checks demonstrate local harness acceptance and rejection. Their
invented products, permissions and receipts are not pilot evidence. No real
export was validated because no real artifact exists. No source retrieval,
runtime product test, pipeline ingestion, release or website delivery occurred.
An empty real intake passing validation establishes none of those outcomes.

## Manual and matrix consistency review

The reviewer should compare the matrix against actual repository state and issue
criteria, not merely assert that prose labels match. The preparation inspection
found six candidate files with two sightings each, all `unresolved` with
`product_id: null`; no JSON intake/pricing records; and zero source-use decisions.
All real artifact slots and reviewer/receipt fields remain missing. H09/H10
remain pending, with H09's venue unresolved and H10's historical venue distinct
from any actual accepting reviewer. The three-stratum bound is a proposal.

Manual criteria: the selection depends on permitted scopes; each downstream stage
requires its actual predecessor; no blocked stage is counted complete; every
missing input has an accountable role with actual owner null; zero selected
products yield no percentage; the two receiving decisions are separate; and
all existing cited paths/ledger IDs resolve. These checks assess consistency,
not factual or legal acceptance. Their dated execution result is recorded below.

Executed a one-off Python manual comparison at
`2026-11-17T21:32:34.905595+00:00` (exit 0), reading the matrix, actual candidate
files, intake paths, source-use register and handoff ledger. It also walked the
ordered stage dependencies, checked the required accountable roles and null
artifact/receipt fields, and resolved relative Markdown paths. Exact result:

```text
PASS: corpus observations match actual files/register; selection empty; all stages blocked/not-run with ordered dependencies and accountable roles; H09/H10 pending match ledger and have no fabricated receipts; missing artifacts remain null; Markdown paths resolve.
```

This was a consistency inspection, not a new automated acceptance test or a
reviewer's approval. The protocol is still awaiting non-author exact-revision
review. Git whitespace validation is performed on the staged contribution.

## Current structural observation: 2026-12-08

Observed current main `a5026b41b45e089534e57f25f973a7f66d369fe9` independently of
the historical preparation counts above:

| Current checkout observation | Meaning and limit |
| --- | --- |
| One application intake JSON record in `notes`; zero standalone price JSON records | File/metadata counts only, not selected or rights-cleared pilot products |
| Two candidate files containing two sightings | The historical twelve D01 sightings are not current-main counts; this is not a complete discovery denominator |
| `data/source-use-decisions.json` and `research/foundations/source-policy.md` are absent | Missing prerequisites, not a verified empty rights register or a grant |
| Export/publication scripts and their contract documents are absent on main; #194/#195 are separate proposals | No real artifact is constructed or validated here; documentation references do not imply integration or adoption |
| Recorded H09 and H10 decisions remain pending | Distinct actual receiving authority and receipts are still required; informational H04/H05/H06/H20 links are not promoted to universal acceptance gates |

The restored matrix remains byte-identical to the original: selected_products is
empty, denominator zero, percentage null, nine real stages blocked/not_run, eight
artifact slots missing and actual owner/receipt fields null. Its historical
corpus and offline-result fields were not rewritten to resemble current evidence.
No existing candidate is promoted merely because it appears in today's corpus.

Current validation uses the normal application/planning validators and repository
tests. A separately recovered, read-only preparation checker is used only as
local QA for the historical blocked-state format, not installed in this PR.
That snapshot check cannot validate future real selection or acceptance. After
actual inputs arrive, reviewed stage-transition checks must use the real
predecessor evidence, selected IDs, permissions, factual review, projection bytes
and independent H09/H10 decisions; do not require permanently empty slots.

Actual current-check results, kept separate from the historical table above:

| Check performed on 2026-12-08 | Result | Evidence limit |
| --- | --- | --- |
| `python3.12 scripts/validate_applications.py` | Exit 0 | Structural intake validation only |
| `python3.12 scripts/validate_planning.py` | Exit 0 | Taxonomy, planning and record-backed coverage integrity only |
| `python3.12 -m unittest discover -s tests -v` | 203 tests, exit 0 | Existing offline repository tests, not real pilot execution |
| Recovered optional blocked-preparation checker, supplied this matrix explicitly | Exit 0; five deliberately inconsistent structural copies rejected | Historical blocked-format consistency only; no actual receipt or selection produced |

The matrix remains identical to the donor. Actual pilot artifact slots and
receiving receipts remain empty; no real export/publication or consumer command
was run. The absent historical standalone taxonomy/export/publication commands
are not reported as passing current checks.

### Boundary note: 2026-12-17

The 2026-12-08 observation above is preserved as dated history, and two of its
statements no longer hold:

- `acceptance-matrix.json` is no longer byte-identical to the November donor.
  [PR #246](https://github.com/Pick-Your-AI/pick-your-ai-applications/pull/246)
  changes only `selection_bound.order` (the proposed injective joint-assignment
  rule, pending coordinator and non-author review) and the `missing` text of
  `stages[0..2]` (timeless prerequisite wording). The November historical pins,
  empty `selected_products`, null coverage percentage and empty artifact and
  receipt slots are unchanged.
- The export contract and validator described above as absent are present: the
  [wire proposal](../../contracts/applications/v0/README.md),
  [export schema](../../schemas/application-export.schema.json) and
  [offline validator](../../scripts/validate_application_export.py) exist at the
  README's 2026-12-12 readback pin `9a1deaf` and on main at `d5b3e3d`.
  `data/source-use-decisions.json` and `research/foundations/source-policy.md`
  are still absent.

| Check performed on 2026-12-17, PR #246 branch with main `d5b3e3d` merged, Python 3.13 | Result | Evidence limit |
| --- | --- | --- |
| `python3 scripts/validate_applications.py` | Exit 0 | Structural intake validation only |
| `python3 scripts/validate_planning.py` | Exit 0 | Taxonomy, planning and record-backed coverage integrity only |
| `python3 -m unittest discover -s tests -v` | 344 tests, exit 0 | Existing offline repository tests, not real pilot execution |
| `python3 scripts/validate_application_export.py` on `tests/fixtures/application_export/` | `valid.json` accepted only with `--allow-synthetic`; the three `invalid-*` fixtures rejected with and without it | Synthetic fixture behavior only; no real projection produced |

These are offline structure and synthetic-fixture checks only. Actual
capability, rights, selection, consumer acceptance and delivery remain
unverified, and #134 stays open for its remaining acceptance criteria.

### Proposed pilot-only projection pin

The [projection-pin supplement](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/135#issuecomment-7130060431)
is proposed for coordinator and receiving-owner review, not an adopted shared
manifest standard or a populated receipt format here.

For a multi-file artifact, record each literal repository-relative path and
SHA-256 of its actual bytes at the reviewed producer commit. Retain a versioned
manifest and its digest; never imply that one unlabelled digest covers several
paths. Keep a single-file slot's file SHA-256 separately, with the manifest's
algorithm and serialization recorded. The proposed pilot-only projection pin is
the SHA-256 of canonical JSON containing producer repository, exact commit and
ordered path/digest pairs; it does not substitute for the actual export byte hash.

Under this proposed binding, both actual H09 and H10 receipts would refer to the
same projection pin (or a separately reviewed binding resolving their exact paths
to it), alongside each receiver's own consumer revision, authority, decision and
scope. Changed bytes, paths, producer commit, contract/taxonomy, fields/uses or
rights conditions require affected acceptance to be reviewed again. Preserve
permitted prior receipts as history. Matching digests do not establish rights,
truth, acceptance, ingestion or delivery; no slot is filled from a synthetic example.

The [exact-byte prerequisite](https://github.com/Pick-Your-AI/pick-your-ai-applications/issues/135#issuecomment-7140903674)
requires reviewed committed regular-file bytes, not working-copy content, aliases,
globs, symlinks or directories; reject duplicate paths and account for replacement
objects when establishing provenance. Complete path scope, permitted material,
repository/object provenance and actual receipt authority remain independent
review obligations. No Git extraction helper, release binder or receipt validator
is implemented or adopted by this documentation change.

## Resume with actual inputs

First obtain the inputs/decisions listed by role in README and the matrix. A
maintainer must use authorized privacy-safe source transport and required
independent review. Source publication does not authorize pilot execution.
Refresh live issue ownership and receiving authority before interpreting a
historical ledger entry as current. Record exact source/material/field/use
permissions and actual factual-review receipts before constructing a real export.
The standalone source-use register is not automatically consumed or mapped by
the existing application validator; that mapping needs explicit reviewed evidence.

At the actual producer revision, run and retain full stdout/stderr, UTC start/end
times, exit codes, `git rev-parse HEAD` and artifact digests:

```sh
git rev-parse HEAD
python --version
python scripts/validate_applications.py
python scripts/validate_planning.py
python -m unittest discover -s tests -v
# Supply the literal existing path to the actual reviewed, rights-safe artifact.
: "${PILOT_EXPORT:?Set PILOT_EXPORT to the real export JSON path}"
python scripts/validate_application_export.py "$PILOT_EXPORT"
sha256sum "$PILOT_EXPORT"
```

The historical standalone `validate_taxonomy.py` is not on current main;
current taxonomy checks run through `validate_planning.py`. Verify the exact
reviewed producer's available commands and prerequisites before resuming.

Do not add `--allow-synthetic` for the real artifact. Manually verify actual input
commit contents, identity continuity, all source/right dependencies, metadata
publication permission, notices and conditions; structural validators cannot
prove these. Record actual paths, 40-character commits and digests in artifact
slots, and actual scope/receipts in the corresponding matrix stage. Missing
receipts stay null; never generate an approval URL/date for a proposed reviewer.

After real projection validation, authorized receiving owners must supply their
own H09/H10 exact-revision review/test evidence and disposition. Those actions
are outside offline execution here. Acceptance and later observed delivery need
separate evidence. No command above sends data to a consumer or proves runtime
ingestion, release, field removal, caching, public rendering or website visibility.
An unfilled stratum or rejected receipt remains visible until reviewed scope
disposition or actual remediation; none can be erased by a passing test.
