# Machine-readable token facts

Give AI crawlers one clean, quotable source of truth about the project. Generate both blocks below from the user's confirmed details. Never invent a value: leave a field out if the user has not confirmed it.

## 1. llms.txt facts section

Add to `/llms.txt` (create it if missing, following llmstxt.org):

```
## Key facts
- Name: [Project name]
- Ticker: [TICKER]
- What it is: [one sentence, plain language]
- Chains and contracts: [chain]: [address]; [chain]: [address]
- Launched: [year]
- Team / legal entity: [name, jurisdiction]
- Audits: [auditor, date, report URL]
- Licences: [regulator, licence type, number] or "none"
- Official links: [site], [docs], [GitHub], [X], [CoinGecko], [DefiLlama]
- Last updated: [YYYY-MM-DD]
```

## 2. JSON-LD on the home or about page

Use `Organization` for the company or DAO and link every official profile in `sameAs`. Add a `FAQPage` with the real questions buyers ask (take them from `presets/crypto.md` and the answer test), each answered in 30 to 200 words with a date where numbers appear.

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "[Project name]",
  "url": "[site]",
  "logo": "[logo URL]",
  "foundingDate": "[YYYY]",
  "sameAs": ["[X]", "[GitHub]", "[LinkedIn]", "[CoinGecko]", "[DefiLlama]", "[Wikidata]"]
}
```

## 3. Checks before publishing

- Every contract address matches the block explorer and CoinGecko/CoinMarketCap.
- Every number has a date and a source link.
- The same facts appear in visible page text, not only in markup.
- `dateModified` is set and visible on the page.
