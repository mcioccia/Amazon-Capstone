**AI use:** I used OpenAI Codex to help build the system and prepare this export. The analysis and final decision are mine; unresolved evidence is identified below.

**Educational purposes only. Not financial or investment advice.**

# Committee decision packet

**Investment action:** Continue paper research; defer allocation because no mix clears the uncertainty screen.

**System decision:** REVISE before decision use

**Mode:** HISTORICAL REHEARSAL; NOT A CURRENT TRADE AUTHORIZATION

## Dates and scope

| Record | Date or period |
| --- | --- |
| Corporate information cutoff | 2026-02-06 |
| Portfolio snapshot | 2026-10-30 |
| Price estimate endpoint | 2026-09-30 |
| Return-estimation window | 59 monthly returns |

This is an archived-data rehearsal, not a contemporaneous strategy backtest. The two prior projects have different source dates. No current trade authorization follows from this export.

## Corporate result

Money is USD millions; coverage is times.

| Measure | Result |
| --- | ---: |
| First forecast year | 2026 |
| Cash capex | 200,000 |
| Operating cash flow | 165,128.15727 |
| Cash after capex | -34,871.84273 |
| Cash coverage | 0.825641 |
| FCFF | -56,848.111043 |
| Additional modeled borrowing | 0 |
| Final-year FCFF | 91,119.430137 |

Cash after capex and economic FCFF are different definitions. Company-wide investment is not isolated AI spending. A cash shortfall is not proof of insolvency.

## Mandate and allocations

| Active input | Value |
| --- | ---: |
| Net objective (%) | 5.575 |
| BIL minimum before CPI (%) | 3 |
| Monthly returns | 59 |
| Switching cost (bp per dollar switched) | 10 |
| QQQ shift (percentage points) | 0 |
| Signal delay (days) | 0 |
| Annual volatility limit (%) | 10 |

Effective BIL minimum: 10.000%.

| Portfolio | Net estimate (%) | Annual volatility (%) | BIL (%) | Verdict / failed rule |
| --- | ---: | ---: | ---: | --- |
| Equal weight | 7.494386 | 12.137798 | 16.667 | FAIL: Annual volatility above limit; Conservative net-return bound below target |
| Inverse volatility | 3.775029 | 1.999064 | 84.367 | FAIL: Nominal net estimate below target; Conservative net-return bound below target |
| Constrained | — | — | — | No eligible mix |

## Revised mandate and uncertainty

Approved December 10: 3% real annual growth over five years, no withdrawals. At the retained 2.5% planning inflation estimate, the compounded nominal planning hurdle is 5.575%. A 10% peak-to-current drop pauses new allocations and discretionary rebalancing for review; it does not guarantee a maximum loss.

Ordinary qualifying mixes: 3665; uncertainty-qualified mixes: 0. Bounds use joint block resampling and approximate simultaneous mean coverage, not guaranteed future returns.

| Nominal candidate | Net estimate (%) | Conservative net bound (%) | Verdict including uncertainty |
| --- | ---: | ---: | --- |
| Equal weight | 7.494 | -2.551 | FAIL |
| Inverse volatility | 3.775 | 1.653 | FAIL |
| Constrained | 5.655 | 2.098 | FAIL |

Observed drawdown: **NOT OBSERVED**. Missing NAV is not a passing observation.

Method and saved stresses: https://github.com/mcioccia/Amazon-Capstone/blob/main/docs/uncertainty-analysis.md

## Combined gate

**REVIEW REQUIRED**

**Monitoring scope:** QQQ, ONEQ and VUG are a proposed growth-equity monitoring proxy, not measured Amazon exposure.

- No allocation passes the portfolio mandate.
- No mix meets the target after the uncertainty allowance within the risk and reserve limits.
- No actual paper NAV/high-water mark supplied. Do not treat this as a pass.

Accounting/model checks: PASS (29 checks).

## AI review status

