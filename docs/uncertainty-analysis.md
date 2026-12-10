I used OpenAI Codex to implement and test this analysis. I own the decision. Educational purposes only; not financial or investment advice.

# Mandate and uncertainty results — December 10, 2026

This is a new, disclosed analysis using the unchanged archived data. It is not another locked prediction or a live investment result.

My approved objective is 3.0% real annual growth over five years, with no withdrawals. With the retained 2.5% course planning inflation assumption, the nominal annual planning hurdle is **5.575%**. The exact compounded hurdle is used, not rounded to 5.58% in calculations.

The one-year paper pilot is distinct from the five-year investment horizon. A 10% or greater peak-to-current drawdown pauses new allocations and discretionary rebalancing for review; it is not an automatic sale or a maximum-loss guarantee. No actual paper NAV has been supplied, so the observed drawdown status is NOT OBSERVED.

## What the revised screen found

Ordinary estimated-return constraints admit **3,665** grid mixes. After the simultaneous uncertainty allowance, **0** qualify.

| Portfolio | Net estimate (%) | Conservative net bound (%) | Haircut (pp) | Volatility (%) | Nominal verdict | Uncertainty-inclusive verdict |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Equal weight | 7.494 | -2.551 | 10.045 | 12.138 | FAIL | FAIL |
| Inverse volatility | 3.775 | 1.653 | 2.122 | 1.999 | FAIL | FAIL |
| Constrained | 5.655 | 2.098 | 3.557 | 4.182 | PASS | FAIL |

Constrained in the table means the nominal minimum-volatility candidate before the uncertainty check; it is not an approved allocation.

Nominal candidate weights: QQQ 0%, ONEQ 10%, VUG 10%, BIL 80%, IEF 0%, LQD 0%.

Uncertainty-qualified weights: **none**.

**Action:** Continue paper research; defer allocation because no mix clears the uncertainty screen.

**System:** revise before decision use. These results do not authorize real funding.

## How the allowance was sized

I used 5,000 joint circular block resamples, 3-month blocks, seed 43900, and an approximate 90% simultaneous lower-bound procedure. The common critical value is 1.769703. These are disclosed implementation choices, fixed before running the study; the client did not choose the statistical method.

For each fund, annual mean = 12 × monthly mean. Bootstrap standard error is the sample standard deviation of the resampled annual means. The critical value is the 90th percentile of the largest standardized positive mean error across the six funds. Asset lower bound = observed mean − critical value × standard error. For a long-only portfolio, the conservative net bound is the weight-averaged asset bounds minus its initial switching cost. This simultaneous construction addresses selection among many mixes more conservatively than applying a pointwise interval only to the winning mix.

The bounds are approximate and model-dependent, not an exact 90% guarantee. Only 59 monthly returns are available; dependence beyond blocks, nonstationarity, regime changes, inflation uncertainty and covariance estimation error remain. Return uncertainty is not the same as volatility or a prediction interval for next year's realized return.

| Fund | Annual historical mean (%) | Bootstrap SE (pp) | Simultaneous lower mean (%) |
| --- | ---: | ---: | ---: |
| QQQ | 16.040 | 8.800 | 0.467 |
| ONEQ | 14.258 | 8.590 | -0.944 |
| VUG | 13.668 | 8.575 | -1.507 |
| BIL | 3.657 | 0.367 | 3.009 |
| IEF | -1.729 | 3.469 | -7.868 |
| LQD | -0.928 | 4.257 | -8.460 |

## Target and method stresses

Every row resets all other independent settings to revised base. Fixed candidate means the new nominal base weights held unchanged; replacement search is reported separately. All costs are measured from the same original equal-weight starting holdings.

