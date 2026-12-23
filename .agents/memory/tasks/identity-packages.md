# Pages for the identity packages

**Status:** done

## Goal

A reader finds Identity 0.4.0 and the seven packages that extend it, and sees that those seven need Identity.

## Objective

- The page of Identity describes 0.4.0: identities, symbols, attributes, bags and quests.
- Skills, Rune, Perk, Equipment, Aura, Skin and GUI have a page and a card each, in a group of their own.
- No page says any more that every package works alone.

## Detail

- **Names:** "Identity Skills" and so on, because Aura is also the name of another package.
- **Grouping:** Identity and its seven extensions get their own heading. Spread over "Looks" and "Player data", nobody would see
  that they belong together.
- **Drawings:** one shared style file for the seven pages. Each drawing shows what the player sees.
- Words only, as on every page. Minor version: new pages.

## Tasks

| # | Title | Scope | Branch | Files / areas | PR |
|---|---|---|---|---|---|
| 1 | Plan the identity pages | This record | `plan/identity-packages` | `.agents/memory/tasks/identity-packages.md` | #11 |
| 2 | Describe Identity 0.4.0 | The page of Identity | `docs/identity` | `docs/package/identity/` | #12 |
| 3 | Add the pages of the seven identity packages | A page, a card and a link each; the home and install pages | `docs/identity-extensions` | `docs/package/identity-*/`, `docs/packages/`, `docs/partials/nav.html` | #13 |
| 4 | Release 0.2.0 | Release notes, close the record | `release/0.2.0` | `wiki/logs/0/2/0/CHANGELOG.md` | #14 |

## Progress

### Task 1 — plan/identity-packages

- Landed: this record.
- Left: every other task.

### Task 2 — docs/identity

- Landed: the page of Identity describes 0.4.0, and its card and the home page say the same.
- Left: the seven new pages.

### Task 3 — docs/identity-extensions

- Landed: seven pages, a group of their own in the list and the navigation, and the home and installation pages.
- Left: the release.

### Task 4 — release/0.2.0

- Landed: the release notes, the PR column above, and this closing entry.
- Record closed.
