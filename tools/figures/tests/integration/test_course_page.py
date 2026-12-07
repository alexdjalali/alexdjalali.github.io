"""The Courses page presents its three courses; the post explaining the graduate course names no school."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from tests.helpers import read_html

pytestmark = pytest.mark.integration

NAME = "Professional Software Engineering for AI and Distributed Systems"
POST_SLUG = "professional-software-engineering-for-ai-and-distributed-systems"
POST = f"content/posts/{POST_SLUG}.md"
COURSE_REPO = "https://github.com/alexdjalali/professional-software-engineering"
ORION_REPO = "https://github.com/alexdjalali/orion"


def _cards(built_site: Path) -> list[str]:
    """Return the HTML of each ``.project-card`` on the Courses page, cut at the next card or the footer."""
    html = read_html(built_site, "courses/index.html")
    return [part.split("<footer", 1)[0] for part in re.split(r'<div class="?project-card"?>', html)[1:]]


def test_the_post_names_no_institution_and_links_both_public_repositories(repo_root: Path) -> None:
    """The course stands on its own: no school named, two public repositories linked, solutions private."""
    text = (repo_root / POST).read_text(encoding="utf-8")
    assert not re.search(r"georgia tech|gatech", text, re.IGNORECASE)
    assert COURSE_REPO in text
    assert ORION_REPO in text
    assert "The solutions are not public." in text


def test_the_new_course_card_follows_the_existing_one_and_is_neutral_and_linked(built_site: Path) -> None:
    """TIYA keeps the first card; the graduate course is second, names no school, and links repos and post."""
    cards = _cards(built_site)
    assert len(cards) == 3
    assert "Applied AI at TIYA Services" in cards[0]
    new = cards[1]
    assert NAME in new
    assert len(re.findall(r"<svg\b", new)) == 1
    assert not re.search(r"georgia tech|gatech", new, re.IGNORECASE)
    for href in (COURSE_REPO, ORION_REPO, f"/posts/{POST_SLUG}/"):
        assert href in new


def test_the_course_has_structured_data_with_a_provider_and_no_institution(repo_root: Path) -> None:
    """The Course object names the course and its provider and invents no offering or venue."""
    courses = json.loads((repo_root / "data" / "schema" / "courses.json").read_text(encoding="utf-8"))
    mine = next(c for c in courses if c["name"] == NAME)
    assert mine["@type"] == "Course"
    assert mine["provider"] == {"@type": "Person", "name": "AJ Djalali"}
    assert "hasCourseInstance" not in mine
    assert not re.search(r"georgia|gatech", json.dumps(mine), re.IGNORECASE)


def test_each_course_card_states_its_format_and_the_open_course_invites_instructors(built_site: Path) -> None:
    """Both cards open with a format line; the open course tells instructors how to get the solutions."""
    tiya, course, _ = _cards(built_site)
    for card in (tiya, course):
        assert re.search(r'class="?course-meta', card)
    assert "Onsite" in tiya and "Graduate" in course
    assert "calendly.com/alex-djalali/30min" in course


def test_the_tiya_materials_are_grouped_by_day(built_site: Path) -> None:
    """Ten loose buttons become a kit row and one row per day, so the card reads like the other one.

    Why this test is important: the TIYA card carries the most links on the page; without rows a
    reader cannot tell which materials belong to which day, and the proposed Day 4 must sit apart.
    What it tests: the card has five material rows: the kit, Days 1-3 and the proposed Day 4.
    """
    tiya = _cards(built_site)[0]
    rows = re.findall(r'<(?:li|div) class="?course-materials__row', tiya)
    assert len(rows) == 5  # the kit, Days 1-3, and the proposed Day 4


def test_the_tiya_card_names_both_deliveries_and_a_proposed_fourth_day(built_site: Path) -> None:
    """The TIYA card says who taught which days when, and lists Day 4 as proposed with working links.

    Why this test is important: the course ran twice (Days 1-2 in October with Alex Rhodeen, Days
    2-3 in December by AJ alone), and Day 4 is a proposal; the page must not claim it was taught.
    What it tests: the format line says a fourth day is proposed; the text names October, December
    and Rhodeen; a "Day 4 (proposed)" row links the outline, slides and workbook, and each link
    resolves to a file in the built site.
    """
    tiya = _cards(built_site)[0]
    meta = re.search(r'class="?course-meta label"?>([^<]*)<', tiya)
    assert meta and "a fourth proposed" in meta.group(1)
    text = re.sub(r"<[^>]+>", " ", tiya)
    assert "October" in text and "December" in text and "Rhodeen" in text
    day4 = r'<li class="?course-materials__row"?><span class="?label"?>Day 4 \(proposed\)</span>(.*?)</li>'
    row = re.search(day4, tiya)
    assert row
    links = re.findall(r'href="?(/presentations/tiya-applied-ai/[^" >]+)', row.group(1))
    assert [link.rsplit("/", 1)[1] for link in links] == [
        "day4-outline.html",
        "day4-slides.html",
        "participant-workbook-day4.html",
    ]
    for link in links:
        assert (built_site / link.lstrip("/")).is_file(), link


DISCIPLINE = "Enforcing Engineering Discipline with AI"
KIT = "/presentations/enforcing-engineering-discipline/"


def test_the_discipline_course_card_is_last_and_links_a_working_kit(built_site: Path) -> None:
    """The three-day discipline course gets the third card, with its figure, format and kit.

    Why this test is important: the card is how a buyer finds the course; a dead kit link or a
    missing format line sells a course that can't be inspected.
    What it tests: the third card names the course, draws one figure, opens with a format line
    saying three days, links the post it grew out of and a booking call, and every kit link on it
    resolves to a file in the built site, the lab zip included.
    """
    card = _cards(built_site)[2]
    assert DISCIPLINE in card
    assert len(re.findall(r"<svg\b", card)) == 1
    meta = re.search(r'class="?course-meta label"?>([^<]*)<', card)
    assert meta and "Three days" in meta.group(1)
    assert "/posts/anatomy-revisited/" in card
    assert "calendly.com/alex-djalali/30min" in card
    links = re.findall(rf'href="?({re.escape(KIT)}[^" >]*)', card)
    assert any(link.endswith("tally-lab.zip") for link in links)
    for link in links:
        target = built_site / link.lstrip("/")
        assert (target / "index.html" if link.endswith("/") else target).is_file(), link
