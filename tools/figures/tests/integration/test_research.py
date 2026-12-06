"""Research, Talks and Patents pages: figures, generated counts, and the retained links and toggles."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

from tests.helpers import read_html

pytestmark = pytest.mark.integration


def _hrefs(text: str, cls: str) -> list[str]:
    return re.findall(rf'<a [^>]*href="?([^"\s>]+)"?[^>]*class="?[^">]*{cls}', text) + re.findall(
        rf'<a [^>]*class="?[^">]*{cls}[^>]*href="?([^"\s>]+)', text
    )


def _bib_stems(repo_root: Path) -> list[str]:
    return [p.stem for p in (repo_root / "static" / "bib").glob("*.bib")]


def test_research_hero_counts_match_bib_files(built_site: Path, repo_root: Path) -> None:
    """The Publications lede quotes the paper count from the .bib file names and lists no patents."""
    stems = _bib_stems(repo_root)
    papers = sum("patent" not in f and "dissertation" not in f for f in stems)
    html = read_html(built_site, "publications/index.html")
    assert f"{papers} papers and a doctoral dissertation" in html
    assert "fig-pages-research-output-cap" in html
    assert "patents.google.com" not in html


def test_patents_hero_counts_and_lists_every_patent(built_site: Path, repo_root: Path) -> None:
    """The Patents Book quotes the patent count and links every patent's BibTeX file once."""
    patents = sorted(f for f in _bib_stems(repo_root) if "patent" in f)
    html = read_html(built_site, "patents/index.html")
    assert f"{len(patents)} patents" in html
    assert "fig-pages-patent-output-cap" in html
    linked = sorted(re.findall(r'href="?/bib/([^"/\s>]+)\.bib', html))
    assert linked == patents


@pytest.mark.parametrize("page", ["publications", "patents"])
def test_every_bib_link_resolves(built_site: Path, page: str) -> None:
    """Each local .bib href on the page points at a file in the built site."""
    html = read_html(built_site, f"{page}/index.html")
    local = [h for h in re.findall(r'href="?(/bib/[^"\s>]+\.bib)', html)]
    assert local
    for href in local:
        assert (built_site / href.lstrip("/")).is_file(), href


@pytest.mark.parametrize("page", ["publications", "patents"])
def test_abstract_toggle_selector_matches_each_abstract(built_site: Path, repo_root: Path, page: str) -> None:
    """Each source ``<li>`` with an abstract still yields one ``.pub-abstract`` for the toggle."""
    source = (repo_root / "content" / f"{page}.md").read_text(encoding="utf-8")
    expected = len(re.findall(r'class="pub-abstract"', source))
    html = read_html(built_site, f"{page}/index.html")
    assert expected > 0
    assert len(re.findall(r'class="?pub-abstract"?', html)) == expected


def test_talks_has_a_figure_per_talk_and_all_links(built_site: Path, repo_root: Path) -> None:
    """Every talk in ``data/talks.yaml`` renders once with its figure, its links and its BibTeX.

    Why this test is important: the talks moved from hand-written HTML to data (ADR-0011); a field
    the partial forgets to render would silently drop a slide deck or a citation.
    What it tests: one figure and one ``talk-body`` per entry, every link URL and BibTeX path in
    the data, and the Day 1 materials the October delivery added.
    """
    talks = yaml.safe_load((repo_root / "data" / "talks.yaml").read_text(encoding="utf-8"))
    html = read_html(built_site, "presentations/index.html")
    assert len(talks) == 9
    assert html.count("<svg role=") == html.count("talk-body") == len(talks)
    for talk in talks:
        for href in [link["url"] for link in talk.get("links", [])] + [talk.get("bib")]:
            if href:
                assert re.search(rf'href="?{re.escape(href)}"?', html), href
    for day1 in ("day1-slides.html", "participant-workbook-day1.html"):
        assert f"/presentations/tiya-applied-ai/{day1}" in html
