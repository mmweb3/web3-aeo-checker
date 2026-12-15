# Web3 entity footprint check

AI assistants answer crypto questions from what they can find and cross-check about a project. For crypto, a lot of that sits on third-party data sites, not only on the project's own website. This check finds gaps and contradictions in that footprint.

Use it for any exchange, wallet, token, DeFi protocol, L1/L2 chain or infra project.

## Inputs

- Project name, ticker (if any), main site URL
- Chains and contract addresses (if a token exists)
- Up to 3 competitors

## Step 1: Presence

For each surface, record: listed (yes/no), URL, and whether the name, ticker, logo and site link match the project's own site.

| Surface | Applies to | What to check |
|---|---|---|
| CoinGecko | tokens, exchanges | Listing exists, description current, links correct, contract addresses match |
| CoinMarketCap | tokens, exchanges | Same as above |
| DefiLlama | DeFi, chains, bridges | Protocol page exists, TVL tracked, category correct |
| L2BEAT | L2s, rollups | Listed, stage shown, risk notes current |
| Token Terminal / Messari / Dune | protocols with revenue or users | Profile or public dashboard exists |
| Block explorer (Etherscan, Solscan, etc.) | tokens | Contract verified, token info (logo, site, socials) submitted |
| GitHub organisation | all | Public org, linked from site, recent activity |
| Docs site | all | Public, crawlable, not behind JavaScript-only rendering |
| Security audits | protocols, wallets | Reports public, linked from site with auditor name and date |
| Wikipedia / Wikidata | larger projects | Entry exists; for smaller ones, Wikidata item is the realistic target |
| Crunchbase, LinkedIn company page | companies | Exist, same name and site URL |
| X (Twitter), Discord, Telegram | all | Official handles linked from site and from data sites |

## Step 2: Consistency

Contradictions make AI hedge or skip a project. Flag every mismatch across the surfaces above in:

- Project name spelling and ticker
- Contract addresses per chain
- Official site URL and social handles
- Founding year, team or company name, headquarters or jurisdiction
- Key numbers quoted on the site (TVL, users, volume) versus the data sites. Site numbers should be dated and sourced, or removed.

## Step 3: Trust signals

AI answers to "is [BRAND] safe?" lean on visible trust evidence. Check that the site states, with links:

- Licences or registrations and the regulator (for EU service providers: MiCA authorisation status)
- Audit reports and bug bounty programme
- Proof of reserves (exchanges, custodians)
- Team or legal entity behind the project
- Incident history and how it was handled, if any

## Output

A table per surface (present / missing / inconsistent) and a ranked fix list. Label every finding Confirmed (seen directly), Likely or Hypothesis, as in the main skill.
