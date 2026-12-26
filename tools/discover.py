"""Verify the selected rows from the local Codex app-server skill inventory."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from manage import READER, SKILLS


def request(process, method, params, number=None):
    message = {"method": method, "params": params}
    if number is not None:
        message["id"] = number
    process.stdin.write(json.dumps(message) + "\n")
    process.stdin.flush()
    if number is None:
        return
    for line in process.stdout:
        reply = json.loads(line)
        if reply.get("id") == number:
            if "error" in reply:
                raise RuntimeError(reply["error"])
            return reply["result"]
    raise RuntimeError("Codex closed before replying")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", default=shutil.which("codex.cmd") or "codex")
    parser.add_argument("--reader", action="store_true", help="Require reader-first-writing too")
    parser.add_argument("--all", action="store_true", help="Check all collection skills")
    args = parser.parse_args()
    with subprocess.Popen([args.codex, "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, encoding="utf-8") as process:
        try:
            request(process, "initialize", {"clientInfo": {"name": "research_toolkit", "version": "1"}}, 1)
            request(process, "initialized", {})
            result = request(process, "skills/list", {"cwds": [os.getcwd()], "forceReload": True}, 2)
        finally:
            process.stdin.close()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.terminate()
    data = result["data"][0]
    missing = []
    selected = (*SKILLS, READER, "context-handoff", "prompt-refiner", "adaptive-tutor") if args.all else (*SKILLS, READER)
    for name in selected:
        aliases = {name} if name not in SKILLS else {name, "research-toolkit:" + name}
        matches = [s for s in data["skills"] if s["name"] in aliases and s["enabled"]]
        if not matches and (name != READER or args.reader or args.all):
            missing.append(name)
        for item in matches:
            print(item["name"], item["scope"], Path(item["path"]))
        if len(matches) > 1:
            sys.exit("Duplicate skill: " + name)
    if missing:
        sys.exit("Missing or disabled: " + ", ".join(missing))
    if data["errors"]:
        sys.exit("Codex reported skill loading errors. Check /skills for details.")


if __name__ == "__main__":
    main()
