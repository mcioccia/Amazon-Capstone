**AI use:** OpenAI Codex helped build the system and prepare this export. Matt owns the analysis and final decision; unresolved evidence is identified below.

**Educational purposes only. Not financial or investment advice.**

# Current committee result — December 6, 2026

Not a current trade authorization. Amazon information cutoff: February 6, 2026. Portfolio exercise: October 30, 2026; prices end September 2026.

## Modeled Amazon cash pressure

All money below is USD billions. Coverage is times.

| Measure | Base |
| --- | ---: |
| 2026 cash capex | 200.000 |
| 2026 operating cash flow | 165.128 |
| 2026 cash after capex | -34.872 |
| 2026 cash coverage | 0.826 |
| 2026 FCFF | -56.848 |
| 2030 FCFF | 91.119 |
| Total new borrowing | 0.000 |

## Portfolio estimates

| Portfolio | Net (%) | Volatility (%) | BIL (%) | Verdict |
| --- | ---: | ---: | ---: | --- |
| Equal weight | 7.494 | 12.138 | 16.7 | FAIL: Annual volatility above limit |
| Inverse volatility | 3.775 | 1.999 | 84.4 | FAIL: First-year net return below objective |
| Constrained | 7.498 | 7.241 | 65.0 | PASS: all mandate tests |

Constrained weights: QQQ 15%, ONEQ 5%, VUG 15%, BIL 65%, IEF 0%, LQD 0%.

## Integrated decision

Pilot the monitoring workflow on paper; defer new money pending review.

**System: REVISE before decision use.**

Review reasons:

- Forecast first-year operating cash flow does not cover cash capital spending.
- Evidence review is pending or raises a concern requiring committee review.

Accounting checks: PASS. Actual base AI review: accepted by the guards, insufficient evidence assessment. Paper-pilot policy approved December 3; real funding not authorized.

Full linked annual statements, assumptions, units and checks are in [reviewed-base-result.json](reviewed-base-result.json).

## Locked $210 billion experiment

Saved December 6, 2026; the prediction commit preceded the run. This is the saved experiment, separate from the selected live scenario.

| Measure | $200bn base | $210bn test | Signed change |
| --- | ---: | ---: | ---: |
| 2026 CFO ($bn) | 165.128157 | 165.303157 | +0.175000 |
| 2026 cash after capex ($bn) | -34.871843 | -44.696843 | -9.825000 |
| 2026 coverage (x) | 0.825641 | 0.787158 | -0.038483 |
| Five-year new borrowing ($bn) | 0.000000 | 1.218227 | +1.218227 |
| 2030 economic FCFF ($bn) | 91.119430 | 83.877180 | -7.242250 |

Matt predicted 0.77x, with a judgment range of 0.77–0.81x. Actual coverage is inside that range; the range is not a statistical confidence interval.

Borrowing occurs in 2027 and restores the $25bn cash floor. Higher depreciation reduces modeled 2026 taxes by $0.175bn; that is a tax effect, not evidence of investment payoff.

All 29 engine checks pass in each run; all ten experiment invariants pass. The exact base was restored. Portfolio weights and its PASS verdict are unchanged, while the combined gate still requires review and adds a borrowing reason.

The saved base AI review is correctly rejected on changed inputs; no new AI review was obtained for the test.

[Prediction commit](https://github.com/mcioccia/Amazon-Capstone/commit/213c92e80136565b0fe0437adb4261401ab47ba1) · [Original comparison](https://github.com/mcioccia/Amazon-Capstone/blob/334b5c8a75672aa7adeb9d79654010b1232c9d85/outputs/capex-210bn-2026-12-06/comparison.md) · [Authorship clarification](https://github.com/mcioccia/Amazon-Capstone/blob/main/docs/prediction-authorship-clarification.md)

## Evidence remaining before submission

Fresh Capstone partner cold run, final videos with face visible, corrected transcripts/captions, launch-post review and final access checks remain pending. Matt’s authorship clarification is recorded with the locked prediction; original pre-run artifacts remain intact.
