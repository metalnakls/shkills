---
name: klear
description: Audit disk use in a Git checkout, identify what is safe to reclaim, and protect local history, worktrees and reusable caches. Use for repository size questions or scoped cleanup requests.
---

# klear

Start with the user's space goal. A size question calls for measurements and candidates. For a cleanup request, apply the deletions the user authorized. Identify the exact paths, refs, offline history, or rollback copies at stake before asking for any additional scope. Keep remote operations read-only during local cleanup.

## Find the savings

For a trusted local checkout, run `bash scripts/audit.sh "/path/to/checkout"` from the skill directory. Review unfamiliar repository configuration and hooks before running Git commands. Add `--history` when Git storage is material. The helper reads local state, reports allocated disk use and ranks reachable blobs by their current size on disk. In a linked worktree the Git directory is shared. Nested totals, shared objects, hard links, and APFS clones can make estimates non-additive. Use the same paths and units before and after.

Inspect relevant build, install, cleanup and release scripts as text. Only run a cleanup preview after confirming it is read-only and in scope. Classify the largest paths by what removal would cost:

- **Build output and caches.** Check who owns them, whether a build is using them, and what the next build will regenerate or download. Keep compatible caches for ongoing or paused work, especially when the same data is repeatedly rebuilt. Distinguish disposable outputs from pinned offline packages, custom toolchains, and prepared native libraries. Check symlinks and nested repositories before recursive removal.
- **Dependencies and upstream comparisons.** Inspect each nested checkout's HEAD, status, staged and unstaged diffs, untracked files, ignored inputs, and submodules. For patched dependencies, verify the modified file contents against the pinned source plus the tracked patch. A matching version string cannot establish reproducibility.
- **Traces, design originals, and app backups.** Check whether raw captures are unique, whether findings are recorded elsewhere, and which backup serves the installer. Identify the exact rollback or diagnostic capability being discarded. Keep the installed app separate. If an installer recreates a backup, disclose that behavior before proposing a policy change.
- **Git storage.** Use [Git preservation and fetch scope](references/git-storage.md) when packs, recovery bundles, refs, or worktrees account for meaningful space. Rank by packed bytes and test reachability before proposing a repack.

Prefer the cheapest verified opportunity first. For large temporary indexes, repacks, dependency restores, or build checks, estimate peak disk as well as retained disk and follow the project's storage and backup policies. One bundle at a time. A fresh clone or a full build solely to measure savings can consume more space than the proposed cleanup.

## Finish

Apply only the agreed operations. Verify retained files and recovery anchors, compare worktree status with the baseline, and measure the checkout and common Git directory again. Report actual MiB/GiB saved, any remaining local-only recovery data, and what will recreate the removed content. Follow the project's version control policy for any authorized changes to tracked files. Local refs and checkout configuration belong in Git metadata.
