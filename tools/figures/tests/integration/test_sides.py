"""The three sides (ADR-0011): every post and talk belongs to a known side, and each side has its page."""

from __future__ import annotations

import re
import shutil
import tomllib
from html import unescape
from pathlib import Path
from typing import Any

import pytest
import yaml

from tests.helpers import hugo_build, published_posts, read_html, scratch_site

pytestmark = pytest.mark.integration

SIDES = ["business", "teaching", "academic"]


def _sides_of(post: Path) -> list[str]:
    """Return the ``sides`` list in a post's YAML front matter, in flow or block style."""
    front = yaml.safe_load(post.read_text(encoding="utf-8").split("---", 2)[1])
    sides = front.get("sides") if isinstance(front, dict) else None
    assert isinstance(sides, list), f"{post.name} has no sides list"
    return [str(s) for s in sides]


@pytest.mark.parametrize("side", SIDES)
def test_side_feed_lists_exactly_its_posts(built_site: Path, repo_root: Path, side: str) -> None:
    """A side's RSS feed carries the posts tagged with that side and no others.

    Why this test is important: a reader who follows one side must not get the other two.
    What it tests: the item links in the side's feed equal the posts whose ``sides`` include it.
    """
    expected = {f"/posts/{p.stem}/" for p in published_posts(repo_root) if side in _sides_of(p)}
    feed = built_site / side / "index.xml"
    assert feed.is_file(), f"no feed at /{side}/index.xml"
    links = set(re.findall(r"<link>https?://[^/]+(/posts/[^<]+/)</link>", feed.read_text(encoding="utf-8")))
    assert links == expected


@pytest.mark.parametrize(
    ("front", "label"),
    [("", "no sides"), ("sides: [marketing]\n", "an unknown side"), ("sides: business\n", "a scalar side")],
)
def test_post_without_a_known_side_fails_the_build(
    repo_root: Path, tmp_path: Path, front: str, label: str
) -> None:
    """A post with no sides, a side outside the three, or a bare scalar stops ``hugo`` and names the file.

    Why this test is important: a typo would otherwise create a silent ``/sides/<typo>/`` page and
    hide the post from every side's landing page; a scalar ``sides: business`` must get the same
    message, not a template type error.
    What it tests: the build exits non-zero, and stderr names the post and the allowed sides.
    """
    site = scratch_site(repo_root, tmp_path / "site")
    bad = site / "content" / "posts" / "zz-bad-side.md"
    bad.write_text(
        f'---\ntitle: Bad\ndate: 2026-01-01\ndescription: "x"\ntags: ["ai"]\n{front}---\nBody.\n',
        encoding="utf-8",
    )
    proc = hugo_build(site)
    assert proc.returncode != 0, f"build passed with {label}"
    assert "zz-bad-side" in proc.stderr
    assert "business, teaching, academic" in proc.stderr


def test_side_lists_agree(repo_root: Path) -> None:
    """``params.sides``, the numbered menu entries and the ``content/sides`` folders agree.

    Why this test is important: the guard, the menu numerals and the landing pages all read the
    side list; if one copy drifts, a side loses its menu entry or its numeral.
    What it tests: the identifiers of the top-level menu entries without ``shared``, by weight,
    equal ``params.sides``, and each side has exactly one landing-page folder.
    """
    config = tomllib.loads((repo_root / "hugo.toml").read_text(encoding="utf-8"))
    menu = config["languages"]["en"]["menu"]["main"]
    numbered = sorted(
        (e for e in menu if "parent" not in e and not e.get("params", {}).get("shared")),
        key=lambda e: e["weight"],
    )
    assert [e["identifier"] for e in numbered] == config["params"]["sides"]
    folders = {p.name for p in (repo_root / "content" / "sides").iterdir() if p.is_dir()}
    assert folders == set(config["params"]["sides"])


KICKERS = {"business": "Book I.", "teaching": "Book II.", "academic": "Book III."}


