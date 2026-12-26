"""Manage the standalone user skills locally with recoverable directory swaps."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import uuid

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("research-planning", "experiment-design", "academic-paper-writing", "research-review")
READER = "reader-first-writing"


def check_path(path):
    if path.is_symlink() or (path.exists() and getattr(path.stat(), "st_file_attributes", 0) & 1024):
        raise ValueError(f"Refusing link or reparse point: {path}")


def snapshot(folder):
    check_path(folder)
    if not folder.exists():
        return None
    if not folder.is_dir():
        raise ValueError(f"Expected directory: {folder}")
    result = {}
    for path in sorted(folder.rglob("*")):
        check_path(path)
        if path.is_file():
            result[path.relative_to(folder).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
        elif not path.is_dir():
            raise ValueError(f"Unsupported entry: {path}")
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, data):
    pending = path.with_suffix(".tmp")
    pending.write_text(json.dumps(data, indent=2), encoding="utf-8")
    os.replace(pending, path)


def available(args, names, stage):
    source = args.source.resolve()
    collection = (source / "VERSION").is_file() and (source / "skills").is_dir()
    if collection:
        version = (source / "VERSION").read_text(encoding="utf-8").strip()
        if not re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+", version):
            raise ValueError("Invalid release version")
    elif args.reader:
        version = "reader-local"
        if (source / ".git").exists():
            version = subprocess.check_output(
                ["git", "-C", str(source), "rev-parse", "HEAD"], text=True
            ).strip()
    else:
        meta = read_json(source / "plugin.json")
        if meta["name"] != "research-toolkit":
            raise ValueError("Unexpected package name")
        version = meta["version"]
    for name in names:
        folder = source if args.reader and not collection else source / "skills" / name
        target = stage / name
        check_path(folder)
        entries = ["SKILL.md", "agents", "references"]
        if args.reader:
            entries += ["README.md", "README.en.md", "CHECKS.md"]
        for rel in entries:
            entry = folder / rel
            check_path(entry)
            if entry.is_dir():
                snapshot(entry)
                shutil.copytree(entry, target / rel)
            elif entry.is_file():
                target.mkdir(exist_ok=True)
                shutil.copy2(entry, target / rel)
        text = (target / "SKILL.md").read_text(encoding="utf-8")
        if f"name: {name}" not in text.split("---", 2)[1].splitlines():
            raise ValueError(f"Wrong skill name: {name}")
        for rel in re.findall(r"\]\((references/[^)]+)\)", text):
            if ".." in Path(rel).parts or not (target / rel).is_file():
                raise ValueError(f"Missing reference in {name}: {rel}")
    return version


def recover(dest, state, names):
    journal = state / "pending.json"
    if not journal.exists():
        return
    tx = read_json(journal)
    backup = state / tx["backup"]
    for name in names:
        original = backup / name
        current = dest / name
        previous = tx["before"][name]
        if snapshot(current) == previous and not original.exists():
            continue
        if current.exists():
            if snapshot(current) != tx["after"][name]:
                raise ValueError(f"Recovery stopped on unexpected customization: {current}")
            current.rename(backup / (name + ".interrupted"))
        if previous is not None:
            if snapshot(original) != previous:
                raise ValueError(f"Missing or modified recovery data: {original}")
            original.rename(current)
    write_json(state / "installed.json", tx["old"])
    journal.unlink()


def run(args):
    dest = args.dest.expanduser().absolute()
    check_path(dest)
    names = (READER,) if args.reader else SKILLS
    group = "reader" if args.reader else "toolkit"
    state = dest.parent / ("." + dest.name + "-research-state") / group
    check_path(state.parent)
    check_path(state)
    state.mkdir(parents=True, exist_ok=True)
    dest.mkdir(parents=True, exist_ok=True)
    lock = state / "busy"
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError(f"Busy. After a crash verify no manager is running before removing empty {lock}")
    try:
        recover(dest, state, names)
        record = state / "installed.json"
        old = read_json(record) if record.exists() else {}
        current = {name: snapshot(dest / name) for name in names}
        if args.action == "status":
            for name, data in current.items():
                status = "missing" if data is None else "unmanaged"
                if old.get("files", {}).get(name) is not None:
                    status = "clean" if data == old["files"][name] else "modified or missing"
                print(name, status)
            print("Version:", old.get("version", "untracked"))
            return
        if args.action != "adopt" and current != old.get("files", dict.fromkeys(names)):
            raise ValueError("Unmanaged or customized files. Back up and reconcile manually. No overwrite.")
        with tempfile.TemporaryDirectory(dir=state) as tmp:
            stage = Path(tmp)
            if args.action == "rollback":
                if not old.get("previous"):
                    raise ValueError("No saved version to restore")
                backup = state / old["previous"]
                previous = read_json(backup / "version.json")
                for name in names:
                    if snapshot(backup / name) != previous["files"][name]:
                        raise ValueError("Backup mismatch")
                    if previous["files"][name] is not None:
                        shutil.copytree(backup / name, stage / name)
                version = previous["version"]
            elif args.action == "uninstall":
                if not any(current.values()):
                    raise ValueError("Nothing installed")
                version = "uninstalled"
            else:
                version = available(args, names, stage)
            after = {name: snapshot(stage / name) for name in names}
            if args.action == "adopt":
                if old or current != after:
                    raise ValueError("Adoption requires an exact unmanaged match")
                write_json(record, {"files": current, "version": version})
                return
            if current == after and old.get("version") == version:
                print("Already current:", version)
                return
            if args.action == "install" and any(x is not None for x in current.values()):
                raise ValueError("Use update for installed skills")
            if args.action == "update" and not all(current.values()):
                raise ValueError("Use install first")
            backup = state / uuid.uuid4().hex
            backup.mkdir()
            write_json(backup / "version.json", {"files": current, "version": old.get("version","uninstalled")})
            journal = state / "pending.json"
            write_json(journal, {"before": current, "after": after, "backup": backup.name, "old": old})
            try:
                for name in names:
                    if snapshot(dest / name) != current[name]:
                        raise ValueError(f"Concurrent change: {name}")
                    if current[name] is not None:
                        (dest / name).rename(backup / name)
                    if after[name] is not None:
                        (stage / name).rename(dest / name)
                if any(snapshot(dest / name) != after[name] for name in names):
                    raise ValueError("Verification failed")
                write_json(record, {"version": version, "files": after, "previous": backup.name})
                journal.unlink()
            except BaseException:
                recover(dest, state, names)
                raise
            print(args.action, version, dest)
    finally:
        lock.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["status", "install", "adopt", "update", "uninstall", "rollback", "check"])
    parser.add_argument("--dest", type=Path, default=Path(os.getenv("CODEX_HOME") or Path.home() / ".codex") / "skills")
    parser.add_argument("--source", type=Path, default=ROOT)
    parser.add_argument("--reader", action="store_true", help="Manage reader-first-writing separately")
    args = parser.parse_args()
    if args.action == "check":
        repo = ["git", "-C", str(args.source)]
        print("Local:", subprocess.check_output(repo + ["rev-parse","HEAD"], text=True).strip())
        subprocess.run(repo + ["ls-remote", "origin", "HEAD"], check=True, timeout=45)
        return
    run(args)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, IndexError, subprocess.SubprocessError) as exc:
        sys.exit(str(exc))
