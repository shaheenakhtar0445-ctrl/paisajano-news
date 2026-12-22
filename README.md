# paisajano-news

Daily "Banking Today" feed for [paisajano.com](https://paisajano.com). The site reads `news.json` from this repo on every page load.

## How the daily update works

A scheduled task updates `news.json` every morning (about 7:40 AM IST):

1. Reads the latest banking news from:
   - Business Standard (banking and finance sections)
   - The Hindu (business: banking and economy)
   - RBI press releases and notifications (rbi.org.in)
   - Ministry of Finance (PIB)
   - Economic Times BFSI and Indian Banks' Association, as backup sources
2. Picks the 6 most important stories of the last 1–2 days for ordinary savers and borrowers:
   - Prefers RBI rules, repo and deposit/loan rate changes, customer-facing rule changes (KYC, UPI, cheques, charges, deposit insurance), government schemes and major bank events.
   - Skips share-price moves, corporate gossip and rumours.
3. Writes each story in its own words, in English and Hindi, with a "what it means for you" line and a link to the source. It never copies article text.
4. Runs `python3 validate.py` and pushes only if the check passes.

## news.json format

```json
{
  "updated": "22 Dec 2026",
  "items": [
    {
      "d": "18 Dec 2026",
      "src": "RBI / Business Standard",
      "url": "https://...",
      "en": { "h": "Headline", "s": "Two-sentence summary.", "why": "What it means for you." },
      "hi": { "h": "शीर्षक", "s": "दो वाक्य का सार।", "why": "आप पर असर।" }
    }
  ]
}
```

Keep 3–12 items, newest first. Every `url` must use https. The text is plain, with no HTML.