def _menu_children(repo_root: Path, side: str) -> list[str]:
    """Return the URLs (``/x/``) of the main-menu children of ``side``, the side's own page excluded."""
    config = tomllib.loads((repo_root / "hugo.toml").read_text(encoding="utf-8"))
    menu = config["languages"]["en"]["menu"]["main"]
    urls = [f"/{e['url'].strip('/')}/" for e in menu if e.get("parent") == side]
    return [u for u in urls if u != f"/{side}/"]


@pytest.mark.parametrize("side", SIDES)
def test_landing_page_shows_its_kicker_actions_pages_and_posts(
    built_site: Path, repo_root: Path, side: str
) -> None:
    """``/<side>/`` is the side's landing page: kicker, a call to action, its pages, its posts only.

    Why this test is important: each side must stand on its own (ADR-0011); a reader who arrives
    for teaching should not have to wade through consulting posts to find a course.
    What it tests: the hero kicker, a ``btn`` link inside the call-to-action block, a link to
    every sub-page in the side's menu entry, and the post links equal the posts tagged with it.
    """
    html = read_html(built_site, f"{side}/index.html")
    kicker = re.search(r'<p class="?kicker"?>([^<]*)</p>', html)
    assert kicker and kicker.group(1) == KICKERS[side]
    cta = re.search(r'class="?side-cta"?(.*?)</div>', html, re.DOTALL)
    assert cta and re.search(r'class="?btn', cta.group(1))
    pages = set(re.findall(r'class="?side-pages__link"? href="?([^" >]+)', html))
    assert pages == set(_menu_children(repo_root, side))
    posts = set(re.findall(r'href="?(/posts/[^/" >]+/)', html))
    expected = {f"/posts/{p.stem}/" for p in published_posts(repo_root) if side in _sides_of(p)}
    assert posts == expected


def test_sides_list_page_is_not_rendered(built_site: Path) -> None:
    """The taxonomy list ``/sides/`` is neither rendered nor listed in the sitemap.

    Why this test is important: the three landing pages are the entry points; a bare list of
    term names at ``/sides/`` would be a fourth, unstyled one that search engines could index.
    What it tests: no ``sides/index.html``, and no ``/sides/`` URL in ``sitemap.xml``.
    """
    assert not (built_site / "sides" / "index.html").exists()
    assert "/sides/" not in read_html(built_site, "sitemap.xml")


def test_landing_breadcrumb_skips_the_sides_list(built_site: Path) -> None:
    """The breadcrumb JSON-LD on ``/business/`` is Home then Business, with no ``/sides/`` step.

    Why this test is important: ``/sides/`` is not rendered, so a breadcrumb item pointing at it
    would send search engines to a missing page.
    What it tests: the BreadcrumbList positions are exactly 1 and 2, and no item names ``/sides/``.
    """
    html = read_html(built_site, "business/index.html")
    crumbs = re.search(r'"BreadcrumbList".*?</script>', html, re.DOTALL)
    assert crumbs
    assert re.findall(r'"position":\s*(\d+)', crumbs.group(0)) == ["1", "2"]
    assert "/sides/" not in crumbs.group(0)


def test_writing_page_links_to_each_side(built_site: Path) -> None:
    """``/posts/`` offers a "Read by side" link to each landing page.

    Why this test is important: the side feeds and pages are useless if a reader on the shared
    Writing page cannot find them.
    What it tests: the ``side-links`` row links to ``/business/``, ``/teaching/`` and ``/academic/``.
    """
    html = read_html(built_site, "posts/index.html")
    row = re.search(r'class="?side-links"?(.*?)</p>', html, re.DOTALL)
    assert row
    assert re.findall(r'href="?(/[a-z]+/)', row.group(1)) == [f"/{s}/" for s in SIDES]


def _active_book(html: str) -> str | None:
    """Return the text of the Primary nav link marked ``aria-current="true"``, or ``None``."""
    nav = re.search(r'<nav aria-label="?Primary"?.*?</nav>', html, re.DOTALL)
    link = nav and re.search(r'aria-current="?true"?>(.*?)</a>', nav.group(0), re.DOTALL)
    return unescape(re.sub(r"<[^>]+>", "", link.group(1))).strip() if link else None


