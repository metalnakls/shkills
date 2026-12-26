# shkills

- [klear](skills/klear/SKILL.md) — see what takes up space in a Git checkout and what you would lose by removing it
- [big-picture](skills/big-picture/SKILL.md) — trace a recurring bug and find out why the tests missed it

## Install

Pick either skill with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add metalnakls/shkills --skill klear
npx skills add metalnakls/shkills --skill big-picture
```

For a manual install, copy the entire skill folder into your agent’s skills directory.

## Try it

**klear** · “What’s using the most disk space in this checkout? Show me what I could reclaim without losing local changes. Don’t delete anything.”

The [audit script](skills/klear/scripts/audit.sh) runs locally with Bash and Git. Add `--history` to rank Git blobs by stored size. That option also needs Python 3. The script only reports findings.

**big-picture** · “We fixed this twice. The tests pass, but the setting still resets on restart. Find the first place the saved value and the displayed value disagree.”
