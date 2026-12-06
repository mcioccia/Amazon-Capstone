OpenAI Codex assisted with code and documentation; the analyst owns the analysis and decision. Education only; not investment advice.

# Deeper base diagnostics

Historical rehearsal; all amounts and comparisons are calculated from the saved inputs. These are disclosed development cases, not a fresh locked prediction.

- Net-return cushion: 0.8034 basis points.
- Switching-cost ceiling for the unchanged candidate: 11.6622 basis points per dollar switched.
- First-year cash-coverage spending boundary: USD 164.507 billion, holding the other corporate assumptions fixed.

| Fund | Capital weight (%) | Share of estimated variance (%) | Component annual volatility (pp) |
| --- | ---: | ---: | ---: |
| QQQ | 15.0 | 42.839 | 3.102 |
| ONEQ | 5.0 | 13.957 | 1.011 |
| VUG | 15.0 | 41.755 | 3.023 |
| BIL | 65.0 | 1.449 | 0.105 |
| IEF | 0.0 | 0.000 | 0.000 |
| LQD | 0.0 | 0.000 | 0.000 |

Risk contributions are covariance-based estimates, not measured issuer exposure. Correlation is not holdings overlap.

| Disclosed stress | Original candidate verdict | Reoptimized verdict | Largest weight change (pp) |
| --- | --- | --- | ---: |
| QQQ estimate −1 point | FAIL | PASS | 15.0 |
| 36-month window | PASS | PASS | 20.0 |
| 48-month window | PASS | PASS | 20.0 |
| Cost 50 bp | FAIL | PASS | 10.0 |
| BIL minimum 90% | FAIL | No eligible mix | not available |
| Prior CPI vintage (30-day lag) | PASS | PASS | 0.0 |

Both implementations measure switching costs from the original equal-weight starting holdings. A passing replacement allocation does not mean the original candidate survived the stress.

Full assumptions, annual bridge lines, stress outputs and units: [dashboard-analytics.json](dashboard-analytics.json). Committee-ready narrative: [committee-packet.md](committee-packet.md).
