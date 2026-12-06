# ADR-0011: Three Independent Sides: Business, Teaching, Academic

**Date**: 2026-12-05
**Status**: Accepted
**Status history**: Proposed 2026-12-05 → Accepted 2026-12-05
**Amended**: 2026-12-05, during implementation (see *Amendments*, below the Decision)
**Deciders**: a.j.djalali
**Supersedes**: the four-Book primary menu of [ADR-0009](0009-byrne-euclid-redesign-in-repo-theme.md) (Decision, *Navigation*), as amended by [ADR-0010](0010-patents-book.md)
**Related**: [ADR-0008](0008-404-rss-series-responsive-enhancements.md) (RSS), [ADR-0010](0010-patents-book.md) (narrow-nav wrapping)

## Context

The author's work now draws three different audiences, and each one arrives looking for something
different. A company that might hire him wants consulting offers, shipped systems and proof. An
organization that might book a course or workshop wants the courses, what participants built and a
way to ask for one. A colleague, program committee or student wants the papers, the dissertation
and the academic talks.

The four Books from ADR-0009 (I. Writing, II. Research, III. Projects, IV. About) sort the site by
*kind of artifact*, not by audience, so every visitor has to assemble their own view:

- Consulting sits under About (`content/consulting.md`, kicker `Book IV. · Consulting`), next to
  Gear and Media.
- Courses sit under Projects (`content/courses.md`, `Book III. · Courses`), beside the systems.
- Talks (`content/presentations.md`) is one hand-written list under Research. Workshops from 2026,
  a founder session and LSA abstracts from 2008 sit in the same list, and the TIYA course appears
  twice.
- Patents sit under Research (ADR-0010), although they are industry work from the Ask Data years.
- The home page leads with a consulting band (`layouts/_partials/home.html:18-35`). An academic
  visitor meets a sales pitch first, and a teaching visitor finds no route to the courses at all.
- The 18 posts carry topic tags only, so nothing says which audience a post serves.

## Decision

The site keeps one domain, one Hugo build and one theme. The primary menu becomes three numbered
**sides**, followed by two shared, unnumbered entries:

`I. Business · II. Teaching · III. Academic · Writing · About`

1. **Each side gets a landing page** at a new URL, written for its own audience. The page opens
   with a pitch, the evidence for it and one call to action. It then lists that side's pages, posts
   and talks.

   | Side | Landing page | Sub-pages (existing URLs, unchanged) | Call to action |
   |---|---|---|---|
   | I. Business | `/business/` | Consulting `/consulting/`, Systems `/projects/`, Patents `/patents/` | Book a call (`params.bookingURL`) |
   | II. Teaching | `/teaching/` | Courses `/courses/` | Ask about a course or workshop for your team |
   | III. Academic | `/academic/` | Publications `/publications/` | Read the papers; dissertation link |
   | Writing (shared) | `/posts/` | Series, tags, archive | none |
   | About (shared) | `/about/` | Resume `/cv/`, All talks `/presentations/`, Media, Gear, AI disclosure | none |

   Business is the new home of Patents; the patents figure and BibTeX links stay as ADR-0010 set
   them.

2. **Every post belongs to one or more sides.** A new Hugo taxonomy, `sides`, has exactly three
   terms: `business`, `teaching` and `academic`. Each post lists one or more in its front matter.
   The landing pages list their side's posts from this taxonomy. Hugo also builds
   `/sides/<side>/` and an RSS feed per side, so a reader can follow one side without the other
   two. The first assignment follows the topic tags: AI-assisted engineering, architecture and
   distributed systems go to `business`; `education` goes to `teaching`; `formal-semantics` and
   `nlp` research go to `academic`. A post that serves two audiences, such as the graduate-course
   post or the interviewer post, lists both.

3. **Talks become data with a side.** The talk list moves from hand-written HTML in
   `content/presentations.md` to `data/talks.yaml`. Each entry carries the existing fields
   (authors, title, venue, year, links, abstract, BibTeX, figure) plus `side`. Each landing page
   renders its own side's talks. `/presentations/` renders all of them, grouped by side, so
   existing links keep working. The duplicate TIYA entry is merged in the move.

