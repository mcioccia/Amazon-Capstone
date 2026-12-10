**AI use:** OpenAI Codex designed, implemented and tested this dashboard update. Matt owns the analysis and final decision.

**Educational purposes only. Not financial or investment advice.**

# Dashboard update — December 6, 2026

## What changed

The app uses a navy, teal and amber committee layout, a compact opening, readable decision cards, precise units and a persistent distinction between live scenarios and the saved test. Seven views retain the existing statements, bridges, baselines, risk attribution, stress tools, AI review and source ledger while adding a dedicated **Locked test** page.

The saved-test page shows the 0.77–0.81× prediction range with actual 0.787158× coverage, the $1.218227bn 2027 funding requirement, annual cash trajectories and the $25bn floor. A detailed bridge and signed-change table keep the result traceable. Prediction and result commits are directly linked. The range is explicitly a judgment, not a confidence interval.

**Load locked $210bn inputs** resets all independent controls to the recorded experiment. **Restore original base** resets them to the original base and reloads the actual archived AI review. The saved test never changes with the live controls. The AI guard still rejects a review from another input set.

## Files and reproduction

- Presentation: `app.py`, `dashboard.py`, `.streamlit/config.toml`.
- Evidence status and immutable-archive verification: `reporting.py`.
- Committee export: `governance.py`; current reports: `build_report.py`.
- Automated checks: `tests/test_reporting.py`, `check_dashboard.py`, the existing test suite.

Run the README launch command from the Capstone directory. `python build_report.py` regenerates the current documents under `outputs/dashboard-2026-12-06/`; `python verify.py` and `python check_dashboard.py` reproduce the code and app checks. The original financial engines, data, prediction commit and `outputs/capex-210bn-2026-12-06/` are preserved.

## Verification

The automated suite passed 58 tests, and six Streamlit workflow checks passed. The current presentation is tested against the frozen base and changed financial results; administrative labels do not change the allocation gate. Altered experiment files are refused. UI checks include an infeasible live target and exact base restoration.

A browser inspection on December 6 checked the Decision page, prediction-range chart and commit timeline, annual cash/funding table, portfolio comparison, AI-review rejection at $210bn, acceptance after base restoration, and completed/pending evidence register. The review corrected low-contrast custom headings, a Unicode display issue and an accidental Streamlit object-documentation dump. Those display fixes are included in the final app. The workflow check now explicitly rejects object-documentation leakage.

The inspected viewport was 1280 × 720, with the sidebar both collapsed and expanded. The selected live case was restored to the original base after inspection. This was an assistant browser review, not an independent partner cold run; a phone layout was not separately verified. Real recordings, final access checks and the fresh Capstone partner run remain pending in the manifest.

## December 10 — mandate and uncertainty update

The new default uses the approved real-growth goal and a separately labelled planning inflation estimate. **Mandate & uncertainty** shows nominal versus conservative return, all fund-level bounds, the saved 14-case comparison, and five-year resampling diagnostics. Optional actual-NAV inputs implement the 10% pause; absence of NAV is explicitly NOT OBSERVED. The sidebar distinguishes revised policy from original-base and locked-test modes. Revised inputs correctly invalidate the original AI review.

Nine automated workflows verify revised startup, exact drawdown pause, restoration, original experiment, accounting drilldown and infeasibility. The current committee download includes the uncertainty verdict and source lineage. Original engine and experiment artifacts remain unchanged.
