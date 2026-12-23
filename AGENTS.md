# rbengine.github.io — Agent Guide

This file covers this repository only.

## What this repository is

The public website of the RB packages, served by GitHub Pages from `docs/`. It takes the place of the separate sites of
RBBarbatos, RBClauneck, RBNaberius, RBPaimon and RBZagan. Nothing is written in those repositories any more.

## Layout

| Path | What it is |
|---|---|
| `docs/index.html` | The home page, at `/` |
| `docs/packages/` | Every package, as cards |
| `docs/package/{package}/` | The page of one package |
| `docs/package/{package}/skills/` | The list of its skills. Made by `tools/copy_skills.py` |
| `docs/package/{package}/skill/{skill-id}/` | One skill, with a button that copies it. Made by `tools/copy_skills.py` |
| `docs/install/` | How to install a package. The same for all of them |
| `docs/universe/{universe}/` | The summary of one game. None yet |
| `docs/universe/{universe}/place/{place}/` | The summary of one place of a game. None yet |
| `docs/404.html` | Shown for an address that does not exist |
| `docs/partials/` | `header.html`, `nav.html` and `footer.html`, shared by every page |
| `docs/css/shared/` | `main.css` (colours, sizes, base elements), `layout.css` (the frame), `components.css` (shared parts) |
| `docs/css/{page}/` | Styles of one page, such as `membership`. `package` is shared by all package pages, `identity-extensions` by the packages that extend Identity |
| `docs/js/` | `site.js` loads the partials. `membership.js` is the VIP calculator, `copy.js` the copy button of a skill |
| `tools/copy_skills.py` | Copies the skills of the packages into the site |
| `tests/check_site.py` | Checks links, cards and navigation |
| `wiki/logs/` | Release notes, one folder per version |

[`.agents/index/root-index.md`](.agents/index/root-index.md) lists the files for agents.

## Rules

* **Words only, except on the page of a skill.** No other page shows code, function names or setting names. Explain what
  players and the owner of a game notice. The API page of the package has the rest.
* **The page of a skill is a copy** of `skills/{skill-id}/SKILL.md` in the repository of the package. Never edit it here:
  change the file there, then run `python tools/copy_skills.py FOLDER`, where `FOLDER` holds the repositories.
* **The site is public, the packages are private.** Never copy the source code of a package, keys, ids or anything secret
  into a page. A skill holds only its own short examples.
* **Read the package first.** Every statement about a package comes from its `README.md`, `wiki/information/` or source.
  The page names the version it describes. Update both together.
* **Addresses start and end with `/`.** Link to `/package/party/`, never to `index.html` and never with `../`.
* **One home for shared parts.** Change the header, navigation or footer only in `docs/partials/`.
* **Colours, sizes and spaces come from `docs/css/shared/main.css`.** The look is white and silver. Only a drawing of
  something that has a colour of its own, such as an aura or a gold coin, sets one in its page's file.
* **Nothing from another server.** No fonts, scripts, styles or images from outside, and no tracking.
* **Everyone can use it.** Text has a contrast of at least 4.5:1, everything works with a keyboard and at 375 pixels, and
  movement stops for people who ask for less of it.
* **Before a pull request,** run `python tests/check_site.py`.
