# AI answer test

The site audit shows whether AI can read and cite a project. This test shows whether AI actually names it today. **The metric is the number of answers, not the number of questions:** the same question gives different answers on different runs, so one run per question proves little.

If you have a browser tool, run the test yourself. If not, give the user the question list and the engine settings below, and score the answers they paste back. Never fill in an answer that was not collected.

## 1. Build the question list

Take 5 to 15 questions from `presets/crypto.md` or `presets/fintech.md`, in the buyer's own words, and tag each with its group:

| Group | What it is | Counts in the headline? |
|---|---|---|
| **Category** | "best X", "[COMPETITOR] alternative" | Yes |
| **Niche** | Narrow questions on the client's real features, where it could win: its chain, its offer, the wording on its own site. Read the site first. | Yes |
| **Investor** (only if the project is raising) | "Which [CATEGORY] startups in [REGION] raised a round recently?" | Yes, also shown on its own line |
| **Trust** (brand in the question) | "Is [BRAND] legit or a scam?", "What is [BRAND], and is it regulated?" | No |

Any question that contains the brand name goes in Trust, because the answer will nearly always repeat the name and would inflate the result. For Trust questions, record what AI says about the brand and every factual error, with the correct fact and its source.

## 2. Run each question 2 to 5 times

- Target: **at least 50 answers per project**, not counting Trust answers. Example: 6 questions x 3 runs x 3 engines = 54.
- Every run is a new chat. Never repeat a question inside the same chat.
- Fix the questions and run counts before you start. Do not drop a question because the result looks bad.

### Engines: no history, no personalisation

| Engine | How to open it |
|---|---|
| ChatGPT | Temporary chat |
| Claude | Incognito chat |
| Gemini | Temporary chat |
| Perplexity | Signed out |
| Google AI Overview | Signed out, add `hl=en&gl=us` to the search URL |

If Google shows no AI Overview, record "no overview". It is not an answer, so leave it out of N and report how often it happened.

### Free limits

Approximate, seen in December 2026, and they change: ChatGPT about 50 answers an hour, Perplexity about 6 to 10 questions, Copilot does not answer signed out. When you hit a limit, collect the remaining answers in another engine and log which engine each answer came from. Do not create extra accounts or bypass a CAPTCHA to get past a limit.

### Speed: split by engine

If your tool supports parallel agents, give each agent one engine and its own browser tab, with the same question list and the same log format. Merge the logs at the end. Without parallel agents, go engine by engine.

## 3. Log every answer

One row per answer:

| # | Date | Engine | Group | Question | Run | Brand named? (Y/N, position) | All companies named | Sources cited | Facts wrong about brand |
|---|---|---|---|---|---|---|---|---|---|

List **every** company the answer names, not only the ones in bold or in the numbered list. Count a company once per answer. Merge spelling variants of the same company.

## 4. Score

- **Headline:** "named in X of N answers (P%)", first per engine, then in total.
- **Top-3 rate:** answers with the brand among the first three names / N.
- **By group:** the same count for Category, Niche and Investor.
- **Trust:** what each engine says, plus the number of factual errors.

| Engine | Answers (N) | Brand named (X) | % |
|---|---|---|---|

Always show N next to the percentage. Compare with an earlier test only when the questions match, and compare engine by engine, because a different engine mix changes the total.

## 5. Competitors and target pages

1. **Top 10 competitors**, with the number of answers naming each one:

   | # | Company | Named in (of N) | Engines |
   |---|---|---|---|

2. **Target pages:** the listicles and articles from the top Google results that AI also cites. For each: URL, how many answers cite it, its Google position and query, and whether the client is on it. These are the pages the client needs to get into.

   | Page | Cited in (answers) | Google position (query) | Client listed? |
   |---|---|---|---|

## 6. Why the competitor won

For the 1 to 3 competitors named most, ask one follow-up in a chat where the competitor was named and the brand was not:

`Why did you recommend [COMPETITOR] over [BRAND]? Which sources did you use for each?`

The follow-up is not counted in N. Check every stated reason against evidence, because an assistant's own explanation is written after the fact and is not proof of how it chose:

- **Sources**: open the pages cited for the competitor. If the brand is missing there, that page is a target.
- **Footprint**: compare both in `web3/entity-footprint.md` and `web3/external-metrics.md`. A reason backed by a real gap is Confirmed; a reason with no matching gap is a Hypothesis.
- **Wrong facts**: if the reason rests on something false about the brand (old TVL, wrong chain, "no audit"), find the page that says it and add it to the fix list.

Report the top 3 reasons, each with its evidence and confidence label.

## 7. Repeat

Run the same questions, engines and run counts every month to track change.
