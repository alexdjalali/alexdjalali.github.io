"""Build the course kit into static/presentations/enforcing-engineering-discipline/.

Decks come from ``slides.py``, agendas and the index from ``course.py``, and every other
page from ``pages/*.md``. Run through ``make.sh``, which supplies the ``markdown`` package.

    uv run --with markdown python build.py           # HTML only
    uv run --with markdown python build.py --pdf     # HTML, then PDFs and the lab zip
"""

from __future__ import annotations

import html
import re
import subprocess
import sys
import zipfile
from pathlib import Path

import markdown

import course
from slides import DECKS, Slide

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / "static" / "presentations" / "enforcing-engineering-discipline"
LAB = HERE.parent / "lab"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family='
    "IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;600;700&family="
    'IBM+Plex+Serif:ital,wght@0,400;0,600;1,400&display=swap">\n'
)
MARK = '<span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>'
LAB_SKIP = {".venv", "__pycache__", ".pytest_cache", ".ruff_cache"}
e = html.escape


def page(title: str, body: str, css: str, extra_head: str = "") -> str:
    """Wrap ``body`` in a complete, self-contained HTML document."""
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{e(title)}</title>\n{FONTS}<style>\n{css}</style>\n{extra_head}"
        f"</head>\n<body>\n{body}\n</body>\n</html>\n"
    )


def inline(text: str) -> str:
    """Escape ``text`` and render `code` spans inside it."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", e(text))


# ---------------------------------------------------------------- decks


def slide_body(kind: str, title: str, items: list[str], day: int) -> str:
    """Return the inner HTML of one slide."""
    h = f"<h2>{inline(title)}</h2>"
    if kind in ("title", "section"):
        meta = "".join(f"<p>{inline(i)}</p>" for i in items)
        tag = "h1"
        return f"{MARK}<{tag}>{inline(title)}</{tag}><div class='meta'>{meta}</div>"
    if kind == "agenda":
        rows = "".join(
            f"<li class='k-{b.kind}'><span>{b.start}</span><b>{e(b.code)}</b>{e(b.title)}</li>"
            for b in course.day(day).blocks
        )
        return f"{h}<ol class='agenda'>{rows}</ol>"
    if kind == "columns":
        cols = "".join(
            f"<div><h3>{inline(c.split(':', 1)[0])}</h3><p>{inline(c.split(':', 1)[1])}</p></div>"
            for c in items
        )
        return f"{h}<div class='cols' style='--n:{len(items)}'>{cols}</div>"
    if kind == "stat":
        big = f"<p class='big'>{e(items[0])}</p>"
        return f"<p class='label'>{inline(title)}</p>{big}<p class='cap'>{inline(items[1])}</p>"
    if kind == "quote":
        quote = f"<blockquote>{inline(items[0])}</blockquote>"
        return f"<p class='label'>{inline(title)}</p>{quote}<p class='cap'>{inline(items[1])}</p>"
    if kind == "code":
        lang = items[0][5:] if items and items[0].startswith("lang:") else ""
        lines = items[1:] if lang else items
        return f"{h}<pre data-lang='{e(lang)}'><code>{e(chr(10).join(lines))}</code></pre>"
    if kind == "flow":
        boxes = "<i>→</i>".join(f"<span>{inline(s)}</span>" for s in items)
        return f"{h}<div class='flow'>{boxes}</div>"
    tag = {"lab": "Lab", "demo": "Demo"}.get(kind, "")
    chip = f"<p class='tag'>{tag}</p>" if tag else ""
    lis = "".join(f"<li>{inline(i)}</li>" for i in items)
    listtag = "ol" if kind == "lab" else "ul"
    return f"{chip}{h}<{listtag}>{lis}</{listtag}>"


def deck(day: int, slides: list[Slide]) -> str:
    """Render one day's deck as a presentable, printable HTML document."""
    d = course.day(day)
    parts: list[str] = []
    for n, (kind, title, items, note) in enumerate(slides, 1):
        minutes = re.match(r"(\d+) min", note)
        chip = f"<p class='min'>{minutes.group(1)} min</p>" if minutes else ""
        foot = f"<footer>{e(course.TITLE)} · Day {day} · {e(d.name)}<span>{n}</span></footer>"
        parts.append(
            f"<section class='slide s-{kind}' data-n='{n}'><div class='in'>"
            f"{slide_body(kind, title, items, day)}{chip}</div>{foot}"
            f"<aside class='note'>{inline(note)}</aside></section>"
        )
    body = (
        f"<main class='deck'>{''.join(parts)}</main>"
        "<nav class='bar'><button id='prev' aria-label='Previous'>←</button>"
        "<span id='pos'></span><button id='next' aria-label='Next'>→</button>"
        "<button id='notes'>Notes (N)</button><button id='full'>Full screen (F)</button></nav>"
        f"<script>{(HERE / 'deck.js').read_text(encoding='utf-8')}</script>"
    )
    css = (HERE / "deck.css").read_text(encoding="utf-8")
    return page(f"Day {day} slides · {course.TITLE}", body, css)


