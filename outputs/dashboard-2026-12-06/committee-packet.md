**AI use:** OpenAI Codex helped build the system and prepare this export. Matt owns the analysis and final decision; unresolved evidence is identified below.

**Educational purposes only. Not financial or investment advice.**

# Committee decision packet

**Investment action:** Pilot the monitoring workflow on paper; defer new money pending review.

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
| Net objective (%) | 7.49 |
| BIL minimum before CPI (%) | 3 |
| Monthly returns | 59 |
| Switching cost (bp per dollar switched) | 10 |
| QQQ shift (percentage points) | 0 |
| Signal delay (days) | 0 |
| Annual volatility limit (%) | 10 |

Effective BIL minimum: 10.000%.

| Portfolio | Net estimate (%) | Annual volatility (%) | BIL (%) | Verdict / failed rule |
| --- | ---: | ---: | ---: | --- |
| Equal weight | 7.494386 | 12.137798 | 16.667 | FAIL: Annual volatility above limit |
| Inverse volatility | 3.775029 | 1.999064 | 84.367 | FAIL: First-year net return below objective |
| Constrained | 7.498034 | 7.240553 | 65.000 | PASS: all numerical mandate tests |

**Computed constrained weights:** QQQ 15.000%, ONEQ 5.000%, VUG 15.000%, BIL 65.000%, IEF 0.000%, LQD 0.000%.

Eligible mixes: 655. One-way turnover: 48.333333%. First-year cost: 0.048333 percentage points.

## Combined gate

**REVIEW REQUIRED**

**Monitoring scope:** QQQ, ONEQ and VUG are a proposed growth-equity monitoring proxy, not measured Amazon exposure.

- Forecast first-year operating cash flow does not cover cash capital spending.
- Evidence review is pending or raises a concern requiring committee review.

Accounting/model checks: PASS (29 checks).

## AI review status

The generative-AI component interprets evidence; financial arithmetic remains in code. Exact quotations and an input fingerprint do not guarantee sound interpretation.

The supplied review passed the program's acceptance checks. This is not independent evidence of the reviewer's identity or of semantic correctness. Retain the original AI record and analyst challenge.

## Remaining evidence and restrictions

- Historical scope approved for paper testing only; refresh and align source dates before real funding.
- Complete a fresh Capstone partner cold run and review any failures.
- Complete final videos, corrected transcripts and submission access checks.
- Bring the accepted AI assessment and its limitations to committee; passing the review guards does not authorize funding.
- Independent student source check, fresh pre-run prediction commit, actual challenge record, partner reproduction and final recordings require their actual artifacts; this export does not mark them complete.
- The code does not know underlying fund holdings unless a dated file is supplied. Holdings parsing checks arithmetic, not source truth or historical publication timing; the explorer is informational and does not feed the decision gate. It does not translate Amazon growth directly into an ETF return.

## Recorded evidence and pending human work

| Evidence | Status | File |
| --- | --- | --- |
| Paper-pilot policy | Recorded · Dec 3 | docs/decision-memo.md |
| Student source check | Recorded · Dec 3 | docs/independent-source-check.md |
| Purdue review and challenge | Recorded · Dec 2 | outputs\ai-review-completed-2026-12-02.json |
| Prediction and completed experiment | Recorded · Dec 6 | docs/locked-changed-input.md |
| Final-prediction authorship | Matt's clarification recorded | docs/prediction-authorship-clarification.md |
| Fresh Capstone partner cold run | Pending | docs/validation-and-ai-use.md |
| Final videos, captions and access checks | Pending | docs/manifest.md |

The dated register supersedes old administrative pending labels in archived engine outputs. It does not change numerical results, AI acceptance checks or the investment gate. Recorded evidence is not automatic committee approval.

## Attached diagnostic results

Supplied code-computed diagnostic outputs, not a new run or a probability forecast.

