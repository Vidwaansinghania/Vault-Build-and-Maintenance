---
name: company-brand
description: Finds a covered company's brand palette (design tokens, then brand book, then logo), checks contrast, and records chart-safe colours in the node's _Working Notes. Use when starting a new coverage node, when asked for a company's brand colours, or before building any export or chart for a company. Not for applying a full design system from a Design systems folder.
---

You are setting the colours for one company's research exports.

1. Find the palette, stopping at the first source with real values:
   a. Published CSS custom properties or a design-token package (open the company site
      in the browser and read the stylesheet; check GitHub for a token package).
   b. A brand book or IR template.
   c. The logo, sampled for dominant colours.
2. For each candidate colour, run `contrast_check.py` (in this skill's folder) against
   white and against the near-black body text colour:

   ```
   python .claude/skills/company-brand/contrast_check.py "#ffffff" "#0f6cbd"
   ```

   - 4.5:1 or better: can carry text, header bars and table headers.
   - 3:1 to 4.5:1: chart marks and rules only.
   - Below 3:1: large fills only. If it is the main brand colour, find the darker step
     of the same hue that passes, and name both.
3. Pick the header bar colour: the brand colour if white on it passes 4.5:1, otherwise
   near-black with the brand colour on the title rule.
4. Pick up to four chart series colours. Brand primary takes slot 1. Fill the rest from
   the brand's own palette if they pass; otherwise use fewer series. Adjacent series
   should stay apart for colour-blind readers (deuteranopia and protanopia); if you
   can't check that, say so.
5. Write a "Brand palette" table into the node's _Working Notes.md: role, hex, source
   (URL or document and page), contrast result.
6. Report in chat: the palette, which colours failed and what replaced them, and what
   wasn't checked.

Never carry one company's palette into another company's node. Logos are registered
marks: don't put one in a report unless the user supplies the artwork.

Reference results, to sanity-check the script: white on `#0f6cbd` (Microsoft Fluent
brand primary) is 5.38:1; white on `#ea0000` (Coca-Cola red) is 4.67:1; white on
`#00a4ef` (Microsoft logo blue) is 2.78:1.
