# SPDX-License-Identifier: AGPL-3.0-only
"""Generate review cases and check the evidence recorded for one review stage."""
import argparse
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

STAGES = ("offline", "native", "game")
RESULTS = ("pending", "pass", "fail")


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load(path):
    data = json.loads(path.read_bytes().decode("utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected an object in {path}")
    return data


def label(value):
    if not isinstance(value, str) or not value.strip() or value.strip() != value:
        raise ValueError(f"Expected a nonempty label, got {value!r}")
    return value


def labels(values, optional=False):
    if not isinstance(values, list) or (not optional and not values):
        raise ValueError("Expected a list of labels")
    items = [label(v) for v in values]
    if len(set(items)) != len(items):
        raise ValueError("Duplicate labels")
    return items


def material(directory, name):
    p = Path(label(name))
    if p.is_absolute() or p.drive:
        raise ValueError("Use relative paths")
    f = (directory / p).resolve(strict=True)
    if not f.is_file() or not f.stat().st_size:
        raise ValueError(f"Empty or missing file {name}")
    return f


def plan(profile):
    p = load(profile)
    for k in ("target_rig", "weapon_id"):
        if not p.get(k):
            raise ValueError(f"Fill in {k} in the project copy")
        label(p[k])
    scope = p["scope"]
    axes = [labels(scope[k]) for k in ("stances", "aims", "actions")]
    combinations = [list(x) for x in itertools.product(*axes)]
    extras = scope.get("extra_cases", [])
    if not isinstance(extras, list):
        raise ValueError("extra_cases must be a list")
    for row in extras:
        if not isinstance(row, list) or len(row) != 3:
            raise ValueError("Extra cases must be [stance, aim, action]")
        combinations.append([label(x) for x in row])
    if len({tuple(x) for x in combinations}) != len(combinations):
        raise ValueError("Duplicate case")
    files = labels(p.get("input_files", []), optional=True)
    return {
        "target_rig": p["target_rig"], "weapon_id": p["weapon_id"],
        "profile_sha256": sha256(profile),
        "source_sha256": {n: sha256(material(profile.parent, n)) for n in files},
        "cases": [
            {"case": case, **{s: {"result": "pending", "evidence": [], "note": ""}
                              for s in STAGES}}
            for case in combinations
        ]
    }


def check(expected, path, stage):
    data = load(path)
    for key in ("target_rig", "weapon_id", "profile_sha256", "source_sha256"):
        if data.get(key) != expected[key]:
            raise ValueError(f"{key} changed. Start a fresh review for these inputs.")
    wanted = {tuple(x["case"]) for x in expected["cases"]}
    seen, counts = set(), Counter()
    if not isinstance(data["cases"], list):
        raise ValueError("cases must be a list")
    for row in data["cases"]:
        if not isinstance(row["case"], list):
            raise ValueError("case must be [stance, aim, action]")
        case = tuple(row["case"])
        if case in seen or case not in wanted:
            raise ValueError(f"Duplicate or unexpected case {case}")
        seen.add(case)
        item = row[stage]
        result = item["result"]
        if result not in RESULTS:
            raise ValueError(f"Unknown result in {case}")
        counts[result] += 1
        if result == "pass":
            label(item["note"])
            for filename in labels(item["evidence"]):
                evidence = material(path.parent, filename)
                if evidence == path.resolve():
                    raise ValueError("Review cannot serve as its own evidence")
        else:
            print(result, *case, item.get("note", ""))
    for case in sorted(wanted - seen):
        print("missing", *case)
    print(stage, " ".join(f"{s}={counts[s]}" for s in RESULTS), "missing=", len(wanted - seen))
    if not expected["source_sha256"]:
        print("No input files listed. Only the profile is fingerprinted.")
    print("Checks records and file presence only. Inspect motion and evidence separately.")
    return 0 if counts["pass"] == len(wanted) else 1


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    create = commands.add_parser("plan")
    create.add_argument("profile", type=Path)
    create.add_argument("output", type=Path)
    verify = commands.add_parser("check")
    verify.add_argument("profile", type=Path)
    verify.add_argument("report", type=Path)
    verify.add_argument("--stage", choices=STAGES, required=True)
    args = cli.parse_args()
    try:
        expected = plan(args.profile)
        if args.command == "plan":
            with args.output.open("x", encoding="utf-8") as f:
                json.dump(expected, f, ensure_ascii=False, indent=2)
                f.write("\n")
            print(len(expected["cases"]), "cases written to", args.output)
            return 0
        return check(expected, args.report, args.stage)
    except OSError as error:
        filename = Path(error.filename).name if error.filename else "file"
        cli.error(f"{filename}: {error.strerror or type(error).__name__}")
    except (KeyError, TypeError, ValueError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
