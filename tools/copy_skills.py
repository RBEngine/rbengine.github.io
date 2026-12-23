"""Copies the skills of the packages into the site, one page for each skill and one list for each package.

Run: python tools/copy_skills.py FOLDER

FOLDER holds the repositories of the packages, such as FOLDER/package-economy. A skill is the file
skills/{skill-id}/SKILL.md of a repository. Every page is written again, and the page of a skill that is gone is
removed. Don't edit these pages by hand.
"""
import html
import re
import shutil
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
FIELD = r"^{}: *(.+)$"

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}: RBEngine</title>
  <meta name="description" content="{summary}">
  <link rel="canonical" href="https://rbengine.github.io{address}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/css/shared/main.css">
  <link rel="stylesheet" href="/css/shared/layout.css">
  <link rel="stylesheet" href="/css/shared/components.css">
  <link rel="stylesheet" href="/css/skill/skill.css">
  <script src="/js/site.js" defer></script>{script}
</head>
<body>
  <a class="skip-link" href="#content">Skip to the content</a>
  <div id="site-header"></div>
  <div id="site-nav"></div>

  <main id="content">
    <nav class="breadcrumbs" aria-label="Breadcrumb">
      <ol>
        <li><a href="/">Home</a></li>
        <li><a href="/packages/">Packages</a></li>
{crumbs}
      </ol>
    </nav>
    <h1>{heading}</h1>
{content}
  </main>

  <div id="site-footer"></div>
</body>
</html>
"""

LIST = """    <p class="lead">Each skill is one guide. It shows how a package of your own can work with {package}, and keep working in a game that does not have it.</p>
    <p class="note">Choose a skill, copy it into your own project, and let your AI follow it. One skill is enough, because none of them needs another file.</p>

    <ul class="skills section">
{items}
    </ul>"""

ITEM = """      <li>
        <h2><a href="{address}">{title}</a></h2>
        <p>{summary}</p>
      </li>"""

SKILL = """    <p class="lead">{summary}</p>

    <section class="section">
      <div class="skill-bar">
        <p class="note">Save it in your own project as skills/{id}/SKILL.md</p>
        <button class="button button--primary" type="button" data-copy="skill">Copy the skill</button>
      </div>
      <div class="skill" id="skill" role="region" aria-label="The text of the skill" tabindex="0">{text}</div>
    </section>

    <div class="section button-row">
      <a class="button" href="{skills}">All skills of {package}</a>
      <a class="button" href="{home}">About {package}</a>
    </div>"""


def read(path):
    """The id, the title, the description and the whole text of a skill."""
    text = path.read_text(encoding="utf-8")
    summary = re.search(FIELD.format("description"), text, re.M).group(1).strip('"')
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    return {"id": path.parent.name, "title": title, "summary": summary, "text": text}


def write(address, **values):
    folder = DOCS / address.strip("/")
    folder.mkdir(parents=True)
    (folder / "index.html").write_text(PAGE.format(address=address, **values), encoding="utf-8")


def copy(repository):
    name = repository.name.removeprefix("package-")
    home = f"/package/{name}/"
    folder = DOCS / "package" / name
    package = re.search(r"<h1>(.+?)</h1>", (folder / "index.html").read_text(encoding="utf-8")).group(1)
    skills = [read(path) for path in sorted(repository.glob("skills/*/SKILL.md"))]
    for old in ("skills", "skill"):
        shutil.rmtree(folder / old, ignore_errors=True)

    items = []
    for skill in skills:
        # The text goes on the page exactly as it is in the file.
        safe = {key: html.escape(value, quote=key != "text") for key, value in skill.items()}
        address = f"{home}skill/{skill['id']}/"
        items.append(ITEM.format(address=address, **safe))
        crumbs = [
            f'        <li><a href="{home}">{package}</a></li>',
            f'        <li><a href="{home}skills/">Skills</a></li>',
            f'        <li aria-current="page">{safe["title"]}</li>',
        ]
        write(
            address,
            title=safe["title"],
            heading=safe["title"],
            summary=safe["summary"],
            crumbs="\n".join(crumbs),
            script='\n  <script src="/js/copy.js" defer></script>',
            content=SKILL.format(package=package, home=home, skills=f"{home}skills/", **safe),
        )
    write(
        f"{home}skills/",
        title=f"Skills of {package}",
        heading=f"Skills of {package}",
        summary=f"Guides that let a package of your own work with {package}, with or without it in the game.",
        crumbs=f'        <li><a href="{home}">{package}</a></li>\n        <li aria-current="page">Skills</li>',
        script="",
        content=LIST.format(package=package, items="\n".join(items)),
    )
    return len(skills)


def main(folder):
    repositories = [path for path in sorted(Path(folder).glob("package-*")) if (path / "skills").is_dir()]
    if not repositories:
        sys.exit(f"{folder} has no package with skills")
    for repository in repositories:
        print(f"{repository.name}: {copy(repository)} skills")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
