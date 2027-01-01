# The Agents page for version 0.5.0

**Status:** done

## Goal

The page of Agents says how its key is kept since version 0.5.0.

## Objective

- The page names only the secret in the Creator Dashboard, and no passphrase or encryption.
- Somebody with an older version reads what to do before the update.

## Decisions

- **Only the Agents page changes.** No other page tells how to give the key, and no skill changed.

## Tasks

| # | Title | Scope | Branch | Files / areas | PR |
|---|---|---|---|---|---|
| 1 | Plan the Agents page for 0.5.0 | This record | `plan/agents-secret` | `.agents/memory/tasks/agents-secret.md` | #38 |
| 2 | Describe the key of Agents as a secret | The page of Agents | `docs/agents-secret` | `docs/package/agents/index.html` | #39 |
| 3 | Release 0.7.1 | Release notes, close the record. Patch: texts only | `release/0.7.1` | `wiki/logs/0/7/1/CHANGELOG.md` | #40 |

## Progress

### Task 1 — plan/agents-secret

- Landed: this record, written before the work.
- Left: every other task.

### Task 2 — docs/agents-secret

- Landed: the page of Agents for version 0.5.0.
- Left: nothing.

### Task 3 — release/0.7.1

- Landed: the release notes, the PR column above, and this closing entry.
- Left: nothing.