def test_kickers_match_their_book(built_site: Path) -> None:
    """Every page's kicker names the Book its nav highlights; shared Books name no Book number.

    Why this test is important: kickers are hand-written in front matter and templates, so a
    renumbered menu leaves stale ones behind (ADR-0011 moved every Book).
    What it tests: on each built page whose Primary nav marks an entry current, a numbered entry
    (``II. Teaching``) means the first kicker starts with ``Book II.``, a shared entry means the
    kicker holds no ``Book ``; and no built page anywhere still says ``Book IV``.
    """
    checked = 0
    for page in sorted(built_site.rglob("*.html")):
        html = page.read_text(encoding="utf-8")
        rel = page.relative_to(built_site).as_posix()
        assert "Book IV" not in html, rel
        book = _active_book(html)
        if book is None:
            continue
        kicker = re.search(r'<p class="?kicker"?>([^<]*)</p>', html)
        numeral = re.match(r"([IVX]+)\. ", book)
        if numeral:
            assert kicker, f"{rel}: no kicker under {book}"
            assert unescape(kicker.group(1)).startswith(f"Book {numeral.group(1)}."), rel
        else:
            assert not kicker or "Book " not in kicker.group(1), rel
        checked += 1
    assert checked > 20, "expected most pages to highlight a Book"


def _talks(repo_root: Path) -> list[dict[str, Any]]:
    """Return the entries of ``data/talks.yaml``."""
    talks: list[dict[str, Any]] = yaml.safe_load(
        (repo_root / "data" / "talks.yaml").read_text(encoding="utf-8")
    )
    return talks


def _talk_titles(html: str) -> list[str]:
    """Return the talk titles on a page, in order, without quotes or the final period."""
    titles = re.findall(r'class="?pub-title"?>(.*?)</span>', html, re.DOTALL)
    return [unescape(re.sub(r"<[^>]+>", "", t)).strip().strip('"').rstrip(".") for t in titles]


@pytest.mark.parametrize("side", SIDES)
def test_landing_page_lists_its_talks(built_site: Path, repo_root: Path, side: str) -> None:
    """``/<side>/`` lists exactly the talks whose ``sides`` include it.

    Why this test is important: a talk that serves two audiences (the IDEaS talk) must reach both,
    and a talk must never leak onto a side it does not belong to.
    What it tests: the talk titles on the landing page equal the data's titles for that side.
    """
    expected = [str(t["title"]) for t in _talks(repo_root) if side in t["sides"]]
    assert _talk_titles(read_html(built_site, f"{side}/index.html")) == expected


def test_talks_page_groups_each_talk_once_under_its_first_side(built_site: Path, repo_root: Path) -> None:
    """``/presentations/`` groups the talks under Business, Teaching, Academic, each talk once.

    Why this test is important: the full list stays at its old URL (ADR-0011, Decision 6); a talk
    with two sides must not appear twice there.
    What it tests: the group headings in ``params.sides`` order, each led by its side's Book numeral
    from the landing kicker (``I. Business``), so the numeral holds even when a side has no talks;
    and each group's titles equal the data's titles whose first side is that group, in data order.
    """
    html = read_html(built_site, "presentations/index.html")
    groups = re.findall(r'<section class="?talks-group"?.*?</section>', html, re.DOTALL)
    headings = [re.search(r"<h2[^>]*>(.*?)</h2>", g, re.DOTALL) for g in groups]
    texts = [" ".join(re.sub(r"<[^>]+>", " ", h.group(1)).split()) if h else None for h in headings]
    assert texts == ["I. Business", "II. Teaching", "III. Academic"]
    talks = _talks(repo_root)
    for side, group in zip(SIDES, groups, strict=True):
        assert _talk_titles(group) == [str(t["title"]) for t in talks if t["sides"][0] == side], side


