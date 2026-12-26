"""Export reviewed upstream snapshots to a NEW directory and verify the checked-in copies."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "sources.json"
LOCK = ROOT / "snapshots.json"


def sources():
    return json.loads(SOURCES.read_text(encoding="utf-8"))


def digest(data):
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def collect(config, repos):
    files = {}
    for repo, details in config.items():
        revision = details["commit"]
        if not re.fullmatch("[a-f0-9]{40}", revision):
            raise ValueError("Use a full commit ID")
        def git(*args):
            return subprocess.check_output(["git", "-C", str(repos/repo), *args])
        for skill, folder in details["paths"].items():
            prefix = folder + "/" if folder else ""
            entries = git("ls-tree", "-r", "-z", revision).decode().rstrip("\0").split("\0")
            for entry in entries:
                mode, path = entry.split("\t", 1)
                if not path.startswith(prefix):
                    continue
                rel = path[len(prefix):]
                if not (rel in ("SKILL.md", "agents/openai.yaml") or
                        re.fullmatch(r"references/[a-z0-9-]+\.md", rel) or
                        (skill == "context-handoff" and rel == "scripts/packet.py") or
                        (skill == "reader-first-writing" and rel in ("CHECKS.md","README.md","README.en.md"))):
                    raise ValueError("Review new upstream file: " + path)
                if not mode.startswith("100644 blob "):
                    raise ValueError("Unexpected mode")
                dest = skill + "/" + rel
                if dest in files:
                    raise ValueError("Repeated skill path")
                files[dest] = git("cat-file", "blob", mode.split()[-1])
            if skill + "/SKILL.md" not in files:
                raise ValueError("Missing entry " + skill)
    return files


def index(files):
    return {k: digest(v) for k,v in sorted(files.items())}


def check(base=ROOT):
    lock = json.loads((base / "snapshots.json").read_text(encoding="utf-8"))
    cfg = json.loads((base / "sources.json").read_text(encoding="utf-8"))
    if lock["sources"] != cfg:
        raise ValueError("Stale snapshot metadata")
    actual = {}
    for origin in cfg.values():
        for name in origin["paths"]:
            for path in (base/"skills"/name).rglob("*"):
                if "__pycache__" in path.parts:
                    continue
                if path.is_symlink():
                    raise ValueError("Unexpected link")
                if path.is_file():
                    actual[path.relative_to(base/"skills").as_posix()] = path.read_bytes()
    if index(actual) != lock["sha256_lf"]:
        raise ValueError("Snapshot drift. Change the source repository and regenerate.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repos", type=Path, help="Parent of the upstream Git checkouts")
    ap.add_argument("--out", type=Path, help="New preview directory")
    opt = ap.parse_args()
    if opt.repos and opt.out:
        cfg = sources()
        payload = collect(cfg, opt.repos)
        opt.out.mkdir(parents=True, exist_ok=False)
        for key,data in payload.items():
            path = opt.out / "skills" / key
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        (opt.out/"snapshots.json").write_text(json.dumps(
            {"sources": cfg, "sha256_lf": index(payload)}, indent=2)+"\n", encoding="utf-8")
        print("Prepared",len(payload),"files. Review the preview before copying.")
    elif opt.repos or opt.out:
        ap.error("Provide both --repos and --out")
    else:
        check()
        print("Pinned snapshots match.")
