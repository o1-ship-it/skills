"""Validate and project a private local handoff journal. No writes or network."""
import argparse
import json
from pathlib import Path
import re
import sys

KINDS = {"goal", "correction", "limit", "permission", "result", "next", "pending",
         "question", "criterion", "evidence", "output", "opinion", "private"}
BLIND = {"question", "criterion", "evidence", "output"}
STATES = {"standing", "temporary", "expired", "spent", "revoked", "unknown"}
BLOCKED = {"expired", "spent", "revoked", "unknown"}
BASE = {"id", "area", "kind", "src", "text"}


def require(test, message):
    if not test:
        raise ValueError(message)


def pairs(items):
    obj = {}
    for k, v in items:
        require(k not in obj, "Duplicate JSON key")
        obj[k] = v
    return obj


def load(path):
    with path.open("r", encoding="utf-8-sig") as f:
        return json.load(f, object_pairs_hook=pairs)


def identifier(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", value)


def validate(doc):
    require(type(doc) is dict and set(doc) == {"v", "records"} and
            type(doc["v"]) is int and doc["v"] == 1, "Expected journal v1")
    rows = doc["records"]
    require(isinstance(rows, list) and rows, "Expected nonempty records")
    seen, active, rights = set(), {}, {}
    for n, r in enumerate(rows, 1):
        err = f"Invalid record {n}"
        require(type(r) is dict and BASE <= set(r), err)
        require(all(type(v) is str and v.strip() and v.isprintable()
                    for v in r.values()), err + ": use nonempty single-line strings")
        key, area, kind = r["id"], r["area"], r["kind"]
        require(identifier(key) and identifier(area) and key not in seen and kind in KINDS, err)
        seen.add(key)
        extra = set(r) - BASE - {"replaces"}
        old = r.get("replaces")
        if old:
            require(old in active and active[old]["area"] == area and
                    active[old]["kind"] == kind, err + ": stale or unrelated predecessor")
        if kind == "permission":
            require({"right", "state"} <= extra <= {"right", "state", "until", "renewal"}, err)
            state = r["state"]
            require(state in STATES and identifier(r["right"]), err)
            require(("until" in r) == (state == "temporary"), err + ": specify temporary expiry")
            ref = area, r["right"]
            require(rights.get(ref) == old, err + ": identify latest permission explicitly")
            if old:
                require(active[old]["right"] == r["right"], err)
            renew = old and active[old]["state"] in BLOCKED and state not in BLOCKED
            require(bool(renew) == ("renewal" in r), err + ": renewed permission needs user source")
            rights[ref] = key
        else:
            require(not extra, err + ": unexpected field")
        if old:
            del active[old]
        active[key] = r
    return active


def project(doc, mode, area, ids=None, expect=None):
    active = validate(doc)
    tail = doc["records"][-1]["id"]
    require(expect is None or tail == expect, "Unexpected journal tip")
    require(mode in {"resume", "lead", "branch", "blind"}, "Unsupported mode")
    require(identifier(area), "Invalid area")
    scoped = {k:r for k,r in active.items() if r["area"] == area
              and r["kind"] not in {"opinion", "private"}}
    require(scoped, "No eligible records")
    if mode == "blind":
        require(ids and len(ids) == len(set(ids)), "Blind export needs distinct selected IDs")
        require(all(i in scoped and scoped[i]["kind"] in BLIND for i in ids),
                "Invalid selection for blind review")
        chosen = [scoped[i] for i in ids]
        require({"question", "criterion", "evidence"} <= {r["kind"] for r in chosen},
                "Missing question, criterion or evidence")
        return {"v":1, "mode":mode, "items":[[r["kind"], r["text"]] for r in chosen]}
    require(not ids, "Only blind exports use --ids. Prepare a separate area for a subset.")
    rows = list(scoped.values())
    require(any(r["kind"] == "goal" for r in rows), "Missing scoped goal")
    require(any(r["kind"] in {"next", "pending"} for r in rows), "Missing next step or stop")
    return {"v":1, "mode":mode, "area":area, "authority":"Historical records only. Verify current scope.",
            "items":rows}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("journal", type=Path)
    ap.add_argument("mode", choices=["check","resume","lead","branch","blind"])
    ap.add_argument("--area")
    ap.add_argument("--ids", nargs="+")
    ap.add_argument("--expect", help="Required last ID if known independently")
    ap.add_argument("--max-chars", type=int)
    args = ap.parse_args()
    try:
        doc = load(args.journal)
        if args.mode == "check":
            require(not args.area and not args.ids, "Unexpected filter for check")
            active = validate(doc)
            tip = doc["records"][-1]["id"]
            require(args.expect is None or args.expect == tip, "Unexpected journal tip")
            result = dict(tip=tip, active=len(active))
        else:
            result = project(doc, args.mode, args.area, args.ids, args.expect)
        output = json.dumps(result, ensure_ascii=False, separators=(",", ":"))
        require(args.max_chars is None or len(output) <= args.max_chars,
                "Over budget. Curate a smaller complete packet.")
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        print(output)
    except (ValueError, OSError, RecursionError) as e:
        ap.error(str(e))


if __name__ == "__main__":
    main()
