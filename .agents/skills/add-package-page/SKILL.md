---
name: add-package-page
description: Add the page of a package to rbengine.github.io, or update it after the package has a new release. Use when a package is new, renamed, removed or released.
---

# Add or update a package page

## Steps

1. Read `README.md`, `wiki/information/` and the newest release notes in the repository of the package.
2. Copy the page of a similar package, such as `docs/package/multiverse/index.html`, to `docs/package/{package}/`.
   `{package}` is the repository name without `package-`.
3. Write the sections in the same order: opening with a drawing, facts, "What it does", "How it works", "What you can
   change", "Good to know". Use plain words. No code, function names or setting names.
4. Set the version in the facts, the title, the description and the canonical address.
5. If the drawing needs its own styles, put them in `docs/css/{package}/{package}.css` and link that file after
   `package/package.css`.
6. For a new package, add a card in `docs/packages/index.html`, a link in `docs/partials/nav.html`, and a mention on
   the home page. Change the number of packages in the description of `docs/index.html`.

7. Copy its skills with `python tools/copy_skills.py FOLDER`, where `FOLDER` holds the repositories of the packages, and link
   `/package/{package}/skills/` in the button row of the page.

For an update, copy the skills again, and change only what the release notes changed, and the version.

## Verification

1. `python tests/check_site.py` reports no problems.
2. Serve the site as `README.md` says. Open the page at a width of 1280 and of 375 pixels: nothing is cut off, and the
   navigation marks the page.
