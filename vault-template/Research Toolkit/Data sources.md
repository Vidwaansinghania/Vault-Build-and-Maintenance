# Data sources

> The one place every data-source rule is written in full. The root CLAUDE.md and
> Coverage/CLAUDE.md link here rather than repeating it.

## Which source for which job

| Need | First choice | Fallback |
|---|---|---|
| Reported US financials, segments, guidance | SEC EDGAR (filings and 8-K exhibits) | none; EDGAR is the record |
| Price, market cap, consensus, peer multiples | stockanalysis.com (`/stocks/<ticker>/` and `/forecast/`) | Alpha Vantage |
| Earnings history against estimates, transcripts, insider and institutional data | Alpha Vantage (`EARNINGS`, `EARNINGS_CALL_TRANSCRIPT`, `INSIDER_TRANSACTIONS`) | EDGAR Form 4 and 13F through the `edgar` server |
| Risk-free rate, credit spreads | FRED CSV, for example `fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10` (also DGS30, BAA) | none needed |
| Quick quotes and sanity checks in chat | the `yfinance` server | stockanalysis.com |

- Yahoo Finance is never a source of record in a report. Confirm any figure from it
  against EDGAR or stockanalysis.com before it goes in.
- Canadian tickers need a `.TO` or `.V` suffix to quote at all.

## Alpha Vantage

Free tier: 25 calls a day. Connected through the official MCP server at
mcp.alphavantage.co; the key lives in the connector, never in a vault file.

- Make calls one at a time, at least 1.1 seconds apart.
- A failed call still counts against the 25.
- Log every call with its date in the node's _Working Notes.md, so a later session the
  same day knows what is left.
- Use Alpha Vantage only for what the free sources don't give: earnings against
  estimates, transcripts, news sentiment. Prices come from stockanalysis.com.
- Large responses (INCOME_STATEMENT, CASH_FLOW on a large cap) overflow to a file.
  Parse them with Python rather than reading them into the chat.
- The connector loads about 130 tools into every session. Keep it switched off unless
  a research run needs it.

## SEC EDGAR

- Claude's built-in web fetch gets a 403 from every sec.gov page, because EDGAR wants a
  User-Agent that names a person and an email.
- Use the `edgar` MCP server (set up in .mcp.json, which sends EDGAR_IDENTITY), or
  Python with a User-Agent header.
- SEC's fair-use limit is 10 requests a second.
- Entry points: `data.sec.gov/submissions/CIK##########.json` for the filing index,
  `data.sec.gov/api/xbrl/companyfacts/CIK##########.json` for multi-year XBRL facts.
- 8-K exhibits carry segment detail and guidance that the XBRL facts leave out.
- Cite the filing, not the tool.

## yfinance

- No key. Unofficial: Yahoo throttles it and it breaks now and then.
- Good for quotes and history, analyst targets, holders, options.
