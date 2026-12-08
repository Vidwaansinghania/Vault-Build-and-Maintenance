# Vault Build and Maintenance

![Terminal demo of vault-health-check finding an orphan note and a broken link](assets/demo.gif)

<sub>One of the skills, [vault-health-check](skills/vault-health-check), on an invented four-note vault.</sub>

Everything to set up an Obsidian vault that an AI coding agent works inside, and the skills that keep it in order once it grows. The starter vault is built for one-person equity research; the maintenance skills work on any vault.

[Build](#build-a-vault) · [Maintain](#maintain-it) · [Install the skills](#install-the-skills) · [Layout](#layout) · [Licence](#licence)

If this saves you time, please star the repo. It tells me the kit is worth keeping up to date.

## Build a vault

`vault-template/` is a ready-to-copy vault for a one-person research desk, cut down from a larger setup that runs school, job applications and a portfolio from one vault. [SETUP.md](SETUP.md) is the full guide: install steps, the reasoning behind each rule, data setup, the branding method with worked examples, and a checklist.

| Part | What it does |
|---|---|
| Rules files | A `CLAUDE.md` at the root and in each folder, read by the agent at the start of every session: who you are, research standards, stay-in-the-vault rule |
| Data | Alpha Vantage through its official MCP server (free key, 25 calls a day), plus local MCP servers for SEC EDGAR and Yahoo Finance that need no key |
| Coverage | A blank company folder with ten numbered report notes, and a `Coverage.base` table that reads every call from each company's index |
| Branding | A `company-brand` skill that finds each company's palette from its design tokens, brand book or logo, and a contrast script that decides which colours can carry text |
| Voice | A hook that applies the [human-voice](https://github.com/Vidwaansinghania/AI-Skills/tree/main/skills/human-voice) writing skill on every message |

### Quick start

1. Install [Obsidian](https://obsidian.md), Claude Code (the Claude desktop app's Code tab is simplest), Python 3.11 or newer, and [uv](https://docs.astral.sh/uv/).
2. Create two empty folders side by side: `ResearchVault` and `ResearchTools`. The agent can read, write and run commands in whatever folder it is opened in, so give it a folder of its own, never your home folder or a drive root.
3. Download this repo (Code → Download ZIP) and copy everything inside `vault-template/` into `ResearchVault`. Rename the `claude` folder to `.claude` and `mcp.example.json` to `.mcp.json`; they ship without the dot so they upload and download cleanly. On Windows, File Explorer shows dot-names after View → Show → Hidden items.
4. Save [human-voice's SKILL.md](https://github.com/Vidwaansinghania/AI-Skills/blob/main/skills/human-voice/SKILL.md) as `ResearchVault/.claude/skills/human-voice/SKILL.md`.
5. In `.mcp.json`, put your name and email in `EDGAR_IDENTITY`. SEC EDGAR refuses requests without them.
6. Get a free [Alpha Vantage key](https://www.alphavantage.co/support/#api-key) and add the connector: in the Claude desktop app under Settings → Connectors, or with `claude mcp add --transport http alphavantage https://mcp.alphavantage.co/mcp`.
7. Open `ResearchVault` in Obsidian and Claude Code in the same folder. Attach [SETUP.md](SETUP.md) and paste the prompt from its "Start here" section. The agent asks you the `[ASK]` questions in `CLAUDE.md` and fills them in.
8. Start a new session so the hook loads, and ask the agent to quote the reminder it got with your message. If it can, the hook works.

On macOS or Linux, change `"shell": "powershell"` to `"bash"` in `.claude/settings.json` and `Write-Output` to `echo`.

### Covering a company

Ask: "Start a new coverage node for `<TICKER>`. Follow Coverage/CLAUDE.md. Gather the working notes first and stop for me to review them before drafting."

| Step | What happens | Where it lands |
|---|---|---|
| Gather | Filings from EDGAR, consensus and peers, earnings history and transcripts from Alpha Vantage, rates from FRED | `_Working Notes.md`, `data/` |
| Brand | The company-brand skill sources the palette and checks contrast | `_Working Notes.md` |
| Draft | Notes 01 to 09, every number tied to the working notes | `01`–`09` |
| Value | DCF first, comps second, three scenarios with probabilities, a football field | `05 - Valuation`, `08` |
| Call | BUY, HOLD or SELL from the probability-weighted return | `_Index` front matter, read by `Coverage.base` |
| Export | PDF, DOCX and an Excel model in the company's colours | The company folder |

Read `_Working Notes.md` before the agent drafts, and check three numbers against the 10-K yourself. When one is wrong, fix the rule in `Data sources.md`, not only the number.

## Maintain it

| Skill | What it does |
|---|---|
| [vault-health-check](skills/vault-health-check) | A read-only script finds orphan notes, broken links, duplicate names and stale index notes. The agent makes the safe fixes, asks about the rest and logs the trend |
| [pdf-to-profile-note](skills/pdf-to-profile-note) | Turns a long PDF about you (a personality report, assessment results, a study guide) into a short, page-cited Profile note, merged with what the vault already says |
| [project-readme-publisher](skills/project-readme-publisher) | Turns a project's vault notes into tab-style GitHub docs and opens a pull request, stripping private material first |
| [design](skills/design) | Type `/design <brand>` and it restyles a document, deck, page, chart or project from that brand's folder in your vault |

Run the health check after any folder move, and monthly. Moving a folder a level deeper breaks its relative links, and the check finds them.

## Install the skills

Copy the folders you want into your agent's skills folder. With Claude Code:

```bash
git clone https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance.git
cp -r Vault-Build-and-Maintenance/skills/* ~/.claude/skills/
```

They also work in OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor and the other agents at [agentskills.io](https://agentskills.io). Swap in that agent's skills folder.

## Layout

```
vault-template/
├── CLAUDE.md                     root rules
├── Coverage.base                 live table of every call
├── mcp.example.json              EDGAR and Yahoo Finance servers; rename to .mcp.json
├── claude/                       rename to .claude
│   ├── settings.json             the human-voice hook
│   ├── memory/MEMORY.md
│   └── skills/company-brand/
├── Research Toolkit/             data sources and their rules
└── Coverage/
    └── _Template/                blank company: _Index, 00–09, _Working Notes
skills/
├── vault-health-check/           SKILL.md, scripts/audit_vault.py
├── pdf-to-profile-note/
├── project-readme-publisher/
└── design/
SETUP.md                          the full build guide
```

This repo was called EquityResearchSetup until December 2026; old links redirect here. The maintenance skills used to have their own repos (Vault-Health-Check, PDF-to-Profile-Note, Project-README-Publisher), which are archived and point here.

## More

| Repo | What it is |
|---|---|
| [AI-Skills](https://github.com/Vidwaansinghania/AI-Skills) | Skills for finance, writing and improving a coding agent, including human-voice and the investment committee |
| [Productivity-Tools](https://github.com/Vidwaansinghania/Productivity-Tools) | Timetable to calendar, lecture notes, video questions and job applications |
| [Multi-Agent-Equity-Research](https://github.com/Vidwaansinghania/Multi-Agent-Equity-Research) | Ten agents in eight stages that research a company and log a call. Try it once you've covered a few companies by hand, and compare |

## Licence

Apache-2.0, see [LICENSE](LICENSE). Anyone who uses or builds on this work must keep the [NOTICE](NOTICE) file and credit Vidwaan Singhania. Research produced with this kit is educational and not investment advice.
