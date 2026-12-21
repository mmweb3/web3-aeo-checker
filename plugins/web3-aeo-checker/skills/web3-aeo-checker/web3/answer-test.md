# AI answer test

The site audit shows whether AI can read and cite a project. This test shows whether AI actually names it today. Claude cannot query other assistants for the user, so this is a guided manual test that Claude scores.

## Steps

1. Build the question list: take `presets/crypto.md` (or `presets/fintech.md`), replace [BRAND], [TOKEN] and [COMPETITOR], and keep 10 to 15 questions buyers would really ask.
2. The user asks each question in ChatGPT, Perplexity, Gemini and Claude (fresh chat, no memory, web search on where available) and pastes the answers back.
3. For each answer, record in the table below.
4. **Why the competitor won.** For each answer where a competitor is named and the brand is not (or ranks lower), the user asks one follow-up in the same chat and pastes it back:
   `Why did you recommend [COMPETITOR] over [BRAND]? Which sources did you use for each?`
5. Claude checks every stated reason against evidence, because an assistant's own explanation is written after the fact and is not proof of how it chose:
   - **Sources**: open the pages the assistant cited for the competitor. Does the brand appear there? If not, that page is a target.
   - **Footprint**: compare the competitor and the brand in `web3/entity-footprint.md` (listings, TVL or volume on data sites, audits, licences, docs). A reason backed by a real gap is labelled Confirmed; a reason with no matching gap is labelled Hypothesis.
   - **Wrong facts**: if the reason rests on something false about the brand (old TVL, wrong chain, "no audit"), find the page that says it and add it to the fix list.
6. Claude summarises: share of answers naming the brand, the competitors named most, the sources cited most often, and the top 3 reasons competitors win, each with its evidence and confidence label. Those cited sources and gaps are the first outreach, listing and content targets.
7. Repeat monthly with the same questions to track change.

## Table

| # | Question | Assistant | Brand named? (Y/N, position) | Competitors named | Sources cited | Facts wrong about brand | Why competitor won (stated) | Evidence found | Confidence |
|---|---|---|---|---|---|---|---|---|---|

## Scoring

- Mention rate = answers naming the brand / total answers
- Top-3 rate = answers with the brand in the first three names / total answers
- Accuracy issues = count of wrong facts about the brand (fees, licences, chains, safety)
- Win reasons = the 3 most common reasons competitors are chosen, each with the gap that backs it (or "Hypothesis" when no gap was found)

Report these three numbers with the date of the test. Do not compare against tests that used different questions.
