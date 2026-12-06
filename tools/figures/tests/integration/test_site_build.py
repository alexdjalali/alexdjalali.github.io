"""The in-repo theme builds, keeps every URL, and shows three sides plus Writing and About (ADR-0011)."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

from tests.helpers import nav_links, published_posts, read_html

pytestmark = pytest.mark.integration

PAGES = [
    "index.html",
    "posts/index.html",
    "publications/index.html",
    "presentations/index.html",
    "patents/index.html",
    "projects/index.html",
    "about/index.html",
    "cv/index.html",
    "media/index.html",
    "consulting/index.html",
    "gear/index.html",
    "ai-disclaimer/index.html",
    "search/index.html",
    "archives/index.html",
    "series/index.html",
    "tags/index.html",
    "404.html",
    "index.json",
    "index.xml",
]


def test_hugo_config_has_no_theme_and_coder_is_gone(repo_root: Path) -> None:
    """The root ``theme`` key, ``themes/coder`` and ``.gitmodules`` are all absent."""
    config = tomllib.loads((repo_root / "hugo.toml").read_text(encoding="utf-8"))
    assert "theme" not in config  # [params.giscus] theme is a nested key and allowed
    assert not (repo_root / "themes" / "coder").exists()
    assert not (repo_root / ".gitmodules").exists()


def test_every_pre_redesign_url_still_renders(built_site: Path, repo_root: Path) -> None:
    """Every URL that existed before the redesign has a non-empty built file."""
    posts = sorted(p.stem for p in published_posts(repo_root))
    assert posts, "expected posts in content/posts"
    for rel in [*PAGES, *(f"posts/{slug}/index.html" for slug in posts)]:
        path = built_site / rel
        assert path.is_file() and path.stat().st_size > 0, rel


def test_primary_nav_has_three_sides_and_two_shared_books(built_site: Path) -> None:
    """The primary nav numbers the three sides and leaves the shared Writing and About unnumbered.

    Why this test is important: the numerals are the site's map (ADR-0011); a shared entry that
    loses its ``shared`` flag would shift every numeral after it.
    What it tests: the exact link texts, numerals included, in menu order.
    """
    links = nav_links(read_html(built_site, "index.html"))["Primary"]
    assert links == ["I. Business", "II. Teaching", "III. Academic", "Writing", "About"]


SUBNAV = {
    "Business sections": ["Overview", "Consulting", "Systems", "Patents"],
    "Teaching sections": ["Overview", "Courses"],
    "Academic sections": ["Overview", "Publications"],
    "About sections": ["About", "Resume", "Talks", "Media", "Gear", "AI disclosure"],
}


@pytest.mark.parametrize(
    ("page", "label"),
    [
        ("consulting/index.html", "Business sections"),
        ("projects/index.html", "Business sections"),
        ("patents/index.html", "Business sections"),
        ("courses/index.html", "Teaching sections"),
        ("publications/index.html", "Academic sections"),
        ("presentations/index.html", "About sections"),
        ("cv/index.html", "About sections"),
        ("gear/index.html", "About sections"),
    ],
)
def test_book_pages_show_subnav(built_site: Path, page: str, label: str) -> None:
    """A page under a side or under About renders that entry's sub-navigation.

    Why this test is important: the sub-nav is how a reader moves within a side; ``match`` and
    ``url`` live in different menu entries and drift apart silently.
    What it tests: each page shows exactly its entry's children, in menu order.
    """
    assert nav_links(read_html(built_site, page)).get(label) == SUBNAV[label]


def test_no_coder_artifacts_in_output(built_site: Path) -> None:
    """No Coder stylesheet or colour-scheme class survives in the built site."""
    html = read_html(built_site, "index.html")
    assert "coder" not in " ".join(re.findall(r'href="([^"]+\.css)"', html))
    assert "colorscheme" not in html
    assert not list(built_site.glob("css/coder*.css"))


def test_no_build_tooling_is_published(built_site: Path) -> None:
    """Course-kit generator sources under ``static/`` (scripts, partial templates) stay out of the site."""
    kit_build = built_site / "presentations" / "tiya-applied-ai" / "build"
    assert [p for p in kit_build.rglob("*") if p.is_file()] == []  # Hugo may leave the empty folder
    scripts = [p.relative_to(built_site) for p in built_site.rglob("*") if p.suffix in {".py", ".sh"}]
    assert scripts == []
    assert (built_site / "presentations" / "tiya-applied-ai" / "index.html").exists()