def test_talks_page_invites_speaking_requests(built_site: Path, repo_root: Path) -> None:
    """``/presentations/`` opens with a speaker pitch and an "Invite me to speak" email button.

    Why this test is important: the talks page is the speaker page; without the button an
    organizer has to hunt for an address.
    What it tests: a solid button labelled "Invite me to speak" whose href is a mailto to
    ``params.email`` with the subject ``Speaking inquiry``.
    """
    email = tomllib.loads((repo_root / "hugo.toml").read_text(encoding="utf-8"))["params"]["email"]
    html = read_html(built_site, "presentations/index.html")
    button = re.search(r'<a href="?([^" >]+)"? class="?btn btn--solid"?[^>]*>(.*?)</a>', html, re.DOTALL)
    assert button and "Invite me to speak" in button.group(2)
    assert button.group(1) == f"mailto:{email}?subject=Speaking%20inquiry"


@pytest.mark.parametrize("bad", ["[]", "[marketing]"])
def test_talk_without_a_known_side_fails_the_build(repo_root: Path, tmp_path: Path, bad: str) -> None:
    """A talk with no sides, or an unknown one, stops ``hugo`` and names ``data/talks.yaml``.

    Why this test is important: a talk with a bad side would vanish from every landing page and from
    its group on ``/presentations/`` without a sound.
    What it tests: the build exits non-zero, and stderr names the data file and the allowed sides.
    """
    site = scratch_site(repo_root, tmp_path / "site")
    shutil.copy(repo_root / "content" / "presentations.md", site / "content" / "presentations.md")
    talks = site / "data" / "talks.yaml"
    text = talks.read_text(encoding="utf-8")
    talks.write_text(text.replace("sides: [business]", f"sides: {bad}", 1), encoding="utf-8")
    proc = hugo_build(site)
    assert proc.returncode != 0, f"build passed with sides: {bad}"
    assert "data/talks.yaml" in proc.stderr
    assert "business, teaching, academic" in proc.stderr


def test_landing_page_without_a_card_fails_naming_its_file(repo_root: Path, tmp_path: Path) -> None:
    """A landing page whose ``card`` is missing stops ``hugo`` with a message naming its ``_index.md``.

    Why this test is important: the landing layout splits ``card`` into a figure kind and key; a
    missing field would otherwise fail with an index error that names no content file.
    What it tests: with ``card`` removed from the Teaching landing page, the build exits non-zero
    and stderr names ``content/sides/teaching/_index.md`` and ``card``.
    """
    site = scratch_site(repo_root, tmp_path / "site")
    page = site / "content" / "sides" / "teaching" / "_index.md"
    text = page.read_text(encoding="utf-8")
    page.write_text(re.sub(r"^card: .*\n", "", text, count=1, flags=re.MULTILINE), encoding="utf-8")
    proc = hugo_build(site)
    assert proc.returncode != 0, "build passed without a card"
    assert "content/sides/teaching/_index.md" in proc.stderr
    assert "card" in proc.stderr


BUSINESS_NAMES = ["Georgia Tech", "Zapier", "Salesforce", "Tableau", "StartX", "Nuance"]


@pytest.mark.parametrize(
    ("page", "label", "names"),
    [
        ("business/index.html", "Trusted By", BUSINESS_NAMES),
        ("consulting/index.html", "Trusted By", BUSINESS_NAMES),
        ("academic/index.html", "Education", ["Stanford", "Northwestern"]),
        ("teaching/index.html", None, []),
    ],
)
def test_trust_row_names_only_its_sides_organizations(
    built_site: Path, page: str, label: str | None, names: list[str]
) -> None:
    """Business and Consulting name clients and employers; Academic names its schools; Teaching none.

    Why this test is important: a single "Trusted By" row mixed universities into a sales list
    (ADR-0011); each side should show the proof its own audience cares about.
    What it tests: the row's label and its linked names, in ``data/trusted.json`` order, or no row.
    """
    html = read_html(built_site, page)
    row = re.search(r'<div class="?consulting__trust"?>(.*?)</div>', html, re.DOTALL)
    if label is None:
        assert row is None
        return
    assert row
    shown = re.search(r'<p class="?label"?>([^<]*)</p>', row.group(1))
    assert shown and shown.group(1) == label
    found = re.findall(r'class="?consulting__name"?[^>]*>([^<]+)</a>', row.group(1))
    assert [unescape(n) for n in found] == names
