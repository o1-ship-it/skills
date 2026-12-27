"""Install or verify one standalone skill. Existing customizations are never overwritten."""
import argparse
import os
from pathlib import Path
import re
import shutil
import tempfile

NAME = "context-handoff"  # compatibility with the original single-skill command
BASE = Path(__file__).resolve().parents[1] / "skills"


def plain(path):
    if path.is_symlink() or (path.exists() and getattr(path.stat(), "st_file_attributes", 0) & 1024):
        raise ValueError("Refusing a link: " + str(path))


def names():
    return sorted(p.name for p in BASE.iterdir() if (p/"SKILL.md").is_file()
                  and re.fullmatch("[a-z0-9-]+",p.name))


def files(name):
    if name not in names():
        raise ValueError("Unknown skill")
    root = BASE/name
    plain(root)
    manifest = []
    for f in sorted(root.rglob("*")):
        plain(f)
        rel = f.relative_to(root)
        if "__pycache__" in rel.parts or not f.is_file():
            continue
        path = rel.as_posix()
        if not (path in ("SKILL.md", "agents/openai.yaml", "README.md", "README.en.md", "CHECKS.md")
                or re.fullmatch("references/[a-z0-9-]+[.]md",path)
                or (name == NAME and path == "scripts/packet.py")):
            raise ValueError("Review unexpected skill file: " + path)
        manifest.append(path)
    if name in {"research-planning", "experiment-design", "research-review"}:
        entry = (root / "SKILL.md").read_text(encoding="utf-8")
        linked = set(re.findall(r"\]\((references/[^)]+)\)", entry))
        if linked != {p for p in manifest if p.startswith("references/")}:
            raise ValueError(f"Missing or unlinked reference in {name}")
    if name == "adaptive-tutor" and set(manifest) != {
        "SKILL.md", "agents/openai.yaml", "references/records.md"
    }:
        raise ValueError("Unexpected tutor contents. Keep learning records outside skills.")
    return manifest


def matches(folder, name=NAME):
    plain(folder)
    for f in folder.rglob("*"):
        plain(f)
    actual = {f.relative_to(folder).as_posix() for f in folder.rglob("*")
              if f.is_file() and "__pycache__" not in f.relative_to(folder).parts}
    def normalized(path):
        return path.read_bytes().replace(b"\r\n", b"\n")
    expected = set(files(name))
    return actual == expected and all(normalized(folder/f) == normalized(BASE/name/f) for f in expected)


def install(dest, check=False, name=NAME):
    manifest = files(name)
    plain(dest)
    target = dest / name
    plain(target)
    if target.exists():
        if not matches(target, name):
            raise ValueError("Different local copy. Back up and compare manually. No overwrite.")
        return target
    if check:
        raise ValueError("Not installed here")
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp)/name
        for rel in manifest:
            (stage/rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(BASE/name/rel, stage/rel)
        if not matches(stage, name) or target.exists():
            raise ValueError("Copy mismatch or destination changed")
        stage.rename(target)
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", choices=names(), nargs="?", default=NAME)
    parser.add_argument("--dest", type=Path, default=Path(os.environ.get("CODEX_HOME") or
                        Path.home()/".codex") / "skills")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        print(install(args.dest.expanduser().absolute(), args.check, args.skill))
    except (OSError, ValueError) as err:
        parser.error(str(err))
