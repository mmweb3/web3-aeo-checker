---
name: audit
description: "Run a full GEO audit on a URL. Computes 0-100 composite score across Technical/Citability/Schema/Entity vectors. Returns confidence-labeled findings. Use when the user asks to audit, check, diagnose, or score a website's AI search visibility."
---

# audit — sub-skill

Diagnose a URL's AI search visibility. Returns a 0–100 composite GEO Score with ranked, confidence-labeled findings.

## When to invoke
- "Audit https://example.com"
- "Run a GEO audit on my site"
- "Why isn't my site cited by ChatGPT?"
- "Check my AI search visibility"

## Inputs
- `--url <URL>` (required) — single page audit
- `--sitemap <URL>` (alt) — batch up to 100 pages
- `--profile [default|saas|ecommerce|publisher|local|agency|devtools|academic]`
- `--format [terminal|markdown|json]`

## Outputs
- Composite GEO Score (0-100) with band classification (Excellent/Good/Foundation/Critical)
- Per-vector breakdown
- Ranked findings with severity × confidence × projected impact
- Recommended fix command for each finding

## Always include
External metrics and site check, without asking the user: Ahrefs DR (client and 1 or 2 top competitors), PageSpeed mobile, SimilarWeb, text without JavaScript, robots.txt, sitemap, llms.txt, schema, Google index. Method: `../web3-aeo-checker/web3/external-metrics.md`. The Python CLI does not collect Ahrefs, PageSpeed, SimilarWeb or Google index data; use a browser or web fetch.

## Run
Run these checks with web fetch and the rules in this skill. The Python CLI collectors live in the full repo: https://github.com/mmweb3/web3-aeo-checker

## Implementation