# ---------------------------------------------------------------- pages


def masthead(kicker: str, title: str, sub: str) -> str:
    """Return the shared page header: brand mark, kit link, kicker, title, subtitle."""
    return (
        "<header class='mast'><div class='wrap'>"
        f"<p class='top'>{MARK}<a href='index.html'>← Course kit</a></p>"
        f"<p class='kicker'>{inline(kicker)}</p><h1>{inline(title)}</h1>"
        f"<p class='sub'>{inline(sub)}</p></div></header>"
    )


def schedule_table(day: int) -> str:
    """Return the day's schedule as an HTML table."""
    rows = "".join(
        f"<tr class='k-{b.kind}'><td class='t'>{b.start}–{b.end}</td><td>{e(b.code)}</td>"
        f"<td><strong>{e(b.title)}</strong>{'<br>' + e(b.summary) if b.summary else ''}</td></tr>"
        for b in course.day(day).blocks
    )
    return (
        "<div class='scroll'><table class='sched'><thead><tr><th>Time</th><th></th>"
        f"<th>Block</th></tr></thead><tbody>{rows}</tbody></table></div>"
    )


def render_md(text: str) -> tuple[dict[str, str], str]:
    """Split a page's ``key: value`` header from its Markdown and render the body."""
    head, _, body = text.partition("\n---\n")
    meta = dict((k.strip(), v.strip()) for k, v in (ln.split(":", 1) for ln in head.splitlines() if ln))
    body = re.sub(r"\{\{SCHEDULE:(\d)\}\}", lambda m: schedule_table(int(m.group(1))), body)
    md = markdown.Markdown(
        extensions=[
            "tables",
            "pymdownx.superfences",
            "attr_list",
            "md_in_html",
            "toc",
            "sane_lists",
        ]
    )
    return meta, md.convert(body)


def md_page(path: Path, css: str) -> str:
    """Render one Markdown page from ``pages/``."""
    meta, body = render_md(path.read_text(encoding="utf-8"))
    head = masthead(meta["kicker"], meta["title"], meta.get("sub", ""))
    return page(
        f"{meta['title']} · {course.TITLE}",
        f"{head}<main class='wrap'>{body}</main>",
        css,
    )


def agenda(day: int, css: str) -> str:
    """Render the one-page agenda for ``day``, for the wall and the handout."""
    d = course.day(day)
    head = masthead(f"Agenda · Day {day} · {d.name}", d.title, d.promise)
    return page(
        f"Day {day} agenda · {course.TITLE}",
        f"{head}<main class='wrap'>{schedule_table(day)}</main>",
        css,
    )


# ---------------------------------------------------------------- outputs


def lab_zip() -> None:
    """Zip the lab repository (without caches or a venv) into downloads/."""
    target = OUT / course.LAB_ZIP
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(LAB.rglob("*")):
            rel = f.relative_to(LAB)
            if f.is_file() and not LAB_SKIP & set(rel.parts) and f.suffix != ".log":
                z.write(f, Path("tally-lab") / rel)
    print(f"{target.relative_to(ROOT)}  {target.stat().st_size // 1024} KB")


def pdf(name: str) -> None:
    """Print ``<name>.html`` to ``downloads/<name>.pdf`` with headless Chrome."""
    out = OUT / "downloads" / f"{name}.pdf"
    out.unlink(missing_ok=True)
    # Chrome can exit nonzero on teardown after writing the PDF; the file is the result.
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--virtual-time-budget=10000",
            f"--print-to-pdf={out}",
            (OUT / f"{name}.html").as_uri(),
        ],
        check=False,
        capture_output=True,
        timeout=120,
    )
    if not out.exists() or out.stat().st_size == 0:
        raise SystemExit(f"pdf: {out.name} not written")
    print(f"{out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB")


def write(name: str, text: str) -> None:
    """Write ``<name>.html`` into the kit and report it."""
    (OUT / f"{name}.html").write_text(text, encoding="utf-8")
    print(f"{name}.html  {len(text) // 1024} KB")


def main() -> None:
    """Build every page; with ``--pdf``, also the PDFs and the lab zip."""
    OUT.mkdir(parents=True, exist_ok=True)
    css = (HERE / "kit.css").read_text(encoding="utf-8")
    names: list[str] = []
    for day, slides in DECKS.items():
        write(f"day{day}-slides", deck(day, slides))
        write(f"agenda-day{day}", agenda(day, css))
        names += [f"day{day}-slides", f"agenda-day{day}"]
    for path in sorted((HERE / "pages").glob("*.md")):
        write(path.stem, md_page(path, css))
        names.append(path.stem)
    if "--pdf" in sys.argv:
        lab_zip()
        for name in names:
            if name != "index":
                pdf(name)


if __name__ == "__main__":
    main()
