I used OpenAI Codex to implement the rules I selected and calculate the uncertainty analysis. I am responsible for the analysis and decision.

This is an educational course project, not financial or investment advice.

# Revised Capstone mandate — December 10, 2026

I selected **3% annual growth above inflation, a five-year investment horizon with no planned withdrawals, and a 10% drawdown pause-and-review trigger**. These goals replace the sample-derived 7.49% objective for the current Capstone screen. They do not retrospectively change the original locked $210bn experiment or authorize real funding.

| Policy | Rule and basis |
| --- | --- |
| Intended use | Committee research and a one-year paper pilot within a five-year investment horizon. |
| Real objective | Seek a 3% annual compound increase in purchasing power over five years, net of modeled trading costs. This is my policy goal, not a return forecast. |
| Inflation assumption | Retain the course's labelled 2.5% annual planning estimate. This is neither today's measured CPI nor a forecast. Stress target changes separately. |
| Nominal annual planning hurdle | `(1.025 × 1.03 − 1) × 100 = 5.575%`, calculated at full precision. The old 7.49% equal-weight sample mean is only an archived comparison. |
| Five-year measurement | Evaluate terminal wealth after modeled costs relative to starting wealth and cumulative inflation. Real CAGR is `(terminal wealth / starting wealth / inflation factor)^(1/5) − 1`. The annual arithmetic mean screen alone does not demonstrate attainment. |
| Withdrawals | None planned during five years. This does not eliminate market or liquidity risk. |
| Risk ceiling | Retain my previously selected 10% estimated annual standard deviation. It does not cap losses. |
| Drawdown rule | At a decline of 10% or more from the paper portfolio's prior highest NAV, pause new allocations and discretionary rebalancing and conduct a review. No automatic sale. Resume only after a documented review. Monthly monitoring may miss intramonth breaches and cannot prevent losses exceeding 10%. |
| NAV evidence | Use an actual unitized paper NAV, net of recorded costs, and its running high-water mark. Until supplied, report NOT OBSERVED rather than PASS. Example inputs and resampled paths are not actual observations. |
| Universe and constraints | Keep QQQ, ONEQ, VUG, BIL, IEF and LQD; fully invested, long only, no borrowing or derivatives, five-percentage-point grid. Fund overlap is not quantified issuer diversification. |
| Reserve | Only BIL qualifies: at least 3%, rising to 10% under the unchanged archived CPI rule when same-vintage annual inflation reaches 3%. This liquidity trigger is separate from the planning inflation assumption. |
| Benchmark / starting holdings | Equal weight across six funds; inverse volatility is the second transparent baseline. Both receive explicit mandate verdicts. |
| Costs | Retain 10 bp per dollar switched; one-way turnover is half the absolute weight changes. Initial cost is deducted once from the one-year screening estimate. Five-year path diagnostics additionally charge annual rebalancing turnover. Before personal taxes and advisory fees; fund expenses are already reflected in the adjusted-price return history. |
| Uncertainty screen | Require the conservative simultaneous lower estimate of net return, not only the sample mean, to meet the selected planning hurdle. If no mix meets it with the risk and reserve rules, defer allocation and retain the target. |
| Rebalancing and review | Annual scheduled rebalancing, monthly monitoring, subject to the drawdown pause rule. No live execution is implemented. |
| Corporate integration | Amazon cash coverage, borrowing, accounting and grounded AI concerns still constrain the combined decision. Changing the portfolio target does not cure the corporate cash shortfall. |

## Implementation choices and limits

The statistical method is an AI-assisted analyst design, separate from my three approved mandate choices. Its settings were written before this run in [the configuration](../data/mandate-2026-12-10.json): 5,000 joint circular block resamples, seed 43900, three-month blocks and approximate 90% simultaneous lower bounds; six/twelve-month blocks and 95% bounds are sensitivities. Full calculations, assumptions, failures and results are in [the uncertainty report](uncertainty-analysis.md).

The simultaneous method accounts for searching across long-only combinations through bounds on all six asset means, rather than treating the chosen winner as if selected independently. It remains approximate: few observations, serial dependence, regime changes and uncertain covariance can invalidate apparent precision. The data have not been refreshed or turned into a current investment snapshot.

I will keep the 3% real goal even if the revised screen finds no eligible allocation. Continuing paper research and deferring allocation is an admissible result. The 9% volatility and 55% BIL levels in my Project 2 record remain historical review preferences; they are not silently added as new hard constraints here. The newly approved drawdown trigger is distinct from both.

Sources for methodology: [CFA Institute on objectives, risk and horizon](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/basics-of-portfolio-planning-and-construction), [NIST on uncertainty of a mean](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm), and [Forecasting: Principles and Practice on block resampling](https://otexts.com/fpp3/advanced.html#bootstrapping-and-bagging). The sources do not prescribe my numeric goal or certify feasibility.
