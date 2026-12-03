**AI use:** OpenAI Codex inspected and adapted the prior projects and prepared this record. Student verification remains separately identified.

**Education only. Not financial or investment advice.**

# Data, timing and reuse

## Corporate inputs

Amazon FY2025 financial statements are from the [Form 10-K](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm). The operating assumptions were copied from Project 1, with its February 6, 2026 information cutoff. The [February earnings release](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/) supplies the company-wide investment outlook. No later guidance is represented as incorporated.

Assistant checked the source pages on December 2. The following filing arithmetic is reconciled in code:

| FY2025 item | USD millions | Locator |
| --- | ---: | --- |
| Operating cash flow | 139,514 | Consolidated cash flow statement |
| Gross purchases of property and equipment | 131,819 | Consolidated cash flow statement |
| Sale proceeds and incentives | 3,499 | Consolidated cash flow statement |
| Net cash capital spending | 128,320 | Non-GAAP free cash flow reconciliation |
| Reported free cash flow | 11,194 | Non-GAAP free cash flow reconciliation |

Net spending = gross purchases minus proceeds. Reported free cash flow = operating cash flow minus net spending. The model's cash-after-capex measure uses forecast gross cash spending and assumes no sale proceeds; its economic FCFF additionally treats stock compensation as a cost and includes finance-lease investment. These are different measures.

The source wording supports company-wide investment, including infrastructure and fulfillment. The app cannot classify every dollar as AI spending. The cash interpretation of the outlook, capex fade, useful lives and AWS capacity response remain analyst assumptions inherited from Project 1.

**Student source check recorded December 3:** Matt supplied a screenshot of the company-wide capital-spending outlook, confirmed its amount matches the model, and explained why it does not prove investment returns. His exact approved paragraph and unaltered image are saved in [the source-check record](independent-source-check.md). AI assistance and screenshot limitations are disclosed there. This does not claim that he separately verified every historical filing number above.

## Portfolio inputs and vintage

The six funds are QQQ, ONEQ, VUG, BIL, IEF and LQD. The frozen Yahoo adjusted-price history has 60 month-end prices, October 2021 through September 2026, yielding 59 monthly returns. Download dates, exact provider links and hashes are in [the copied ledger](../data/portfolio-source-ledger.json). CPIAUCSL uses the latest eligible archived ALFRED vintage, with the same-vintage twelve-month comparison. The saved portfolio exercise has an October 30 cutoff. The mandate was adopted later: it is not evidence of a strategy operating on that historical date.

No common live information date has been established. The prototype displays the February corporate snapshot and September price endpoint separately. A current decision requires refreshed sources and an explicit decision cutoff.

## Attribution

| Prior work | Archived original | Adaptation used |
| --- | --- | --- |
| [Amazon Project 1](https://github.com/mcioccia/AMAZON-PROJECT-1-) | `reused/project1/model.py`, `inputs.json` | `corporate.py`: same operating and accounting links, valuation removed from execution |
| [Project 2](https://github.com/mcioccia/Amazon-Project-2) | `reused/project2/analysis.py`, `portfolio.py` | `allocation.py`, `portfolio.py`: same portfolio math and vintage logic, ledger filename changed |
| New capstone work | No prior artifact | `monitor.py`, `ai_review.py`, `app.py`, integrated checks and records |

The [reuse ledger](../data/reuse-ledger.json) records source paths and SHA-256 hashes of the copied originals. Frozen raw files remain byte-for-byte copies, with disclosure recorded here and in the ledger. No files in the submitted projects were edited.

## Material connection

```mermaid
flowchart LR
    A[Amazon filing and assumptions] --> B[Linked operating statements]
    B --> C[Cash coverage and new borrowing]
    E[Management evidence] --> F[Generative AI interpretation]
    B --> F
    F --> G[Citation and input guards plus human challenge]
    H[Fund prices and CPI vintage] --> I[Portfolio mandate and search]
    C --> J[Combined committee review gate]
    G --> J
    I --> J
    J --> K[Paper-pilot action and separate system decision]
```

No Amazon growth assumption is added directly to an ETF's expected return. The transferred corporate inputs change the review status, not a fabricated fund return.
