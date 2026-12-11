**AI use:** OpenAI Codex edited the supplied captions, aligned intended wording to the recording script at my request, and prepared this record. The analysis and final decision are mine.

**Educational purposes only. Not financial or investment advice.**

# Video 2 — edited transcript with disclosed script alignment

[Watch Final Project Vid 2](https://youtu.be/BFJdkSCaDis) · YouTube duration: **9:37** · Prepared December 10, 2026.

This edited account follows the supplied SRT and retains the introduction, navigation comments and closing. Matt instructed **“align it to script.”** Finance terms and intended wording were aligned accordingly. This is **not a verbatim or audio-verified transcript**: material dates, numbers and several incomplete phrases were restored from the script, not independently established from the recording. The [review record](video-2-review.md) preserves the original wording and identifies those changes.

Section times below are approximate YouTube navigation times, using a provisional 3.942-second offset from the supplied SRT. The upload is shorter than the SRT timeline; caption synchronization still needs preview.

## 00:00 — Opening and disclosures

Good afternoon. I used OpenAI Codex to help build and test this app and prepare documentation. I used Purdue GenAI Studio to interpret the business evidence. The analysis and final decision are mine. This is an educational demonstration, not financial or investment advice.

This technical walkthrough follows the data into Amazon's statements, the portfolio search, and the combined decision. My current result is defer allocation and revise the system before use. Now, I'm going to go into evidence.

## 00:38 — Sources and information dates

Amazon's inputs come from its annual filings and published spending outlook with a February 6, 2026 cutoff. The fund data contains 60 monthly adjusted prices through September, producing 59 returns. These different dates make this a historical rehearsal, not a current investment snapshot.

The inflation signal uses the latest eligible archived ALFRED vintage before the portfolio cutoff, comparing levels 12 months apart within the same vintage. That prevents substituting later revisions. Missing vintage evidence stops the search. File hashes also detect changes to documented inputs. They do not prove the source is correct.

*Editorial note, not spoken: February 6 replaces the supplied caption’s February 16 using the script and source record. The audio date remains unconfirmed.*

## 01:26 — Amazon's linked statements

Scroll down to open linked statement detail, then pick Cash Flow. Revenue and operating assumptions drive income, depreciation and working capital. Operating cash flow equals net income plus depreciation and stock compensation, minus the increase in your working capital. In the base scenario, roughly $165.1 billion of operating cash flow faces $200 billion of cash spending. Coverage is 0.826 times and cash after spending is negative 34.87 billion.

Cash is computed last. Opening cash, operating cash flow, investment spending and financing determine closing cash. Borrowing fills a modeled shortfall against the cash floor, subject to a ceiling. The balance sheet and the cash-flow statement must reconcile.

Economic free cash flow to the firm is different. It retains stock compensation as a cost and includes finance-lease investment. That result is negative $56.85 billion. The app checks the bridge between these measures. A failed accounting check blocks progression. Passing checks establish consistency, not that Amazon's investments will pay off. This capstone does not calculate a share price valuation.

## 02:47 — Portfolio calculations and constraints

Now I'm going to go to portfolio. Monthly returns are adjusted price divided by the previous month's price, minus 1. The engine multiplies their mean by 12 and their sample standard deviation by a square root of 12. Portfolio return is the weighted mean. Portfolio volatility is a square root of the weighted variances and all the covariance terms. So correlation matters.

It tries every long-only allocation in five-percentage-point steps. Equal weight and inverse volatility provide transparent comparisons. Eligible mixes must clear the net-return target, the 10% annual volatility ceiling and the effective BIL reserve floor.

One-way turnover is half the sum of absolute weight changes from the starting holdings. Turnover times the cost rate gives the switching deduction. 10 basis points is 0.1% per dollar switched.

This is a one-time deduction, not an annual management fee. The BIL minimum is 3%, raised to 10% when the historical inflation signal reaches 3%. Now I want to go into mandate and uncertainty.

## 04:14 — Mandate and uncertainty

Here we go. My mandate is 3% above inflation over five years with no withdrawals. Compounding that goal with the 2.5% planning inflation assumption gives a 5.575% nominal hurdle. Planning inflation is separate from the historical CPI. An annual arithmetic screen does not establish five-year compounding success.

The nominal candidate estimates 5.655% net return. Its conservative bound is only 2.098%. Ordinary constraints admit 3,665 mixes. The uncertainty screen admits none.

The method uses 5,000 joint block resamples with three-month blocks. Sampling funds together preserves their co-movement. Simultaneous lower bounds address uncertainty across the funds before choosing a mix, rather than checking only the winner. The approximate 90% procedure is not a guarantee about future returns.

Shorter windows produce qualifying replacement mixes, but the fixed base candidate fails the uncertainty screen in every tested case. Choosing the favorable window would hide instability. I keep the full history result and defer allocation.

*Editorial note, not spoken: 5.575%, 5.655% and 2.098% are the exact model/script figures restored here. The supplied captions show 5.75%, 5.6% and 2.09%; actual spoken precision has not been confirmed.*

## 05:33 — Cross-component decision

Now I'm going to go here. I'm going to restore to original base. I am temporarily restoring the original case to show the connection. Its portfolio passes the old mandate, but the combined decision still requires review because Amazon's operating cash flow does not cover spending and the evidence review raises concerns.

Corporate coverage and borrowing feed the review rules when the candidate holds the designated growth-equity funds. They do not become invented ETF return forecasts. Those funds are monitoring proxies, not measured Amazon exposure. This contradiction test proves that a portfolio pass alone cannot clear the system.

## 06:15 — AI interpretation and safeguards

So now I'm going to go to the AI review and scroll through the exact prompt. The Purdue AI call interprets whether management's narrative supports the cash-flow assumptions. Python owns the calculations. The response must match the current input fingerprint, use supported quotations and meet the required structure. The guard also rejects numerical digits in the interpretation fields. It cannot prove the reasoning is sound.

So, an earlier response failed the checks, and that failure was preserved. The corrected original review still says insufficient evidence, which is right here. My challenge was that a spending plan does not prove investment returns. Changing the inputs invalidates this saved review, so the revised mandate needs a new matched review.

## 07:09 — Locked spending test

So now I am going to load locked $210 billion inputs. So the saved experiment raises the starting spending from $200 to $210 billion. My prediction was committed before the run. Coverage falls to 0.787 times, inside my predicted range. Depreciation as well as taxes also recalculate so cash flow doesn't remain exactly fixed.

In 2027, cash before new borrowing falls below the $25 billion floor. About $1.22 billion of borrowing fills the gap. This is modeled funding, not committed lender capacity.

Each run passes 29 accounting and funding checks. Input-isolation checks confirm the intended change, and restoring base reproduces the original results. Portfolio weights stay unchanged because their independent inputs stay fixed. The saved portfolio pass belongs to the old mandate.

The changed-input AI review is rejected, as required.

*Editorial note, not spoken: 0.787× replaces the supplied caption’s 0.0787×. “Input-isolation checks” and the complete changed-input AI-review phrase were restored from the script. These are intended technical statements, not a certification of the exact speech.*

## 08:22 — Validation, limitations and conclusion

Now I'm going to load the revised mandate. It's still loading, my apologies. Now then I'm going to go to evidence. The saved validation reports 69 passing automated tests and nine dashboard workflow checks. They cover accounting failures, stale AI reviews, and mandate behavior. The README explains how to reproduce the saved study. The source files and visible outputs let another analyst inspect it.

Independent Capstone reproduction and revised input AI review remain pending. Source limitations also remain. No actual paper portfolio value has been supplied, so observed drawdown is not known. The 10% drawdown rule pauses decisions; it does not cap losses.

I therefore continue—continue paper research, defer allocation, and revise before decision use. A better-looking estimate alone would not reverse that decision. The uncertainty, evidence, and independent validation need to hold up together. Thank you very much.

*Editorial note, not spoken: 69 is the number of passing tests, not 69%. The final decision wording is aligned to “defer allocation, and revise before decision use”; the SRT’s conjunction was different. These changes do not alter the underlying saved results.*

## Caption files

- [Corrected text with original SRT timing](captions-video-2-corrected.srt): useful for the original editing timeline.
- [YouTube timing draft](captions-video-2-youtube-draft.srt): the same text shifted 3.942 seconds earlier; preview before publishing.
- [Unchanged supplied SRT](evidence/video-2-original.srt).

If the recording contains a spoken error, identify the factual correction separately instead of describing this edited wording as verbatim. Uploading a caption track does not change speech or text burned into the video image.
