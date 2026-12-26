#!/bin/bash
# Local read-only inventory. No scratch packs or dependency downloads.
set -euo pipefail
if [[ $# -lt 1 || $# -gt 2 || ( $# -eq 2 && "$2" != --history ) ]]; then
  echo 'Usage: bash audit.sh CHECKOUT [--history]' >&2
  exit 2
fi
export GIT_OPTIONAL_LOCKS=0 GIT_NO_LAZY_FETCH=1
root=$(git -C "$1" rev-parse --show-toplevel)
cd "$root"
common=$(git rev-parse --path-format=absolute --git-common-dir)
echo 'Allocated KiB (checkout and common Git directory)'
du -skx "$root" "$common"
echo 'Largest top-level entries (KiB)'
shopt -s dotglob nullglob
entries=(./*)
if (( ${#entries[@]} )); then
  du -skx "${entries[@]}" | sort -nr | sed -n '1,15p'
fi
git status --short --branch
git worktree list
git count-objects -vH
if [[ ${2:-} == --history ]]; then
  if git config --get extensions.partialClone >/dev/null || git config --get-regexp '^remote\..*\.promisor$' >/dev/null; then
    echo 'Partial/promisor configuration detected. Skipping historical traversal to avoid downloads.'
    exit 0
  fi
  echo 'Largest reachable blobs: packed MiB, logical MiB, object ID, representative historical path'
  git rev-list --objects --all --reflog --indexed-objects |
    git cat-file --batch-check='%(objecttype) %(objectsize:disk) %(objectsize) %(objectname) %(rest)' |
    python3 -I -c '
import heapq, sys
def blobs():
    for line in sys.stdin.buffer:
        fields = line.rstrip(b"\n").split(b" ", 4)
        if fields[0] == b"blob":
            yield int(fields[1]), int(fields[2]), fields[3], fields[4] if len(fields) > 4 else b""
for disk, logical, oid, path in heapq.nlargest(15, blobs()):
    label = path.decode(errors="backslashreplace")
    print(f"{disk/1048576:8.2f} {logical/1048576:8.2f} {oid.decode()} {label}")
'
fi
