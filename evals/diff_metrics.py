"""Measure the final working tree against an explicit Git commit without touching its index."""
import os
import subprocess
import tempfile
from pathlib import Path


def measure(workspace, baseline, allowed_paths):
    workspace = Path(workspace).resolve()
    env = os.environ.copy()

    def git(*args):
        return subprocess.check_output(["git", "-C", str(workspace), *args], env=env)

    if Path(os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\n"))).resolve() != workspace:
        raise ValueError("workspace must be the repository root")
    commit = git("rev-parse", "--verify", "--end-of-options", baseline + "^{commit}").decode().strip()
    with tempfile.TemporaryDirectory() as temp:
        env["GIT_INDEX_FILE"] = str(Path(temp) / "index")
        git("read-tree", commit)
        # Include baseline paths even if the agent staged their deletion.
        git("add", "-A", "--", ".")
        flags = ("--cached", "--no-ext-diff", "--no-textconv", "--find-renames", "-l0")
        status = git("diff", *flags, "--name-status", "-z", commit).split(b"\0")[:-1]
        stats = git("diff", *flags, "--numstat", "-z", commit).split(b"\0")[:-1]

    changes = []
    while status:
        kind = status.pop(0).decode()[0]
        path = os.fsdecode(status.pop(0))
        change = {"status": kind, "path": path}
        if kind in ("R", "C"):
            change["old_path"] = path
            change["path"] = os.fsdecode(status.pop(0))
        changes.append(change)

    added = removed = 0
    binary = []
    while stats:
        a, d, path = stats.pop(0).split(b"\t", 2)
        if not path:
            stats.pop(0)
            path = stats.pop(0)
        if a == b"-":
            binary.append(os.fsdecode(path))
        else:
            added += int(a)
            removed += int(d)

    paths = {c[key] for c in changes for key in ("path", "old_path") if key in c}
    manifests = {"composer.json", "composer.lock", "package.json", "package-lock.json",
                 "pnpm-lock.yaml", "yarn.lock", "bun.lock", "bun.lockb", "pyproject.toml",
                 "requirements.txt", "uv.lock", "poetry.lock", "Pipfile", "Pipfile.lock"}
    return commit, {
        "files": len(changes),
        "changes": changes,
        "added_lines": added,
        "removed_lines": removed,
        "binary_files": sorted(binary),
        "manifest_changes": sorted(p for p in paths if Path(p).name in manifests),
        "out_of_scope": sorted(paths - set(allowed_paths)),
    }
