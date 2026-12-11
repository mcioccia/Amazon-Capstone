**AI use:** I used OpenAI Codex to build, test and document the system; Purdue GenAI Studio supplied evidence interpretations using `codellama:latest` and `gpt-oss:120b`. The analysis and final decision are mine. This update reports the revised mandate and uncertainty study alongside the preserved experiment.

**Educational purposes only. Not financial or investment advice.**

# Committee decision — Amazon Capital & Portfolio Monitor

**Action: continue paper research; defer allocation. System: revise before decision use.** The December 10 mandate is 3% real annual growth over five years, no withdrawals, and a pause for review at a 10% peak-to-current drop. This retains the paper-only intent and does not authorize real funding. No mix clears the full-history uncertainty screen.

**Scope and dates:** USD billions unless stated; corporate information through February 6, 2026; fund prices through September 2026; portfolio exercise October 30, 2026; test executed December 6. This combines archived projects with different dates. It is neither a contemporaneous strategy backtest nor a current investment recommendation.

## The revised mandate does not clear uncertainty

At the retained **2.5% planning inflation estimate**, the exact nominal annual hurdle is `(1.03 × 1.025 − 1) = 5.575%`. The 10% annual volatility ceiling, BIL/CPI reserve policy, equal-weight benchmark and 10 bp switching cost remain. The annual arithmetic-return screen is a planning approximation, not proof of the five-year compounded goal. A 10% drawdown pauses new allocations and discretionary rebalancing; it is not an automatic sale or guaranteed loss ceiling. Actual paper NAV has not been supplied.

The nominal search admits **3,665** mixes. Its least-volatile candidate is **10% ONEQ, 10% VUG, 80% BIL**, with a **5.655% net estimate** and **4.182% annual volatility**. The approximate simultaneous conservative net bound is only **2.098%**; **zero** mixes qualify after uncertainty. The 48- and 36-month replacement searches find 3,364 and 1,286 qualifying mixes, respectively, but the fixed base candidate fails the uncertainty screen throughout the study. This window dependence supports deferral, not choosing the most favorable window.

The method uses 5,000 joint three-month block resamples and approximate 90% simultaneous lower bounds across fund means. Six- and twelve-month blocks and a 95% bound also leave full-history eligibility at zero. Five-year counterfactual resampling gives the nominal candidate a 0.598%–5.914% p10–p90 real-CAGR range. These are historical resampling diagnostics, not guaranteed coverage or forecast probabilities. Details and limitations are in the [computed study](uncertainty-analysis.md).

## The preserved spending stress reached the cash floor

| Model result | $200bn base | $210bn test | Change |
| --- | ---: | ---: | ---: |
| 2026 operating cash flow | 165.128 | 165.303 | +0.175 |
| 2026 cash after capex | −34.872 | −44.697 | −9.825 |
| 2026 CFO / cash capex | 0.826× | 0.787× | −0.038× |
| Five-year new borrowing | 0.000 | 1.218 | +1.218 |
| 2030 economic FCFF | 91.119 | 83.877 | −7.242 |

The independent input is starting cash capex, increased by $10bn. The existing multi-year spending path recalculates; all other independent assumptions stay fixed. Higher depreciation lowers modeled 2026 taxes by $0.175bn, slightly raising CFO. This tax effect does not demonstrate investment payoff. In 2027, cash before new borrowing is $23.782bn. Borrowing of $1.218bn restores the $25bn model floor; it is assumed financing, not committed lender capacity.

Matt predicted 0.77× coverage within a 0.77–0.81× judgment range and possible borrowing, especially in 2027. Actual coverage of 0.787158× is inside the range and borrowing occurs in that year. The [public prediction commit](https://github.com/mcioccia/Amazon-Capstone/commit/213c92e80136565b0fe0437adb4261401ab47ba1) precedes execution. All 29 engine checks pass in each run and the base restores exactly. The [record](locked-changed-input.md) retains the prediction, actual comparison, diagnosis and [Matt's authorship clarification](prediction-authorship-clarification.md). No archived prediction or result was changed by this dashboard update.

## The older portfolio pass belongs to the locked experiment

The archived allocation remained **15% QQQ, 5% ONEQ, 15% VUG, 65% BIL; 0% IEF and LQD**. Its **7.498%** net estimate and **7.241%** volatility passed the old 7.49% objective, risk and reserve rules. That locked result is preserved; it is not a pass under the revised uncertainty-inclusive mandate.

Amazon's cash coverage and borrowing feed a separate review rule when QQQ, ONEQ or VUG is held. These are monitoring proxies, not measured Amazon exposures. The $210bn change adds a borrowing review reason while portfolio estimates remain fixed. The combined decision remains **REVIEW REQUIRED**. Invalid accounting or an ineligible portfolio always blocks progression. A funded cash floor is not proof of a sound investment thesis or insolvency risk being absent.

## Evidence, conditions and committee ask

The actual Purdue review concludes **insufficient evidence** that the supplied spending narrative substantiates future cash generation. Its corrected response and Matt's challenge are retained. The completed original-base review remains inspectable; the revised default and other changed inputs correctly reject it through fingerprint and prompt guards. No new AI interpretation was obtained for the $210bn case. Numeric results are computed by code, not the model.

**Committee ask:** permit further paper research only; no real-money allocation range is authorized. Reconsider progression whenever CFO/capex is below 1.00×, borrowing is needed, payoff evidence is unresolved, accounting fails, no portfolio clears uncertainty, or drawdown reaches 10%. Before funding or system approval, refresh and align sources, substantiate cash conversion and financing, demonstrate stability without choosing only favorable windows, obtain an input-matched AI review, and finish documenting a fresh Capstone cold run. Matt reports that AJ Champman opened the app without problems on December 10; the control-change check was not performed and setup details remain unconfirmed. The independently chosen objective repairs the former sample-derived target; it does not establish attainability.

The system cannot establish the return on AI spending, Amazon's current fair value, exact fund-level Amazon exposure or a maximum-loss guarantee. Yahoo redistribution terms and the missing October 2025 CPI observation remain unresolved. All three recordings are linked in the [manifest](manifest.md) and passed signed-out playback spot checks; transcript audio confirmation and selectable caption publishing remain pending. Read the [current visible output](../outputs/mandate-2026-12-10/visible-result.md), [preserved locked test](../outputs/capex-210bn-2026-12-06/comparison.md) and [validation record](validation-and-ai-use.md).
