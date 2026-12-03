**AI use:** OpenAI Codex agents researched primary sources, reviewed the existing app and proposed these features. Matt owns the analysis and final decision. Design proposals are not claimed as implemented merely because they appear here.

**Educational purposes only. Not financial or investment advice.**

# Professional-feature research — December 2, 2026

The design goal is a committee research workstation: every material result should show what drives it, what would break it and which decision follows. More charts alone would not repair weak evidence. The capstone's most useful distinction is that the portfolio can pass its numerical mandate while corporate cash pressure still requires a review.

| Priority | Feature | Committee question | Required implementation boundary |
| --- | --- | --- | --- |
| 1 | Decision boundary and reverse stress | What must change before the decision changes? | Recompute the linked model; show cash-coverage break-even and the binding limit. No solution in the tested range is a valid answer. Scenarios are not probabilities. |
| 2 | Capital deployment and funding bridge | How does spending pass through cash, operating profit and funding? | Opening cash plus CFO minus cash capex and principal payments plus new borrowing must reconcile to closing cash. Distinguish cash after capex, reported company free cash flow and economic FCFF. |
| 3 | Risk contribution and dated holdings | What contributes to risk, and what do the funds actually own? | Show covariance-based risk attribution separately from holdings exposure. Correlation is not issuer overlap. Missing positions remain unknown. |
| 4 | Dated evidence lineage | What was known, when, and which assumption depends on it? | Show value, units, source, measurement period, cutoff, download/check status and limitation. A fresh export date must not suggest fresh financial data. |
| 5 | Committee packet and AI challenge record | What are we approving, and what reverses it? | Export actual decisions, active assumptions, source fingerprints and unresolved evidence. Preserve raw AI output, challenge and disposition. No fabricated human completion. |

## Why these features

[CFA Institute's market-risk reading](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/measuring-managing-market-risk) explains sensitivity, scenario analysis, reverse stress testing, tracking error and risk limits. It also emphasizes that scenario outcomes depend on how stresses and co-movements are specified. This supports exposing decision sensitivity, while avoiding probability claims from a small set of scenarios.

[BIS stress-testing principles](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/rma/30) connect stress results to management decisions and require understandable assumptions, limitations, governance and challenge. They inform this app's design by analogy. This coursework app is not subject to, certified under, or demonstrated compliant with a bank-regulatory framework.

The SEC's [asset-allocation and diversification guidance](https://www.investor.gov/introduction-investing/getting-started/asset-allocation) warns that owning several funds does not ensure diversified underlying holdings. That is relevant to QQQ, ONEQ and VUG. The app must obtain dated fund holdings before claiming a measured Amazon exposure; a correlation chart cannot substitute for them.

[CFA Institute's suitability and IPS guidance](https://www.cfainstitute.org/standards/professionals/code-ethics-standards/standards-of-practice-iii-c) supports documented objectives, constraints, benchmarks and periodic review. The committee packet therefore preserves the active mandate and separates numerical eligibility from the committee's decision to use the system.

[NIST's Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) identifies risks from plausible but false reasoning and citations and recommends source review, provenance documentation and human validation. Exact quotation matching is useful but cannot establish that an interpretation follows from the evidence.

The Federal Reserve's [SR 26-2, issued April 17, 2026](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm), superseded SR 11-7. The updated guidance supports proportional model-risk management. This document does not label the old guidance current and does not claim that the capstone or its generative AI is regulator-approved.

## Optional holdings file contract

Exact columns are `fund,issuer,weight_pct,as_of,source`. Weights are percentages of each fund, while the portfolio engine supplies fund weights as fractions. One snapshot date must be used across all uploaded funds, no later than the monitor's historical cutoff. Unknown funds, missing labels, duplicate fund/issuer rows, nonfinite or negative weights, totals above 100%, and missing or invalid source URLs are rejected.

Issuer labels are trimmed and capitalized; only `AMZN` matches an AMZN query. No company-name mapping is guessed. Parsing verifies format and arithmetic, not the authenticity of the linked fund disclosure. Date alignment does not prove that the holdings file was publicly available on that date; publication timing remains an independent source question.

The holdings explorer is informational. Its uploaded exposure result does not feed a trade or review gate until the provenance and historical availability are validated. The QQQ/ONEQ/VUG growth-fund monitoring scope is a policy proxy, not a measured Amazon look-through exposure.

For a partial file, known issuer exposure is a lower bound. A conservative upper bound assigns all unreported portfolio weight to that issuer. The display must state coverage and identify these as bounds, not as estimates. Even a complete uploaded file requires source verification.

## Scope discipline

Do not add unsourced market-news summaries, an unexplained AI confidence score, automatic trading, a guessed Amazon-to-ETF return conversion or a price target based on the unrepaired prior DCF. Preserve a focused committee decision and make every added feature auditable.