| Scenario | Target (%) | Window | Fixed candidate: nominal / uncertainty | Replacement nominal / uncertainty count |
| --- | ---: | ---: | --- | ---: |
| Revised base | 5.575 | 59 | PASS / FAIL | 3665 / 0 |
| Target -1.0 pp | 4.575 | 59 | PASS / FAIL | 5987 / 0 |
| Target +1.0 pp | 6.575 | 59 | FAIL / FAIL | 1797 / 0 |
| Legacy 7.49% target | 7.490 | 59 | FAIL / FAIL | 655 / 0 |
| Window 48 months | 5.575 | 48 | PASS / FAIL | 19047 / 3364 |
| Window 36 months | 5.575 | 36 | PASS / FAIL | 21666 / 1286 |
| Cost 25 bp | 5.575 | 59 | FAIL / FAIL | 3552 / 0 |
| Cost 50 bp | 5.575 | 59 | FAIL / FAIL | 3366 / 0 |
| BIL floor 20% | 5.575 | 59 | PASS / FAIL | 3665 / 0 |
| Volatility ceiling 9% | 5.575 | 59 | PASS / FAIL | 2028 / 0 |
| Earlier CPI vintage | 5.575 | 59 | PASS / FAIL | 3665 / 0 |
| Blocks 6 months | 5.575 | 59 | PASS / FAIL | 3665 / 0 |
| Blocks 12 months | 5.575 | 59 | PASS / FAIL | 3665 / 0 |
| 95% simultaneous bounds | 5.575 | 59 | PASS / FAIL | 3665 / 0 |

Lower and higher targets are sensitivity cases, not replacement mandates. No failing objective is reduced to manufacture a pass. Full changed inputs, fixed-weight numbers and any replacement weights are in the JSON record.

The 48- and 36-month replacement searches admit uncertainty-qualified mixes, while full history admits none. The fixed base candidate fails the uncertainty check in every tested case. This window dependence is evidence of instability; selecting the favorable window would not be independent validation and does not replace the full-history base.

## Five-year compounding and drawdown diagnostic

The annual arithmetic screen does not establish the five-year real compounded goal. Separate historical block-resampled paths use drifting holdings within each year, annual rebalancing, initial and annual switching costs, no withdrawals and constant 2.5% planning inflation. No extra fund-expense subtraction is made from adjusted-price returns; taxes, advisory fees and future inflation shocks are not modeled.

These are counterfactual ungated paths: they continue after a drawdown signal only to expose risk, not to simulate a committee's unknown response or the approved pause policy. The figures below are resampling frequencies, not probabilities of future success. Monthly observations can miss intramonth breaches.

| Candidate | Real CAGR p10 (%) | Median (%) | p90 (%) | Paths reaching 3% real (%) | Paths hitting 10% drawdown (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Equal weight | -2.329 | 4.535 | 11.941 | 60.44 | 90.62 |
| Inverse volatility | 0.053 | 1.364 | 2.669 | 5.48 | 0.00 |
| Constrained | 0.598 | 3.193 | 5.914 | 53.80 | 1.10 |

## Decision limits and next evidence

The revised goal is independent of the historical fund average. That removes the circular target construction; it does not make the historical estimates reliable forecasts. A failure under the uncertainty rule supports continuing research and deferring allocation. The original $210bn corporate test, dates, prediction and outputs remain intact; its 7.49% portfolio pass belongs to the older mandate. A revised-input AI review is still required because the archived base review is invalidated by the changed target.

Yahoo redistribution terms and the missing October 2025 CPI observation remain separate provenance issues to resolve. This study does not mark them resolved. Fresh Capstone partner reproduction and final recordings remain pending.

## Reproduce and inspect

Run `python run_uncertainty.py` from the Capstone folder. Source/code hashes and UTC run time are in `outputs/mandate-2026-12-10/analysis.json`; the configuration is `data/mandate-2026-12-10.json`. The original engines, price file and locked experiment are not overwritten.

Method sources: [CFA Institute: IPS objectives and constraints](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/basics-of-portfolio-planning-and-construction), [NIST: uncertainty of a mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm), [Hyndman and Athanasopoulos: block bootstrap rationale](https://otexts.com/fpp3/advanced.html#bootstrapping-and-bagging). These explain principles; they do not endorse the selected goal or certify this custom implementation.
