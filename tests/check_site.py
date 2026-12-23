"""Checks the site: links lead somewhere, each page of a package or a skill can be found, and no page shows code.

Run: python tests/check_site.py
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
SHARED = ("header", "nav", "footer")


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.tags = [], set(), []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        self.ids.add(attrs.get("id"))
        self.links += [attrs[name] for name in ("href", "src") if attrs.get(name)]


def file_of(address):
    """The file GitHub Pages serves for an address of this site."""
    path = DOCS / address.lstrip("/")
    return path / "index.html" if address.endswith("/") else path


def main():
    problems = []
    pages = {path: Page(path) for path in sorted(DOCS.rglob("*.html"))}

    for path, page in pages.items():
        name = path.relative_to(DOCS).as_posix()
        if {"code", "pre"} & set(page.tags):
            problems.append(f"{name}: shows code. Pages explain in words only")
        for link in page.links:
            if re.match(r"https?:", link):
                continue
            address, _, anchor = link.partition("#")
            target = file_of(address) if address else path
            if address and not address.startswith("/"):
                problems.append(f"{name}: {link} must start with /")
            elif address.endswith("index.html"):
                problems.append(f"{name}: {link} must end with the folder, without index.html")
            elif not target.is_file():
                problems.append(f"{name}: {link} leads nowhere")
            elif anchor and anchor not in pages[target].ids:
                problems.append(f"{name}: {link} has no such place on the page")
        if path.parent != DOCS / "partials":
            missing = [part for part in SHARED if f"site-{part}" not in page.ids]
            if missing:
                problems.append(f"{name}: no element for {', '.join(missing)}")

    listed = pages[DOCS / "packages/index.html"].links
    navigation = pages[DOCS / "partials/nav.html"].links
    for folder in sorted((DOCS / "package").iterdir()):
        address = f"/package/{folder.name}/"
        if address not in listed:
            problems.append(f"{address} has no card on /packages/")
        if address not in navigation:
            problems.append(f"{address} is not in partials/nav.html")
        for skill in folder.glob("skill/*/"):
            if f"{address}skill/{skill.name}/" not in pages[folder / "skills/index.html"].links:
                problems.append(f"{address}skill/{skill.name}/ is not in {address}skills/")
        if f"{address}skills/" not in pages[folder / "index.html"].links:
            problems.append(f"{address} has no link to its skills")

    print("\n".join(problems) or f"{len(pages)} files, no problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