4. **The home page becomes a door.** The definition and postulates stay at the top. Under them,
   three cards, one per side, each give a one-line pitch, a piece of evidence and the side's call to
   action. The consulting band moves to `/business/`. The latest propositions follow the door, under
   the heading "Writing".

5. **Book numerals follow the menu.** Only the three sides are numbered. Every hard-coded "Book N."
   kicker is updated to match: the 11 `kicker:` lines in `content/*.md` and the six templates that
   print "Book I." (`layouts/posts/list.html`, `posts/single.html`, `series/term.html`,
   `_default/terms.html`, `_default/archives.html`, `_partials/home.html`). Posts drop the "Book I."
   prefix and keep "Proposition N.".

6. **No URL moves.** Every existing page keeps its URL, as ADR-0009 also guaranteed, so no
   redirects or aliases are needed. The three landing pages and the `/sides/` pages are new URLs.

## Alternatives Considered

| Alternative | Pros | Cons |
|---|---|---|
| **Three sides on one site, shared Writing and About (chosen)** | One build, one theme, one audience to grow. Each audience gets its own front door without losing the others. Existing URLs survive. | The menu grows from four entries to five. The posts need a one-time side assignment. |
| Three sub-sites, each with its own header, menu and footer (`/business/`, `/teaching/`, `/academic/`), with the root page as a door only | The sides are fully separated inside one domain; a visitor never sees another side's menu. | About twice the template work: three header and footer variants, and shared pages need a rule for which header they show. Rejected by the author. |
| Three separate domains | Fully independent audiences and search ranking. | Three sites to maintain, three places to build an audience, and the credentials (Stanford, Ask Data, Georgia Tech) that support every side are split up. Rejected by the author. |
| Keep the four Books; tag pages and posts by audience | Smallest change. | The menu stays organized by kind of artifact, so the problem in *Context* remains; consulting stays under About. |
| Side as a front-matter param, not a taxonomy | No new taxonomy pages. | No per-side list pages or RSS feeds for free; the landing pages would filter `site.RegularPages` by hand. |

No third-party tool applies: the change is the site's own information architecture, built with
Hugo menus, taxonomies and data files that the site already uses.

## Architecture Diagram

```mermaid
graph TD
    Home["/ home: definition, postulates, three-side door, latest writing"]
    Home --> B["/business/ (new)"]
    Home --> T["/teaching/ (new)"]
    Home --> A["/academic/ (new)"]
    Home --> W["/posts/ Writing (shared)"]
    B --> Consulting["/consulting/"]
    B --> Projects["/projects/ Systems"]
    B --> Patents["/patents/"]
    T --> Courses["/courses/"]
    A --> Pubs["/publications/"]
    About["/about/ (shared)"] --> CV["/cv/"]
    About --> Talks["/presentations/ all talks"]
    Posts[("content/posts/*.md<br/>front matter: sides")] --> Tax["sides taxonomy<br/>/sides/&lt;side&gt;/ + RSS"]
    Tax --> B
    Tax --> T
    Tax --> A
    TalkData[("data/talks.yaml<br/>side per talk")] --> B
    TalkData --> T
    TalkData --> A
    TalkData --> Talks
    Menu["hugo.toml menu.main<br/>3 numbered sides + 2 shared"] --> Header["layouts/_partials/header.html"]
```

## Reference Example

The header numbers every top-level menu entry by position, `layouts/_partials/header.html:11-15`
@ `b2118f2`:

```go-html-template
{{- range $i, $book := .Site.Menus.main -}}
  {{- $on := false -}}
  {{- range $book.Params.match }}{{ if hasPrefix $path . }}{{ $on = true }}{{ end }}{{ end -}}
  <a href="{{ $book.URL | relLangURL }}" class="ul{{ if $on }} on{{ end }}"{{ if $on }} aria-current="true"{{ end }}><span class="books__num">{{ partial "roman.html" (add $i 1) }}.</span> {{ $book.Name }}</a>
{{- end -}}
```

