# shkills

- [queue](skills/queue/SKILL.md) — one queue.md for tasks, ideas and owners across chats and worktrees
- [multinator](skills/multinator/SKILL.md) — claim a task and commit only your edits
- [klear](skills/klear/SKILL.md) — see what takes up space in a Git checkout and what you would lose by removing it
- [big-picture](skills/big-picture/SKILL.md) — trace a recurring bug and find out why the tests missed it
- [art](skills/art/SKILL.md) — show comparable interactive previews or generated image studies and recommend one

## Install

Pick a skill with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add metalnakls/shkills --skill queue
npx skills add metalnakls/shkills --skill multinator
npx skills add metalnakls/shkills --skill klear
npx skills add metalnakls/shkills --skill big-picture
npx skills add metalnakls/shkills --skill art
```

For a manual install, copy the entire skill folder into your agent’s skills directory. Each skill works on its own. To use queue commands inside multinator, install both as siblings from the same revision.

## Try it

**queue** · “Add the export bug to the queue and assign it to sam. Keep the new layout as an idea.”

The [helper](skills/queue/scripts/queue) runs from any Git worktree with Python 3.8+. It edits the primary checkout’s `queue.md` without staging or committing. New tasks show the Git committer’s name by default. Use `queue owners off` to opt out. See the [command examples](skills/queue/SKILL.md#helper).

**multinator** · “Claim the export fix. Commit my change and leave the other agent’s edit alone.”

The [helper](skills/multinator/scripts/multinator) coordinates agents in one local checkout and its linked worktrees. It uses Git and Python 3.8+, respects the existing Git configuration and never pushes. [See examples](skills/multinator/SKILL.md#coordinate).

**klear** · “What’s using the most disk space in this checkout? Show me what I could reclaim without losing local changes. Don’t delete anything.”

The [audit script](skills/klear/scripts/audit.sh) runs locally with Bash and Git. Add `--history` to rank Git blobs by stored size. That option also needs Python 3. The script only reports findings.

**big-picture** · “We fixed this twice. The tests pass, but the setting still resets on restart. Find the first place the saved value and the displayed value disagree.”

**art** · “I like the drawings, but the list still feels wrong. Show me a few different ways it could work with the same content.”
