# Vault health check

An AI skill that audits an Obsidian vault for orphan notes, broken links and stale index notes, then repairs it with the smallest safe edits.

It works with any capable AI model. The skill is a plain Markdown prompt (`SKILL.md`) in the open Agent Skills format plus one Python script, so nothing in it is tied to one vendor.

## What it does

A read-only script measures the vault. The model sorts what it found into fixes that are safe to make now, decisions that need you, and things to ignore (templates, daily notes, inbox). It makes the safe fixes, asks about the rest, re-runs the audit and logs a dated line in `Vault Health.md` so the next audit can show the trend.

Safe without asking: adding a missing note to its folder's index, and fixing a broken link that has exactly one plausible target. Always asked first: deleting, renaming, merging duplicates, or linking an orphan into a different topic. It never rewrites note content.

## How it works

| Step | What happens |
|---|---|
| 1. Audit | `scripts/audit_vault.py` reports orphans, notes with no inbound links, broken `[[wikilinks]]` and relative `.md` links, duplicate note names, unused images and PDFs, and index notes that don't list every note in their folder. |
| 2. Triage | Each finding goes in fix now, needs a decision, or ignore. For each orphan it reads the note and suggests which index should link to it. |
| 3. Report | Headline counts and the change since the last audit, the safe fixes, and a numbered list of decisions with a recommendation for each. |
| 4. Fix | Adds index entries in the existing format and order, corrects unambiguous links, applies your decisions. |
| 5. Log | Re-runs the audit to confirm the counts dropped, and appends a dated line to `Vault Health.md`. |

## Requirements

| Need | Why |
|---|---|
| Python 3 (tested on 3.13) | Runs `scripts/audit_vault.py`. Standard library only, nothing to install. |
| An agent that can run commands and edit files, optional | To run the audit and apply fixes for you. Otherwise run the script yourself and paste the report into any chat. |
| An Obsidian vault, or any folder of Markdown notes using `[[wikilinks]]` | What gets audited |

## Install

| Where you run it | How |
|---|---|
| An agent that reads skills folders (Claude Code, OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor and the others listed at [agentskills.io](https://agentskills.io)) | Copy this folder into the agent's skills folder as `vault-health-check`, for example `git clone https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance.git` and then `cp -r Vault-Build-and-Maintenance/skills/vault-health-check ~/.claude/skills/`. Each agent documents its own folder. |
| A chat assistant without skills (ChatGPT, Gemini, Claude.ai, a local model) | Run the audit yourself, then paste `SKILL.md` (below the `---` header) and the report into the chat. It will give you the triage and the list of edits to make. |

## Using it

```
Run a health check on my vault at ~/Obsidian/Main and fix what's safe.
```

Running the audit on its own:

```bash
python3 scripts/audit_vault.py ~/Obsidian/Main --ignore Templates Archive
```

Add `--json` for machine-readable output. On Windows the command is usually `python` or `py` in place of `python3`.

## Licence

Apache-2.0, like the rest of this repo. See [LICENSE](../../LICENSE). Anyone who uses or builds on this work must keep the [NOTICE](../../NOTICE) file and credit Vidwaan Singhania.
