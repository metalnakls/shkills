# Git preservation and fetch scope

Choose the sections that match the user's request. Run mutations in a quiet checkout. A common object database serves all linked worktrees. Check for active writers, IDE or scheduled maintenance, and locks before immediate expiration. Leave an active operation to finish. Use Git plumbing for objects and refs.

## Measure what holds an object

Record HEAD, status, symbolic refs and targets, stash reflog OIDs, worktree HEADs, and the shallow boundary if present. Check alternates, object pools, partial clones, and promisor remotes. Scope any deletion to storage the checkout owns. Prevent lazy downloads while auditing. Missing promised objects or a shallow boundary limits what local evidence proves.

Use `git count-objects -vH` for loose objects, packs, and garbage. Compare the object IDs from `git cat-file --batch-all-objects --batch-check='%(objectname)'` with `git rev-list --objects --all --reflog --indexed-objects --no-object-names`. Account for alternates, additional worktrees and their indexes, detached HEADs, and in-progress operations. Treat the difference as an estimate. Never unlink object files based on that estimate. Packed deltas can change size when repacked.

For a large blob, identify the current tree, branches, tags, archive refs, and other roots that actually reach its ID. Walk each candidate tip with `git rev-list --objects --no-object-names <tip>`. Include tree-valued refs and annotated tags. A filename search or `--contains` on a commit can miss a tree-only checkpoint. Simulate the exact proposed surviving roots before changing refs.

## Recovery bundles, checkpoints, worktrees

- Enumerate bundle heads, prerequisites, and sidecars. Preserve stash reflog **old and new** nonzero OIDs, rewrite maps, and detached worktree tips when requested. An existing object can be pruned later unless a durable ref reaches it.
- To remove a bundle while preserving everything, verify the bundle and enumerate its actual packed object IDs (for example, index its pack stream in an isolated temporary object directory). For a thin bundle, supply verified prerequisites. Compare every ID and each promised recovery-record ID against the reachable set from retained durable refs. Import missing objects and anchor missing history before deletion. If coverage is incomplete, retain the bundle. Preserve sidecar checksums and any requested records. Repeat the reachability check after removal.
- Preview stale registrations with `git worktree prune --dry-run --verbose`. Verify directories are gone and account for each registration's index, reflog, and detached HEAD. Archive unique work before pruning. Inspect a live worktree for local changes and untracked files independently.
- When the user wants to remove a captured artifact from a local tree-only checkpoint, recreate only the affected tree, retaining every other name, mode and object ID. Compare entries and simulate what becomes unreachable. Update the specific refs transactionally with expected old OIDs. Disclose changed checkpoint IDs. Commit-backed or published history needs a separate decision.

## Trim and repack

Before removing recoverable legacy refs, verify each **exact object ID** against an advertised named remote ref using `git ls-remote`. Resolve PR heads and compare the tag object itself for annotated tags. A matching name, a peeled commit, or a web page for an orphaned SHA is insufficient. Keep unverifiable refs unless the user explicitly accepts their loss. When useful, retain a small local restoration list under the common Git directory's `info/` with local ref, OID, remote and remote ref. Remote refs can move later.

Protect the selected surviving refs, symbolic targets, stashes, worktrees and indexes. Update approved refs in one `git update-ref --stdin` transaction with expected old IDs. Handle symbolic refs explicitly to avoid deleting their targets. Recompute reachability before collecting objects. Preserve unrelated reflogs.

For authorized immediate reclamation in a quiet, self-contained repository, check available peak space and Git version. With supported Git, `git repack -a -d --cruft --cruft-expiration=now` followed by `git prune --expire=now` can reclaim unreachable objects. Check the **whole** unreachable set: immediate expiration also discards unrelated abandoned objects. Obtain scope or preserve those first. For stale temporary files identified by Git as garbage, check age and open writers, then target the exact confirmed files. Never manually unlink valid packs.

Run `git fsck --full --no-dangling` and compare surviving refs, stash entries, worktree state, and retained object reachability before and after. Check both target removal and measured disk use. Avoid expiring all reflogs to force an estimate to match.

## Keep ordinary fetches small

Inspect configured refspecs and tag settings with `git config --show-origin`. Read release scripts for explicit remote names, branches, tag discovery and publication checks. Preserve the default branch, tracking relationships, release and deployment branches, and tags the workflow relies on. A shared common-directory config affects every linked worktree.

For an authorized local config change, replace a wildcard fetch refspec with explicit source/destination mappings for the required branches. Use local `remote.<name>.tagOpt = --no-tags` where automatic tag following would restore old history. Use `remote.<name>.skipFetchAll = true` only for a remote intended to be opt-in, after checking Git support. Repair a stale local remote HEAD against the advertised default when in scope.

Check effective fetch arguments for explicit tags, broad refspecs, and command-line overrides. Dry-run first on unfamiliar remotes. When within disk budget, test plain fetch, fetch-all, and the **fetch-only** portions of release scripts. Compare refs and unwanted object IDs after each. Legitimate upstream progress can add new objects. Verify against the targeted exclusions. Fetch tests require no pushes, releases, tags on the server, or publication.