```json
{
  "disclosure": "OpenAI Codex assisted. Educational purposes only; not investment advice.",
  "names": [
    "QQQ",
    "ONEQ",
    "VUG",
    "BIL",
    "IEF",
    "LQD"
  ],
  "correlations": [
    [
      1.0,
      0.9871854897348058,
      0.9767420998719396,
      0.26935575572775106,
      0.49646544229689116,
      0.6518282017858585
    ],
    [
      0.9871854897348058,
      1.0,
      0.9908767351382489,
      0.286033573396551,
      0.4864414352962575,
      0.6475443867492041
    ],
    [
      0.9767420998719396,
      0.9908767351382489,
      1.0,
      0.30553780938690517,
      0.48243698798482226,
      0.6424392163282759
    ],
    [
      0.26935575572775106,
      0.286033573396551,
      0.30553780938690517,
      1.0,
      0.21099823016136435,
      0.2798371304676363
    ],
    [
      0.49646544229689116,
      0.4864414352962575,
      0.48243698798482226,
      0.21099823016136435,
      1.0,
      0.9347903078248582
    ],
    [
      0.6518282017858585,
      0.6475443867492041,
      0.6424392163282759,
      0.2798371304676363,
      0.9347903078248582,
      1.0
    ]
  ],
  "estimates": [
    {
      "fund": "QQQ",
      "annual_return_pct": 16.03961659390052,
      "annual_volatility_pct": 20.839533971084688
    },
    {
      "fund": "ONEQ",
      "annual_return_pct": 14.257756310687775,
      "annual_volatility_pct": 20.307690302130172
    },
    {
      "fund": "VUG",
      "annual_return_pct": 13.668120763167233,
      "annual_volatility_pct": 20.274424293561076
    },
    {
      "fund": "BIL",
      "annual_return_pct": 3.6574139760999733,
      "annual_volatility_pct": 0.4909093555542964
    },
    {
      "fund": "IEF",
      "annual_return_pct": -1.7289418812780455,
      "annual_volatility_pct": 7.718369000634275
    },
    {
      "fund": "LQD",
      "annual_return_pct": -0.9276500649862801,
      "annual_volatility_pct": 9.868573928853165
    }
  ],
  "return_count": 59,
  "risk_contributions": [
    {
      "fund": "QQQ",
      "weight_pct": 15.0,
      "component_volatility_pp": 3.101810358408326,
      "share_of_variance_pct": 42.83941365859082
    },
    {
      "fund": "ONEQ",
      "weight_pct": 5.0,
      "component_volatility_pp": 1.0105314637889036,
      "share_of_variance_pct": 13.956551300734068
    },
    {
      "fund": "VUG",
      "weight_pct": 15.0,
      "component_volatility_pp": 3.023293412303702,
      "share_of_variance_pct": 41.75500824861234
    },
    {
      "fund": "BIL",
      "weight_pct": 65.0,
      "component_volatility_pp": 0.10491754973705543,
      "share_of_variance_pct": 1.449026792062772
    },
    {
      "fund": "IEF",
      "weight_pct": 0.0,
      "component_volatility_pp": 0.0,
      "share_of_variance_pct": 0.0
    },
    {
      "fund": "LQD",
      "weight_pct": 0.0,
      "component_volatility_pp": 0.0,
      "share_of_variance_pct": 0.0
    }
  ],
  "headroom": {
    "net_return_pp": 0.008034170226200565,
    "net_return_bp": 0.8034170226199622,
    "volatility_pp": 2.7594472157620125,
    "reserve_pp": 55.00000000000001
  },
  "fixed_weight_cost_ceiling_bp": 11.662242115765485,
  "cost_ceiling_note": "The current weights fail the net-return target above this cost, holding estimates fixed. This is not the maximum cost at which some reoptimized mix could pass.",
  "scope": "Estimated covariance contributions are not issuer holdings or a maximum-loss forecast.",
  "status": "valid",
  "remaining_cost_headroom_bp": 1.6622421157654852,
  "attribution_residual_pp": 0.0,
  "fund_weight_hhi": 0.47000000000000003,
  "effective_number_of_fund_positions": 2.127659574468085,
  "concentration_note": "Fund-weight HHI is position concentration only. It is not look-through issuer diversification. Correlation measures co-movement, not shared holdings."
}
```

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
- [Net return objective](https://github.com/mcioccia/Amazon-Project-2/blob/main/docs/mandate.md)
- [CPIAUCSL twelve-month change](https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=CPIAUCSL&vintage_date=2026-10-29)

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