Proposed: a menu entry carries `params.shared = true` to be printed without a numeral, and the
header numbers only the entries without it.

```toml
# proposed (hugo.toml)
[taxonomies]
  tag = "tags"
  series = "series"
  side = "sides"

[[languages.en.menu.main]]
identifier = "business"
name = "Business"
weight = 1
url = "business/"
[languages.en.menu.main.params]
match = ["/business/", "/consulting/", "/projects/", "/patents/", "/sides/business/"]

[[languages.en.menu.main]]
identifier = "writing"
name = "Writing"
weight = 4
url = "posts/"
[languages.en.menu.main.params]
shared = true
match = ["/posts/", "/tags/", "/series/", "/archives/"]
```

## Amendments

Amended 2026-12-05, while building it. The decision above stands as written; these points record
what the build settled.

- **Decision 2, landing pages.** The landing pages *are* the `sides` term pages. Each
  `content/sides/<side>/_index.md` sets `url: /<side>/`, so the page renders at `/business/`,
  `/teaching/` or `/academic/` (not `/sides/<side>/`), with its feed at `/<side>/index.xml`. The
  taxonomy list `/sides/` is not rendered (`build: {render: never, list: never}` in
  `content/sides/_index.md`), and the breadcrumb skips it.
- **Decision 3, a talk's sides.** A talk lists `sides`, one or more, as a post does, so a talk that
  serves two audiences sits on both landing pages. On `/presentations/` it appears once, under its
  first side.
- **Decision 3, TIYA.** The two TIYA entries are two deliveries, not a duplicate: Days 1–2,
  co-taught with Alex Rhodeen on October 20–21, 2026, and Days 2–3, taught by A.J. alone on
  December 1–2, 2026. They are corrected and kept apart, not merged.
- **Enforcement, kickers.** The kicker check is an integration test over the built site
  (`test_sides.py::test_kickers_match_their_book`) rather than a `figures check` rule: it reads the
  kicker and the highlighted menu entry from the same built page, which covers templates as well
  as front matter.
- **Negative, figures.** The three landing cards reuse existing figures (Business:
  `projects/perceptivepanda`; Teaching: `courses/tiya-applied-ai`; Academic:
  `projects/dissertation`); only the social cards are new.

## Enforcement

- Every post lists at least one side, and only the three known ones. The post template (`layouts/posts/single.html`) calls
  `layouts/_partials/sides-guard.html`, which stops the build with `errorf` when a post has no
  `sides`, a side outside `params.sides`, or a bare scalar instead of a list. CI's Hugo build fails,
  so the deploy never runs. `test_sides.py::test_post_without_a_known_side_fails_the_build` proves it.
- Every talk in `data/talks.yaml` has a `sides` list of known sides. The same partial stops the
  build from the talks page and partial (`test_talk_without_a_known_side_fails_the_build`).
- Kickers match the menu. An integration test over the built site,
  `test_sides.py::test_kickers_match_their_book`, reads each page's kicker and its highlighted menu
  entry and fails on a mismatch (see *Amendments*; it replaced the planned `figures check` rule).
- `params.sides`, the numbered menu entries and the `content/sides/` folders agree
  (`test_side_lists_agree`).
- Whether each side's pitch, evidence and call to action are right is the author's judgment,
  reviewed when the landing pages are written.

## Gaps & Unknowns

- **Assumptions:**
  - No existing URL needs to move. Checked: every sub-page in the table keeps its current path, and
    the new pages use new paths.
  - Hugo builds per-term RSS feeds for a new taxonomy with no extra output configuration. Checked:
    `hugo.toml` lists `[outputs]` for `home` only, so taxonomy and term pages keep Hugo's default
    HTML and RSS outputs. Verify `/sides/business/index.xml` in the first story's build.
  - Five menu entries fit the narrow navigation. Not verified: ADR-0010 made the narrow nav wrap to a
    second row rather than hide an entry, but five labels at 390 px have not been rendered.
