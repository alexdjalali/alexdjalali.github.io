"""Small helpers shared by the integration tests."""

from __future__ import annotations

import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path

from figures.content import post_titles


def published_posts(repo_root: Path) -> list[Path]:
    """Return the post files Hugo publishes (drafts excluded, by the generator's own rule), sorted."""
    posts = repo_root / "content" / "posts"
    return [posts / f"{slug}.md" for slug in post_titles(posts)]


def read_html(site: Path, rel: str) -> str:
    """Return the text of ``rel`` inside the built site."""
    return (site / rel).read_text(encoding="utf-8")


def site_stylesheet(site: Path) -> str:
    """Return the text of the one bundled stylesheet the built home page links."""
    match = re.search(r'href="?(/css/site[^"\s>]*\.css)', read_html(site, "index.html"))
    assert match, "built home page does not link the site stylesheet"
    return (site / match.group(1).lstrip("/")).read_text(encoding="utf-8")


class _NavLinks(HTMLParser):
    """Collect the link texts inside every ``<nav aria-label=...>``, keyed by label."""

    def __init__(self) -> None:
        super().__init__()
        self.navs: dict[str, list[str]] = {}
        self._label: str | None = None
        self._in_a = False
        self._buf = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag == "nav" and a.get("aria-label"):
            self._label = a["aria-label"]
            self.navs.setdefault(self._label or "", [])
        elif tag == "a" and self._label is not None:
            self._in_a, self._buf = True, ""

    def handle_data(self, data: str) -> None:
        if self._in_a:
            self._buf += data

    def handle_endtag(self, tag: str) -> None:
        if tag == "a" and self._in_a and self._label is not None:
            text = " ".join(self._buf.split())
            if text:
                self.navs[self._label].append(text)
            self._in_a = False
        elif tag == "nav":
            self._label = None


def nav_links(html: str) -> dict[str, list[str]]:
    """Return ``{aria-label: [link text, ...]}`` for every labelled ``<nav>`` in ``html``."""
    parser = _NavLinks()
    parser.feed(html)
    return parser.navs


def scratch_site(repo_root: Path, work: Path) -> Path:
    """Copy enough of the site into ``work`` for ``hugo -s work`` to build it, and return ``work``.

    Copies ``layouts``, ``assets``, ``data`` and ``i18n``, the posts, and ``content/sides`` when it
    exists (posts carry sides, so their term pages must come along). Git info is switched off
    because the copy is not a repository.
    """
    for name in ("layouts", "assets", "data", "i18n"):
        shutil.copytree(repo_root / name, work / name)
    config = (repo_root / "hugo.toml").read_text(encoding="utf-8")
    (work / "hugo.toml").write_text(
        config.replace("enableGitInfo = true", "enableGitInfo = false"), encoding="utf-8"
    )
    shutil.copytree(repo_root / "content" / "posts", work / "content" / "posts")
    sides = repo_root / "content" / "sides"
    if sides.is_dir():
        shutil.copytree(sides, work / "content" / "sides")
    return work


def hugo_build(site: Path) -> subprocess.CompletedProcess[str]:
    """Run the real ``hugo`` on ``site`` into ``site/public`` and return the finished process."""
    hugo = shutil.which("hugo")
    assert hugo, "hugo is required"
    return subprocess.run(
        [hugo, "-s", str(site), "-d", str(site / "public")], capture_output=True, text=True, check=False
    )
