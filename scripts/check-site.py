"""Check rendered pages, local links, feed, and excluded paths."""
import os
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path("_site").resolve()
BASE = urlsplit(os.environ.get("PAGES_URL", "")).path.rstrip("/")
errors = []


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        for key in ("id", "name"):
            if values.get(key):
                self.anchors.add(values[key])
        for key in ("href", "src"):
            if values.get(key):
                self.links.append(values[key])


def read_page(path):
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    return page


if not ROOT.is_dir():
    raise SystemExit("_site is missing. Run quarto render first.")
pages = {p.resolve(): read_page(p) for p in ROOT.rglob("*.html")}
for name in ("index.html", "about.html", "thoughts.html", "paper-notes.html"):
    if ROOT / name not in pages:
        errors.append(f"Missing page {name}")
for source in Path("posts").glob("*/index.qmd"):
    target = (ROOT / source.parent / "index.html").resolve()
    if target not in pages:
        errors.append(f"Missing rendered article {source}")

for path, page in pages.items():
    for link in page.links:
        parts = urlsplit(link)
        if parts.scheme or parts.netloc or link.startswith("//"):
            continue
        value = unquote(parts.path)
        if value.startswith("/"):
            if BASE and (value == BASE or value.startswith(BASE + "/")):
                value = value[len(BASE):]
            target = ROOT / value.lstrip("/")
        elif value:
            target = path.parent / value
        else:
            target = path
        target = target.resolve()
        if target.is_dir():
            target = target / "index.html"
        if not target.is_relative_to(ROOT) or not target.exists():
            errors.append(f"{path.relative_to(ROOT)} -> {link}")
            continue
        fragment = unquote(parts.fragment)
        if fragment and target in pages and fragment not in pages[target].anchors:
            errors.append(f"{path.relative_to(ROOT)} -> missing anchor {link}")

feed = ROOT / "index.xml"
if not feed.exists():
    errors.append("RSS feed is missing")
else:
    channel = ET.parse(feed).getroot().find("channel")
    if channel is None or not channel.findall("item"):
        errors.append("RSS feed has no articles")
    elif os.environ.get("PAGES_URL"):
        expected = os.environ["PAGES_URL"].rstrip("/") + "/"
        if not (channel.findtext("link") or "").startswith(expected):
            errors.append("RSS site URL does not match Pages URL")

for forbidden in (".git", ".github", "private-research", ".env"):
    if any(ROOT.rglob(forbidden)):
        errors.append(f"Unexpected output path {forbidden}")

if errors:
    print("\n".join(errors[:50]), file=sys.stderr)
    raise SystemExit(f"{len(errors)} site checks failed")
print(f"Checked {len(pages)} HTML pages and RSS successfully.")
