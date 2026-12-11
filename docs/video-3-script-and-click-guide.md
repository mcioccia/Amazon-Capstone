**AI use:** I used OpenAI Codex to help build and test the system and prepare this recording script. Purdue GenAI Studio supplied the archived evidence interpretations. The analysis and final decision are mine.

**Educational purposes only. Not financial or investment advice.**

# Video 3 — Committee presentation: the action and the system decision

Prepared December 10, 2026, using the current decision memo, revised mandate and saved results, against app version `1d086a213bed0da780bbf648f0ff6a75ca0bc23f`. This is a recording script, not a transcript or evidence that the video has been recorded. No model inputs, archived predictions or financial results were changed to prepare it.

**Hard limit: 8:00. Aim for 7:00–7:40 including clicks.** Read only the **SAY** blockquotes. All other text is guidance for you, not narration. Keep your face visible throughout. The video must open with the actual app running; do not start with a slide or this document.

## Set up before recording

1. Open the [live dashboard](http://localhost:8510/) and maximize your browser. Keep the script outside the recorded area, on another screen or printed beside you. Put your webcam overlay where it does not cover the metrics, table or navigation tabs.
2. If the app is not running, open PowerShell and use:

   ```powershell
   Set-Location 'C:\Users\mac10\finance-ai-work\Capstone'
   & '..\Lab_14\.venv\Scripts\python.exe' -m streamlit run app.py --server.port 8510
   ```

3. Open the sidebar using the upper-left double arrow if needed. Click **Load revised mandate** and wait for **Active mode: revised**. Close the sidebar if it covers the page. Click the **Decision** tab and scroll the main page to the top.
4. Check the opening cards: **Defer allocation**, **Revise before decision use.**, **0.826×** cash coverage and **No mix**. This is the correct current case.
5. The **sidebar buttons** select inputs. The **horizontal tabs** select what you see. **Load locked $210bn inputs does not open the Locked test tab.** You must click both when the directions below say to do so. The tab row is beneath the four live-model metrics.
6. Keep API credentials offscreen and do not run a new AI call. Do not enter example values as actual paper NAV. Use only the named load/reset buttons during this route; do not lower the target to create a passing allocation.
7. Rehearse with a timer. Pause briefly for recalculation. If the sidebar covers a tab or chart, close it first. Use the arrows at the ends of the tab row to reveal a hidden tab. You can scroll while speaking, but do not read the click instructions aloud.

## 1. Open live and give the committee your decision — 0:00–0:45

**CLICK / SHOW:** Press Record with **Decision** already open. Keep the app title and both decision cards visible while speaking. Your live demonstration continues immediately in section 2.

**SAY:**

> I used OpenAI Codex to help build and test this system and prepare documentation. I used Purdue GenAI Studio to interpret the business evidence. The analysis and final decision are mine. This is an educational demonstration, not financial or investment advice.
>
> My recommendation has two parts: continue paper research and defer allocation; revise the system before decision use. I am asking the committee to permit further research, not real funding. I will show why, starting in the live app.

## 2. Demonstrate the spending stress live — 0:45–2:00

**SHOW FIRST:** Stay on **Decision** and scroll just enough to display **Cash spending coverage: 0.826×**. Read this paragraph before changing inputs.

**SAY:**

> At two hundred billion dollars of modeled spending, Amazon’s operating cash flow covers about eighty-three percent of that spending. Now I am loading the preserved two-hundred-ten-billion-dollar test under its original portfolio rules.

**NOW CLICK, in this order:**

1. Open the sidebar and click **Load locked $210bn inputs**. Wait for **Active mode: archive** and coverage **0.787×**. Close the sidebar if it overlaps the page. Point to the changed coverage card as you begin the next paragraph.
2. Click the **Locked test** tab — the **third tab from the left**, between **Mandate & uncertainty** and **Amazon cash**. Confirm the heading **More spending. Less cash cover.** If you still see **A portfolio pass is one part of the decision**, you are on **Decision**, not **Locked test**.
3. Show the **$1.218bn** borrowing metric and **Prediction versus observation** chart for the rest of this narration. No need to open the cash-bridge or accounting expanders for this committee video.

**SAY:**

> Coverage falls to zero point seven eight seven times. In twenty twenty-seven, the model needs about one point two two billion dollars of borrowing to maintain its cash floor. That is assumed financing, not a lender commitment.
>
> My prediction was committed before the test, and the result falls inside my range. The accounting checks pass. But matching a prediction does not make the investment attractive. Higher spending increases cash pressure, while the spending plan alone does not prove future returns. This saved test uses the older portfolio mandate; I am restoring the current one next.

## 3. State the mandate you are defending — 2:00–2:50

**CLICK / SHOW:** Open the sidebar, click **Load revised mandate**, and wait for **Active mode: revised** and **No mix**. Close the sidebar. Click **Mandate & uncertainty** — the **second tab**. Show **A goal first. An uncertainty test second.** and the three cards **3.0%**, **5.575%**, **10.0%**.

**SAY:**

> The mandate seeks three percent annual growth above inflation over five years, with no withdrawals. Using the labelled two point five percent planning inflation assumption gives a nominal hurdle of five point five seven five percent. That inflation assumption is not a promise.
>
> The portfolio must also respect the ten percent estimated annual volatility ceiling and the BIL reserve rule. A separate ten percent drop from the portfolio’s peak pauses allocations and discretionary rebalancing for review. Neither rule guarantees a maximum loss.

## 4. Compare the alternatives and explain why none is approved — 2:50–3:55

**CLICK / SHOW:** Stay on **Mandate & uncertainty**. Scroll down to the comparison table and the paired horizontal bars. Point to **Equal weight**, **Inverse volatility**, then **Nominal candidate** as each is discussed. Keep the dashed target line visible if possible. You are showing the current uncertainty table, not the old archive’s portfolio pass.

**SAY:**

> Equal weight exceeds the volatility ceiling. Inverse volatility falls below the return target. The nominal constrained candidate looks better: roughly five point six six percent net return and four point one eight percent volatility.
>
> However, its conservative net estimate is only about two point one percent, below the hurdle. Once uncertainty in the estimated returns is included, no full-history mix qualifies. That is why the app says no mix, even though the ordinary search finds thousands of passing combinations.
>
> I am not asking the committee to fund the nominal candidate or switch into a baseline that fails. No real-money allocation is authorized. The candidate remains a research comparison.

## 5. Show what could undermine the attractive estimate — 3:55–4:40

**CLICK / SHOW:** Scroll down on the same tab and open **Saved target, window and method stresses · revised base**. It sits below **Your 10% drawdown rule**. Point to the **Window 48 months** and **Window 36 months** rows, then **Revised base**. These are saved sensitivity results; this step does not create a new prediction record.

**SAY:**

> The result depends on the estimation window. Shorter windows produce qualifying replacement portfolios, but the original nominal candidate fails the uncertainty screen in every tested case. A different winner is not proof that the first allocation survived.
>
> Choosing only the favorable window would hide that instability. The uncertainty method is approximate and based on limited historical data. It does not guarantee future returns. I would need stability across reasonable assumptions and fresh evidence before asking to move beyond research.

## 6. Explain why the corporate evidence also matters — 4:40–5:45

**CLICK / SHOW, in this order:**

1. Click **Decision**. Scroll to **A portfolio pass is one part of the decision**, then **Shared input: cash spending coverage** and **What the integration changes**. Keep these visible for the first paragraph.
2. Click **AI review** for the second paragraph. Show its top warning: **The archived review is retained, but does not pass acceptance for these inputs.** This is expected in the revised case. Do not click **Restore original base**, enter an API key or run a new review here.
3. Stay on that warning for the last paragraph. The earlier assessment is being described as archived evidence, not as a review accepted for today’s inputs.

**SAY:**

> The system connects Amazon’s cash coverage and borrowing to the portfolio review. When a candidate holds the designated growth-equity funds, cash pressure or unresolved evidence can require review even if the portfolio passes. Those funds are monitoring proxies; I have not measured their exact Amazon exposure.
>
> I checked Amazon’s company-wide spending statement. It confirms management’s plan, not the return on that investment. The earlier Purdue review also found insufficient evidence. My challenge was that more spending does not automatically mean more future cash.
>
> Code checks citations and input identity, but I still have to judge the interpretation. The revised inputs invalidate the older review, so a new matched review remains necessary.

## 7. Be clear about what the evidence cannot establish — 5:45–6:35

**CLICK / SHOW:** Click **Evidence**. Show **Completed evidence and remaining work**, then scroll slightly to **A dated, inspectable record**. Keep the actual statuses and source ledger visible; do not change any status or describe pending work as completed.

**SAY:**

> This is a historical research system. Amazon’s information cutoff is in February, while fund prices end in September. These are not one current investment snapshot. The system cannot establish Amazon’s current fair value, the payoff from AI spending, or a guaranteed loss limit.
>
> Automated tests support the calculations, but they do not replace independent reproduction. A fresh Capstone cold run, an updated evidence review and unresolved source issues still need attention. Those limits are part of my recommendation, not details to hide behind a passing test count.

## 8. End with the committee ask and reversal conditions — 6:35–7:40

**CLICK / SHOW, in this order:**

1. Click **Mandate & uncertainty** and scroll to **Your 10% drawdown rule**. Show **NOT OBSERVED** while reading the first paragraph.
2. Click **Decision** and scroll to the top for the last two paragraphs. Finish with **Defer allocation** and **Revise before decision use.** visible together. Stay in **Active mode: revised**; do not finish on the archive.

**SAY:**

> No actual paper portfolio value has been supplied, so drawdown is not observed. Once monitoring begins, a ten percent decline from the peak requires a pause and review. An accounting failure, no qualifying mix, cash coverage below one, borrowing pressure or unresolved evidence also prevents progression under the applicable review rules.
>
> Before funding, I would require aligned current sources, stronger evidence connecting spending to cash generation, credible financing, stability across reasonable estimates and independent reproduction. A passing portfolio must still clear the corporate and evidence review.
>
> My committee ask is permission to continue paper research only. Defer allocation and revise the system before decision use. I would reconsider that position when the evidence and validation support the decision together. Thank you.

## Recording reference — not spoken

### The route in one line

**Decision, revised** → **Load locked $210bn inputs** → **Locked test** → **Load revised mandate** → **Mandate & uncertainty** → **Decision** → **AI review** → **Evidence** → **Mandate & uncertainty** → **Decision, revised**.

### Numbers to pronounce carefully

| Screen value | Say | Meaning |
| --- | --- | --- |
| 5.575% | “five point five seven five percent” | Exact nominal planning hurdle; not 5.75%. |
| 0.787× | “zero point seven eight seven times” | Locked test cash coverage; not 0.0787×. |
| $1.218bn | “about one point two two billion dollars” | Modeled borrowing in 2027, rounded for speech. |
| 5.655% | “roughly five point six six percent” | Nominal candidate’s net estimate, rounded. |
| 4.182% | “four point one eight percent” | Nominal candidate’s estimated annual volatility, rounded. |
| 2.098% | “about two point one percent” | Conservative net bound, rounded; not a realized-return floor. |
| 10% | “ten percent” | Volatility ceiling and drawdown trigger are different measures despite the same percentage. |

The current nominal research candidate is **80% BIL, 10% ONEQ and 10% VUG**, zero in the other funds. It **fails** the uncertainty screen and is not an authorized allocation. The full-history search has **3,665** nominally qualifying mixes and **zero** after uncertainty. The old archived 15/5/15/65 allocation and 7.498% estimate are not the current recommendation.

The sidebar’s **Load locked $210bn inputs** button restores the entire original test context, including its old target. Its live portfolio headline therefore cannot be compared with the revised mandate as if only capex changed. The preserved experiment itself isolated capex while holding all other independent inputs fixed, and the narration identifies that archive before showing it.

### If a section seems missing

- **Locked test is a tab, not the sidebar load button.** After loading the test, click the third tab. Look for **More spending. Less cash cover.**
- The current comparison table and saved window cases are inside **Mandate & uncertainty**, not **Portfolio** or **Stress lab**.
- The AI rejection warning in the revised case demonstrates that the old review is not accepted for changed inputs. It is not permission to claim that a new review has been completed.
- **NOT APPLICABLE** on an Amazon-specific rule means no monitored equity allocation is selected; it does not mean the evidence concern is resolved. A failed portfolio mandate still blocks progression.
- If a click does nothing, close the overlaying sidebar and try the tab again. Do not change financial assumptions to make the screen resemble the script.

### Evidence behind the presentation

- [Current decision memo](decision-memo.md) and [revised mandate](mandate.md): the approved goal, current two-part recommendation, conditions and committee ask.
- [Current visible output](../outputs/mandate-2026-12-10/visible-result.md) and [uncertainty analysis](uncertainty-analysis.md): baselines, nominal candidate, uncertainty failure and window dependence. The lower bound is approximate and concerns the estimated mean, not next year’s realized return.
- [Locked prediction and result](locked-changed-input.md), [saved comparison](../outputs/capex-210bn-2026-12-06/comparison.md), and [pre-run commit](https://github.com/mcioccia/Amazon-Capstone/commit/213c92e80136565b0fe0437adb4261401ab47ba1): prediction chronology, coverage, borrowing and original-mandate boundary.
- [Independent source check](independent-source-check.md), [data and reuse](data-and-reuse.md), and [AI challenge](ai-review-challenge.md): spending-plan evidence, limits, reuse and what the earlier AI review established.
- [Validation and AI use](validation-and-ai-use.md) and [manifest](manifest.md): recorded evidence and remaining work. This script does not complete a cold run, new AI review or video-access check.

The app reuses the Amazon Project 1 operating model and Project 2 portfolio engine. Its financial amounts are modeled USD billions on screen. No share-price valuation or live trade is produced. No new policy, allocation approval or data refresh is implied by this presentation.

## After recording

1. Confirm the actual duration is **8:00 or less**. Your face should remain visible, the opening must show the live app, and the closing must show the revised decision. Check that the load-button demonstration and return to revised mode are visible.
2. Upload to YouTube as **Unlisted or Public**, not Private. Suggested title: **Amazon Capstone — Video 3: Committee Presentation**.
3. Send the video link and exported SRT/captions. Correct the transcript against what you actually said. A script is not a substitute for a transcript, and changing captions does not repair a spoken numerical error.
4. Publish a selectable YouTube caption track after checking timing. Update the manifest with the real duration, timestamp index, video link and signed-out access check. This document is saved locally; the recording, transcript and uploads are not marked complete.
