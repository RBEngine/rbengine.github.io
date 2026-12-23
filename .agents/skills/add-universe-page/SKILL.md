---
name: add-universe-page
description: Add the summary page of a game (universe) or of one of its places to rbengine.github.io. Use when the owner names a game or a place to show on the site.
---

# Add a universe or place page

## Before you start

The owner says which game to show and what may be public. Don't publish a game that is not released without asking.

## Steps

1. Choose the names for the address: lowercase, with hyphens, such as `my-game`.
2. Copy [`universe.html`](universe.html) to `docs/universe/{universe-name}/index.html`, and for each place
   [`place.html`](place.html) to `docs/universe/{universe-name}/place/{place-name}/index.html`.
3. Replace everything in double braces. Remove a section that has nothing to say.
4. Name only packages that the game really uses, and link their pages.
5. Add the game to `docs/partials/nav.html`, under a heading "Games".

## Verification

1. No `{{` is left: `grep -rn "{{" docs` prints nothing.
2. `python tests/check_site.py` reports no problems.
3. The page reads well at a width of 1280 and of 375 pixels.
