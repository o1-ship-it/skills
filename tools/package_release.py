"""Build standalone skill ZIPs and a four-skill Codex marketplace, offline."""
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from manage import ROOT, SKILLS, read_json
from install import names, files


def plugin_meta():
    return {"name": "research-toolkit", "version": (ROOT / "VERSION").read_text().strip(),
            "description": "Plan research, design experiments, write and review papers."}


def build(dest):
    dest.mkdir(exist_ok=True, parents=True)
    version = plugin_meta()["version"]
    assets = {}
    groups = {"skills": names(), **{s:[s] for s in names()}, "research-toolkit-marketplace": SKILLS}
    for label, members in groups.items():
        path = dest / f"{label}-{version}.zip"
        assets[label] = path
        marketplace = label == "research-toolkit-marketplace"
        with ZipFile(path, "w", compression=ZIP_DEFLATED) as z:
            z.write(ROOT / "LICENSE", "LICENSE")
            prefix = ""
            if marketplace:
                market = read_json(ROOT / "examples/marketplace.json")
                entry = market["plugins"][0]
                if entry["source"]["path"] != "./plugins/research-toolkit" or entry["name"] != "research-toolkit":
                    raise ValueError("Unexpected marketplace path")
                z.writestr(".agents/plugins/marketplace.json", json.dumps(market, indent=2))
                folder = "plugins/research-toolkit/"
                prefix = folder + "skills/"
                z.writestr(folder+"plugin.json", json.dumps(plugin_meta(), indent=2))
                z.writestr(folder+".codex-plugin/plugin.json",
                           json.dumps(dict(plugin_meta(), skills="./skills/", license="MIT"), indent=2))
            for skill in members:
                for rel in files(skill):
                    z.write(ROOT/"skills"/skill/rel, prefix + skill + "/" + rel)
        with ZipFile(path) as z:
            if z.testzip() is not None:
                raise ValueError("Corrupt archive")
    return assets


if __name__ == "__main__":
    for path in build(ROOT / "dist").values():
        print(path)
