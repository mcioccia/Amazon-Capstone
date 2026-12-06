**AI use:** OpenAI Codex prepared the form and the earlier forecast proposal. Matt supplied the revised wording below on December 6, 2026; Codex corrected spelling only and applied Matt's explicit clarification of 0.79x. Matt subsequently clarified that he wrote the final prediction independently with AI off; see the dated [authorship clarification](prediction-authorship-clarification.md). Earlier AI preparation and editing are disclosed separately from his statement about the final prediction. Matt owns the analysis and final decision.

**Educational purposes only. Not financial or investment advice.**

# Fresh capstone Locked Changed-Input Record

**Status: Prediction committed and verified on GitHub before the December 6, 2026 experiment. Test, comparison and exact base restoration are complete. Matt states that the final prediction was his independently written AI-off prediction; his post-run clarification and the prior assistance are recorded separately below.** The Project 2 record remains a separate historical artifact. The $160 billion capex development probe is already known and cannot be represented as an unseen test.

## Before the run — Matt's final Amazon prediction

**Drafting note:** The baseline figures come from saved model output. The active forecast is Matt's revised text below. At the pre-run commit the changed-input model had not been executed; results are now recorded below. The range is a judgment, not a statistical confidence interval. Earlier assistant wording is retained at the end for history and is superseded by Matt's latest text.

I'm modifying Amazon's 2026 cash capital spending from $200 billion to $210 billion. That is a $10 billion increase, or 5%. I would like to know if Amazon can still support its investment program when spending is higher than the base case. The $210 billion is a stress assumption, not new guidance from Amazon.

All of my other independent assumptions, source data and portfolio settings will stay at their base levels. Anything linked to the spending input will recalculate. The existing spending path stays the same, which means changing the starting amount also changes spending in later forecast years.

The base case model provides $165.128 billion in operating cash flow and capital spending of $200 billion, providing cash coverage of 0.826x. Cash after capital spending is negative $34.872 billion. The base model uses existing cash to absorb the gap and does not require additional borrowing over the five-year forecast.

### Matt's revised wording — spelling corrections only

**1. Coverage**

I expect Amazon’s cash coverage to go and decrease from .826x to around .77x with a range from about .77x to 0.81x. The reasoning is that the spending increases by 10 billion dollars while the operating growth stay the same. If operating cash flow stays near 165.128 billion, then dividing that by $210 billion that would give about 0.79x. The entire model could change cash flow through depreciation and taxes.

**2. Borrowing**

I think that a small amount of extra borrowing may became necessary especially in 2027. The model ends in 2027 with around 42.591 billion in cash with the 25 billion dollar cash floor. The higher spending adds $19.5 billion across the first two years before the accounting changes in opening cash flow. That could then put pressure on the cash buffer.

**3. My decision**

I want to keep the real funding on hold. My system decision would remain revised before the decision use. Which i expect the portfolio weights and mandate verdict to stay the same because of its independent assumption. While the combined decision still require review of Amazon cash pressure.

**Editing record — outside Matt's wording:** Received and saved December 6, 2026. Only spelling was corrected, plus the ambiguous number `.78\9x` was changed to `0.79x` after Matt explicitly confirmed it. Matt's central prediction remains `.77x`, with a range of `.77x` to `0.81x`; the rough arithmetic in his explanation is a separate figure. Grammar, phrasing and the words “opening cash flow” are retained as supplied. An earlier assistant proposal is retained below. Matt's later clarification about independently writing the final prediction is recorded in the [authorship note](prediction-authorship-clarification.md).

### Reproducible test settings

- Change only `capex_2026`: 200,000 to 210,000 USD millions (app control: $200.00bn to $210.00bn).
- Hold AWS growth at 24%, AWS pre-PPE-depreciation margin at 59%, and the existing capex path and all other independent corporate assumptions fixed. Recalculate linked statements, depreciation, taxes, working capital, cash and borrowing.
- Hold the six-fund universe, 7.49% net return objective, 10% volatility ceiling, 10 bp switching cost, 59-month window, zero QQQ estimate shift and zero extra signal lag fixed. Keep the 3% base BIL setting and archived CPI rule, which currently makes the effective floor 10%.
- Keep the same source files and information cutoffs. Retain the archived AI review and existing fingerprint checks; do not force the base review to validate against changed inputs or run a new AI call during this numerical comparison.
- Observe the portfolio mandate verdict and the combined review gate as well as corporate cash coverage, cash after capex, borrowing and accounting checks.

