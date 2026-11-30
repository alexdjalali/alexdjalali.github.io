# ADR-0010: Patents Become Their Own Book

**Date**: 2026-11-29
**Status**: Accepted
**Deciders**: a.j.djalali

## Context

ADR-0009 set four Books in the primary menu. The nine patents lived at the bottom of the
Publications page (Book II), under the papers and the dissertation, and the research-output figure
stacked them in with the papers. Patents are a different kind of output (industry work from the Ask
Data years, not peer-reviewed research), and buried there they were easy to miss.

## Decision

- Add **Patents** as Book III at `/patents/` (`content/patents.md`, `layouts/patents/single.html`),
  a top-level entry with no sub-nav. Projects becomes Book IV and About Book V; every kicker and the
  home corollary cards are renumbered to match.
- Move the patent list off Publications unchanged (citations, abstracts, BibTeX links). The
  BibTeX files stay in `static/bib/`, so no download URL changes.
- Give the page its own generated figure, `pages/patent-output`: patents per year, granted (red)
  stacked under pending applications (yellow). An entry is pending when its BibTeX note names an
  Application. `research-output` now stacks papers and the dissertation only.
- `data/figures/research.json` gains `patents_granted` and `patents_pending`.

## Alternatives

| Option | Why not |
|---|---|
| Patents as a third sub-nav item under Research | Keeps them in the research Book they don't belong to, and the request was a top-bar entry. |
| Patents as the last Book (VI after About) | About is the colophon; the output Books read better together. |

## Consequences

- `/publications/#patents` no longer exists; the one in-site link (`data/timeline.json`) points at
  `/patents/`. The resume PDF's "full listing" link still lands on `/publications/`, which now
  points onward to the Patents Book; update `resume/` and rebuild its PDF when next edited.
- Five Books overflowed the narrow (< 48rem) one-row nav, whose scrollbar is hidden, so About
  vanished off-screen at 390px. The narrow nav now tracks its labels tighter (0.1em, 0.75rem gaps),
  fitting one row at 390px, and wraps to a second row on smaller phones; only the sub-nav still scrolls.
