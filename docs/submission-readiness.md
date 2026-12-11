**AI use:** OpenAI Codex performed the automated audit, edited submission documentation and prepared this record. It did not perform a human cold run or independently transcribe the audio. Matt owns the analysis and final decision.

**Educational purposes only. Not financial or investment advice.**

# Capstone submission readiness — December 10, 2026

**Technical reproduction passes. Submission still needs human evidence checks.** All three video links, edited transcripts, caption drafts and original SRT records are included in this GitHub update. No financial code, assumptions, data, original prediction or locked experiment was changed. Current recommendation remains **continue paper research; defer allocation; revise before decision use**.

## What was checked

| Check | Actual result |
| --- | --- |
| Public repository | A fresh clone from the public Amazon-Capstone URL succeeded. The tested app commit is `1d086a213bed0da780bbf648f0ff6a75ca0bc23f`. |
| Clean environment | New Python 3.12.14 environment; dependencies installed from requirements.txt; pip dependency check passed. No existing project environment was reused for the reproduced calculation. |
| Setup limitation and fix | The host's Windows launcher did not list Python 3.12. The check used the installed 3.12 executable by full path. README now states this prerequisite and fallback. This is an assistant observation, not a partner's reported failure. |
| Automated unit tests | **69 passed**, including the published Meridian training case, accounting failures, cross-component contradictions, AI guards, experiment integrity and uncertainty rules. |
| Full saved study | Recomputed all **14 cases**. Entire analysis JSON matched after excluding execution timestamps only. Full history still has **3,665 nominal mixes and zero uncertainty-qualified mixes**. |
| Application workflows | **Nine passed**: revised initial state, observed-drawdown boundary, reset, preserved $210bn test, stale-review rejection, statement drill-down, infeasibility and restoration. |
| Actual web-server startup | A separate temporary Streamlit server started; its health endpoint and page returned HTTP 200. The audit server was stopped; the user's running app was left alone. |
| Locked evidence | Existing hashes and commit-before-run chronology passed. No rewriting or backdating of the prediction. |
| Captions | The three upload drafts have 111, 216 and 153 sequential cues within the corresponding video duration; no overlapping intervals. Original SRT hashes match their review records. This checks file structure, not audio accuracy. |
| Written communication | Main recommendation, numerical results and dates agree across memo, README, current output and edited transcripts. Old-mandate numbers are labelled as archived. Video status and links updated; launch draft shortened to about 850 words. |
| Local links and credentials | Local Markdown targets checked. No private-key/API-token patterns or tracked .env/secrets files found by the limited automated scan. This is not a guarantee that every possible secret format was detected. |

[Machine-readable audit](../outputs/submission-audit-2026-12-10/audit-results.json) · [unit test log](../outputs/submission-audit-2026-12-10/unit-tests.txt) · [14-case reproduction log](../outputs/submission-audit-2026-12-10/financial-reproduction.txt) · [dashboard checks](../outputs/submission-audit-2026-12-10/dashboard-workflows.txt) · [installed versions](../outputs/submission-audit-2026-12-10/package-versions.txt).

The computation was performed in a separate fresh checkout. Its generated output did not replace the submitted archived financial results. No Purdue API request or user credential was needed. This automated audit does **not** satisfy the human cold-run note by itself.

## Requirement-to-evidence map

| Requirement | Evidence and status |
| --- | --- |
| Runnable Python web app | README, pinned dependencies, actual server startup and automated app workflows pass. AJ Champman’s app opening is reported successful; fresh-copy details and the control test remain unconfirmed or unperformed. |
| Corporate/investment integration and reuse | Amazon cash coverage/borrowing feed the committee gate; Project 1 and Project 2 attribution is retained in the reuse record. |
| Generative-AI component, guard and challenge | `ai_review.py::review_with_purdue`, exact actual Purdue prompts/responses, rejected original, corrected response and Matt's challenge exist. The older review does not pass for the revised mandate; that gap stays explicit. |
| Locked Changed-Input Record | Pre-run commit, preserved prediction, $200bn to $210bn change, actual result, diagnosis and exact restoration exist. Matt's authorship statement and prior assistance are disclosed; timing does not independently certify authorship. |
| Cross-component test | Portfolio passes while corporate cash coverage fails; bad shared units and accounting failure block the gate. Tests pass. |
| Two-part recommendation | Defer allocation / revise before use, conditions, reversal triggers, committee ask and limits are in the memo and Video 3. No real-money allocation is authorized. |
| AI/ownership and education statements | Present at the start of README, memo, launch post and supplied/edited video transcripts. Original audio remains subject to the video checks below. |
| Submission package | Three links and transcripts, required Markdown documents and manifest exist. Selectable captions, human record and final Brightspace attachment/receipt remain open. |

