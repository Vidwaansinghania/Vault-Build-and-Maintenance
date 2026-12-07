# Project README publisher

An AI skill that turns a project's notes (from an Obsidian vault or any folder) into tab-style GitHub documentation and publishes it on a branch through a pull request.

It works with any capable AI model. The skill is a plain Markdown prompt (`SKILL.md`) in the open Agent Skills format, so nothing in it is tied to one vendor.

## What it does

The README becomes the landing tab: what the project is, why it matters, how to use it and what is inside. Longer material such as methodology, results and data notes goes into linked `docs/` pages that share a navigation bar, so the repo reads like a small tabbed site.

Obsidian syntax that GitHub can't render gets converted. Private material (personal notes, other people's names, credentials, drafts marked private) is stripped. Anything the model inferred rather than read in your notes is flagged before publishing. It never pushes to the default branch; you merge the pull request.

## How it works

| Step | What happens |
|---|---|
| 1. Gather | Reads the project folder: index note, linked notes, code, data, outputs, images. Checks whether the repo already has a README, and updates it if so. |
| 2. Structure | Writes the README with a nav bar of links, and a `docs/*.md` page for anything longer than a screen. |
| 3. Convert | `[[wikilinks]]` become links to published pages or plain text, `![[embeds]]` are copied to `docs/assets/`, Obsidian callouts become GitHub alerts, Dataview and frontmatter are removed, `$math$` is kept. |
| 4. Review | Shows you the README and file list, with what was inferred, what was removed and which links don't resolve. |
| 5. Publish | Creates the repo if needed (asking for the name and visibility), commits to a new branch, pushes and opens a pull request. Never force-pushes. |

## Requirements

| Need | Why |
|---|---|
| An AI agent that can read files and run shell commands | It reads the project folder and runs git |
| git | To branch, commit and push |
| A GitHub account with push access to the target repo | To publish |
| The GitHub CLI (`gh`), signed in, or another way to open a pull request | Step 5 opens the PR. Without it, the agent pushes the branch and you open the PR on github.com. |

No packages to install beyond git. With a chat assistant that can't run commands, the skill still writes the README and `docs/` pages; you commit and push them yourself.

## Install

| Where you run it | How |
|---|---|
| An agent that reads skills folders (Claude Code, OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor and the others listed at [agentskills.io](https://agentskills.io)) | Copy this folder into the agent's skills folder as `project-readme-publisher`, for example `git clone https://github.com/Vidwaansinghania/Vault-Build-and-Maintenance.git` and then `cp -r Vault-Build-and-Maintenance/skills/project-readme-publisher ~/.claude/skills/`. Each agent documents its own folder. |
| A chat assistant without skills (ChatGPT, Gemini, Claude.ai, a local model) | Paste everything in `SKILL.md` below the `---` header into custom instructions, a project, a Gem, or the first message, then share the project notes. Publish the files it writes yourself. |

## Using it

```
Publish my Congress Trading Monitor project from the vault to GitHub with a proper README.
```

## What you get back

A README, `docs/` pages and assets on a new branch, a pull request link, and a list of anything inferred, removed or unresolved to check before you merge.

## Licence

Apache-2.0, like the rest of this repo. See [LICENSE](../../LICENSE). Anyone who uses or builds on this work must keep the [NOTICE](../../NOTICE) file and credit Vidwaan Singhania.
