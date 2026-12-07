# Lean equity research setup: build it from scratch

This guide sets up a research desk for one person: an Obsidian vault that holds every company you cover, Claude Code working inside that vault, free market data through Alpha Vantage, SEC EDGAR and Yahoo Finance, reports styled in each company's own brand colours, and a writing skill that keeps the output from reading as machine-written. It is cut down from a larger setup that also runs school, job applications and a portfolio. Everything that isn't equity research has been left out.

Budget an afternoon for sections 1 to 6 and a second sitting for your first company. The only cost is a Claude subscription that includes Claude Code. Every data source here has a free tier.

The vault template that goes with this guide is on GitHub in the `vault-template/` folder of [Vault-Build-and-Maintenance](https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance): every rules file, the data-source note, the Alpha Vantage and EDGAR config, the hook, the company-brand skill and a blank company folder, ready to copy. Other pieces are public at [github.com/Vidwaansinghania](https://github.com/Vidwaansinghania), and the guide points to them instead of repeating them. If any of them save you time, please star the repo on GitHub. It takes one click, costs nothing, and tells me which ones are worth maintaining.

Replace every `<PLACEHOLDER>` before you use a file. `<VAULT>` is your vault folder and `<TOOLS>` is a tools folder beside it; the next section sets both up.

## Before anything else: give Claude its own folder

Set up one isolated folder on your computer for this whole setup, and only ever open Claude Code inside it. The setup this guide comes from lives in a single vault folder, `ClaudeXObsidian`, with a separate tools folder next to it; nothing Claude builds or edits sits anywhere else.

This matters because Claude Code can read, write and run commands in whatever folder you open it in. Open it in your home folder or a drive root and your documents, downloads, other projects and system files are all in reach. Keep it in one folder and a bad command, a wrong path or an overeager cleanup can only touch research notes.

1. Create two empty folders side by side, for example:

   ```text
   <HOME>/Documents/ResearchVault/     ← the vault: notes, rules, skills, memory
   <HOME>/Documents/ResearchTools/     ← Python packages, scripts, scratch files
   ```

   Use a new folder, not an existing one with other files in it.
2. Open `ResearchVault` as the Obsidian vault, and open Claude Code in `ResearchVault` and nowhere else. In the desktop app, pick that folder when you start a session; on the command line, `cd` into it before running `claude`.
3. When Claude needs the tools folder, add it as an extra working directory for the session rather than opening Claude Code one level up.
4. If Claude asks to read or write a path outside these two folders, say no unless you know why it needs it.
5. Put a line in the root `CLAUDE.md` (rule 14 in section 3 does this) that tells Claude to stay inside the vault and the tools folder.

Everything below assumes this layout. `<VAULT>` means `ResearchVault` and `<TOOLS>` means `ResearchTools`.

## Start here: paste this into Claude

Do section 1 by hand (install the apps). Then pick a path.

The fast path: open [Vault-Build-and-Maintenance](https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance), click the green Code button, choose Download ZIP, and copy everything inside its `vault-template/` folder into your empty `ResearchVault` folder. Then rename the `claude` folder to `.claude` and `mcp.example.json` to `.mcp.json`; Claude Code only reads them under those dot names. Windows hides dot-names until you turn on View → Show → Hidden items in File Explorer. Then open Claude Code in the vault and paste the block below; Claude will find the files already there and fill in the gaps.

The long path: open Claude Code in the empty vault, attach this guide, paste the block below, and Claude writes every file from the templates in this guide.

```text
Read the attached guide "Lean equity research setup" in full before doing anything.
Then build my setup from it, in this order. Work only inside this folder and the tools
folder beside it. Stop and ask me before any step that installs software, touches any
path outside those two folders, or writes my personal details.

1. Create the folder structure in section 2, with the three files in every project folder.
   If I copied in the EquityResearchSetup template, keep its files and only add what
   is missing.
2. Write the root CLAUDE.md from section 3. Ask me the [ASK] questions first.
3. Write Coverage/CLAUDE.md from section 4 and Research Toolkit/Data sources.md from section 5.
4. Write .mcp.json from section 5 with placeholders, and tell me which values to fill in.
   Walk me through adding the Alpha Vantage connector; I will enter the API key myself.
5. Install the human-voice skill and the hook from section 7. Tell me to restart the
   session so the hook loads, then check that it fires.
6. Create the company-brand skill and the contrast script from section 6.
7. Create the memory folder and its index from section 9. Start it empty.
8. Do not copy keys, tokens or email addresses into any file that is not .mcp.json or
   an environment variable.

Report what you created, what you did not do, and what I still have to fill in.
```

## 1. Install the basics

| Tool | Where to get it | Notes |
|---|---|---|
| Obsidian | [obsidian.md](https://obsidian.md) | Free. Choose "Open folder as vault" and pick the `ResearchVault` folder from the step above |
| Claude Code | The Claude desktop app (Code tab), or the command line installer from [claude.com/claude-code](https://claude.com/claude-code) | The desktop app is easier to start with. Open it in the vault folder, so Claude can read and write every note |
| Python 3.11 or newer | [python.org](https://www.python.org/downloads/) | On Windows, tick "Add python.exe to PATH" in the installer. A bare `python` without it opens the Microsoft Store page |
| uv | [docs.astral.sh/uv](https://docs.astral.sh/uv/) | Its `uvx` command runs the EDGAR and Yahoo Finance servers without installing them globally |
| Python libraries | `python -m pip install openpyxl python-docx reportlab matplotlib pandas pdfplumber` | Excel models, Word and PDF exports, charts, reading filings |

Optional, for later: LibreOffice, to recalculate a workbook after a script writes formulas into it.

Obsidian settings worth changing on day one:

| Setting | Value | Why |
|---|---|---|
| Files and links → Use [[Wikilinks]] | On | The node notes link to each other by name |
| Files and links → New link format | Shortest path when possible | Links inside a company folder stay short |
| Files and links → Default location for new attachments | In subfolder under current folder, named `assets` | Charts land in the company's own `assets/` folder |
| General → Command line interface | On | Lets Claude search the vault through Obsidian's CLI |

If the vault sits in OneDrive, Dropbox or iCloud, never put a `.git` folder in it. Sync services corrupt it. Your undo is then the recycle bin and the sync service's file history, which is why the root rules tell Claude to confirm before overwriting anything.

## 2. Vault structure

```
<VAULT>/
├── CLAUDE.md                        ← root rules (section 3)
├── _Changelog.md                    ← vault-wide changes only
├── Coverage.base                    ← table of every call, read from the company index notes
├── .mcp.json                        ← EDGAR and Yahoo Finance servers (section 5)
├── .claude/
│   ├── settings.json                ← the human-voice hook (section 7)
│   ├── memory/                      ← one file per correction (section 9)
│   └── skills/
│       ├── human-voice/SKILL.md     ← from GitHub (section 7)
│       └── company-brand/           ← SKILL.md and contrast_check.py (section 6)
├── Research Toolkit/
│   ├── CLAUDE.md · _Index.md · _Changelog.md
│   ├── Data sources.md              ← the one note with every data rule (section 5)
│   ├── templates/                   ← your report template, once you have one you like
│   └── benchmarks/                  ← sell-side reports you want to match, read-only
├── Coverage/
│   ├── CLAUDE.md · _Index.md · _Changelog.md
│   ├── _Template/                   ← the blank node; copy and rename it for each company
│   └── <Company>/                   ← one folder per company, called a node
│       ├── _Index.md                ← snapshot: ticker, call, target, price, date
│       ├── 00 - Full Report.md      ← transcludes 01–09
│       ├── 01 - Company Overview.md
│       ├── 02 - Investment Thesis.md
│       ├── 03 - Industry & Competitive Positioning.md
│       ├── 04 - Financial Analysis.md
│       ├── 05 - Valuation.md
│       ├── 06 - Risks.md
│       ├── 07 - Catalysts & ESG.md
│       ├── 08 - Bull Base Bear & Recommendation.md
│       ├── 09 - Appendices & Data.md
│       ├── _Working Notes.md        ← source of record for every number and source
│       ├── assets/                  ← charts
│       ├── data/                    ← saved filings and data pulls
│       └── <exports>                ← PDF, DOCX, valuation XLSX
└── Design systems/                  ← optional: full brand books (section 6)
```

The pattern that makes this work is the node. Every company has the same ten numbered notes, so Claude knows where the valuation lives in a company it has never opened, and a revision touches one note instead of a whole report. `00 - Full Report` holds nothing of its own; it embeds the others with `![[01 - Company Overview]]` and so on, which means a fix in `05` shows up in the full report at once.

Every project folder (`Research Toolkit/`, `Coverage/`) has three files:

| File | What it holds |
|---|---|
| `CLAUDE.md` | Rules for that folder, read only when Claude works there |
| `_Index.md` | The map for you: what is in the folder and what is open |
| `_Changelog.md` | What changed, newest first, one dated entry per change |

Each company `_Index.md` carries its call in front matter, so a base can list every call without anyone maintaining a table:

```yaml
---
ticker: MSFT
company: Microsoft
call: HOLD
target: 520
price_at_call: 498.20
expected_return: 6.1
call_date: 2026-11-27
tags: [coverage-node]
---
```

`Coverage.base`, which Obsidian renders as a live table:

```yaml
filters:
  and:
    - file.hasTag("coverage-node")
properties:
  company:
    displayName: Company
  call:
    displayName: Call
  target:
    displayName: Target
  expected_return:
    displayName: Expected return %
  call_date:
    displayName: Date
views:
  - type: table
    name: Coverage
    order:
      - company
      - ticker
      - call
      - target
      - expected_return
      - call_date
```

| Structure rule | Why |
|---|---|
| A fact lives in one note; others link to it | Two copies drift apart, and Claude reads both |
| Links inside a company folder stay bare (`[[05 - Valuation]]`) | They resolve to the note in the same folder. Every node has a `05 - Valuation`, so a bare link from outside the folder is ambiguous; path-qualify those (`[[Coverage/Microsoft/_Index]]`) |
| A revision supersedes, never deletes | Old working notes and exports move to a `superseded/` folder in the node, so you can see what you said before and why it changed |
| Files with no home go in an inbox folder and get moved out | Stops loose files piling up in the root, which Claude reads first |

## 3. Root CLAUDE.md template

Claude reads this file at the start of every session. Keep it short: every line is paid for in every conversation. Answer each `[ASK]` and delete the brackets.

```markdown
# CLAUDE.md — master instructions (read first)

> Each project folder has its own CLAUDE.md; read it before working there.
> The folder tree at the bottom is the map.

## Who you're working with

[ASK: name, role or target role, coverage universe (sector, region, market cap), and the
one or two firms whose reports you want to match.]

## Working with me

1. When I describe a problem or ask a question, the deliverable is your assessment.
   Report what you found and stop. Don't apply a fix until I ask for one.
2. Reversible actions inside the vault proceed without asking. Anything that leaves the
   vault (email, posting, publishing, pushing to GitHub) needs a clear yes in that turn.
3. First sentence answers the question.
4. For decisions, give two or three options with trade-offs and a recommendation.
5. In notes, tables and checklists over paragraphs.

## Voice

6. The human-voice skill governs the wording of every written output, chat included.
   It is enforced by the UserPromptSubmit hook in .claude/settings.json.

## Research standards

7. Three ratings only: BUY, HOLD, SELL. No OVERWEIGHT, ACCUMULATE, REDUCE or paired labels.
8. Bands on the probability-weighted twelve-month total return:
   [ASK: your bands. The setup this comes from uses above +8% BUY, −8% to +8% HOLD,
   below −8% SELL, with exactly ±8.0% as HOLD.]
   Map the return onto the band and take the answer.
9. Marginal calls: say how marginal the call is and name the single assumption that
   would flip it.
10. The rating paragraph states how the company did against consensus in each of the
    last four quarters. Two misses in a row, or a guidance cut, are named next to the rating.
11. "Best business" and "best investment at today's price" are separate rankings.
12. Ownership is a fact. Before writing a disclosure, read [ASK: where your holdings
    live, or "I hold no positions"] and state the position: share count, share of
    portfolio, snapshot date. No commentary on whether it biases the call.
13. Educational research, not investment advice. The disclaimer stays in 09.

## Vault data and links

14. Stay inside this vault and <TOOLS>. Never read, write, move or delete anything
    outside those two folders without asking me first, and never install software
    system-wide when it can go in <TOOLS>.
15. Confirm before removing or overwriting anything you didn't create.
16. Preserve YAML front matter and existing wikilinks when editing a note.
17. Convert relative dates to absolute in anything that persists.
18. Keep wikilinks bare inside a company folder; path-qualify them in index files.

## Tools

19. Data-source rules live in Research Toolkit/Data sources.md. Read the section you
    need before spending any API call.
20. Call Python as [ASK: full path to python, or "python"]. Temporary files go in
    <TOOLS>/scratch/.
21. A build that will run past about 30 minutes keeps <company>-progress.md in scratch
    (steps done, next step, output paths). On "resume" or "try again", read it first.

## How the vault is organized

[Paste the tree from section 2, trimmed to what you created.]
```

The split between files matters. A rule that needs judgment goes in a `CLAUDE.md`. A rule that has to hold on every reply goes in a hook (section 7), because Claude Code runs a hook itself. A one-off correction goes in memory (section 9).

## 4. Coverage/CLAUDE.md: the research workflow

This is where the method lives. It is a cut-down version of the single-analyst process from the setup this guide comes from.

```markdown
# CLAUDE.md — Coverage

> Read the root CLAUDE.md first. Map: [[_Index]]. History: [[_Changelog]].

One node per company. Each node is a full report split into numbered notes 00–09, plus
a company _Index, a _Working Notes file, exports and an Excel model.

## Node rules

- Every node is identical. Front matter on each note: title, ticker, parent: "[[_Index]]", tags.
- Navigation line under each heading: > Back to [[_Index]] · Prev: [[..]] · Next: [[..]]
- Footers cite sources by linking [[09 - Appendices & Data#Sources]].
- Flag every estimate as [est.] or [consensus].

## Workflow

1. Gather into _Working Notes.md: filings, consensus, comps, prices, sources. Follow
   Research Toolkit/Data sources.md for which source to use. Save each source document
   in data/. Log every Alpha Vantage call with its date.
2. Run the company-brand skill. Record the palette and its source in _Working Notes.md.
3. Draft 01–09, every number tied to the working notes.
4. Value it: DCF primary, comps secondary, bull/base/bear with probabilities into a
   probability-weighted target. Charge real costs, such as stock-based compensation.
5. Draw a football field in 05: 52-week range, analyst targets, peer multiple range,
   scenarios bear to bull, DCF bear to bull, with the price, target and band lines
   marked. A row with no data is left out, never guessed. Brand colours.
6. Assemble 00 and the _Index snapshot. Set the call from the bands in the root file.
7. Export PDF and DOCX into the node, in the company's colours. Build the XLSX model.
8. Render every page of the PDF to an image and look at it before calling it done.
9. Record the change in [[_Changelog]] and add the company to [[_Index]].

## Disclosures

09 carries four blocks in this order: rating scale, analyst certification, ownership
and conflicts, disclaimer.

## Exports

- The notes are the source of truth. Exports are rebuilt from them, never edited by hand.
- Rebuild exports after any change to a rating, a target or a disclosure. A corrected
  note with a stale PDF beside it is worse than neither.
- Vault plumbing (file paths, script names, "re-run this") stays out of the PDF and DOCX.
```

Two lessons from the original setup are worth building in from the start. First, put the export builder in one shared script that every node imports, and fix layout there, never in a single node; otherwise each report drifts. Second, keep a progress file during long builds. In one month nine research sessions ended on "try again" after a usage limit, and the progress file is what let the next session pick up at the right step.

On model choice: the original setup runs this single-analyst work on Sonnet at high effort and saves Opus for the judge and debate stages of the multi-agent pipeline. Try both on one company and compare.

## 5. Data: Alpha Vantage, EDGAR, Yahoo Finance

### Which source for which job

Write this table into `Research Toolkit/Data sources.md` and keep every data rule in that one note. The root file and the coverage rules link to it instead of repeating it.

| Need | First choice | Fallback |
|---|---|---|
| Reported US financials, segments, guidance | SEC EDGAR (filings and 8-K exhibits) | none; EDGAR is the record |
| Price, market cap, consensus, peer multiples | stockanalysis.com (`/stocks/<ticker>/` and `/forecast/`) | Alpha Vantage |
| Earnings history against estimates, transcripts, insider and institutional data | Alpha Vantage (`EARNINGS`, `EARNINGS_CALL_TRANSCRIPT`, `INSIDER_TRANSACTIONS`) | EDGAR Form 4 and 13F through the `edgar` server |
| Risk-free rate, credit spreads | FRED CSV, for example `fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10` | none needed |
| Quick quotes and sanity checks in chat | the `yfinance` server | stockanalysis.com |

Two rules go with the table. Yahoo Finance is never a source of record in a report: confirm any figure from it against EDGAR or stockanalysis.com before it goes in. And Canadian tickers need a `.TO` or `.V` suffix to quote at all.

### Alpha Vantage

1. Get a free API key at [alphavantage.co/support/#api-key](https://www.alphavantage.co/support/#api-key). The free tier allows 25 calls a day.
2. Add the official MCP server. In the Claude desktop app, open Settings → Connectors and add Alpha Vantage, which is listed as an Anthropic-verified connector. In the Claude Code command line:

   ```text
   claude mcp add --transport http alphavantage https://mcp.alphavantage.co/mcp
   ```

   Then run `/mcp` in a session and authenticate. Either way, a page opens where you paste the key yourself, so the key never sits in a vault file. Instructions for other clients are at [mcp.alphavantage.co](https://mcp.alphavantage.co/).
3. Write the call rules into the Alpha Vantage section of `Data sources.md`:

```markdown
## Alpha Vantage

Free tier: 25 calls a day.

- Make calls one at a time, at least 1.1 seconds apart.
- A failed call still counts against the 25.
- Log every call with its date in the node's _Working Notes.md, so a later session the
  same day knows what is left.
- Use Alpha Vantage only for what the free sources don't give: earnings against
  estimates, transcripts, news sentiment. Prices come from stockanalysis.com.
- Large responses (INCOME_STATEMENT, CASH_FLOW on a large cap) overflow to a file.
  Parse them with Python rather than reading them into the chat.
```

The connector loads about 130 tools into every session, which costs context even when you don't use them. Switch it off in the connector menu when you aren't pulling data, and turn it on for a research run.

A full company typically needs between 6 and 12 calls: `COMPANY_OVERVIEW`, `EARNINGS`, `EARNINGS_ESTIMATES`, `INCOME_STATEMENT`, `BALANCE_SHEET`, `CASH_FLOW`, `TIME_SERIES_WEEKLY_ADJUSTED` for the 52-week range and beta, one `EARNINGS_CALL_TRANSCRIPT`, and `TREASURY_YIELD` if FRED is down. That leaves room for one company a day on the free tier, or two if EDGAR covers the statements.

### EDGAR and Yahoo Finance servers

These two run on your machine through `uvx` and need no API key. Put this in `.mcp.json` at the vault root:

```json
{
  "mcpServers": {
    "edgar": {
      "command": "uvx",
      "args": ["--from", "edgartools[ai]", "python", "-m", "edgar.ai"],
      "env": {
        "EDGAR_IDENTITY": "<YOUR NAME> <YOUR EMAIL>",
        "PYTHONIOENCODING": "utf-8"
      }
    },
    "yfinance": {
      "command": "uvx",
      "args": ["yfmcp"],
      "env": { "PYTHONIOENCODING": "utf-8" }
    }
  }
}
```

If `uvx` isn't found, use its full path (`<TOOLS>/uv/uvx.exe` on Windows if you unpacked it there). SEC EDGAR refuses requests that don't name a person and an email in the User-Agent, which is what `EDGAR_IDENTITY` supplies. It also explains a common failure: Claude's built-in web fetch gets a 403 from every `sec.gov` page. Tell Claude to use the `edgar` server, or Python with a User-Agent header, and add that as a line in `Data sources.md`.

| Server | Good for | Limits |
|---|---|---|
| `edgar` | Filings by section, ten-year XBRL trends, Form 4 insider trades, 13F holdings, proxy pay, full-text search | SEC's fair-use limit of 10 requests a second. Cite the filing, not the tool |
| `yfinance` | Quotes and history (including `.TO` and `.V`), statements, analyst targets, options, holders | Unofficial; Yahoo throttles it and it breaks now and then |

Restart Claude Code after editing `.mcp.json`, approve the two servers when asked, and test with "Use the edgar server to list Microsoft's last three 10-Q filings."

## 6. Company branding

Every report, chart and workbook for a company uses that company's own colours, and never another company's. It is the detail people notice first, and a report in Coca-Cola red with Coca-Cola's own type reads as finished work in a way a default blue template doesn't. The catch is that brand colours are chosen for logos, not for text and charts, so many fail contrast checks. The method below handles that.

### Where the palette comes from

Stop at the first source that gives real values:

1. The company's published design tokens. Open the company website, inspect the page, and look for CSS custom properties (`--brand-primary`, `--sk-body-text-color` on Apple's site). Some publish a full design system: Microsoft's Fluent 2 tokens are on GitHub, and Google publishes a 50–900 ramp for each brand colour.
2. A brand book or investor-relations template (annual report PDF, IR presentation).
3. The logo, sampled for its dominant colours. This is the last resort, because a logo is drawn to be seen at 16 pixels and a design system is drawn to carry text.

Record each hex value and where it came from in the node's `_Working Notes.md`.

### Contrast rules

| Element | Minimum contrast against its background |
|---|---|
| Body text, headings, white text on a coloured badge or header bar | 4.5:1 |
| Chart marks, thin rules, small fills | 3:1 |
| Large solid fills, thick keylines | No floor; use the pure brand colour |

When a brand colour fails, darken it and keep the hue. Where a colour can't pass without losing its identity, use it for the page chrome (title rule, keylines) and keep the charts on a tested palette. A brand with too few chart-safe colours gets fewer chart series, not borrowed colour.

Compute contrast; don't judge it by eye. Some real results from the original setup: white on Coca-Cola red `#ea0000` is 4.67:1 and passes, so it can be the header bar. White on Google Blue is 3.56:1 and fails, so the header bar there is near-black and the blue moves to the keylines. White on Microsoft's logo blue `#00a4ef` is 2.78:1, but white on Fluent's brand primary `#0f6cbd` is 5.38:1, which is why the design tokens beat the logo.

Save this script as `.claude/skills/company-brand/contrast_check.py`, next to the skill below. It prints the WCAG contrast ratio for two colours.

```python
"""WCAG contrast ratio between two hex colours.

Usage: python contrast_check.py "#0f6cbd" "#ffffff"
"""
import sys


def luminance(hex_colour):
    hex_colour = hex_colour.lstrip("#")
    channels = [int(hex_colour[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    r, g, b = linear
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


if __name__ == "__main__":
    fg, bg = sys.argv[1], sys.argv[2]
    ratio = contrast(fg, bg)
    verdict = "text OK" if ratio >= 4.5 else ("marks only" if ratio >= 3 else "fails")
    print(f"{fg} on {bg}: {ratio:.2f}:1 ({verdict})")
```

For charts with several series there is a second check: adjacent series need to stay distinguishable for colour-blind readers (a colour difference of ΔE 15 or more under normal vision and 8 or more under simulated deuteranopia and protanopia). The report builder in [Multi-Agent-Equity-Research](https://github.com/Vidwaansinghania/Multi-Agent-Equity-Research) (`build/build_report.py`) runs both the contrast check and the colour-blind check and prints the result for every colour it uses. Borrow it rather than writing your own. Only the deuteranopia and protanopia simulations are validated; the common simulation formula gives meaningless results for tritanopia, so treat any tritanopia figure as unverified.

### The company-brand skill

Save this as `.claude/skills/company-brand/SKILL.md`. It turns the method above into a step Claude runs at the start of every new node.

````markdown
---
name: company-brand
description: Finds a covered company's brand palette (design tokens, then brand book, then logo), checks contrast, and records chart-safe colours in the node's _Working Notes. Use when starting a new coverage node, when asked for a company's brand colours, or before building any export or chart for a company. Not for applying a full design system from the Design systems folder.
---

You are setting the colours for one company's research exports.

1. Find the palette, stopping at the first source with real values:
   a. Published CSS custom properties or a design-token package (open the company site
      in the browser and read the stylesheet; check GitHub for a token package).
   b. A brand book or IR template.
   c. The logo, sampled for dominant colours.
2. For each candidate colour, run contrast_check.py (in this skill's folder) against
   white and against the near-black body text colour.
   - 4.5:1 or better: can carry text, header bars and table headers.
   - 3:1 to 4.5:1: chart marks and rules only.
   - Below 3:1: large fills only. If it is the main brand colour, find the darker step
     of the same hue that passes, and name both.
3. Pick the header bar colour: the brand colour if white on it passes 4.5:1, otherwise
   near-black with the brand colour on the title rule.
4. Pick up to four chart series colours. Brand primary takes slot 1. Fill the rest from
   the brand's own palette if they pass; otherwise use fewer series.
5. Write a "Brand palette" table into the node's _Working Notes.md: role, hex, source
   (URL or document and page), contrast result.
6. Report in chat: the palette, which colours failed and what replaced them, and what
   wasn't checked.

Never carry one company's palette into another company's node. Logos are registered
marks: don't put one in a report unless the user supplies the artwork.
````

### Full design systems (optional)

For companies you return to often, or a house style of your own, you can go one step further and keep a full brand book: palette, type, spacing and tone in a `README.md` (plus `tokens.json` if you have exact values), one folder per brand under `Design systems/`. The original setup builds these as claude.ai artifacts and exports them, and has a `/design <brand>` skill that reads the folder and restyles whatever is open, whether a Word report, a deck, an HTML page or a chart. Start with per-company palettes from the skill above; add the design-system folder only when you find yourself restyling the same brand by hand twice.

## 7. The human-voice skill

Unedited model output has habits readers spot quickly: inflated significance ("a pivotal moment"), promotional adjectives, "not just X, but Y", tidy three-item lists, a summary paragraph at the end of every section. In a research note this costs credibility. The human-voice skill is a set of avoidance rules distilled from Wikipedia's "Signs of AI writing" field guide, with finance examples, and a hook makes Claude apply it on every prompt.

### Install the skill

The skill is public, in the [AI-Skills](https://github.com/Vidwaansinghania/AI-Skills/tree/main/skills/human-voice) repo. If you use it, please star the repo.

1. Download `skills/human-voice/SKILL.md` from the repo (or clone it).
2. Save it as `<VAULT>/.claude/skills/human-voice/SKILL.md`. Keep the folder name `human-voice`, because the hook below points at that path.

### Add the hook

A rule in `CLAUDE.md` gets followed most of the time. A hook gets run by Claude Code itself, on every message, so the rules hold on turn forty the same as on turn one. Create `<VAULT>/.claude/settings.json`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "Write-Output 'MANDATORY: apply the human-voice skill (.claude/skills/human-voice/SKILL.md) to ALL written output in this response. No AI-tell vocabulary, no significance inflation, no negative parallelisms, no rule-of-three padding, plain verbs over serves-as, sentence-case headings, minimal bold and em dashes. Read the SKILL.md if its rules are not already in context. If my message is a question, make no file edits this turn: answer in chat.'",
            "shell": "powershell"
          }
        ]
      }
    ]
  }
}
```

On macOS or Linux, set `"shell": "bash"` and replace `Write-Output` with `echo`. The last sentence isn't about voice. It repeats root rule 1, because that rule kept slipping, and a hook is the place for any rule that has to hold every time. Add your own repeat offenders there, and keep the text short, since it is added to every prompt.

Check it works: start a new session (hooks load at session start) and ask Claude to quote the reminder it received with your message.

### Keeping it working

| Do | Why |
|---|---|
| Swap the skill's examples for ones from your own coverage | Claude follows examples more closely than abstract rules |
| When a draft still reads wrong, name the sentence and the reason, and ask Claude to save it as a memory | The skill catches known patterns; your own taste goes in memory |
| Check the repo for updates every few months | The Wikipedia guide changes as models change, and the banned-word list dates |
| Add a word to the banned list only when you keep seeing it | A long list gets skimmed |

## 8. More from GitHub

All of these are public at [github.com/Vidwaansinghania](https://github.com/Vidwaansinghania). The skills sit in folders under `skills/`, each already named for the skill: download the repo and copy the folders you want into `.claude/skills/`. Read each README before the first run; it lists what the skill needs and what it won't do. Please star any you use.

| Repo | What it does | When to add it |
|---|---|---|
| [Vault-Build-and-Maintenance](https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance) | The vault template for this guide (rules files, data sources, MCP config, hook, company-brand skill, blank company node), plus skills that keep a vault in order | Day one (the fast path above) |
| [human-voice](https://github.com/Vidwaansinghania/AI-Skills/tree/main/skills/human-voice) in AI-Skills | The writing skill from section 7 | Day one |
| [Multi-Agent-Equity-Research](https://github.com/Vidwaansinghania/Multi-Agent-Equity-Research) | Ten agents in eight stages: four analysts gather evidence, a valuation agent builds the base case, a bull and a bear attack it, a judge rules, a risk gate checks sizing, and a writer produces a branded report PDF, a fourteen-sheet model workbook and the full workpapers. Every call is logged for scoring a year later | After your first two or three companies by hand. Build the worked example first (no API key needed), then run it on a company you already cover and compare the calls. A full run spends most of a day's Alpha Vantage quota. The repo still uses ±15% bands; edit them to match yours |
| [Investment committee](https://github.com/Vidwaansinghania/AI-Skills#investment-committee) in AI-Skills | Four prompt-only skills that split an investment committee into roles: analyst, risk officer, macro analyst, portfolio manager | When you want a second opinion on a call without the full pipeline. Copy `buy-side-equity-analyst`, `chief-risk-officer`, `macro-analyst` and `portfolio-manager` from `skills/` |
| [vault-health-check](https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance/tree/main/skills/vault-health-check) in this repo | Finds orphan notes, broken wikilinks, duplicate note names and stale index notes | After any folder move, and monthly |
| [self-improve-suggestions](https://github.com/Vidwaansinghania/AI-Skills/tree/main/skills/self-improve-suggestions) in AI-Skills | Reads your recent Claude Code sessions and reports what keeps going wrong, repeated hand work that should be a skill, and whether the last round of fixes worked | After the first week, then monthly |
| [The-House-Always-Wins](https://github.com/Vidwaansinghania/The-House-Always-Wins) | Tracks stock trades disclosed by members of the US Congress into a CSV, a digest and an infographic | Optional, as a side screen for ideas |

The paper behind the multi-agent pipeline is linked from the repo's README. Its early result: on six companies, the agents and the single-analyst process agreed on five ratings and split on one.

Two other sources of skills that fit this setup:

| Source | What it has |
|---|---|
| [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | Skills that teach Claude correct Obsidian syntax (`obsidian-markdown`, `obsidian-bases` for `Coverage.base`, `json-canvas`), the Obsidian CLI, and `defuddle`, which pulls article text out of a web page without menus and ads |
| [anthropics/financial-services-plugins](https://github.com/anthropics/financial-services-plugins) | Anthropic's plugin marketplace for financial work. Add it in Claude Code with `/plugin marketplace add anthropics/financial-services-plugins` and browse what is there |

## 9. Memory

Memory is how a correction survives to the next session. Each memory is one file holding one fact; an index file, `MEMORY.md`, lists them one line each.

```markdown
---
name: earnings-record-up-front
description: The rating paragraph names the last four quarters against consensus
metadata:
  type: feedback
---

The rating paragraph states beat or miss against consensus for each of the last four
quarters, and names two misses in a row or a guidance cut next to the rating.

**Why:** a HOLD went out with two straight misses buried in section 04.
**How to apply:** every new node and every revision.
```

```markdown
- [Earnings record up front](earnings-record-up-front.md) — last four quarters vs consensus in the rating paragraph
```

Claude Code keeps memory under your user folder, at `<HOME>/.claude/projects/<vault-path-with-dashes>/memory/`. To keep it inside the vault, move that folder's contents to `<VAULT>/.claude/memory/` and link the old path to the new one (on Windows `mklink /J`, on macOS or Linux `ln -s`). Keep the index and the files in the same folder; when they were split in the original setup, the index listed 5 of 38 memories for nine days and the rest went unread.

When a memory keeps applying, promote it to a rule in the relevant `CLAUDE.md` and delete the memory. The earnings-record rule above started as a memory and is now root rule 10.

## 10. Your first company

1. Pick a company you already know, so you can tell when Claude is wrong.
2. Turn on the Alpha Vantage connector. Ask: "Start a new coverage node for `<TICKER>`. Follow Coverage/CLAUDE.md. Gather the working notes first and stop for me to review them before drafting."
3. Read `_Working Notes.md`. Check three numbers against the 10-K yourself. If one is off, find out which source it came from and fix the rule in `Data sources.md`, not only the number.
4. Ask Claude to run the company-brand skill, then draft 01 to 09.
5. Read 05 and 08 closely. The valuation and the scenario weights decide the call, and they are where a confident wrong number does the most damage.
6. Ask for the exports. Open the PDF and read it as someone at the firm you want to work for would.
7. Every correction you made along the way: ask Claude to save it as a memory.

By the third company, ask Claude to write the export step as a shared script that every node imports. That script is what keeps reports consistent.

## 11. What stays out of anything you share

| Item | Why |
|---|---|
| API keys and tokens | Anyone with the file gets your quota. Alpha Vantage's key lives in the connector, not a file |
| The name and email in `.mcp.json` | Personal data |
| `.claude/settings.local.json` | Your permission allowlist, with paths to your own folders |
| The memory folder | Personal preferences and facts |
| Your holdings file | Private |
| Paid data (Bloomberg, Refinitiv, FactSet pulls) | Licensed to you, not to the reader |

## 12. Checklist

- [ ] The vault and tools folders are new, dedicated folders, and Claude Code is only ever opened in the vault
- [ ] Root `CLAUDE.md` rule 14 keeps Claude inside those two folders
- [ ] Vault opens in Obsidian and in Claude Code
- [ ] `Coverage/` and `Research Toolkit/` each have `CLAUDE.md`, `_Index.md` and `_Changelog.md`
- [ ] Root `CLAUDE.md` has no `[ASK]` left and ends with the real folder tree
- [ ] Ratings and bands are written in the root file
- [ ] `Data sources.md` has the source table and the Alpha Vantage call rules
- [ ] Alpha Vantage connector authenticated; key not saved in any vault file
- [ ] `edgar` and `yfinance` servers start, and the EDGAR test query returns filings
- [ ] `human-voice` skill installed and the hook fires in a new session
- [ ] `company-brand` skill and `contrast_check.py` in place; the script prints 5.38:1 for `"#ffffff" "#0f6cbd"`
- [ ] Memory folder and index exist
- [ ] First company built, PDF read page by page, corrections saved as memories
- [ ] Starred the GitHub repos you used
