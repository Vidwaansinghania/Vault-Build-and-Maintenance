# CLAUDE.md — Coverage

> Read the root CLAUDE.md first. Map: [[_Index]]. History: [[_Changelog]].

One node per company. Each node is a full report split into numbered notes 00–09, plus
a company _Index, a _Working Notes file, exports and an Excel model. `_Template/` is the
blank node: copy it, rename the folder to the company, and change the tag in its
_Index from coverage-template to coverage-node.

## Node rules

- Every node is identical. Front matter on each note: title, ticker, parent: "[[_Index]]", tags.
- Navigation line under each heading: > Back to [[_Index]] · Prev: [[..]] · Next: [[..]]
- Footers cite sources by linking [[09 - Appendices & Data#Sources]].
- Flag every estimate as [est.] or [consensus].
- Wikilinks inside a node stay bare. Every node has the same note names, so links from
  outside a node are path-qualified ([[Coverage/<Company>/_Index]]).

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
- One shared export script that every node imports. Fix layout there, never in a node.
- Rebuild exports after any change to a rating, a target or a disclosure. A corrected
  note with a stale PDF beside it is worse than neither.
- Vault plumbing (file paths, script names, "re-run this") stays out of the PDF and DOCX.
- A revision supersedes, never deletes: old working notes and exports move to the
  node's superseded/ folder.
