**AI use:** OpenAI Codex helped adapt the engines, design the monitor, write documentation and test the app. Purdue GenAI Studio supplied evidence interpretations using `codellama:latest` and `gpt-oss:120b`. Matt owns the analysis and final decision; this is an unfinished capstone draft.

**Educational purposes only. Not financial or investment advice.**

# Amazon Capital & Portfolio Monitor

**Repository:** [mcioccia/Amazon-Capstone](https://github.com/mcioccia/Amazon-Capstone). This is the working capstone repository; outstanding submission items are listed in the [manifest](docs/manifest.md).

**Question:** Does Amazon's spending-payoff story warrant additional review even when the portfolio passes its mandate?

The working prototype links the Amazon Project 1 operating model to the Project 2 portfolio engine. Amazon's forecast operating cash-flow coverage and borrowing needs flow into a portfolio review gate. A generative-AI evidence reviewer interprets management's narrative, subject to citation, input-fingerprint and numerical-claim guards. A portfolio pass alone cannot clear the combined review gate.

**Current status:** historical rehearsal; Matt approved the paper-pilot scope, monitoring rule and **revise before decision use** system verdict on December 3, 2026. The application runs offline without an API key. A [real Purdue review and correction record](docs/ai-review-challenge.md) is saved: the revised response passes structural checks and concludes insufficient evidence. Matt's exact critique is included in the [completed review](outputs/ai-review-completed-2026-12-02.json). A fresh app session requires loading that completed review or running a new one; nothing submits trades.

## Start the app

Use Python 3.12. Download this folder, open PowerShell in it, and run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local URL printed by Streamlit. If the default port is busy, append `--server.port 8510`. Do not run from inside the `.venv` folder.

From an installed environment, one command reproduces the visible financial result:

```powershell
.\.venv\Scripts\python.exe monitor.py
```

It writes [outputs/base-result.json](outputs/base-result.json). Run checks with:

```powershell
.\.venv\Scripts\python.exe verify.py
```

## How to operate it

1. Read the historical-data warning and the separate investment and system recommendations.
2. Move Amazon cash spending, AWS growth or its pre-depreciation margin. Read the cash-coverage ratio and portfolio review reason.
3. Open **Capital & cash flow** for the full statements and cash bridges; **Portfolio risk** for baselines, risk contributions and correlations.
4. Open **AI evidence review**. Sign in to Purdue, list your available models, run the review, challenge it against the sources and save the complete evidence record. The key is never written to a file by this app.
5. Restore the original base. An older AI response becomes invalid after an input changes.

The app does not automatically save a response to the repository. Use its download button and place the reviewed record in `outputs/`. Retain the original response when correcting it.

### Purdue connection troubleshooting

After entering the key privately, click **List my available models**, choose an available model and click **Run evidence review**. The app uses the operating system's verified certificate store through `truststore`; keep all dependencies installed from `requirements.txt`. A December 2 connection repair is recorded in [validation](docs/validation-and-ai-use.md). Certificate checks remain enabled.

An HTTP 401 means the API did not accept the key; HTTP 403 means access is denied; HTTP 429 means wait before retrying. Certificate, network, timeout and unreadable-response errors now have separate messages. A failed request leaves the review pending. Never paste the key into chat, a source file or GitHub. An unauthenticated connection check does not validate account access or complete the required AI review.

If a page still shows the old generic error after an update, stop this app's Streamlit process with Ctrl+C in its terminal, rerun the launch command above, and reload the browser. Reenter the key privately if the session reset. Restarting clears old imported code as well as session-only inputs and unsaved reviews; download any completed review before a planned restart.

## Professional research tools added December 2

Three agents researched committee workflows, audited the finance and developed the analytical views. The implemented additions are:

- Pinned original-base comparison, signed changes and a live table of decision rules.
- Five-year statements, opening-to-closing cash waterfall, CFO-to-economic-FCFF bridge and cash-floor trend.
- Return cushion in basis points, risk/reserve headroom and the switching-cost ceiling for the unchanged candidate.
- Covariance-based risk contributions beside capital weights, with a correlation heatmap.
- An actual-engine solution for the spending level that produces first-year cash coverage of one.
- Disclosed corporate driver sensitivities and a stress comparison of original holdings versus a newly optimized candidate.
- Optional dated fund-holdings upload with conservative issuer-exposure bounds when coverage is incomplete.
- A filterable evidence ledger, downloadable committee packet and preservation of earlier AI responses in the session.

The [research record](docs/professional-feature-research.md) cites CFA Institute, SEC, BIS, NIST and Federal Reserve material. It explains the design rationale; the app is not represented as regulatory compliance software. The [analyst guide](docs/analyst-guide.md) explains how to defend each feature.

## Read the evidence without running anything

- [Visible result](outputs/visible-result.md)
- [Deeper diagnostics](outputs/deeper-diagnostics.md)
- [Generated committee packet](outputs/committee-packet.md)
- [Decision memo — draft](docs/decision-memo.md)
- [Validation and AI use](docs/validation-and-ai-use.md)
- [Data and reuse record](docs/data-and-reuse.md)
- [Finish-by-Friday plan](docs/build-plan.md)
- [Pre-run prediction and completed comparison](docs/locked-changed-input.md) — chronology verified. Matt states the final prediction was independently written with AI off; see the dated [authorship clarification](docs/prediction-authorship-clarification.md), which also discloses earlier AI assistance. Original archived outputs retain their original labels.
- [$210 billion test: before, after, borrowing and accounting checks](outputs/capex-210bn-2026-12-06/comparison.md)
- [Submission manifest — incomplete](docs/manifest.md)

## What is reused and what changed

Amazon's original operating, financing and accounting links are adapted in `corporate.py`. The original DCF is preserved under `reused/project1/`, but the capstone does not compute a price target, WACC or terminal value. Project 2's portfolio math is reused in `portfolio.py`, with its frozen data and CPI-vintage logic in `allocation.py`. Original files and hashes are preserved for inspection.

New work includes the shared-input review gate in `monitor.release_gate`, the AI evidence interpretation in `ai_review.review_with_purdue`, its guard in `ai_review.validate_response`, committee analytics in `analytics.py`, evidence/export helpers in `governance.py`, and the integrated Streamlit views in `app.py` and `terminal_views.py`.

## Limits that affect the decision

This uses Amazon's February information snapshot with the saved October portfolio exercise. It is a rehearsal combining prior projects, **not a historical strategy backtest and not a current recommendation**. Later quarterly evidence has not been incorporated. The source packet does not isolate AI spending or the payoff on it. Fund holdings are not loaded, so Amazon's look-through portfolio exposure is unknown. Historical fund means are estimates, the target was sample-derived, and the volatility ceiling does not promise a loss limit.

For a candidate holding QQQ, ONEQ or VUG, the gate requires review when first-year operating cash flow covers less than cash capex, additional borrowing is modeled or an Amazon AI concern is unresolved. Those funds are a growth-equity monitoring proxy, not measured Amazon exposure. Without that sleeve, Amazon-specific checks are **not applicable**, not falsely marked completed. Invalid accounts or a failed mandate always block progression. This is a monitoring rule, not a claim that a shortfall makes Amazon insolvent. Matt approved it for the historical paper pilot on December 3, 2026; real decision use remains subject to revision and the outstanding evidence requirements.