**Current policy and unresolved condition:** The app's approved review boundary remains 1.00x and already flags the 0.826x base. Matt's latest text does not restate a numerical pilot-reversal threshold. The earlier assistant suggestion of 0.75x is not adopted on his behalf; it remains only in the historical draft. No app controls or policies were changed.

- AI-assisted draft prepared: December 6, 2026, before any execution of this selected scenario.
- Matt's revised wording received: December 6, 2026; the explanatory arithmetic was explicitly clarified to 0.79x.
- Final-prediction authorship: Matt states he wrote it independently with AI off. This clarification was received December 6, 2026 after the test; it is not represented as a statement included in the pre-run commit. Earlier AI preparation and spelling assistance remain disclosed.
- GitHub commit proving the prediction came first: [213c92e](https://github.com/mcioccia/Amazon-Capstone/commit/213c92e80136565b0fe0437adb4261401ab47ba1); [immutable prediction](https://github.com/mcioccia/Amazon-Capstone/blob/213c92e80136565b0fe0437adb4261401ab47ba1/docs/locked-changed-input.md).
- Pre-run preparation timestamp (UTC): 2026-12-06T21:10:45.846428+00:00
- Execution order authorized by Matt: commit and verify on GitHub first; only then run and compare. The public commit verifies this order; the authorship statement is Matt's own clarification.

**Pre-run checkpoint completed:** the prediction was committed and verified before execution. The immutable commit and the archived prediction retain the wording present at that time. The dated authorship clarification supplements that record without rewriting it.

## After the run — December 6, 2026

- Pre-run commit time: **December 06, 2026, 04:11:39 PM EST**; verified public bytes before execution.
- Run time: **December 06, 2026, 04:14:30 PM EST** through **December 06, 2026, 04:14:32 PM EST**.
- Command from the Capstone folder: `python run_capex_test.py --output-dir outputs/capex-210bn-2026-12-06` (Python 3.12 environment).
- [Before output](../outputs/capex-210bn-2026-12-06/before.json), [after output](../outputs/capex-210bn-2026-12-06/after.json), [restored base](../outputs/capex-210bn-2026-12-06/restored-base.json).
- [Full visible comparison, annual trace, checks and diagnosis](../outputs/capex-210bn-2026-12-06/comparison.md).
- Actual 2026 coverage: **0.787158x**, down **0.038483x**; within the **0.77x–0.81x** prediction range, but **+0.017158x** above the **0.77x** central prediction.
- New borrowing: **$1.218227 billion in 2027**, consistent with the predicted timing. Ending cash reaches the $25 billion floor after funding.
- 2026 cash after capex: **negative $44.696843 billion**, a **$9.825000 billion deterioration**. Economic FCFF is reported separately in the comparison.
- Diagnosis: higher depreciation reduces modeled first-year taxes by $0.175 billion; CFO rises by that amount, partially offsetting the $10 billion spending increase. The accumulated spending increase creates a 2027 funding gap. The numerical center was conservative; the direction, range, borrowing year and unchanged portfolio prediction matched.
- All **29 accounting/funding checks** pass in each run; all cash floors and experiment invariants pass. Restored base matches exactly. The stale AI review is correctly rejected for changed inputs and accepted again on restoration; no new AI call was made.
- Engine action remains **paper pilot; defer real funding**, and system verdict remains **REVISE before decision use**. The combined gate remains **REVIEW REQUIRED** with an additional borrowing reason. These are model outputs and the comparison with Matt's pre-run position, not a fabricated new post-run endorsement.
- Result and reproduction commit: [334b5c8](https://github.com/mcioccia/Amazon-Capstone/commit/334b5c8a75672aa7adeb9d79654010b1232c9d85); [immutable result comparison](https://github.com/mcioccia/Amazon-Capstone/blob/334b5c8a75672aa7adeb9d79654010b1232c9d85/outputs/capex-210bn-2026-12-06/comparison.md).
- Authorship clarification: Matt states that he wrote the final prediction independently with AI off. The [dated note](prediction-authorship-clarification.md) records his exact statement and distinguishes earlier AI assistance from his final authorship. The original commit, archived prediction, runner metadata and results remain unchanged; the assistant's earlier categorical authorship label is not independent evidence of how Matt wrote his text.

## Spelling-corrected draft supplied December 3, 2026

**Record note — separate from Matt's wording:** The following text is preserved with spelling corrections only. Its 8% to 6% growth change, $120 million operating cash flow, $100 million capex, and 1.20x coverage come from the fictional teaching example, not the Amazon model. The actual saved Amazon base has 2026 operating cash flow of $165.128 billion, cash capex of $200.000 billion, and coverage of 0.826x. The previously proposed Amazon experiment is cash capex of $200 billion to $210 billion; it has not been executed as this locked test. No forecast numbers or reversal conditions have been substituted on Matt's behalf.

**Unresolved before a valid lock:** Matt must select the actual Amazon input change and write his own prediction using the real base. His below-1x reconsideration condition is already met by the Amazon base and needs his explanation or revision. “Without having to borrow that much” does not specify a borrowing threshold. The sample's prediction and reasons were AI-assisted and cannot be relabeled as an AI-off prediction.

### Matt's text — spelling corrections only

I'm modifying the firm’s first year revenue growth from 8% to 6% – a 2 percentage point reduction. I would like to know if the firm can still support their investment program in case their sales growth is lower than forecast.

All of my other independent assumptions, source data and portfolio settings will stay at the base levels – which in turn will adjust everything that's dependent on the base assumption.

The base case model provides $120 million in Operating Cash Flows and capital expenditure of $100 million, providing a cash cover of 1.20x.

Before I go into the test, I estimate coverage will be somewhere around 1.10x, with a range of 1.05 to 1.15x, again, just an estimate based on my assumptions and not an actual calculation. My assumption is that lower sales will affect the firm's operating cash flows whereas the spending remains the same. In addition, certain costs and working capital items will be down as well, so I can’t accurately quantify the exact number.

I will save and commit this prediction before running the test. Afterward, I will compare the actual result with my predicted range and explain any difference.

I want to still support the paper pilot. That is if the accounting check pass and the company can actually cover that spending without having to borrow that much. My systems would remain revise before use until the validation is actually complete.

I would have to reconsider the pilot if the coverage gets below 1x, also borrowing becomes necessary and then the accounting fails. Any one of those results would then require more investigation. I will save and then commit this prediction before running the actual test which afterward i will compare.

## Superseded assistant forecast proposal — retained for history

**Not the active prediction.** Matt's revised text above supersedes this proposal, including its 0.79x central forecast and suggested 0.75x reconsideration threshold.

Before I go into the test, I expect coverage to decrease from 0.826x to around 0.79x, with a reasonable range of 0.77x to 0.81x. This is a rough prediction, not an actual result from the changed-input test.

My reason is that Amazon would be spending $10 billion more while the operating-growth assumptions stay the same. If operating cash flow stayed near $165.128 billion, dividing it by $210 billion gives coverage of about 0.79x. Cash after capex would be around negative $45 billion under that simple assumption. The full model can change cash flow through depreciation and taxes, so I do not expect the rough estimate to match exactly.

I expect a small amount of additional borrowing may become necessary, especially around 2027. The saved base ends 2027 with about $42.591 billion in cash against a $25 billion cash floor. The spending change adds $19.5 billion across the first two years before allowing for changes in operating cash flow. That looks large enough to put pressure on the cash buffer, although the full model still needs to show whether borrowing is required.

I still want to support paper testing, but I expect this result could make me reconsider expanding the pilot if new borrowing is required. I would keep real funding on hold, and my system decision would remain revise before decision use. I expect the portfolio weights and mandate verdict to stay the same because its independent assumptions are unchanged, while the combined decision still requires review of Amazon's cash pressure and unresolved evidence concerns.

I would have to reconsider the pilot if coverage falls below 0.75x, additional borrowing becomes necessary, or an accounting check fails. Any one of those results would require more investigation before moving forward. Since I think borrowing may be needed, I expect that condition could trigger a review even if coverage stays inside my predicted range. Reconsidering the pilot means reassessing it; it does not automatically mean rejecting all paper testing.

I will save and commit my final prediction before running the test. Afterward, I will compare the actual result with my predicted range and explain any difference.
