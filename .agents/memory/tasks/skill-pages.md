# Pages for the skills of the packages

**Status:** done

## Goal

Every skill of every package can be read and copied on the website.

## Objective

- `/package/{package}/skills/` lists the skills of a package.
- `/package/{package}/skill/{skill-id}/` shows one skill, exactly as the file is, with a button that copies it.
- The page of each package links to its list.

## Decisions

- **Asked by the owner, and an exception to "words only".** The pages of skills show the text of the file, with its short examples. Every other page stays words only.
- **A script makes the pages from the repositories of the packages.** The files there stay the only source. Not chosen: a page that loads the file when it is opened, because the repositories are private.
- **The text is shown as it is, not as formatted Markdown.** People copy it, so they see what they get.

## Tasks

| # | Title | Scope | Branch | Files / areas | PR |
|---|---|---|---|---|---|
| 1 | Plan the pages for the skills of the packages | This record | `plan/skill-pages` | `.agents/memory/tasks/skill-pages.md` | #35 |
| 2 | Show the skills of every package | The script, the pages, the copy button and the links | `feat/skill-pages` | `tools/`, `docs/`, `tests/`, `AGENTS.md` | #36 |
| 3 | Release 0.7.0 | Release notes, close the record. Minor: new pages | `release/0.7.0` | `wiki/logs/0/7/0/CHANGELOG.md` | #37 |

## Progress

### Task 1 — plan/skill-pages

- Landed: this record, written before the work.
- Left: every other task.

### Task 2 — feat/skill-pages

- Landed: 63 skills of 15 packages, each with a page and a copy button.
- Left: nothing.

### Task 3 — release/0.7.0

- Landed: the release notes, the PR column above, and this closing entry.
- Left: nothing.
