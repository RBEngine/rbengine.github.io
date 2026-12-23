# Menu over the footer

**Status:** done

## Goal

The side menu never lies over the footer.

## Objective

- At the end of every page the menu stops above the footer, on every window size.
- The scroll bar of the menu is as quiet as the rest of the page.
- The menu of a phone works as before.

## Decisions

- **The list sticks inside its own column.** Before, the whole page was the limit, so the menu stayed in view until the end of the page and covered the footer.
- **Not chosen: a background for the footer.** It would hide the last links of the menu.

## Tasks

| # | Title | Scope | Branch | Files / areas | PR |
|---|---|---|---|---|---|
| 1 | Plan the menu over the footer | This record | `plan/menu-overlap` | `.agents/memory/tasks/menu-overlap.md` | #32 |
| 2 | Stop the menu above the footer | The menu and its scroll bar | `fix/menu-overlap` | `docs/css/shared/layout.css` | #33 |
| 3 | Release 0.6.2 | Release notes, close the record. Patch: a fix | `release/0.6.2` | `wiki/logs/0/6/2/CHANGELOG.md` | #34 |

## Progress

### Task 1 — plan/menu-overlap

- Landed: this record, written before the work.
- Left: every other task.

### Task 2 — fix/menu-overlap

- Landed: the menu stops above the footer and has a thin scroll bar.
- Left: nothing.

### Task 3 — release/0.6.2

- Landed: the release notes, the PR column above, and this closing entry.
- Left: nothing.
