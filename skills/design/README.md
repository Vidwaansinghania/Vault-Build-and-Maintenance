# Design

An AI skill that restyles a document, slide deck, HTML page, chart or whole project in a brand's design system when you type `/design <brand>`.

The brand values don't live in the skill. You keep one folder per brand in your vault (a README with colours, type, shape and voice, plus an optional `tokens.json`), and the skill reads the folder and follows it. Adding a brand means adding a folder.

## What it does

| Step | What happens |
|---|---|
| 1. Find | Matches the name you typed to a brand folder, or lists the brands if nothing matches |
| 2. Read | Reads the README in full and the exact values in `tokens.json`, which win if the two disagree |
| 3. Target | Works out what to style: a Word or PDF file, slides, an HTML page, a chart or a project folder |
| 4. Apply | Copies the real palette, fonts, shapes and spacing. A formatting pass changes no words |
| 5. Check | Renders the result, checks text contrast, and reports what fell back (a missing font, a logo it didn't have) |

For a project folder it also adds a line to the folder's rules file, so later sessions keep using the brand without being told.

## Brand folder layout

```
Design systems/
└── Acme/
    ├── README.md        front matter: name, source, type: design-system
    ├── tokens.json      optional: exact colour, type and spacing values
    └── patterns.md      optional: layouts, components
```

## Install

| Where you run it | How |
|---|---|
| An agent that reads skills folders (Claude Code, OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor and the others listed at [agentskills.io](https://agentskills.io)) | Copy this folder into the agent's skills folder as `design`, for example `git clone https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance.git` and then `cp -r Vault-Build-and-Maintenance/skills/design ~/.claude/skills/`. |
| A chat assistant without skills | Paste `SKILL.md` below the `---` header and the brand's README into the first message, with the file to restyle. |

## Using it

```
/design acme the quarterly report I just built
```

## Licence

Apache-2.0, like the rest of this repo. See [LICENSE](../../LICENSE). Anyone who uses or builds on this work must keep the [NOTICE](../../NOTICE) file and credit Vidwaan Singhania.
