# External metrics and site check

Required in **every** audit, for any type of project. Collect all of it without asking the user whether they want it. Record the source and the date next to each number.

If a tool has no data, write "no data". If it could not be opened (login, CAPTCHA, no browser), write "not checked" and why. Never estimate a number.

## 1. Ahrefs Domain Rating

Free tool: [Website Authority Checker](https://ahrefs.com/website-authority-checker). Check the client and the 1 or 2 competitors named most in the AI answer test.

| Site | DR | Backlinks | Linking websites | Date |
|---|---|---|---|---|

## 2. PageSpeed Insights, mobile

[pagespeed.web.dev](https://pagespeed.web.dev/), Mobile tab, client's home page.

| Performance | Accessibility | Best Practices | SEO | Agentic Browsing | Date |
|---|---|---|---|---|---|

Copy each score as shown. If a category is not shown, write "not shown". Add Core Web Vitals (LCP, INP, CLS) only when the page has real-user data; otherwise write "no real-user data". Do not present lab values as Core Web Vitals.

## 3. SimilarWeb

[similarweb.com](https://www.similarweb.com/): the client's visits for each of the last 3 months. Small sites often have none: write "no data".

## 4. Site check

| Check | How | Record |
|---|---|---|
| Text without JavaScript | Fetch the raw HTML, remove scripts, styles and tags, count words | Word count. Near zero means AI crawlers that do not run JavaScript see an empty page |
| robots.txt | Open `/robots.txt` | Open or closed, for all bots and for AI bots by name (GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended) |
| Sitemap | URL from robots.txt, or `/sitemap.xml`; follow sitemap index files | Number of URLs |
| llms.txt | Open `/llms.txt` | Present or missing. A 200 that returns the HTML home page counts as missing |
| Schema | JSON-LD in the raw HTML | Types found |
| Google index | Search `site:domain` | Approximate number of results; label it approximate |

Word count, run from the root of the [full repo](https://github.com/mmweb3/web3-aeo-checker):

```bash
python3 scripts/word_count.py https://example.com
```

## Output

These tables, plus every gap that matters in the ranked fix list. Label findings Confirmed when seen directly.