The generative-AI component interprets evidence; financial arithmetic remains in code. Exact quotations and an input fingerprint do not guarantee sound interpretation.

- Review belongs to different inputs or evidence. Rerun the AI review.
- Archived prompt does not match current inputs.

## Remaining evidence and restrictions

- Historical scope approved for paper testing only; refresh and align source dates before real funding.
- Complete a fresh Capstone partner cold run and review any failures.
- Complete final videos, corrected transcripts and submission access checks.
- The selected scenario needs a valid AI review bound to its exact inputs; the saved base review cannot clear changed inputs.
- Independent student source check, fresh pre-run prediction commit, actual challenge record, partner reproduction and final recordings require their actual artifacts; this export does not mark them complete.
- The code does not know underlying fund holdings unless a dated file is supplied. Holdings parsing checks arithmetic, not source truth or historical publication timing; the explorer is informational and does not feed the decision gate. It does not translate Amazon growth directly into an ETF return.

## Recorded evidence and pending human work

| Evidence | Status | File |
| --- | --- | --- |
| Paper-pilot policy | Recorded · Dec 3 | docs/decision-memo.md |
| Revised mandate | Approved · Dec 10 | docs/mandate.md |
| Return uncertainty analysis | Executed · Dec 10 | docs/uncertainty-analysis.md |
| Student source check | Recorded · Dec 3 | docs/independent-source-check.md |
| Purdue review and challenge | Recorded · Dec 2 | outputs\ai-review-completed-2026-12-02.json |
| Prediction and completed experiment | Recorded · Dec 6 | docs/locked-changed-input.md |
| Final-prediction authorship | Matt's clarification recorded | docs/prediction-authorship-clarification.md |
| Fresh Capstone partner cold run | Pending | docs/validation-and-ai-use.md |
| Final videos, captions and access checks | Pending | docs/manifest.md |

The dated register supersedes old administrative pending labels in archived engine outputs. It does not change numerical results, AI acceptance checks or the investment gate. Recorded evidence is not automatic committee approval.

## Source fingerprints at export

Hashes identify the source files currently on disk. Keep the full scenario JSON; the hashes do not authenticate an independently supplied older result.

| File | SHA-256 |
| --- | --- |
| data/amazon-inputs.json | `31c74c98921bf789b30b4d5a945ee32d60aee8005210d7ce66196c9fc659daf9` |
| data/prices.csv | `2c93e65a793d2ecc89f704cff078f0bdf92bf2ec3bcb03e57b0ac57214fdc9c6` |
| data/cpi-vintages.json | `38fdcd3fabeb45924ee0d8dc34ecf331c56bbb185640917ba5eff340e6476c78` |
| data/evidence.json | `51de8bde10553eb06005a540cd861bd27dbf0b74f2e32e678686f2dcfe4e6869` |
| data/portfolio-source-ledger.json | `8ecba890d40a9667fccd07138512117a5f87a8cf9a7f58053886c7cc741b82a9` |
| data/reuse-ledger.json | `c8f1a5b8cb73a101fb3cf015a69866fcf06b668abfdc0f90d25655f0d03a1039` |

## Source register

- [Reported revenue](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm)
- [Management investment outlook anchor](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/)
- [QQQ adjusted prices](https://finance.yahoo.com/quote/QQQ/history/)
- [ONEQ adjusted prices](https://finance.yahoo.com/quote/ONEQ/history/)
- [VUG adjusted prices](https://finance.yahoo.com/quote/VUG/history/)
- [BIL adjusted prices](https://finance.yahoo.com/quote/BIL/history/)
- [IEF adjusted prices](https://finance.yahoo.com/quote/IEF/history/)
- [LQD adjusted prices](https://finance.yahoo.com/quote/LQD/history/)
- [Net return objective](https://github.com/mcioccia/Amazon-Capstone/blob/main/docs/mandate.md)
- [CPIAUCSL twelve-month change](https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=CPIAUCSL&vintage_date=2026-10-29)
