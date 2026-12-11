**AI use:** I used OpenAI Codex to adapt the engines, design the monitor, write documentation and test the app. Purdue GenAI Studio supplied evidence interpretations using `codellama:latest` and `gpt-oss:120b`. The analysis and final decision are mine; unfinished submission evidence is identified in the manifest.

**Educational purposes only. Not financial or investment advice.**

# Amazon Capital & Portfolio Monitor

**Repository:** [mcioccia/Amazon-Capstone](https://github.com/mcioccia/Amazon-Capstone). This is the working capstone repository; outstanding submission items are listed in the [manifest](docs/manifest.md).

**Question:** Does Amazon's spending-payoff story warrant additional review even when the portfolio passes its mandate?

The committee workbench links the Amazon Project 1 operating model to the Project 2 portfolio engine. Amazon's forecast operating cash-flow coverage and borrowing needs flow into a portfolio review gate. A generative-AI evidence reviewer interprets management's narrative, subject to citation, input-fingerprint and numerical-claim guards. A portfolio pass alone cannot clear the combined review gate.

**Current status — December 10:** continue paper research; **defer allocation and revise before decision use**. My revised mandate is 3% real annual growth over five years, no withdrawals, and pause/review after a 10% peak-to-current drop. The retained 2.5% planning inflation estimate converts the goal to a **5.575% nominal hurdle**. Full-history uncertainty analysis finds **no qualifying mix**, despite 3,665 ordinary qualifying mixes. Shorter windows give different answers; the app does not discard the failing base. Read the [mandate](docs/mandate.md) and [computed study](docs/uncertainty-analysis.md).

The application runs offline without an API key. The [actual Purdue review and challenge](docs/ai-review-challenge.md) is preserved but correctly rejected for revised inputs. A new review remains pending. The **Locked test** view retains the original $210bn experiment and its old mandate. Nothing submits trades.

## Start the app

Install Python 3.12 first and confirm `py -3.12 --version` works. Download this folder, open PowerShell in it, and run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If the Windows launcher does not find Python 3.12, install it or use the full path to your Python 3.12 executable in the first command. The remaining commands use the new local environment.

Open the local URL printed by Streamlit. If the default port is busy, append `--server.port 8510`. Do not run from inside the `.venv` folder.

From an installed environment, one command reproduces the visible financial result:

```powershell
.\.venv\Scripts\python.exe run_uncertainty.py
```

It writes the current [visible result](outputs/mandate-2026-12-10/visible-result.md), [full analysis JSON](outputs/mandate-2026-12-10/analysis.json) and [committee packet](outputs/mandate-2026-12-10/committee-packet.md). It uses archived data, not a network refresh. `build_report.py` reproduces the older December 6 presentation only. Original engines and the locked experiment stay unchanged. Run checks with:

```powershell
.\.venv\Scripts\python.exe verify.py
.\.venv\Scripts\python.exe check_dashboard.py
```

## How to operate it

1. **Decision** separates the investment action from whether the system is ready for decision use. Cards above the tabs always reflect the selected live inputs.
2. Open **Mandate & uncertainty** for estimates versus conservative bounds, method stresses and five-year paths. **Load revised mandate** restores current policy. Optional paper-NAV fields apply the 10% drawdown pause; missing observations remain **NOT OBSERVED**. **Load locked $210bn inputs** instead restores the historical experiment settings; its portfolio pass is under the old mandate.
3. Open **Locked test** for the saved prediction range, actual result, cash-floor chart, 2027 financing bridge, 29/29 checks and original GitHub commit. This archive does not change with the sidebar.
4. Use **Amazon cash** for statements and reconciliations, **Portfolio** for baselines and risk attribution, and **Stress lab** for disclosed development scenarios. An infeasible mandate stays infeasible.
5. Use **AI review** to inspect the saved actual response and Matt's critique or obtain a new review for changed inputs. Enter an API key privately; it is never written to a file by the app.
6. Open **Evidence** for the source ledger, recorded/pending work and a downloadable committee packet. Click **Restore original base** to reset independent controls and reload the archived base review.

A new response is not automatically saved to the repository. Download the complete review and retain its original if you correct it. The dashboard has no trade-execution capability.

### Completed $210bn result

Coverage falls from **0.826× to 0.787×**, inside Matt's 0.77–0.81× prediction range. The model needs **$1.218bn of borrowing in 2027**. All accounting checks pass, the original base restores exactly and the portfolio remains unchanged. **Paper pilot / defer funding; revise before decision use** remains the recorded two-part position. See the [current memo](docs/decision-memo.md).

The historical engines are deliberately preserved for exact experiment reproduction. `reporting.current_presentation` replaces outdated administrative labels using dated evidence; it never alters corporate calculations, portfolio results, AI acceptance or the combined gate. `reporting.load_experiment` rejects altered/missing archived test files.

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

- [Current visible result](outputs/mandate-2026-12-10/visible-result.md)
- [Mandate and uncertainty method](docs/mandate.md)
- [Current committee packet](outputs/mandate-2026-12-10/committee-packet.md)
- [Historical December 6 corporate diagnostics](outputs/dashboard-2026-12-06/deeper-diagnostics.md)
- [Decision memo](docs/decision-memo.md)
- [Validation and AI use](docs/validation-and-ai-use.md)
- [Data and reuse record](docs/data-and-reuse.md)
- [Remaining work and recording plan](docs/build-plan.md)
- [Launch-post draft for Matt’s review](docs/launch-post.md)
- [Dashboard operation and verification](docs/dashboard-update.md)
- [Pre-run prediction and completed comparison](docs/locked-changed-input.md) — chronology verified. Matt states the final prediction was independently written with AI off; see the dated [authorship clarification](docs/prediction-authorship-clarification.md), which also discloses earlier AI assistance. Original archived outputs retain their original labels.
- [$210 billion test: before, after, borrowing and accounting checks](outputs/capex-210bn-2026-12-06/comparison.md)
- [Submission manifest and remaining checks](docs/manifest.md)
- [December 10 submission-readiness audit](docs/submission-readiness.md)

## Recorded presentations

| Video | Recording | Duration / limit | Edited transcript |
| --- | --- | --- | --- |
| 1 — Built with AI | [YouTube](https://youtu.be/_JAZ9Qz9TeY) | 4:56 / 6:00 | [Transcript](docs/transcript-video-1.md) |
| 2 — Technical overview | [YouTube](https://youtu.be/BFJdkSCaDis) | 9:37 / 10:00 | [Transcript](docs/transcript-video-2.md) |
| 3 — Committee presentation, app opening | [YouTube](https://youtu.be/phLVjnjhNz8) | 7:10 / 8:00 | [Transcript](docs/transcript-video-3.md) |

These transcripts contain disclosed script-based editorial restorations; audio confirmation and selectable YouTube caption publishing remain pending. Original SRT exports and correction logs are retained. The [manifest](docs/manifest.md) gives access checks, timestamp indices and caption links.

## What is reused and what changed

Amazon's original operating, financing and accounting links are adapted in `corporate.py`. The original DCF is preserved under `reused/project1/`, but the capstone does not compute a price target, WACC or terminal value. Project 2's portfolio math is reused in `portfolio.py`, with its frozen data and CPI-vintage logic in `allocation.py`. Original files and hashes are preserved for inspection.

New work includes the shared-input review gate in `monitor.release_gate`, the AI evidence interpretation in `ai_review.review_with_purdue`, its guard in `ai_review.validate_response`, committee analytics in `analytics.py`, and evidence/export helpers in `governance.py`. `uncertainty.py` adds joint-block mean uncertainty, a revised eligibility overlay and drawdown checks; `mandate_views.py` presents them. `reporting.py` binds the saved experiment to verified file hashes and updates administrative evidence status without changing the archived engines.

## Limits that affect the decision

This uses Amazon's February information snapshot with the saved October portfolio exercise. It is a rehearsal combining prior projects, **not a historical strategy backtest and not a current recommendation**. Later quarterly evidence has not been incorporated. The source packet does not isolate AI spending or its payoff. Fund holdings are not loaded, so Amazon's look-through exposure is unknown. The revised goal is independently chosen; historical means and uncertainty bounds remain estimates. Neither the volatility ceiling nor the drawdown pause promises a loss limit. Five-year resampling frequencies are not forecast probabilities. Yahoo redistribution terms and the missing October 2025 CPI observation remain unresolved provenance issues.

For a candidate holding QQQ, ONEQ or VUG, the gate requires review when first-year operating cash flow covers less than cash capex, additional borrowing is modeled or an Amazon AI concern is unresolved. Those funds are a growth-equity monitoring proxy, not measured Amazon exposure. Without that sleeve, Amazon-specific checks are **not applicable**, not falsely marked completed. Invalid accounts or a failed mandate always block progression. This is a monitoring rule, not a claim that a shortfall makes Amazon insolvent. Matt approved it for the historical paper pilot on December 3, 2026; real decision use remains subject to revision and the outstanding evidence requirements.
