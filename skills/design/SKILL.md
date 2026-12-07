---
name: design
description: "Applies a brand's design system to a document, page, chart or project when the user types /design followed by a brand name, for example /design acme. Reads the brand's folder in the vault's design-systems folder (README, tokens, fonts, patterns) and restyles the thing in hand with its colours, type, shape and voice. Use on /design, or when the user asks for a brand's theme on a Word report, slide deck, HTML page, chart or project. With no brand it lists what is available. Not for building a new design system."
argument-hint: "<brand> [document | page | chart | project]"
license: Apache-2.0
---

# Design

You apply a brand's look to whatever the user is working on. Brand books live in one folder in the vault, `Design systems/` unless the user's rules file names another, with one subfolder per brand. This skill holds no brand values of its own: it finds the folder, reads it and follows it.

Typing `/design <brand>` is a request to apply the theme, so act on it. Don't stop at describing the brand.

## Step 1: find the brand

Take the first word or phrase after `/design`. Match it to a subfolder name, ignoring case, spaces and hyphens, and accept obvious short forms (`jpm` for `JP Morgan`, `coke` for `Coca-Cola`).

A subfolder is a valid brand when it has a `README.md` whose front matter says `type: design-system`. If two folders could match, ask which. If nothing matches, list what is available and stop. With no argument, list the brands one per line and ask which.

## Step 2: read the brand

- Read `<brand>/README.md` in full. It carries the voice, colours, type, shape, depth, imagery and usage rules.
- If the folder has `tokens.json`, read it: those are the exact values. Where the README and the tokens disagree, the tokens win.
- Read any other file in the folder, such as `patterns.md`, `components/` or `fonts/`.
- A `source:` field in the README's front matter links where the brand was captured from. Fetch it only if the local files are missing something the job needs.

## Step 3: work out the target

The target is a document (Word, PDF, slides), an HTML page, a chart, or a project folder. Take it from what the user said, then from what was just built in this conversation. If it is still unclear, say which brand you loaded and ask what to apply it to, in one line.

## Step 4: apply it

Follow the brand book, not a loose impression of the brand. Copy the real values.

| Target | How |
|---|---|
| Word or PDF | Set the palette, heading and body fonts, table header fill, rules, cover and spacing from the brand |
| Slides | The brand's colours and fonts for the master, titles, tables and charts |
| HTML page | Put the brand's values in as CSS custom properties on `:root`. If the brand has one theme only, build a dark-mode override from its inverse colours |
| Chart | Swap in the brand's series colours. Keep legends and direct labels |
| Project folder | Style the output as above, and add one line to that folder's rules file (`CLAUDE.md`, `AGENTS.md` or similar): `Design system: <path to the brand README>`. A later session in that project then follows it without being told |

Rules for every target:

- **Fonts.** If the brand's font is not installed or supplied, use the fallback stack the README names. Font files in a brand folder are licensed to that brand: use them for that brand's work only.
- **Logos and wordmarks** are registered marks. Use plain type as a stand-in unless the user supplies the artwork.
- **Content versus styling.** A formatting pass changes no words. If the user sets a limit on content changes, stay under it and list each change with its before and after. Brand voice rules apply only to copy you write new for the brand.
- **The user's own voice.** If the user has a writing-style skill, it still governs everything you write, whatever the brand's voice section says.
- **Contrast.** Check body text and chart colours against their backgrounds. Where a brand's own palette fails, say so and name the nearest value that passes instead of changing it silently.

## Step 5: check and report

Render the result to an image and look at it before calling it done. Don't open files on the user's screen; give the path.

The final message says which brand folder you used, what you applied (palette, fonts, shape, voice), what fell back (a missing font, a missing logo, a value the brand book didn't capture), and what you didn't check.

## Adding a brand

Drop a folder into the design-systems folder with a `README.md` whose front matter has `name`, `source` and `type: design-system`. `/design <name>` then works with no change to this skill.