- **Questions nobody asked:**
  - Where do talks that serve two audiences go? The IDEaS workshop "Enforcing Engineering Discipline
    with AI" is both teaching and business. If `side` must be a list, the data shape changes before
    the first story.
  - What does the Teaching call to action link to before a workshop-offer page exists: the booking
    link, email, or a short form? The Teaching story needs the answer.
  - Should "Trusted by" on the business page list only clients and employers, with Stanford and
    Northwestern moved to education? The Business story needs the answer.
- **Case against this decision:** Five top-level entries and three landing pages are more to keep
  current than four Books, and a side with little fresh content will look stale on its own page.
  The answer is that each landing page is built from the taxonomy and `data/talks.yaml`, so a new
  post or talk appears on the right side with no landing-page edit. The hand-written part is the
  pitch, which changes rarely.

## Consequences

### Positive

- Each audience lands on a page written for it, with one call to action, and can subscribe to that
  side alone through its RSS feed.
- Consulting stops being a sub-page of About; Courses stops being a sub-page of Projects.
- Talks become data, so the same entry renders on its side's page and in the full list without
  being copied, and the duplicate TIYA entry disappears.
- Existing links, search results and social shares keep working; no URL changes.

### Negative

- Every post gains a front-matter field, and every new post must set it (enforced by the build).
- The Byrne-style "Book I–IV" sequence breaks: Writing and About lose their numerals, and every
  hard-coded kicker changes once.
- Three new social cards are needed for the landing pages; their figures are reused (see
  *Amendments*).

### Risks

- The narrow navigation may wrap awkwardly with five entries. The first story renders it at 390 px
  and 768 px before anything else depends on it.
- A post assigned to the wrong side is hidden from the audience it was written for. The author
  reviews the full assignment table once, in the plan.

## Implementation Notes

- **Order of work:**
  1. Menu, header numbering and kickers.
  2. The `sides` taxonomy, with every post assigned.
  3. `data/talks.yaml` and the talks partial.
  4. The three landing pages and their social cards.
  5. The home-page door.
  6. Documentation.
- **Testing:**
  - Unit tests in `tools/figures/tests/unit/` pin the new figures and the kicker check.
  - The CI Hugo build proves the `errorf` guards fire. Each guard gets a one-off negative check: a
    post without `sides` must fail the build.
  - CI's offline link check covers every link.
  - A browser pass covers the home door, the three landing pages, a post and the narrow nav, at
    desktop and 390 px.
- **Rollback:** The change is templates, front matter and data in one repository. Reverting the
  merge commit restores the four Books, because no URL was moved or deleted.
- **Cross-cutting layers this decision reaches:**

  | Layer | What changes |
  |---|---|
  | Config | `hugo.toml`: menu and `side` taxonomy |
  | Templates | header, home, posts list and single, series, terms, archives, one landing layout (`layouts/sides/term.html`), talks, trusted-by, call-to-action and sides-guard partials |
  | Content | 18 posts' front matter, 11 page kickers, three new landing pages |
  | Data | new `data/talks.yaml` |
  | Generator | `tools/figures`: three page cards and the shared Writing kicker; the kicker check is an integration test |
  | CSS | door cards, side landing layout |
  | Docs | `README.md` layout and Books description; `CLAUDE.md` *Writing a post* (the required `sides` field) and *Where things are* |
  | CI | `lighthouserc.json` gains the three landing URLs; `.github/workflows/hugo.yml` is unchanged, since its build, figures check, link check and Lighthouse steps cover the new pages |
  | Schema.org | `data/` structured data reviewed for page-type changes |
  | Search | the home JSON index (`layouts/_default/index.json`) covers posts only, so the landing pages are not indexed and no change is made |

## Quality Checklist

### Architecture & Design

- [x] ADR addresses a real architectural concern (not a trivial implementation detail)
- [x] Alternatives section has at least 2 genuine options
- [x] Consequences section is honest about trade-offs
- [x] Implementation notes include a testing strategy
- [x] Architecture diagram accurately reflects the change

### Implementation Readiness

- [x] Decision is clear enough for an implementer unfamiliar with the codebase
- [x] Affected files/modules are identified
- [x] Testing strategy covers unit, integration, and edge cases
- [x] Rollback plan is defined (if applicable)
- [x] Documentation requirements are identified
