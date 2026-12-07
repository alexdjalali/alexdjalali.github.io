# a.j.djalali

Personal academic blog built with [Hugo](https://gohugo.io/) on an in-repo theme ("Byrne's Euclid", [ADR-0009](docs/adr/0009-byrne-euclid-redesign-in-repo-theme.md)). Deployed to GitHub Pages at [alexdjalali.github.io](https://alexdjalali.github.io/).

## Structure

```
content/
  about.md, cv.md, publications.md, presentations.md, patents.md, projects.md, media.md, gear.md, ai-disclaimer.md
  posts/                    Blog posts (LaTeX math via KaTeX, collapsible code blocks); each lists its `sides`
  sides/                    The three side landing pages (business/, teaching/, academic/ _index.md, served at /<side>/)
  search/                   Site search index
layouts/                    The whole theme: baseof, one folder per page type
  _partials/                Head, header (sides I.–III., shared Writing and About), footer, figure/numeral/glyph helpers, JSON-LD
  _partials/figures/        Generated SVG figures (committed; never hand-edited)
  _shortcodes/              construction (embeds a generated figure), mermaid
assets/
  css/tokens.css            Design tokens: palette, IBM Plex fonts (the only file with colour literals)
  css/*.css, css/pages/     Base, motion, components, content, syntax; one stylesheet per page type
  js/                       reveal.js (scroll reveal), topic-filter, search, timelines, card-deck, share, abstract toggle
data/                       talks.yaml (every talk, its sides, and the source of the Talks Event JSON-LD), topics.json, trusted.json (trusted-by names, each with its sides), locations.json, timeline.json, technologies.json, schema/<page>.json (schema.org objects for that page, e.g. courses); figures/research.json is generated
tools/figures/              Python figure generator (uv, ruff, basedpyright, pytest)
static/
  bib/                      25 individual BibTeX files (publications, dissertation, patents)
  images/, fonts/           Portrait, generated favicons and social cards (images/og/), vendored Font Awesome fonts
  presentations/            Compiled slide decks and two course kits: tiya-applied-ai/ (rebuild with its build/make.sh) and enforcing-engineering-discipline/ (generated; see below)
presentations/              Presentation source files (Markdown, demos); enforcing-engineering-discipline/ holds that course's kit sources, its Tally lab repository and the answer key
resume/                     Resume source (LaTeX) and compiled PDF
hugo.toml                   Site configuration, menu (three sides + Writing, About), params.sides, social links, KaTeX, Google Analytics
```

## Features

- **Byrne's Euclid design**: five-colour palette (red, yellow, blue, black, white), thin IBM Plex, light only (no dark mode)
- **Three sides, two shared Books** ([ADR-0011](docs/adr/0011-three-sides-business-teaching-academic.md)): I Business (Consulting, Systems, Patents), II Teaching (Courses), III Academic (Publications), then the shared, unnumbered Writing and About (Resume, Talks, Media, Gear, AI disclosure). Each side has a landing page at `/business/`, `/teaching/` or `/academic/`, generated as a term page of the `sides` taxonomy, with its own posts and an RSS feed at `/<side>/index.xml`; `/sides/` itself is not rendered. Every post lists one or more of `params.sides` in its `sides` front matter, and the build stops on a missing or unknown side. Home is a door to the three sides, under the Definition, the postulates and the thesis (`params.thesis`)
- **Propositions**: each post is numbered by chronological rank, its description is the "To prove:" line, and it ends with Q.E.D.
- **Generated figures**: every post and data page has an SVG drawn from its own argument or data (see below)
- **Motion**: figures draw themselves and headlines rise word by word as they scroll into view; `prefers-reduced-motion` and no-JS show everything fully drawn
- **Timelines**: static lanes generated from `data/timeline.json`, replaced by the interactive D3 timelines when JS is on
- **Technologies** (Resume): the `{{< technologies >}}` shortcode renders `data/technologies.json`; every icon is vendored in `static/images/tech/` and its entry records the URL it was copied from (Devicon, Simple Icons, LobeHub, or the project's own repo)
- **LaTeX math rendering** via KaTeX with Goldmark passthrough delimiters (`$...$` inline, `$$...$$` display); a post opts in with `math: true` in its front matter, so pages without math load no KaTeX
- **Tags and series**: front matter uses tag slugs; each tag's display name (and the aliases of tags merged into it) lives in `content/tags/<slug>/_index.md`, and every tag groups at least two posts unless it is a topic's first post. Series are `Software Architecture` and `AI-Assisted Engineering`
- **Scripts**: the `customJS` files in `hugo.toml` are concatenated into one deferred, fingerprinted `js/site.js`; Mermaid loads deferred, only on pages using the `mermaid` shortcode, and is configured by `assets/js/mermaid-init.js`
- **Feeds**: `index.xml` carries every post in full; tag and series feeds list only their own posts, as summaries
- **Collapsible code blocks** with language headers and copy-to-clipboard
- **Topic filter and search** on the Writing index; publication abstract toggles; downloadable BibTeX
- **Reveal.js presentations** embedded via custom layout; card-deck navigation on Media
- **Giscus comments**, **JSON-LD** structured data, **Google Analytics** (G-R50JVPX7MP)

## Local Development

```sh
hugo server -D
```

Requires Hugo extended 0.156.0 or newer (the templates use `hugo.Data`; CI pins 0.156.0, developed on 0.169.0) and [uv](https://docs.astral.sh/uv/) for the figure generator.

## Adding a figure for a new post

Figures are SVG partials generated by `tools/figures` and committed under `layouts/_partials/figures/`.

1. Write the post in `content/posts/<slug>.md`. Without further work it gets a default construction derived from the slug.
2. For a figure drawn from the post's argument, add `tools/figures/src/figures/posts/<name>.py` with a builder registered under the post slug, and import it in `posts/__init__.py`:

   ```python
   from figures.model import Figure, FigureContext
   from figures.registry import register
   from figures.svg import B, Fig, rect


   @register("my-new-post")
   def my_post(ctx: FigureContext) -> Figure:
       f = Fig()
       f.grow(rect(20, 20, 60, 40, B))
       return Figure(svg=f.svg(), caption="Describe the figure for screen readers")
   ```

3. Regenerate and review the diff: `cd tools/figures && uv run figures generate`.
4. Run the checks: `uv run figures check` (CI fails when committed output drifts from the generator) and `uv run pytest -q`.

The same command renders the PNG social cards (`static/images/og/<slug>.png`, one per post; `static/images/og/pages/<page>.png`, one per Book page; plus `og-default.png`) and the favicons from the red-triangle mark, using only the fonts vendored in `tools/figures/fonts/` (IBM Plex, plus Noto Sans Math for logic symbols). Each PNG carries a digest of its SVG, the fonts and the resvg version; `figures check` fails when a card is missing or was drawn from an older title, figure, font or renderer. The card headline for `og-default.png` and the Home definition both come from `params.definition` in `hugo.toml`, and their kicker from `params.definitionLabel`; each post card's kicker is the `posts/` entry's name in the main menu (found by `url` or `pageRef`; the entry needs its own `name` and `weight`, since the generator does not read them from the page). Writing is shared (`params.shared = true`, ADR-0011), so the kicker reads `Writing`; a numbered entry would read `Book <numeral> · <name>`, counting only entries that are not shared, as the header does. A post with no `title`, or with front matter that is not valid YAML, fails generation; drafts (`draft: true`, or `published: false` when `draft` is absent) get no figure or card.

Each Book page (`content/<page>.md`) and each side landing page (`content/sides/<side>/_index.md`, ADR-0011, named `<side>`) sets `kicker`, `headline` and `card` in its front matter. The page hero shows the kicker and headline, and the generator draws the same pair over the `card` figure into `static/images/og/pages/<page>.png`, which the page lists under `images`. `card` is a page-figure key from `pages.py` (`<kind>/<key>`) or `definition`; an unknown key, or a `card` without a string `kicker` and `headline`, fails generation. In a headline, `{homes}` stands for the number of entries in `data/locations.json`.

Data-driven figures (research histogram, homes line, career lanes) regenerate from `static/bib/*.bib`, `data/locations.json` and `data/timeline.json` with the same command. The time axis ends at `HORIZON` in `tools/figures/src/figures/data.py`; bump it each year so ongoing bars and the axis keep matching.

## Deployment

Pushes to `main` deploy automatically via GitHub Pages. Pull requests run the same checks (figures, tests, build, links, Lighthouse) without uploading or deploying. The site is served from the `public/` directory at `https://alexdjalali.github.io/`.

The deploy fails on a broken internal link: [lychee](https://lychee.cli.rs/) checks the built `public/` offline with `lychee.toml`. A weekly workflow (`.github/workflows/links.yml`, also runnable by hand) checks external links; `lychee.toml` skips hosts that refuse automated requests. Run either locally with `lychee --config lychee.toml [--offline] --root-dir "$PWD/public" 'public/**/*.html'` after `hugo --minify`.

The deploy also fails when Lighthouse (desktop, median of three runs over six representative pages in `lighthouserc.json`) scores below 1.0 accessibility, 0.95 best practices or 0.9 SEO; performance below 0.9 is only a warning, since shared CI runners score it 15–20 points lower than a workstation; the reports are attached to the run as `lighthouse-reports`. Run it locally with `npx -y @lhci/cli@0.15.1 autorun` after `hugo --minify`.

The course kit's generator sources (`static/presentations/tiya-applied-ai/build/`) live beside the kit they write but are excluded from publishing by the `static` mount in `hugo.toml`.

The three-day *Enforcing Engineering Discipline with AI* kit is generated from `presentations/enforcing-engineering-discipline/kit/` (its own uv project) into `static/presentations/enforcing-engineering-discipline/`, which is never hand-edited. `course.py` is the single source for the schedule (agendas, outline tables and each deck's "Today" slide), `slides.py` holds the decks, and `pages/*.md` the workbooks, assessment kits, facilitator guide, outline, setup page and index. `kit/make.sh` rebuilds the HTML, prints every page to PDF with Chrome, and zips `lab/` (the Tally repository participants use, with its `reference/` configuration and hook tests) into `downloads/tally-lab.zip`. Opening a deck with `?check` lists slides whose content overflows. `solutions/answer-key.patch` applies the fixes for every planted gap to `lab/` (the gate passes with it applied); it isn't linked from the site, but this repository is public.
