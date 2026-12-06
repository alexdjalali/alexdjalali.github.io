# ADR-0010: Patents Get Their Own Page Under Research

**Date**: 2026-11-29
**Status**: Accepted
**Superseded in part by**: [ADR-0011](0011-three-sides-business-teaching-academic.md) (Patents moves from Research to Business; the page itself stands)
**Deciders**: a.j.djalali

## Context

ADR-0009 set four Books in the primary menu. The nine patents lived at the bottom of the
Publications page (Book II), under the papers and the dissertation, and the research-output figure
stacked them in with the papers. Patents are a different kind of output (industry work from the Ask
Data years, not peer-reviewed research), and buried there they were easy to miss.

## Decision

- Add a **Patents** page at `/patents/` (`content/patents.md`, `layouts/patents/single.html`) as
  the third sub-page of Research (Book II), after Publications and Talks. Its kicker is
  `Book II. · Patents`; the four Books and their numbering are unchanged.
- Move the patent list off Publications unchanged (citations, abstracts, BibTeX links). The
  BibTeX files stay in `static/bib/`, so no download URL changes.
- Give the page its own generated figure, `pages/patent-output`: patents per year, granted (red)
  stacked under pending applications (yellow). An entry is pending when its BibTeX note names an
  Application. `research-output` now stacks papers and the dissertation only.
- `data/figures/research.json` gains `patents_granted` and `patents_pending`.

## Alternatives

| Option | Why not |
|---|---|
| Patents as a fifth top-level Book (III) | Tried first and shipped briefly; patents are research output and read better beside Publications and Talks than as a peer of Projects and About. |
| Keep patents as a section of Publications | Leaves them at the bottom of a long page under work of a different kind. |

## Consequences

- `/publications/#patents` no longer exists; the one in-site link (`data/timeline.json`) points at
  `/patents/`. The resume PDF's "full listing" link still lands on `/publications/`, which points
  onward to Patents; update `resume/` and rebuild its PDF when next edited.
- While Patents was briefly a fifth Book, the narrow (< 48rem) one-row nav overflowed its hidden
  scrollbar and hid About at 390px. That fix stays: the narrow nav tracks its labels tighter (0.1em,
  0.75rem gaps) and wraps to a second row rather than scrolling a Book out of sight; only the
  sub-nav still scrolls.
