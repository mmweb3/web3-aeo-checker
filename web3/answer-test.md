# AI answer test

The site audit shows whether AI can read and cite a project. This test shows whether AI actually names it today. Claude cannot query other assistants for the user, so this is a guided manual test that Claude scores.

## Steps

1. Build the question list: take `presets/crypto.md` (or `presets/fintech.md`), replace [BRAND], [TOKEN] and [COMPETITOR], and keep 10 to 15 questions buyers would really ask.
2. The user asks each question in ChatGPT, Perplexity, Gemini and Claude (fresh chat, no memory, web search on where available) and pastes the answers back.
3. For each answer, record in the table below.
4. Claude summarises: share of answers naming the brand, the competitors named most, and the sources cited most often. Those cited sources are the first outreach and listing targets.
5. Repeat monthly with the same questions to track change.

## Table

| # | Question | Assistant | Brand named? (Y/N, position) | Competitors named | Sources cited | Facts wrong about brand |
|---|---|---|---|---|---|---|

## Scoring

- Mention rate = answers naming the brand / total answers
- Top-3 rate = answers with the brand in the first three names / total answers
- Accuracy issues = count of wrong facts about the brand (fees, licences, chains, safety)

Report these three numbers with the date of the test. Do not compare against tests that used different questions.
