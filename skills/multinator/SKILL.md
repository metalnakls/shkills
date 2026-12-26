---
name: multinator
description: Coordinate agents sharing a Git checkout or its linked worktrees. Claim tasks before editing and commit only explicitly owned files or exact text replacements. Use for local collaboration and scoped commits.
---

# Multinator

Run [scripts/multinator](scripts/multinator) from the root of a trusted checkout with Python 3.8+ and Git. Replace `multinator` in the examples with `python3 /path/to/installed/multinator/scripts/multinator` if needed. Use the project’s commit policy. The helper never pushes or changes Git settings.

## Coordinate

Each agent needs a distinct stable identifier. Pass `--agent ID` before the command or set `MULTINATOR_AGENT` for that agent. Otherwise the helper uses `CODEX_THREAD_ID`. Give separate IDs to workers sharing a thread.

```sh
multinator --agent a status "Fix export"
multinator --agent a claim "Fix export"
multinator --agent a commit "Fix export" --file export.py --finish "Fix export"
```

Use the same exact task title across agents. A claim lasts two hours. Repeat the claim to renew it. If another agent holds it, coordinate or work elsewhere. On pause or handoff run `multinator --agent a release "Fix export"`. Claims are local to a repository and its linked worktrees. Separate clones need their own coordination.

A claim reserves a task title among cooperating agents. It grants no permission, locks no source file and cannot detect edits made outside the helper. Check the existing diff before editing. Use `--finish` to require and release your active claim on a successful commit. A failed or empty commit keeps the claim.

## Commit

- `--file PATH` includes every unstaged change in that file. Use only for files you own in full.
- `--edit PATH OLD NEW` applies one exact replacement itself. Use it before editing the file. If unrelated lines already differ, it stages just the replacement. Example: `multinator commit "Fix label" --edit ui.txt "Exprt" "Export"`.
- Repeat a flag for more changes. Use one mode per file. Use exact repository-relative paths. Review the diff for secrets, attribution and scope. The helper's filters cannot identify every secret.
- Keep existing staged work intact. If blocked by a conflict, active Git operation, binary file, removal or ambiguous edit, stop and review. Never clear someone else's index or bypass hooks or signing. A failed commit may leave your edits in the working tree. Inspect them before retrying.

## Optional queue integration

Install the matching `queue` folder beside `multinator` to combine a task update and the code change in one commit. Run combined commands in the primary checkout.

```sh
multinator commit "Plan export" --task "Fix export" --owner sam
multinator --agent a claim "Fix export"
multinator --agent a commit "Fix export" --file export.py --complete "Fix export"
```

New items default to the Git committer's display name. Override with `--owner` or opt out per repository with `--owners off`. Claims never change an assignment. `--complete` closes an existing item and releases the matching claim on success. Use `--assign "Fix export" alex` to reassign, `--block` or `--resume` to change status, and `--idea` to record a suggestion. Use `--done` for finished work without a prior entry.

Choose either integrated queue flags or a standalone queue edit. If the queue already has unstaged changes, the integrated flags stop. Review it and use `--file queue.md` only when you own the entire diff. Keep existing commit and publication permissions.
