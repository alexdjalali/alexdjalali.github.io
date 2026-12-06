"""Home page (ADR-0011): the Definition and postulates, a thesis, a door to the three sides, then Writing."""

from __future__ import annotations

import json
import re
import tomllib
from html import unescape
from pathlib import Path

import pytest

from tests.helpers import published_posts, read_html

pytestmark = pytest.mark.integration

SIDES = ["business", "teaching", "academic"]


def _config(repo_root: Path) -> dict[str, object]:
    """Return ``hugo.toml`` parsed."""
    return tomllib.loads((repo_root / "hugo.toml").read_text(encoding="utf-8"))


def _door_cards(html: str) -> list[str]:
    """Return the HTML of each door card, in page order."""
    door = re.search(r'<section class="?door"?.*?</section>', html, re.DOTALL)
    assert door, "no door section"
    return re.findall(r'<article class="?card door__card.*?</article>', door.group(0), re.DOTALL)


def _text(fragment: str) -> str:
    """Return ``fragment`` without tags, unescaped, with whitespace collapsed."""
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def _definition(repo_root: Path) -> str:
    """Return ``params.definition`` from ``hugo.toml``."""
    params = _config(repo_root)["params"]
    assert isinstance(params, dict)
    return str(params["definition"])


def test_home_keeps_the_definition_and_six_figures(built_site: Path, repo_root: Path) -> None:
    """The Definition stays, and the Writing grid shows up to six post figures and nothing else.

    Why this test is important: the door must not crowd out the site's Definition or the writing.
    What it tests: the Definition sentence, ``min(6, posts)`` post figures, and no leftover
    consulting band, trust names or corollaries.
    """
    html = read_html(built_site, "index.html")
    assert _definition(repo_root) in _text(html)
    n_posts = len(published_posts(repo_root))
    assert html.count("<svg role=img") + html.count('<svg role="img"') == min(6, n_posts)
    for gone in ("consulting__trust", "consulting__line", "corollary", "home-latest"):
        assert gone not in html, gone


def test_layouts_take_the_email_from_config(repo_root: Path) -> None:
    """No template hard-codes the contact address; every mailto reads ``params.email``.

    Why this test is important: the address sat in two templates before ADR-0011, and a change of
    address would have left one of them stale.
    What it tests: the value of ``params.email`` occurs in no file under ``layouts/``.
    """
    params = _config(repo_root)["params"]
    assert isinstance(params, dict) and params.get("email")
    stale = [
        p.relative_to(repo_root).as_posix()
        for p in sorted((repo_root / "layouts").rglob("*.html"))
        if str(params["email"]) in p.read_text(encoding="utf-8")
    ]
    assert stale == []


def test_home_kicker_is_the_definition_label(built_site: Path, repo_root: Path) -> None:
    """The kicker above the Definition is ``params.definitionLabel``, the label the default card uses.

    Why this test is important: the home kicker and the default social card must name the same
    label; with the Books renumbered (ADR-0011) it no longer carries a Book number of its own.
    What it tests: the first kicker in the home hero equals ``params.definitionLabel`` in ``hugo.toml``.
    """
    params = _config(repo_root)["params"]
    assert isinstance(params, dict)
    html = read_html(built_site, "index.html")
    kicker = re.search(r'<div class="?home-hero__text"?>\s*<p class="?kicker"?>([^<]*)</p>', html)
    assert params["definitionLabel"] and kicker and unescape(kicker.group(1)) == params["definitionLabel"]


def test_home_states_the_thesis(built_site: Path, repo_root: Path) -> None:
    """The one-sentence thesis from ``params.thesis`` sits between the postulates and the door.

    Why this test is important: the thesis is the site's signature claim; it must come from one
    place in config so it cannot drift between pages.
    What it tests: the ``thesis`` paragraph holds ``params.thesis`` and precedes the door.
    """
    params = _config(repo_root)["params"]
    assert isinstance(params, dict) and params.get("thesis")
    html = read_html(built_site, "index.html")
    thesis = re.search(r'<p class="?thesis"?>(.*?)</p>', html, re.DOTALL)
    assert thesis and str(params["thesis"]) in _text(thesis.group(1))
    assert html.index("postulates") < thesis.start() < html.index("door__card")


