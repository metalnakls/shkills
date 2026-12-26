"""One shared queue and two agents in disposable linked worktrees."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

skills = Path(__file__).resolve().parents[1] / "skills"
command = [sys.executable, "-I", str(skills / "queue/scripts/queue")]
multi = skills / "multinator/scripts/multinator"


def agent(name, *args, **kw):
    return run(sys.executable, "-I", str(multi), "--agent", name, *args, **kw).strip()


def run(*args, cwd=None, fail=False):
    result = subprocess.run(args, cwd=cwd or root, env=env, capture_output=True, text=True)
    assert bool(result.returncode) == fail, (args, result.stderr, result.stdout)
    return result.stdout


def queue(*args, **kw):
    return run(*command, *args, **kw)


with TemporaryDirectory() as tmp:
    root = Path(tmp).resolve() / "main checkout"
    root.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(HOME=tmp, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_AUTHOR_NAME="sam", GIT_AUTHOR_EMAIL="test@example.invalid",
               GIT_COMMITTER_NAME="sam", GIT_COMMITTER_EMAIL="test@example.invalid")
    run("git", "init", "-q")
    path = root / "queue.md"
    assert not queue("list") and not path.exists()
    path.write_text("# Queue\n\n## Queue\n- Old task\n")
    queue("add", "New task")
    assert "New task · owner: sam" in queue("list")
    queue("idea", "Try export")
    assert "Try export · owner: sam" in queue("list", "--all")
    queue("done", "Try export", fail=True)
    queue("add", "Try export")
    queue("add", "try  EXPORT.")
    assert queue("list").count("Try export · owner: sam") == 1
    assert "Old task ·" not in path.read_text()
    run("git", "add", "queue.md")
    run("git", "commit", "-qm", "fixture")
    other = root.parent / "linked"
    run("git", "worktree", "add", "-q", "--detach", str(other), "HEAD")
    queue("assign", "Try export", "alex", cwd=other)
    queue("block", "Try export")
    assert "Blocked" in queue("list", "--owner", "alex", cwd=other)
    assert "Try export" not in queue("list", "--owner", "sam")
    queue("resume", "Try export")
    queue("done", "Try export", cwd=other)
    assert "Try export" not in queue("list")
    assert "Try export · owner: alex" in queue("list", "--all")
    queue("tiny", "Fix label")
    queue("tiny", "Fix padding")
    queue("tiny", "Fix padding")
    assert path.read_text().count("Fix padding") == 1 and "Fix label · Fix padding" in path.read_text()
    queue("owners", "off")
    queue("add", "Unowned")
    assert "Unowned ·" not in path.read_text()
    queue("add", "Other task", "--owner", "alex")
    assert "Other task · owner: alex" in queue("list")
    queue("unassign", "Other task")
    assert "Other task ·" not in path.read_text()
    queue("owners", "on")
    queue("add", "Restored")
    assert "Restored · owner: sam" in queue("list") and "Unowned ·" not in path.read_text()
    jobs = [subprocess.Popen(command + ["add", "Task " + str(i)], env=env,
                             cwd=other if i % 2 else root, stdout=subprocess.DEVNULL) for i in range(6)]
    assert [p.wait() for p in jobs] == [0] * len(jobs)
    assert all(path.read_text().count("— Task " + str(i)) == 1 for i in range(6))
    assert not run("git", "diff", "--cached") and not run("git", "status", "--porcelain", cwd=other)
    path.write_text("## Queue\n- Custom\n  preserve this note\n- Repeated\n- Repeated\n")
    before = path.read_bytes()
    queue("done", "Custom", fail=True)
    queue("assign", "Repeated", "alex", fail=True)
    queue("add", "Two\n- tasks", fail=True)
    queue("add", "Email", "--owner", "test@example.invalid", fail=True)
    assert path.read_bytes() == before
    if os.name != "nt":
        path.rename(root / "original")
        path.symlink_to(root / "original")
        queue("add", "Unsafe", fail=True)
        assert path.read_bytes() == before
        path.unlink()
    run("git", "restore", "--", "queue.md")
    doc = root / "example.txt"
    doc.write_text("one\ntwo\n")
    title = "Fix export"
    agent("a", "commit", "Start", "--file", doc.name, "--task", title)
    claims = [subprocess.Popen([sys.executable, "-I", str(multi), "--agent", who, "claim", title], cwd=folder,
              env=env, stderr=subprocess.PIPE, stdout=subprocess.PIPE) for who, folder in (("a", root), ("b", other))]
    results = [p.communicate() for p in claims]
    assert sorted(p.returncode for p in claims) == [0, 1], results
    winner, loser = ("a", "b") if claims[0].returncode == 0 else ("b", "a")
    assert agent(loser, "status", title).startswith("busy")
    agent(loser, "release", title, fail=True)
    agent(loser, "commit", "Wrong", "--complete", title, fail=True)
    doc.write_text("peer edit\ntwo\n")
    agent(loser, "commit", "Wrong", "--edit", doc.name, "two", "other", "--finish", title, fail=True)
    assert doc.read_text() == "peer edit\ntwo\n"
    agent(winner, "commit", "Fix", "--edit", doc.name, "two", "three", "--complete", title)
    assert doc.read_text() == "peer edit\nthree\n"
    assert run("git", "show", "HEAD:example.txt") == "one\nthree\n"
    assert run("git", "show", "HEAD:queue.md").split("## Completed")[1].strip().endswith("Fix export · owner: sam")
    assert agent(loser, "status", title, cwd=other) == "available"
    run("git", "add", doc.name)
    agent(winner, "commit", "Stop", "--task", "Other", fail=True)
    assert run("git", "diff", "--cached", "--name-only").strip() == doc.name
    assert "Other" not in (root / "queue.md").read_text()
    print("Queue, shared claims and scoped commits passed")
