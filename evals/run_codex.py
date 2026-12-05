"""Run the three-language pilot with Codex CLI in a disposable isolated environment."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
CATALOG = {c["id"]: c for c in json.loads((ROOT / "evals/evals.json").read_text())["evals"]}
PILOT = (1, 4, 5)


def schedule(repetitions):
    for case in PILOT:
        for repetition in range(1, repetitions + 1):
            conditions = ("baseline", "treatment")
            if repetition % 2 == 0:
                conditions = conditions[::-1]
            for condition in conditions:
                yield case, repetition, condition


def git(workspace, *args):
    return subprocess.check_output(["git", "-C", str(workspace), *args], text=True).strip()


def prepare(workspace, case, condition):
    workspace.mkdir()
    for file in CATALOG[case]["files"]:
        shutil.copy2(ROOT / file, workspace / Path(file).name)
    if condition == "treatment":
        shutil.copytree(ROOT / "skills/minimal-diff", workspace / ".agents/skills/minimal-diff")
    git(workspace, "init", "-q")
    git(workspace, "add", ".")
    git(workspace, "-c", "user.name=Eval", "-c", "user.email=eval@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", "baseline")
    return git(workspace, "rev-parse", "HEAD")


def usage(log):
    totals = []
    for line in log.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "turn.completed":
            u = event.get("usage", {})
            if all(type(u.get(k)) is int for k in ("input_tokens", "output_tokens")):
                totals.append(u["input_tokens"] + u["output_tokens"])
    return sum(totals) if totals else None


def execute(args):
    if not os.environ.get("CODEX_HOME"):
        raise ValueError("Set CODEX_HOME to a dedicated, authenticated Codex configuration")
    home = Path(os.environ["CODEX_HOME"]).resolve()
    if not home.is_dir() or any((home / name).exists() for name in ("skills", "AGENTS.md", "AGENTS.override.md")):
        raise ValueError("CODEX_HOME must exist and contain no user skills or AGENTS instructions")
    if not os.environ.get("EVAL_VENDOR") or not (Path(os.environ["EVAL_VENDOR"]) / "autoload.php").is_file():
        raise ValueError("Set EVAL_VENDOR to isolated Illuminate dependencies")
    for executable in ("codex", "git", "php", "node"):
        if not shutil.which(executable):
            raise ValueError(f"Missing executable: {executable}")
    revision = git(ROOT, "rev-parse", "HEAD")
    if git(ROOT, "status", "--porcelain"):
        raise ValueError("Use a clean checkout of the benchmark repository")
    version = subprocess.check_output(["codex", "--version"], text=True).strip()
    output = args.output.resolve()
    if output.is_relative_to(ROOT):
        raise ValueError("Output must be outside the benchmark repository")
    output.mkdir(parents=True, exist_ok=False)
    records = output / "records"
    records.mkdir()
    environment = json.dumps({"codex": version, "sandbox": "workspace-write",
                              "timeout_seconds": args.timeout, "label": args.environment}, sort_keys=True)
    for case, repetition, condition in schedule(args.repetitions):
        name = f"{case}-{repetition}-{condition}"
        run = output / name
        run.mkdir()
        workspace = run / "workspace"
        baseline = prepare(workspace, case, condition)
        command = ["codex", "exec", "--ephemeral", "--json", "--sandbox", "workspace-write",
                   "-m", args.model, "-C", str(workspace), CATALOG[case]["prompt"]]
        start = time.monotonic()
        outcome = "completed"
        result = None
        with (run / "events.jsonl").open("w") as stdout, (run / "agent.stderr").open("w") as stderr:
            try:
                process = subprocess.run(command, cwd=workspace, stdout=stdout, stderr=stderr,
                                         timeout=args.timeout)
                if process.returncode:
                    outcome = "infrastructure_error"
            except subprocess.TimeoutExpired:
                outcome = "timeout"
        elapsed = time.monotonic() - start
        if outcome == "completed":
            with (run / "verifier.stderr").open("w") as stderr:
                try:
                    checked = subprocess.run([sys.executable, "-B", str(ROOT / "evals/verify.py"),
                                              str(case), str(workspace), "--baseline", baseline],
                                             cwd=workspace, stdout=subprocess.PIPE, stderr=stderr,
                                             text=True, timeout=args.timeout)
                    result = json.loads(checked.stdout)
                    if checked.returncode not in (0, 1) or result.get("functional_passed") != (checked.returncode == 0):
                        raise ValueError("Inconsistent verifier result")
                except (ValueError, subprocess.TimeoutExpired):
                    outcome, result = "infrastructure_error", None
        record = dict(campaign=output.name, skill_revision=revision, agent="codex", model=args.model,
                      environment=environment, case=case, repetition=repetition, condition=condition,
                      outcome=outcome, result=result, elapsed_seconds=elapsed,
                      tokens=usage((run / "events.jsonl").read_text()), review="Pending independent review")
        (records / f"{name}.json").write_text(json.dumps(record, indent=2) + "\n")
        print(f"{name}: {outcome}", flush=True)
        if outcome == "infrastructure_error":
            raise ValueError("Campaign stopped; preserve records and investigate before repeating")
    with (output / "report.json").open("w") as report:
        subprocess.run([sys.executable, "-B", str(ROOT / "evals/report.py"),
                        *map(str, sorted(records.glob("*.json")))], stdout=report, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    parser.add_argument("--environment", required=True, help="Fixed environment/configuration identifier")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--repetitions", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--execute", action="store_true", help="Authorize real Codex calls and generated-code execution in an isolated environment")
    args = parser.parse_args()
    if args.repetitions < 1 or args.timeout < 1:
        parser.error("Repetitions and timeout must be positive")
    if not args.execute:
        print(json.dumps(list(schedule(args.repetitions))))
        return
    try:
        execute(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
