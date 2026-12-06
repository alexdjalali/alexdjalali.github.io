"""schema.org markup: Courses from ``data/schema/courses.json``, Talks' Events from ``data/talks.yaml``."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pytest
import yaml

from tests.helpers import read_html

pytestmark = pytest.mark.integration


def _ld(html: str) -> list[dict[str, Any]]:
    """Return every JSON-LD object on the page."""
    blocks = re.findall(r'<script type="?application/ld\+json"?>(.*?)</script>', html, re.DOTALL)
    return [json.loads(b) for b in blocks]


def test_courses_page_emits_its_schema_objects(built_site: Path, repo_root: Path) -> None:
    """Each object in ``data/schema/courses.json`` is emitted once, typed and with the schema.org context.

    Why this test is important: search engines read the Course markup as fact; an object dropped or
    emitted on the wrong page misdescribes the courses.
    What it tests: the Course names on ``/courses/`` equal those in the data, in order, each with
    the schema.org context and the Courses URL.
    """
    expected = json.loads((repo_root / "data" / "schema" / "courses.json").read_text(encoding="utf-8"))
    found = [o for o in _ld(read_html(built_site, "courses/index.html")) if o.get("@type") == "Course"]
    assert expected and [o["name"] for o in found] == [o["name"] for o in expected]
    assert all(o["@context"] == "https://schema.org" for o in found)
    assert all(o["url"].endswith("/courses/") for o in found)


def test_talks_page_emits_one_event_per_talk(built_site: Path, repo_root: Path) -> None:
    """``/presentations/`` emits one schema.org Event per entry of ``data/talks.yaml``, in order.

    Why this test is important: the Events used to be a hand-kept copy of the talk list and drifted
    from it (the TIYA delivery credited the wrong performers); one source keeps them in step.
    What it tests: the Event names equal the talk titles, each once; every Event has the context
    and the page URL; each performer list matches the talk's authors (Days 2 and 3: one person),
    and ``data/schema/presentations.json`` is gone.
    """
    talks = yaml.safe_load((repo_root / "data" / "talks.yaml").read_text(encoding="utf-8"))
    found = [o for o in _ld(read_html(built_site, "presentations/index.html")) if o.get("@type") == "Event"]
    assert [o["name"] for o in found] == [t["title"] for t in talks]
    assert all(o["@context"] == "https://schema.org" for o in found)
    assert all(o["url"].endswith("/presentations/") for o in found)
    for event, talk in zip(found, talks, strict=True):
        performers = [p["name"] for p in event["performer"]]
        assert performers == [a["person"] for a in talk["authors"]], talk["title"]
        assert event["startDate"] == str(talk["year"])
        assert event["location"]["name"] == talk["location"]["name"]
    days_two_three = next(o for o in found if o["name"].endswith("Days 2 and 3"))
    assert len(days_two_three["performer"]) == 1
    assert not (repo_root / "data" / "schema" / "presentations.json").exists()


def test_tiya_course_schema_names_both_deliveries_and_a_proposed_day(built_site: Path) -> None:
    """The TIYA Course says three days were taught and a fourth is proposed, with one instance per delivery.

    Why this test is important: search engines read this markup as fact; it must say what the page says.
    What it tests: the description mentions the proposed fourth day; the October instance names two
    instructors and the December instance one.
    """
    found = [o for o in _ld(read_html(built_site, "courses/index.html")) if o.get("@type") == "Course"]
    tiya = next(o for o in found if o["name"] == "Applied AI at TIYA Services")
    assert "fourth" in tiya["description"] and "proposed" in tiya["description"]
    instances = {i["startDate"]: i for i in tiya["hasCourseInstance"]}
    assert len(instances["2026-10-20"]["instructor"]) == 2
    assert [p["name"] for p in instances["2026-12-01"]["instructor"]] == ["AJ Djalali"]
