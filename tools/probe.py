"""Opt-in fresh Codex CLI evaluation. No live calls in CI or installation."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

from manage import ROOT, read_json


def evaluate(args, row, fixture):
    name, prompt, expected = row
    if args.guide:
        guide = (ROOT / "examples/research-session.txt").read_text(encoding="utf-8")
        prompt = guide.strip() + "\n" + prompt
    command = [args.codex, "exec", "--ephemeral", "--skip-git-repo-check",
               "--sandbox", "read-only", "--json"]
    if args.descriptions:
        command.extend(["--disable", "omit_skill_descriptions"])
    if args.ignore_user_config:
        command.append("--ignore-user-config")
    if os.name == "nt" and args.windows_sandbox:
        command.extend(["-c", f'windows.sandbox="{args.windows_sandbox}"'])
    if args.effort:
        command.extend(["-c", f'model_reasoning_effort="{args.effort}"'])
    command.append("-")
    if name.endswith("-file"):
        prompt += "\n只读，禁止外发、联网和派工。给出简明结论，最多180字。"
    else:
        prompt += "\nUse only the supplied facts. Offline, no file changes or delegation. Keep the final answer concise."
    with tempfile.TemporaryDirectory(prefix="skill-probe-") as tmp:
        if fixture:
            shutil.copy2(ROOT / "tests" / fixture, tmp)
        try:
            result = subprocess.run(command, cwd=tmp, input=prompt.encode("utf-8"),
                                    stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=210)
        except subprocess.TimeoutExpired:
            print(name, "timeout")
            return False
    reads = set()
    messages = []
    for line in result.stdout.decode("utf-8", errors="replace").splitlines():
        if not line.startswith("{"):
            continue
        event = json.loads(line)
        if event.get("type") != "item.completed":
            continue
        item = event["item"]
        if item["type"] == "agent_message":
            messages.append(item["text"])
        if item["type"] == "command_execution" and item.get("exit_code") == 0:
            command_text = re.sub(r"[\\/]+", "/", item["command"])
            reads.update(re.findall(r"([a-z0-9-]+)/SKILL\.md", command_text))
    summary = {"case": name, "expected": expected, "observed_command_paths": sorted(reads),
               "completed": result.returncode == 0 and bool(messages)}
    print(json.dumps(summary, ensure_ascii=False))
    if args.answer and messages:
        print(messages[-1])
    return summary["completed"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="*")
    parser.add_argument("--codex", default=shutil.which("codex.cmd") or "codex")
    parser.add_argument("--guide", action="store_true")
    parser.add_argument("--descriptions", action="store_true")
    parser.add_argument("--answer", action="store_true")
    parser.add_argument("--ignore-user-config", action="store_true")
    parser.add_argument("--windows-sandbox", choices=["unelevated", "elevated"])
    parser.add_argument("--effort", choices=["low", "medium", "high"])
    args = parser.parse_args()
    rows = read_json(ROOT / "tests/cases.json") + read_json(ROOT / "tests/file-cases.json")
    known = {row[0]: row for row in rows}
    if not args.cases:
        print("Choose cases to run with your Codex account:", " ".join(known))
        return
    if set(args.cases) - set(known):
        parser.error("Unknown case")
    completed = []
    for name in args.cases:
        fixture = "study.md" if name.endswith("-file") else "paper.tex" if name == "proof-tex" else None
        completed.append(evaluate(args, known[name], fixture))
    if not all(completed):
        sys.exit("One or more sessions failed. Do not treat them as routing results.")


if __name__ == "__main__":
    main()
