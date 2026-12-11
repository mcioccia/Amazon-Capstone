**AI use:** I used OpenAI Codex to help build and test the system and prepare this recording script. Purdue GenAI Studio supplied the archived evidence interpretations. The analysis and final decision are mine.

**Educational purposes only. Not financial or investment advice.**

# Video 1 — How I built the system with AI

Prepared December 10, 2026, against app version `1d086a213bed0da780bbf648f0ff6a75ca0bc23f`. This is a recording script, not a transcript or evidence that the video has been recorded. No financial inputs or results were changed to prepare it.

**Hard limit: 6:00. Aim for 5:30–5:45 including clicks.** Read only the blockquotes marked **SAY**. The click instructions, time windows and notes are not spoken. Times are rehearsal targets, not captions. Keep your face visible throughout.

## Before pressing Record

1. Open the [live local dashboard](http://localhost:8510/). Maximize your browser so the figures and tabs are readable. Record the dashboard with a webcam overlay; keep this script outside the captured area, on another screen or printed beside you.
2. If the app is not running, open PowerShell and use the commands below. Keep that terminal open. You do not need to install anything again in your existing laptop environment.

   ```powershell
   Set-Location 'C:\Users\mac10\finance-ai-work\Capstone'
   & '..\Lab_14\.venv\Scripts\python.exe' -m streamlit run app.py --server.port 8510
   ```

3. Open the sidebar with the upper-left double arrow if it is hidden. Click **Load revised mandate**. Wait until the page finishes updating and shows **Active mode: revised**. If the sidebar covers the page, close it with its upper-right double arrow. Click **Decision** and scroll the main page to the top.
4. Confirm the opening screen says **Defer allocation**, **Revise before decision use.**, coverage **0.826×**, and portfolio **No mix**. These are the correct current results.
5. Keep the API-key field blank and never reveal a key on camera. This route uses saved evidence; do not click **List my available models**, **Run evidence review**, or **Save my review note to this session** during the recording. There is no need to change the saved review text.
6. Rehearse once with a timer. Pause briefly at each transition and let the app finish updating before the next click. On a narrow window, close the sidebar before clicking a tab. Use the small right/left arrows at the ends of the tab row to reach tabs that are out of view.

## 1. Opening and ownership — 0:00–0:30

**CLICK / SHOW:** Start recording with the **Decision** page at the top. Keep the app title and the two decision cards visible. Do not change a control yet.

**SAY:**

> I used OpenAI Codex to help build the app, write tests, and prepare documentation. I used Purdue GenAI Studio to interpret the business evidence. The analysis and final decision are mine. This is an educational demonstration, not financial or investment advice.
>
> This is my Amazon Capital and Portfolio Monitor. My current decision is to continue paper research, defer allocation, and revise the system before decision use.

## 2. What I reused and connected — 0:30–1:10

**CLICK / SHOW:** Stay on **Decision**. Scroll down to **A portfolio pass is one part of the decision**. Show **Shared input: cash spending coverage** and the **What the integration changes** table beside it. Point at the coverage calculation without selecting or editing anything.

**SAY:**

> I reused my Amazon operating model from Project One and my portfolio engine from Project Two. Codex helped connect them, improve the dashboard, and add checks. I did not build a separate third system.
>
> The connection is Amazon’s operating cash flow compared with capital spending, plus its borrowing needs. When a candidate holds the designated growth-equity funds, those corporate results can require further review even if the portfolio passes. The funds are monitoring proxies; I have not measured their exact Amazon exposure.

## 3. What AI did, and what I challenged — 1:10–2:30

**CLICK / SHOW, in this order:**

1. Open the sidebar and click **Restore original base**. Wait for **Active mode: archive**. Close the sidebar if it covers the main page.
2. Click **AI review**. This temporarily shows the original inputs so the original saved review can be checked fairly. It does not replace your current mandate.
3. Scroll down to **Structure, input fingerprint and exact quotations pass. Meaning still requires your review.** and **AI assessment: insufficient evidence**. Leave that result visible for the first two spoken paragraphs.
4. For the last paragraph, scroll slightly farther to **Your evidence challenge and validation: what did you check, disagree with or correct?** Show your existing note; do not edit it. The **Original model output — retained verbatim** expander is immediately above the note if you want to point to the preserved response.

**SAY:**

> I am temporarily showing the original case to demonstrate its saved AI review. Python computes the financial numbers. The AI’s job is to interpret whether management’s spending narrative actually supports the cash-flow assumptions. That judgment cannot be established by an accounting formula alone.
>
> The first response failed the checks. It copied multiple assessment choices and supplied too few grounded claims. The prompt example was also ambiguous. Codex helped correct the prompt, and a new Purdue response passed the structural checks. The original failure stayed in the record.
>
> My challenge was that spending does not prove investment returns. I checked Amazon’s roughly two-hundred-billion-dollar spending statement, but that statement does not establish the future cash flows. The accepted original review still concludes that the evidence is insufficient. Passing the format checks does not prove the AI is right.

## 4. How I tested the build — 2:30–3:20

**CLICK / SHOW, in this order:**

1. Open the sidebar and click **Load locked $210bn inputs**. Wait for the live coverage card to update to **0.787×**. Close the sidebar if necessary.
2. Click **Locked test**. Show **More spending. Less cash cover.**, the **0.787×** coverage card, **$1.218bn** new-borrowing card and **Prediction versus observation** chart.
3. Remain on these saved results. Do not run another prediction or test during filming. The tab always shows the preserved December 6 experiment.

**SAY:**

> I also tested a specific change: starting capital spending rose from two hundred to two hundred ten billion dollars. My final prediction was committed before the run; earlier AI assistance is disclosed separately.
>
> I expected coverage between zero point seven seven and zero point eight one times. The actual result was zero point seven eight seven, with about one point two two billion dollars of borrowing in twenty twenty-seven. The accounting checks passed and the original base restored exactly.
>
> The portfolio pass in this saved experiment belongs to the old mandate, not the revised uncertainty screen.

## 5. How feedback improved the system — 3:20–4:35

**CLICK / SHOW, in this order:**

1. Open the sidebar and click **Load revised mandate**. Wait for **Active mode: revised** and portfolio **No mix**. Close the sidebar if necessary.
2. Click **Mandate & uncertainty**. Show the three cards: **3.0%**, **5.575%**, **10.0%** while reading the first paragraph.
3. Scroll down to the comparison table and horizontal bar chart for the remaining paragraphs. In the **Nominal candidate** row, point to **5.655** under net estimate and **2.098** under conservative bound. The dashed chart line is the selected target.

**SAY:**

> Feedback also exposed a weakness: my old return target came from the same historical sample used to choose the portfolio. I replaced it with a goal of three percent above inflation over five years, with no withdrawals. A ten percent drop from the portfolio’s peak pauses allocations for review; it does not guarantee a loss limit.
>
> With the retained two point five percent planning inflation assumption, the nominal hurdle is five point five seven five percent.
>
> Codex helped implement and test an uncertainty allowance using blocks of historical monthly returns. The nominal candidate estimates five point six five five percent net, but its conservative bound is only two point zero nine eight percent. No full-history mix qualifies. Shorter windows change that answer, so choosing the most favorable window would hide the instability. These are estimates, not promises.

## 6. What is verified and what remains — 4:35–5:10

**CLICK / SHOW:** Click **Evidence**. Scroll to **Completed evidence and remaining work** at the top of that tab. Show the recorded/pending evidence table. The **Fresh Capstone partner cold run** entry should still say **Pending**; do not describe an earlier Project 2 test as this Capstone test.

**SAY:**

> The build has sixty-nine passing automated tests and nine passing dashboard checks. Those are software checks, not proof of future investment performance or a substitute for an independent partner run.
>
> A fresh Capstone cold run and an AI review matched to the revised inputs remain pending. The data are archived, and their timing and source limitations remain disclosed. I am not calling those items complete.

## 7. Close with the lesson and decision — 5:10–5:40

**CLICK / SHOW:** Click **Decision** and scroll the main page to the top. End on **Defer allocation** and **Revise before decision use.** Leave the app in revised mode. Look toward your camera for the final sentence, then stop recording.

**SAY:**

> AI helped me build faster, but it also produced an answer that needed correction. My responsibility is to inspect the evidence, challenge the assumptions, and keep unfavorable results visible.
>
> I still want to pilot the research process. I would defer real funding and revise the system before decision use until the evidence, uncertainty analysis, and independent checks support moving forward.

## One-line click route

**Load revised mandate → Decision → Restore original base → AI review → Load locked $210bn inputs → Locked test → Load revised mandate → Mandate & uncertainty → Evidence → Decision.** Open the sidebar for the three named load/reset buttons; close it before switching tabs if it overlays the page.

## If the screen differs during rehearsal

| What you see | What to do before recording |
| --- | --- |
| Clicking a tab seems to do nothing | Close the sidebar if it overlays the content, then click the tab again. Wait for the current calculation to finish. |
| Original AI review still says it belongs to different inputs | Open the sidebar, click **Restore original base**, and wait for **Active mode: archive**. Then return to **AI review**. Do not change the response or remove a guard. |
| Portfolio shows 7.498% at the end | You are still in the original case. Click **Load revised mandate**, wait, then select **Decision**. The current full-history result is **No mix**. |
| Review API asks for a key | No live call is needed for this video. Show the saved response; do not reveal or paste a key while recording. |
| Numbers differ from this guide | Stop and compare the selected inputs and saved output before filming. Do not read this script over conflicting results. |
| Timed rehearsal exceeds 5:45 | Keep the exact script but rehearse the clicks and reduce navigation pauses. Do not speed through finance terms or omit the opening disclosures. If it still runs long, shorten the script before making the final take. |

## After recording

- Confirm the actual duration is **no more than 6:00**, the opening disclosures are audible and your face stays visible.
- Upload **Public or Unlisted** to YouTube, never Private. Use a title such as **Amazon Capstone — Video 1: Building with AI**.
- Export the actual recording captions/SRT. Correct the transcript to what you actually said; identify substantive spoken errors as corrections rather than silently replacing them with the script. This file is not the final transcript.
- Enable corrected captions on YouTube, retain the transcript in the repository, and provide the video link for the manifest. A script and recording plan do not mark the video completed.

## Evidence used to prepare this script

- [Capstone directions supplied in this chat and course page](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md): Video 1 explains the build with AI; maximum six minutes; face visible and transcripts enabled.
- [Actual AI failure, correction and Matt's challenge](ai-review-challenge.md).
- [Independent source check](independent-source-check.md).
- [Locked prediction and comparison](locked-changed-input.md) and [authorship clarification](prediction-authorship-clarification.md).
- [Approved mandate](mandate.md), [uncertainty study](uncertainty-analysis.md), [decision memo](decision-memo.md), [automated UI checks](../outputs/mandate-2026-12-10/ui-checks.json) and [unit-test results](../outputs/test-output.txt).

The script uses the saved figures and actual interface labels. It does not claim a new AI call, partner review, updated market data, or recording has occurred.
