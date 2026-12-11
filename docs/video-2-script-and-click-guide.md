**AI use:** I used OpenAI Codex to help build and test the system and prepare this recording script. Purdue GenAI Studio supplied the archived evidence interpretations. The analysis and final decision are mine.

**Educational purposes only. Not financial or investment advice.**

# Video 2 — Technical overview: from inputs to the committee decision

Prepared December 10, 2026, against app version `1d086a213bed0da780bbf648f0ff6a75ca0bc23f`. This is a recording script, not a transcript or evidence that a video has been recorded. Preparing it did not change the financial inputs, saved experiment or mandate.

**Hard limit: 10:00. Aim for 9:00–9:40, including clicks.** Read only the blockquotes marked **SAY**, word for word. The instructions and reference notes are not spoken. The time windows are rehearsal targets, not caption timestamps. Keep your face visible throughout.

## Before pressing Record

1. Open the [live local dashboard](http://localhost:8510/) and maximize the browser. Keep this guide on another screen or printed beside you. Record the dashboard with a webcam overlay that does not cover the numbers.
2. If the app is not running, open PowerShell and use:

   ```powershell
   Set-Location 'C:\Users\mac10\finance-ai-work\Capstone'
   & '..\Lab_14\.venv\Scripts\python.exe' -m streamlit run app.py --server.port 8510
   ```

3. Open the sidebar using the upper-left double arrow. Click **Load revised mandate**. Wait for **Active mode: revised**. Close the sidebar using its upper-right double arrow before clicking tabs or page controls if it overlaps the page.
4. Click **Decision** and scroll the main page to the top. Confirm **Defer allocation**, **Revise before decision use.**, coverage **0.826×**, and portfolio **No mix**. These are the current results, not an error to fix before filming.
5. During this route, use the three named load/reset buttons instead of dragging sliders. Wait for each recalculation. The two archive buttons temporarily show the original experiment; **Load revised mandate** restores the current policy.
6. Keep the API-key field blank. Do not request a new AI response, edit your review, upload files, or enter invented paper NAV values while recording. The saved review is sufficient to demonstrate the safeguards.
7. Rehearse once with a timer. Use the small arrows at the ends of the tab row if **AI review** or **Evidence** is offscreen. Close an overlaying sidebar before clicking the main page; otherwise a click can hit a sidebar button instead.

## 1. Opening and the calculation route — 0:00–0:40

**CLICK / SHOW:** Start recording on **Decision**, at the top. Show the app title, two decision cards and live model metrics.

**SAY:**

> I used OpenAI Codex to help build and test this app and prepare documentation. I used Purdue GenAI Studio to interpret the business evidence. The analysis and final decision are mine. This is an educational demonstration, not financial or investment advice.
>
> This technical walkthrough follows the data into Amazon’s statements, the portfolio search, and the combined decision. My current result is defer allocation and revise the system before decision use.

## 2. Sources and what was knowable — 0:40–1:30

**CLICK / SHOW:** Click **Evidence**. Scroll to **A dated, inspectable record** and show the source ledger. Leave all evidence classes selected. Do not open an external link during the timed recording.

**SAY:**

> Amazon’s inputs come from its annual filing and published spending outlook, with a February sixth, twenty twenty-six cutoff. The fund data contains sixty monthly adjusted prices through September, producing fifty-nine returns. These different dates make this a historical rehearsal, not a current investment snapshot.
>
> The inflation signal uses the latest eligible archived ALFRED vintage before the portfolio cutoff, comparing levels twelve months apart within that same vintage. That prevents substituting later revisions. Missing vintage evidence stops the search. File hashes also detect changes to the documented inputs; they do not prove the source is correct.

## 3. Amazon’s linked statements and cash bridge — 1:30–3:00

**CLICK / SHOW, in this order:**

1. Click **Amazon cash**. Keep **Year to reconcile** at **2026**. Show the three metrics and the two waterfall charts under **Cash generation, investment and funding** for the first paragraph.
2. Scroll to **Open the linked statement detail**. Click **Balance sheet** for the second paragraph; click **Cash flow** as you say “the cash-flow statement.”
3. Open **Accounting and funding checks** below the statement table for the final paragraph. The rows show the linked checks; do not describe every row aloud.

**SAY:**

> Revenue and operating assumptions drive income, depreciation and working capital. Operating cash flow equals net income plus depreciation and stock compensation, minus the increase in working capital. In the base scenario, roughly one hundred sixty-five point one billion dollars of operating cash flow faces two hundred billion of cash spending. Coverage is zero point eight two six times, and cash after spending is negative thirty-four point eight seven billion.
>
> Cash is computed last. Opening cash, operating cash flow, investment spending and financing determine closing cash. Borrowing fills a modeled shortfall against the cash floor, subject to a ceiling. The balance sheet and the cash-flow statement must reconcile.
>
> Economic free cash flow to the firm is different: it retains stock compensation as a cost and includes finance-lease investment. That result is negative fifty-six point eight five billion. The app checks the bridge between these measures. A failed accounting check blocks progression. Passing checks establish consistency, not that Amazon’s investments will pay off. This capstone does not calculate a share-price valuation.

## 4. Portfolio math, costs and constraints — 3:00–4:10

**CLICK / SHOW:** Click **Portfolio**. Scroll to **Same mandate. Same two baselines.** Show the equal-weight and inverse-volatility results and the no-eligible-allocation message. Keep this view visible while explaining the calculation; no live changes are needed here.

**SAY:**

> Monthly returns are adjusted price divided by the previous month’s price, minus one. The engine multiplies their mean by twelve and their sample standard deviation by the square root of twelve. Portfolio return is the weighted mean. Portfolio volatility is the square root of weighted variances and all the covariance terms, so correlations matter.
>
> It tries every long-only allocation in five-percentage-point steps. Equal weight and inverse volatility provide transparent comparisons. Eligible mixes must clear the net-return target, the ten percent annual volatility ceiling and the effective BIL reserve floor.
>
> One-way turnover is half the sum of absolute weight changes from the starting holdings. Turnover times the cost rate gives the switching deduction. Ten basis points is zero point one percent per dollar switched. This is a one-time deduction, not an annual management fee.
>
> The BIL minimum is three percent, raised to ten when the historical inflation signal reaches three percent.

## 5. Why a nominal pass is insufficient — 4:10–5:50

**CLICK / SHOW, in this order:**

1. Click **Mandate & uncertainty**. Show the **3.0%**, **5.575%** and **10.0%** cards for the first paragraph.
2. Scroll to the comparison table. Point at the **Nominal candidate** row: net estimate **5.655%**, conservative bound **2.098%**, volatility **4.182%**.
3. Open **Trace the allowance from fund estimates** for the resampling explanation.
4. Scroll down and open **Saved target, window and method stresses · revised base** for the last paragraph. Point to the **48-month** and **36-month** rows. These are saved sensitivity results, not a fresh locked test.

**SAY:**

> My mandate is three percent above inflation over five years, with no withdrawals. Compounding that goal with the two point five percent planning inflation assumption gives a five point five seven five percent nominal hurdle. Planning inflation is separate from the historical CPI signal. An annual arithmetic screen does not establish five-year compounded success.
>
> The nominal candidate estimates five point six five five percent net return. Its conservative bound is only two point zero nine eight percent. Ordinary constraints admit three thousand six hundred sixty-five mixes; the uncertainty screen admits none.
>
> The method uses five thousand joint block resamples, with three-month blocks. Sampling funds together preserves their co-movement. Simultaneous lower bounds address uncertainty across the funds before choosing a mix, rather than checking only the winner. The approximate ninety percent procedure is not a guarantee about future returns.
>
> Shorter windows produce qualifying replacement mixes, but the fixed base candidate fails the uncertainty screen in every tested case. Choosing the favorable window would hide instability. I keep the full-history result and defer allocation.

## 6. The material connection between components — 5:50–6:35

**CLICK / SHOW, in this order:**

1. Open the sidebar, click **Restore original base**, and wait for **Active mode: archive**. Close the sidebar.
2. Click **Decision**. Scroll to **A portfolio pass is one part of the decision**. Show **Shared input: cash spending coverage**, **What the integration changes**, and the expanded **Decision rules: what passed and what still needs review** table.

**SAY:**

> I am temporarily restoring the original case to show the connection. Its portfolio passes the old mandate, but the combined decision still requires review because Amazon’s operating cash flow does not cover spending and the evidence review raises concerns.
>
> Corporate coverage and borrowing feed the review rules when the candidate holds the designated growth-equity funds. They do not become invented ETF return forecasts. Those funds are monitoring proxies, not measured Amazon exposure. This contradiction test proves that a portfolio pass alone cannot clear the system.

## 7. The AI call and its safeguards — 6:35–7:25

**CLICK / SHOW, in this order:**

1. Stay in the original archive case. Click **AI review**. Open **Exact prompt and evidence packet** briefly; show that the instructions and supplied evidence are inspectable, then close it.
2. Scroll to **Structure, input fingerprint and exact quotations pass. Meaning still requires your review.** Show **AI assessment: insufficient evidence** and the supported claims.
3. Briefly show your existing note under **Your evidence challenge and validation: what did you check, disagree with or correct?** Do not edit or save it during filming.

**SAY:**

> The Purdue AI call interprets whether management’s narrative supports the cash-flow assumptions. Python owns the calculations. The response must match the current input fingerprint, use supported quotations and meet the required structure. The guard also rejects numerical digits in the interpretation fields; it cannot prove the reasoning is sound.
>
> An earlier response failed the checks, and that failure was preserved. The corrected original review still says insufficient evidence. My challenge was that a spending plan does not prove investment returns. Changing the inputs invalidates this saved review, so the revised mandate needs a new matched review.

## 8. Locked change, actual result and stale-review rejection — 7:25–8:40

**CLICK / SHOW, in this order:**

1. Open the sidebar and click **Load locked $210bn inputs**. Wait for coverage **0.787×**; close the sidebar.
2. Click **Locked test**. Show **Prediction versus observation**, the pre-run commit link, and the **$1.218bn** new-borrowing metric. Do not open the GitHub link during filming.
3. Scroll to **The first two years explain the borrowing** and open **Trace the 2027 cash bridge**. Show the before-funding cash, borrowing and closing cash columns.
4. Open **Accounting checks, input isolation and full audit trail** for the third paragraph.
5. Click **AI review** for the final sentence. Show the warning that the review belongs to different inputs or evidence. This rejection is expected; do not repair it or request a new response during recording.

**SAY:**

> The saved experiment raises starting spending from two hundred to two hundred ten billion dollars. My prediction was committed before the run. Coverage falls to zero point seven eight seven times, inside my predicted range. Depreciation and taxes also recalculate, so cash flow does not remain exactly fixed.
>
> In twenty twenty-seven, cash before new borrowing falls below the twenty-five-billion-dollar floor. About one point two two billion of borrowing fills the gap. That is modeled funding, not committed lender capacity.
>
> Each run passes twenty-nine accounting and funding checks. Input-isolation checks confirm the intended change, and restoring base reproduces the original results. Portfolio weights stay unchanged because their independent inputs stay fixed. The saved portfolio pass belongs to the old mandate.
>
> The changed-input AI review is rejected, as required.

## 9. Reproducibility, limits and the final decision — 8:40–9:40

**CLICK / SHOW, in this order:**

1. Open the sidebar and click **Load revised mandate**. Wait for **Active mode: revised** and portfolio **No mix**; close the sidebar.
2. Click **Evidence** and show **Completed evidence and remaining work**. Do not mark any pending item complete.
3. Click **Decision**, scroll to the top and finish with both decision cards visible.

**SAY:**

> The saved validation reports sixty-nine passing automated tests and nine dashboard workflow checks. They cover accounting failures, stale AI reviews and mandate behavior. The README explains how to reproduce the saved study; the source files and visible outputs let another analyst inspect it.
>
> Independent Capstone reproduction and a revised-input AI review remain pending. Source limitations also remain. No actual paper portfolio value has been supplied, so observed drawdown is not known. The ten percent drawdown rule pauses decisions; it does not cap losses.
>
> I therefore continue paper research, defer allocation, and revise before decision use. A better-looking estimate alone would not reverse that decision; the uncertainty, evidence and independent validation need to hold up together.

## Rehearsal reference — do not read aloud

### Route at a glance

**Revised:** Decision → Evidence → Amazon cash → Portfolio → Mandate & uncertainty. **Original archive:** Restore original base → Decision → AI review. **Locked archive:** Load locked $210bn inputs → Locked test → AI review rejection. **Finish revised:** Load revised mandate → Evidence → Decision.

### Numbers and meanings to keep straight

| Item | Correct wording | Avoid saying |
| --- | --- | --- |
| Current decision | Defer allocation; revise before decision use | The current portfolio passes |
| Current nominal hurdle | 5.575% exactly; 3% real goal compounded with 2.5% planning inflation | 5.5%, or inflation is guaranteed to be 2.5% |
| Corporate base | CFO $165.128bn; cash capex $200bn; coverage 0.826× | These forecast values are reported actuals |
| Cash after capex / economic FCFF | −$34.872bn / −$56.848bn; different definitions | Both measures are Amazon’s reported free cash flow |
| Revised nominal candidate | 5.655% net; 2.098% conservative bound; 4.182% volatility | It qualifies after uncertainty |
| Revised eligible counts | 3,665 nominal; zero uncertainty-qualified | 655 is the current count; that count belongs to the old target |
| Switching-cost conversion | 10 bp = 0.10% = 0.001 as a decimal | 0.001% |
| Locked spending test | $200bn → $210bn first-year spending; later spending follows the existing linked path | Only one statement line changes or CFO is held fixed |
| Locked funding result | $1.218bn new borrowing in 2027; closing cash restored to $25bn | A bank has agreed to lend this amount |
| Prediction / statistical bound | The prediction range was personal judgment; bootstrap bounds are approximate | Both are verified probability guarantees |
| Unknown drawdown | NOT OBSERVED without actual NAV and high-water mark | The portfolio has never breached the trigger |

The $200bn outlook is **company-wide**, not an identified AI-only budget. The model’s treatment of the outlook as cash spending remains a disclosed assumption. Currency is USD: calculations use millions internally; the dashboard’s corporate charts and statement tables show billions. CFO means operating cash flow; FCFF means free cash flow to the firm.

### Technical evidence behind the narration

- Sources and timing: [data-and-reuse.md](data-and-reuse.md), [portfolio source ledger](../data/portfolio-source-ledger.json), and `allocation.py` functions `signal`, `verify_inputs` and `estimates`.
- Corporate calculation and checks: `corporate.py` function `calculate`; [Amazon inputs](../data/amazon-inputs.json). The code checks balance-sheet residuals, cash roll-forward, FCFF reconciliation, funding ceiling and nonnegative balances. A modeled cash floor is not proof of external funding availability.
- Portfolio calculations: [portfolio.py](../portfolio.py), [allocation.py](../allocation.py). The optimizer is exhaustive on its five-point grid, not a proof of the continuous global optimum. The CPI signal may increase the reserve floor; the planning inflation estimate sets the real-to-nominal hurdle separately.
- Revised policy and uncertainty: [mandate.md](mandate.md), [uncertainty-analysis.md](uncertainty-analysis.md), `uncertainty.py`, and [full saved study](../outputs/mandate-2026-12-10/analysis.json). The simultaneous method addresses mean-estimation uncertainty; covariance, regime and inflation risks remain. The separate five-year resampling diagnostic is not a live backtest or a forecast probability.
- Integration: `monitor.py` function `release_gate` and `tests/test_system.py` functions `test_cross_component_contradiction`, `test_shared_input_changes_real_gate` and `test_bad_shared_unit_and_nan_block`. Amazon-specific escalation is not applicable when no monitored equity sleeve is selected; invalid accounting and failed mandate checks still block progression.
- AI call: `ai_review.py` functions `review_with_purdue`, `validate_response` and `accepted_review`; [documented challenge](ai-review-challenge.md). The checks require supported citations and input identity, but do not establish semantic truth. Original output and human challenge remain separately inspectable.
- Locked evidence: [locked-changed-input.md](locked-changed-input.md), [pre-run prediction commit](https://github.com/mcioccia/Amazon-Capstone/commit/213c92e80136565b0fe0437adb4261401ab47ba1), and [executed results](../outputs/capex-210bn-2026-12-06/). The original experiment is preserved, not relabelled as a test of the revised mandate.
- Validation: [validation-and-ai-use.md](validation-and-ai-use.md), [test output](../outputs/test-output.txt), and [nine automated dashboard checks](../outputs/mandate-2026-12-10/ui-checks.json). Automated checks are not a human partner cold run.

## After recording

1. Check the actual duration is **10:00 or less**, your face remains visible, the figures are readable, and both disclosure statements are spoken at the start. Re-record an incorrect material claim; do not silently replace a spoken error with a different claim in the transcript.
2. Upload to YouTube as **Unlisted or Public**, not Private. Suggested title: **Amazon Capstone — Video 2: Technical Overview**.
3. Send the YouTube link and exported captions/SRT. Prepare the corrected transcript from what was actually said, not by labelling this script as a transcript. Correct caption errors and disclose any substantive spoken correction.
4. Enable/publish the corrected YouTube caption track, save the transcript in the repository, and add the actual duration, timestamps and checked video link to the manifest. Those steps remain pending until the recording exists.
