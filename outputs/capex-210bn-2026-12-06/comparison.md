**AI use:** OpenAI Codex wrote the experiment runner and this comparison. Matt supplied the revised prediction after AI assistance and owns the final decision. The record proves pre-run chronology, not independent AI-off authorship.

**Educational purposes only. Not financial or investment advice.**

# Amazon $210 billion capital-spending test — December 6, 2026

The linked model's 2026 coverage fell to **0.787158x**, inside Matt's **0.77x–0.81x** range. New borrowing of **$1.218227 billion** occurs in **2027**. The portfolio remains unchanged and passes its mandate, while the combined review remains required and gains a borrowing warning. The system remains **REVISE before decision use**; real funding stays on hold.

## Evidence that the prediction came first

- Public pre-run commit: [213c92e](https://github.com/mcioccia/Amazon-Capstone/commit/213c92e80136565b0fe0437adb4261401ab47ba1).
- Immutable [prediction as committed](https://github.com/mcioccia/Amazon-Capstone/blob/213c92e80136565b0fe0437adb4261401ab47ba1/docs/locked-changed-input.md); exact-byte local copy: [prediction-before.md](prediction-before.md).
- Prediction committed: **December 06, 2026, 04:11:39 PM EST**.
- Experiment started: **December 06, 2026, 04:14:30 PM EST**; completed: **December 06, 2026, 04:14:32 PM EST**.
- Prediction SHA-256: `66b2235b3d16f68cd3df55fb82d137b162d1d98307cc3ec05c9f249ef7a1b2b1`. The GitHub version was fetched and compared byte for byte before execution. Source and input hashes are in [run-metadata.json](run-metadata.json).
- Matt's central forecast is **0.77x**. The **0.79x** in his explanation is rough arithmetic and is not substituted for that central forecast.

## What changed and what stayed fixed

Only `capex_2026` changes, from **200,000 to 210,000 USD millions**: **$200 billion to $210 billion**, or **+5%**. It is a hypothetical stress, not revised management guidance. The existing spending path propagates this change through later years. AWS growth stays 24%, its pre-PPE-depreciation margin stays 59%, and all other independent operating inputs stay fixed.

Portfolio settings remain the same: QQQ, ONEQ, VUG, BIL, IEF and LQD; 7.49% net target; 10% volatility limit; 10 bp switching cost; 59 monthly returns; zero QQQ estimate shift and zero extra signal lag. The 3% base BIL setting and archived CPI rule still produce a 10% effective reserve floor. Source dates, frozen data and the AI-review validation protocol remain unchanged.

## Before and after

Signed change is after minus before. These are model estimates, not reported company outcomes. Cash after capex is CFO minus gross cash capex; economic FCFF is a separate measure that retains stock compensation as a cost and includes finance-lease investment.

| Measure | Unit | Base | $210bn test | Signed change |
| --- | --- | ---: | ---: | ---: |
| 2026 cash capex | USD bn | 200.000000 | 210.000000 | +10.000000 |
| 2026 operating cash flow | USD bn | 165.128157 | 165.303157 | +0.175000 |
| 2026 cash after capex | USD bn | -34.871843 | -44.696843 | -9.825000 |
| 2026 cash coverage | times | 0.825641 | 0.787158 | -0.038483 |
| 2026 economic FCFF | USD bn | -56.848111 | -66.673111 | -9.825000 |
| New borrowing, 2026–2030 | USD bn | 0.000000 | 1.218227 | +1.218227 |
| 2030 economic FCFF | USD bn | 91.119430 | 83.877180 | -7.242250 |

## Prediction versus result

| Claim locked before the run | Observed result | Comparison |
| --- | --- | --- |
| Coverage decreases from about 0.826x | 0.787158x, a decline of 0.038483x | Direction matched |
| Central estimate 0.77x; range 0.77x–0.81x | Actual is +0.017158x above the central estimate | Inside the range; exact central estimate did not match |
| Small borrowing may be needed, especially in 2027 | $1.218227bn in 2027 only | Qualitative amount and timing matched; no numeric debt forecast was supplied |
| Portfolio weights and mandate verdict stay the same | 15% QQQ, 5% ONEQ, 15% VUG, 65% BIL, 0% IEF, 0% LQD; PASS | Matched |
| Real funding stays on hold; system needs revision | Combined gate REVIEW REQUIRED; paper pilot only; REVISE before decision use | Consistent with the stated position |

No probability was assigned to the range, so being inside it is not evidence of statistical calibration. No new decision is attributed to Matt after the run.

## Why the result moved

First-year revenue and working-capital assumptions are unchanged. Extra investment increases 2026 depreciation by **$0.833333 billion**, reducing modeled taxes by **$0.175 billion**. Depreciation is added back in operating cash flow, so CFO increases by **$0.175 billion** rather than remaining exactly fixed. This is a modeled tax effect, not proof that the investment earns a return. The $10 billion capex increase therefore worsens cash after capex by **$9.825 billion**. That produces coverage near the rough 0.79x calculation, above the 0.77x central prediction.

The higher starting capex also adds **$9.5 billion** of spending in 2027 under the unchanged path. Before new funding, 2027 ending cash would be **$23.781773 billion**, below the **$25 billion** floor. The model borrows **$1.218227 billion** to restore the floor exactly. Borrowing keeps the statements valid; it does not clear the separate no-new-borrowing review condition.

## Five-year trace

All amounts below are USD billions. The existing baseline capex path is unchanged; only its starting level changes. Full statements and individual check residuals are retained in the JSON files.

| Year | Base capex | Changed capex | Changed CFO | Changed cash after capex | New borrowing | Closing cash after funding |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026 | 200.000 | 210.000 | 165.303 | -44.697 | 0.000000 | 37.403 |
| 2027 | 190.000 | 199.500 | 196.669 | -2.831 | 1.218227 | 25.000 |
| 2028 | 180.000 | 189.000 | 230.266 | +41.266 | 0.000000 | 59.556 |
| 2029 | 176.000 | 184.800 | 265.441 | +80.641 | 0.000000 | 135.239 |
| 2030 | 174.000 | 182.700 | 301.750 | +119.050 | 0.000000 | 247.832 |

## Accounting, funding and reset checks

| Run | Engine checks | Largest absolute residual (USD m) | Lowest year-end cash (USD bn) | Cash at least $25bn |
| --- | --- | ---: | ---: | --- |
| before | 29/29 PASS | 1.164e-10 | 42.590523 | PASS |
| after | 29/29 PASS | 2.328e-10 | 25.000000 | PASS |
| restored-base | 29/29 PASS | 1.164e-10 | 42.590523 | PASS |

All ten experiment invariants passed: the base matches the earlier saved financial results; only the selected corporate input changes; portfolio settings and results are unchanged; the same archived review is accepted for the base and rejected for changed inputs; original inputs and code files are unchanged; and the restored base matches the initial base exactly. Tiny residuals are floating-point rounding, far below the engine's 0.01 USD million tolerance.

The constrained portfolio retains a **7.498034%** first-year net estimate and **7.240553%** annual volatility, with **655** eligible mixes. Those unchanged investment outputs are expected: Amazon's cash metrics feed the review gate, not the ETF return estimates or allocation optimizer.

## AI guard and decision effect

The base uses the saved completed Purdue review, which passes structural validation and says `insufficient_evidence`. The changed-input run correctly rejects that same record because the input fingerprint and exact prompt no longer match. No new AI call was made, and the rejection was not suppressed. Restoring the base restores review acceptance.

The headline decision stays the same because review was already required in the base. The changed case adds a material reason: borrowing to maintain the cash floor. A successful accounting check or an unchanged portfolio pass is not evidence that Amazon's spending pays off. Matt's most recent prediction does not adopt the earlier AI-suggested 0.75x reconsideration threshold; it is not used as a pass rule here.

## Limitations and remaining work

This is the frozen historical model: corporate information through February 6, 2026, portfolio prices through September 2026 and the October 30 exercise. It is not a current investment authorization. Its funding and tax assumptions remain model assumptions. The assisted prediction does not satisfy the independent AI-off authorship requirement merely because it was committed first.

The raw frozen engine still contains outdated administrative text about policy approval. Matt approved the historical paper-pilot policy on December 3, as the decision memo records. That wording was retained for this controlled experiment and needs a separate presentation correction before recording; it is not a numerical failure or a new policy judgment.

## Files and reproduction

- [Before — full statements and portfolio](before.json)
- [After — full statements and portfolio](after.json)
- [Restored base](restored-base.json)
- [Machine-readable comparison](comparison.json)
- [Run times, source hashes and verification metadata](run-metadata.json)
- [Console output](console.txt)
- [Reproduction runner](../../run_capex_test.py)

From a Git clone with the README environment installed, keep the archived engine and data unchanged and use a new output folder:

```powershell
.\.venv\Scripts\python.exe run_capex_test.py --output-dir outputs/capex-210bn-reproduction
```

The runner refuses to overwrite the original result and checks the prediction commit, chronology and frozen source bytes before running. It does not change the interactive app's session or submit any trade.
