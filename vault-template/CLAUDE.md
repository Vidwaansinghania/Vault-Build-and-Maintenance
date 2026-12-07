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

```
<VAULT>/
├── CLAUDE.md · _Changelog.md · Coverage.base · .mcp.json
├── .claude/            ← settings.json (hook), memory/, skills/
├── Research Toolkit/   ← Data sources.md, templates/, benchmarks/
└── Coverage/           ← one folder per company; _Template/ is the blank node
```
