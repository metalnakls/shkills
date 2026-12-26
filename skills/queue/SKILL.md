---
name: queue
description: Maintain a shared project queue.md across chats, agents and Git worktrees. Use to record tasks and ideas, assign owners, track blockers, resume plans or mark work complete.
---

# Queue

Keep one tracked `queue.md` at the root of the primary checkout. From any linked worktree use the same file. Separate clones share committed entries through ordinary Git sync.

Read the relevant entries before resuming work. Reconcile older plans against the code and recent decisions. Bring over outstanding items once, preserving original notes, holds and cancellations. Flag stale plans together for implementation, deferral or archiving. Respect review dates. Never treat age, assignment or a recorded idea as authorization.

Keep one line per item. Record decisions, blockers, the next concrete step and completion as they happen. Group tiny fixes by day. Keep secrets, personal details, machine paths and private chat links out. Follow the project's rules for commits and publication.

## Helper

Run [scripts/queue](scripts/queue) from inside the project using Python 3.8+ and Git. In these examples, replace `queue` with `python3 /path/to/installed/queue/scripts/queue` unless you already have this command on PATH.

```sh
queue list
queue idea "Compare two layouts"
queue add "Fix export"
queue block "Fix export"
queue resume "Fix export"
queue done "Fix export"
queue tiny "Correct a label"
queue list --all
```

Use the title without the date or owner. Matching ignores case, extra spaces and final periods. Repeating an entry is harmless. Use `add` on an idea only after approval. `done` closes an existing task. Use distinct titles for new occurrences of completed work.

## Shared projects

New items default to the Git committer's display name. The name is visible to anyone who can read the queue. Use `--owner` to assign someone else or supply a public alias. Run `queue owners off` to opt out for a repository and `queue owners on` to restore the default. Explicit assignments work in both modes.

```sh
queue add "Fix export" --owner sam
queue assign "Fix export" alex
queue list --owner alex
queue unassign "Fix export"
queue owners off
```

The setting lives in a Markdown comment. Switching it never relabels existing entries. Reassignment keeps the date and title. Completion keeps the owner. Ownership records responsibility. Coordinate active work separately.

The helper writes only the primary queue and uses a temporary local lock. It never stages, commits, pushes, contacts assignees or runs a service. For a custom layout, an ambiguous entry or a task with notes, reread the file and edit the relevant lines directly. Preserve other writers' work.
