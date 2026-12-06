"""Layout guards: nothing in a hero escapes its frame, and images and headlines stay bounded."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from figures.content import post_titles
from tests.helpers import read_html, site_stylesheet

pytestmark = pytest.mark.integration


def _rule(css: str, selector: str) -> str:
    """Return the body of the first top-level rule whose selector list is exactly ``selector``."""
    match = re.search(r"(?:^|})" + re.escape(selector) + r"\{([^}]*)\}", css)
    assert match, f"no rule for {selector}"
    return match.group(1)


def _media_blocks(css: str, width: str) -> str:
    """Return the bodies of every ``@media (max-width: <width>)`` block in minified ``css``, joined."""
    starts = list(re.finditer(r"@media\s*\(max-width:\s*" + re.escape(width) + r"\)\{", css))
    assert starts, f"no @media (max-width: {width}) block"
    return "".join(css[m.end() : css.index("}}", m.end()) + 1] for m in starts)


@pytest.mark.parametrize(
    "fig", [".article-hero__fig", ".research-hero__fig", ".disclosure-hero__fig", ".notfound__fig"]
)
def test_narrow_hero_figures_shrink_after_their_base_rule(built_site: Path, fig: str) -> None:
    """Below 64rem each hero figure's 20rem rule comes after its base width rule, so it wins the cascade."""
    css = site_stylesheet(built_site)
    base = css.rfind(fig + "{flex:0 1")
    narrow = [
        m.start()
        for m in re.finditer(re.escape(fig) + r"\{flex:(?:none|0 0 auto);width:min\(20rem,100%\)", css)
    ]
    assert base != -1 and narrow and max(narrow) > base


def test_no_compass_ring_overflows_the_hero_figures(built_site: Path) -> None:
    """The decorative compass ring that spilled past the figure frames is gone from home and articles."""
    pages = ["index.html", "posts/how-i-learned-to-love-the-bomb/index.html"]
    assert [
        p
        for p in pages
        if 'class="compass"' in read_html(built_site, p).replace("class=compass", 'class="compass"')
    ] == []


def test_posts_share_their_generated_card_and_no_ai_image_remains(built_site: Path, repo_root: Path) -> None:
    """Every post's social image is its generated card, and the retired AI images are gone."""
    for slug in post_titles(repo_root / "content" / "posts"):
        html = read_html(built_site, f"posts/{slug}/index.html")
        assert f"images/og/{slug}.png" in html, slug
        assert (repo_root / "static" / "images" / "og" / f"{slug}.png").exists()
        assert "images/posts/" not in html
    retired = ["headshot.png", "suspenders.png", "motorcyle.jpeg", "posts"]
    assert [n for n in retired if (repo_root / "static" / "images" / n).exists()] == []


def test_display_headlines_are_capped_and_narrow_header_stays_compact(built_site: Path) -> None:
    """Headlines top out at 3.75rem, and below 48rem the Books sit on one row under the mark and search."""
    css = site_stylesheet(built_site)
    assert "clamp(2.25rem,4.5vw,3.75rem)" in _rule(css, ".display")
    narrow = _media_blocks(css, "47.99rem")
    assert ".site-header__right{display:contents}" in narrow
    assert ".books__num{display:none}" in narrow


def test_about_article_and_its_text_span_the_page(built_site: Path) -> None:
    """The About article and its text run the full container width, like the Research and Projects pages.

    Why: ``.prose`` caps an element at ``--measure``; on About that cap (on the article, then on its
    paragraphs) read as one narrow column with the rest of the page left empty.
    What: neither the About article nor its children are capped at the measure.
    """
    css = site_stylesheet(built_site)
    assert "about-content prose" in read_html(built_site, "about/index.html")
    assert "max-width:none" in _rule(css, ".about-content.prose")
    assert "--measure" not in "".join(re.findall(r"\.about-content[^{]*\{([^}]*)\}", css))


@pytest.mark.parametrize(
    ("page", "selector"),
    [
        ("projects/index.html", ".projects-content>h2::before"),
        ("courses/index.html", ".courses-content>h2::before"),
    ],
)
def test_section_label_names_the_pages_book(built_site: Path, page: str, selector: str) -> None:
    """The Book label drawn before each section heading matches the page's own kicker.

    Why: the label is a CSS string, so renumbering the Books can leave it naming the wrong Book;
    Courses shares the Projects stylesheet but sits in a different Book (ADR-0011).
    What: the ``::before`` content's numeral equals the numeral in the page's kicker.
    """
    kicker = re.search(r'<p class="?kicker"?>(Book [IVX]+\.)', read_html(built_site, page))
    rule = _rule(site_stylesheet(built_site), selector)
    assert kicker and f'content:"{kicker.group(1)} "' in rule


def test_narrow_books_wrap_instead_of_scrolling_off_screen(built_site: Path) -> None:
    """Below 48rem the Books wrap to a second row rather than hide past the edge in a scroller.

    Why: the nav's scrollbar is hidden, so an off-screen Book (About, at 390px wide) looks absent.
    What: the narrow ``.books`` rule wraps, and only the sub-nav keeps the horizontal scroller.
    """
    narrow = _media_blocks(site_stylesheet(built_site), "47.99rem")
    books = re.findall(r"\.books\{([^}]*)\}", narrow)
    assert books and any("flex-wrap:wrap" in b for b in books)
    assert not any("overflow-x" in b for b in books)
    assert "overflow-x:auto" in _rule(narrow, ".subnav__inner")


def test_resume_technology_logos_are_icon_sized(built_site: Path) -> None:
    """The Resume's Technologies logos are capped at icon size, not drawn at the full prose width."""
    assert read_html(built_site, "cv/index.html").count("tech-icon") > 0
    rule = _rule(site_stylesheet(built_site), ".tech-icon img")
    assert "width:2.25rem" in rule and "height:2.25rem" in rule


def test_resume_lists_do_not_inherit_the_publications_list_style(built_site: Path) -> None:
    """On the Resume, award items drop the publications page's padding, rules and timeline dots."""
    css = site_stylesheet(built_site)
    rule = _rule(css, ".cv-page .cv-list>li")
    assert "padding:0" in rule and "border-bottom:0" in rule
    assert ".cv-page .cv-list>li::before,.cv-page .cv-list>li::after{content:none}" in css


def test_talk_figures_are_thumbnails_beside_their_citation(built_site: Path) -> None:
    """A talk's figure is a capped thumbnail beside its citation, not a full-width banner above it."""
    css = site_stylesheet(built_site)
    assert re.search(r"max-width:\s*\d+(?:\.\d+)?rem", _rule(css, ".talks-content .cv-list>li>.fig-frame"))
    assert "grid-template-columns" in css[css.index(".talks-content .cv-list>li{") :]
    html = read_html(built_site, "presentations/index.html")
    assert html.count("talk-body") == html.count("<svg role=") > 0
