# One website for every package

**Status:** done

## Goal

People find every RB package on one website, in place of one site for each organization.

## Objective

<https://rbengine.github.io/> has a home page, a list of all nine packages, a page for each and an installation page.
Games and their places can be added later without a change to the structure.

## Detail

- The owner chose the structure below `docs/`. The five older sites are read for their contents and look, and are not
  changed.
- Pages explain in words. The owner wants no code on the site.
- Addresses end with a folder: `/`, not `/index.html`.
- No build step: each page is a file, and the shared parts are loaded from `docs/partials/`.

## Tasks

| # | Title | Scope | Branch | Files / areas | PR |
|---|---|---|---|---|---|
| 1 | Plan the website | This record | `plan/website` | `.agents/memory/tasks/website.md` | #1 |
| 2 | Build the website | Shared parts, pages, check, guide for agents | `feat/website` | `docs/`, `tests/`, `AGENTS.md`, `README.md`, `.agents/` | #2 |
| 3 | Release 0.1.0 | Release notes, close the record. The first version | `release/0.1.0` | `wiki/logs/0/1/0/CHANGELOG.md` | #3 |

## Progress

### Task 1 — plan/website

- Landed: this record, written before the site was published.
- Left: every other task.

### Task 2 — feat/website

- Landed: the site, with 13 pages, and `tests/check_site.py`. The pages were opened in Chromium at widths of 1280, 820
  and 375 pixels.
- Left: GitHub Pages serves the repository root. The owner has to choose the folder `/docs` in the settings.
- For later: `.agents/skills/add-universe-page/` has the templates for games and places.

### Task 3 — release/0.1.0

- Landed: the release notes, the PR column above, and this closing entry.
- Left: the Pages setting named in task 2.
- Record closed.