## What Matt still needs to do

### 1. Verify and publish the video captions

| Video | Duration / allowed | Most important audio checks | Upload file |
| --- | --- | --- | --- |
| [1 — Build with AI](https://youtu.be/_JAZ9Qz9TeY) | 4:56 / 6:00 | 2:40–2:45 borrowing; 4:08–4:13 test count; 4:29–4:33 restored phrase | [SRT](captions-video-1-corrected.srt) |
| [2 — Technical overview](https://youtu.be/BFJdkSCaDis) | 9:37 / 10:00 | About 0:45 date; 4:27 nominal hurdle; 7:27 coverage decimal; 8:45 test count. Review all restorations and the provisional timing offset. | [YouTube timing draft](captions-video-2-youtube-draft.srt) |
| [3 — Committee presentation](https://youtu.be/phLVjnjhNz8) | 7:10 / 8:00 | About 0:43: 83%, not 883%; 3:14: thousands, with 3,665 saved nominal mixes. Also preview borrowing/coverage and the reconstructed technical phrases. | [SRT](captions-video-3-corrected.srt) |

The review documents list every material restoration: [Video 1](video-1-review.md), [Video 2](video-2-review.md), [Video 3](video-3-review.md). Script alignment is not audio confirmation. If a mistake was spoken, preserve that fact with a labelled correction rather than presenting the script as a verbatim transcript. An uploaded SRT does not change incorrect text burned into the image; correct that in the editor if needed and update the link if the video is replaced.

In **YouTube Studio → Subtitles → the video → English**, upload the SRT with timing, preview and publish. Then check signed out that the video plays and the caption/transcript control is available. Keep the video Public or Unlisted. Confirm your face remains visible throughout; this audit used spot checks only. Selectable captions were unavailable at the recorded checks for all three videos.

### 2. Finish the reported human Capstone run

Matt reports that AJ Champman opened the app on December 10 without problems and only opened it. This is saved in [cold-run.md](cold-run.md). Ask AJ to confirm a fresh download and README-only setup, supply the commands and elapsed time, and change one control while recording the actual before/after result. The changed-control check has not yet been performed. Preserve missing details as unconfirmed; neither the earlier Project 2 run nor the assistant’s automated audit can supply them.

### 3. Review the current-input AI gap

The actual December 2 Purdue call, guard and challenge are already preserved. To finish the revised-case evidence, open the app, **Load revised mandate → AI review**, run Purdue, inspect citations and interpretation, enter your own actual review, and save the exact response/inputs. Do not reuse the old record as though it passed for this case. If the API fails, the course permits a documented manual route with the exact prompt, actual output and validation.

A current matched review is important for decision use. If it remains unavailable at hand-in, retain the explicit gap and the revise/defer conclusion; this audit does not pretend the original AI evidence is missing or invent a new assessment.

### 4. Read and approve the final written package

Review [decision-memo.md](decision-memo.md), [validation-and-ai-use.md](validation-and-ai-use.md), [launch-post.md](launch-post.md) and [manifest.md](manifest.md). The launch post is a draft; public posting is optional. Keep the frozen experiment, date differences and authorship clarification visible. Do not force a qualifying portfolio or create a replacement prediction simply to hide a limitation.

Remaining decision-use limits include nonaligned historical snapshots, unresolved Yahoo redistribution terms, the missing October 2025 CPI observation, no measured fund-level Amazon exposure and no actual paper NAV. The app therefore cannot establish current investment value, actual drawdown or a guaranteed loss limit. These are disclosed limitations, not completed checks. No source-rights clearance or new market-data validation was performed in this submission audit.

### 5. Freeze and submit

After any final human edits are uploaded, record the final Git commit and confirm every manifest link opens. In Brightspace submit the repository/manifest and the three YouTube links. Attach the same **decision-memo.md**, **validation-and-ai-use.md**, **launch-post.md** and **manifest.md** from the repository; include the linked locked record and transcripts where the form permits or requires supporting attachments. Keep repository links to all supporting records. Confirm the exact deadline time in the assignment header and save the successful submission receipt.

A deployment, a new PDF, Edition A/B and public launch-post publication are not required by the capstone instructions. The required videos are YouTube links, not uploaded video files.

## Scope and standards

Checked against the [Capstone assignment](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md) and [student checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md) on December 10. The exact Brightspace deadline and receipt were not accessible to this audit. A passing technical audit does not certify a grade or turn unresolved financial evidence into approval for investment use.