def test_door_has_one_card_per_side_in_order(built_site: Path, repo_root: Path) -> None:
    """The door shows Business, Teaching and Academic, numbered and linked to their landing pages.

    Why this test is important: the home page is where a visitor picks a side; a missing or
    misnumbered card breaks the map the header draws (ADR-0011).
    What it tests: three cards, kickers ``Book I``–``Book III``, titles linking ``/<side>/``, each
    with its pitch and at least one call to action.
    """
    cards = _door_cards(read_html(built_site, "index.html"))
    assert len(cards) == len(SIDES)
    for numeral, side, card in zip(["I", "II", "III"], SIDES, cards, strict=True):
        assert re.search(rf'class="?label door__book"?>Book {numeral}<', card), side
        assert re.search(rf'class="?door__title"?><a href="?/{side}/"?', card), side
        assert re.search(r'class="?door__pitch"?>[^<]+<', card), side
        assert re.search(r'class="?btn', card), side


def test_door_calls_to_action_reach_the_right_place(built_site: Path, repo_root: Path) -> None:
    """Business books a call, Teaching emails a workshop inquiry, Academic opens the publications.

    Why this test is important: these buttons are how the site turns a visit into work; a wrong
    target loses the inquiry silently.
    What it tests: the booking URL on Business, a mailto to ``params.email`` with the subject
    ``Workshop inquiry`` on Teaching, and ``/publications/`` on Academic.
    """
    params = _config(repo_root)["params"]
    assert isinstance(params, dict)
    business, teaching, academic = _door_cards(read_html(built_site, "index.html"))
    assert re.search(rf'href="?{re.escape(str(params["bookingURL"]))}"?', business)
    assert f"mailto:{params['email']}?subject=Workshop%20inquiry" in teaching
    assert re.search(r'href="?/publications/"?', academic)


def test_door_counts_come_from_generated_data(built_site: Path, repo_root: Path) -> None:
    """The Academic and Business proof lines quote the generated research.json totals.

    Why this test is important: hand-typed counts go stale the day a paper or patent is added.
    What it tests: Academic's proof names ``papers`` papers and Business's names ``patents``
    patents, both read from ``data/figures/research.json``.
    """
    research = json.loads((repo_root / "data" / "figures" / "research.json").read_text(encoding="utf-8"))
    business, _, academic = _door_cards(read_html(built_site, "index.html"))
    proof = {
        k: re.search(r'class="?door__proof"?>(.*?)</p>', v, re.DOTALL)
        for k, v in (("b", business), ("a", academic))
    }
    assert proof["b"] and f"{research['patents']} patents" in _text(proof["b"].group(1))
    assert proof["a"] and f"{research['papers']} papers" in _text(proof["a"].group(1))


def test_home_grid_opens_with_the_newest_proposition(built_site: Path, repo_root: Path) -> None:
    """The Writing grid, headed "Writing", starts at the newest post.

    Why this test is important: below the door, the home page's only job is to show the latest
    writing under the shared Book's name; a stale order or the old heading would hide it.
    What it tests: the grid heading reads "Writing" and its first card links the post with the
    latest ``date``.
    """

    def date(post: Path) -> str:
        found = re.search(r"^date:\s*\"?([^\s\"]+)", post.read_text(encoding="utf-8"), re.MULTILINE)
        assert found, post
        return found.group(1)

    newest = max(published_posts(repo_root), key=date)
    html = read_html(built_site, "index.html")
    heading = re.search(r'<h2 id="?props"?>([^<]*)</h2>', html)
    assert heading and unescape(heading.group(1)).strip() == "Writing"
    grid = html[html.index("card-grid") :]
    first = re.search(r'href="?(/posts/[^/"]+/)', grid)
    assert first and first.group(1) == f"/posts/{newest.stem}/"
