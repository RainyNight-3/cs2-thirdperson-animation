# SPDX-License-Identifier: AGPL-3.0-only
"""Count compiled animation resources reachable via Source 2 RERL in loose files."""
import argparse
import hashlib
import json
import struct
from pathlib import Path

KINDS = {".vnmclip_c": "clips", ".vnmgraph_c": "graphs", ".vnmskel_c": "skeletons"}


def virtual(name):
    if (not isinstance(name, str) or not name or "\\" in name or ":" in name
            or "\0" in name or any(p in ("", ".", "..") for p in name.split("/"))):
        raise ValueError(f"Invalid virtual path {name!r}")
    return name


def references(data):
    """Read the external reference list, validating offsets within each block."""
    size, _, _, offset, count = struct.unpack_from("<IHHII", data)
    directory = 8 + offset
    if size != len(data) or directory < 16 or directory + 12 * count > size:
        raise ValueError("Invalid resource header")
    for idx in range(count):
        entry = directory + idx * 12
        tag, delta, length = struct.unpack_from("<4sII", data, entry)
        if tag != b"RERL":
            continue
        start = entry + 4 + delta
        end = start + length
        if length < 8 or end > size:
            raise ValueError("Invalid RERL bounds")
        rel, total = struct.unpack_from("<II", data, start)
        if (total and rel < 8) or rel + 16 * total > length:
            raise ValueError("Invalid reference table")
        for n in range(total):
            pos = start + rel + 16 * n + 8
            addr = pos + struct.unpack_from("<q", data, pos)[0]
            if not start <= addr < end:
                raise ValueError("Invalid reference offset")
            name = data[addr:data.index(b"\0", addr, end)].decode("utf-8")
            yield virtual(name if name.endswith("_c") else name + "_c")


def inventory(roots, layers, external):
    paths = [Path(p).resolve(strict=True) for p in layers]
    if not paths or not all(p.is_dir() for p in paths):
        raise ValueError("Supply resource directories in highest priority order")
    files, edges, used = {}, {}, set()
    aliases, excluded_local = {}, {}

    def providers(rel):
        for i, folder in enumerate(paths):
            file = (folder / rel).resolve()
            if not file.is_relative_to(folder):
                raise ValueError(f"Resource outside layer {i}: {rel}")
            if file.is_file():
                yield i, file

    def read(rel):
        suffix = Path(rel).suffix
        if suffix not in KINDS:
            raise ValueError(f"Unexpected dependency {rel}. Check the external list.")
        for i, file in providers(rel):
            matches = aliases.setdefault(rel.casefold(), [])
            for other, prev in matches:
                if file.samefile(prev):
                    raise ValueError(f"Case aliases resolve to one file: {other} and {rel}")
            matches.append((rel, file))
            data = file.read_bytes()
            try:
                edges[rel] = set(references(data))
            except (ValueError, struct.error) as exc:
                raise ValueError(f"Cannot parse {rel}: {exc}") from exc
            files[rel] = dict(layer=i, kind=KINDS[suffix], bytes=len(data),
                              sha256=hashlib.sha256(data).hexdigest())
            return
        raise ValueError(f"Unresolved dependency {rel}")

    def stats(names):
        total = sum(files[n]["bytes"] for n in names)
        result = dict(files=len(names), bytes=total, MiB=round(total / 1048576, 6))
        for kind in KINDS.values():
            sizes = [files[n]["bytes"] for n in names if files[n]["kind"] == kind]
            result[kind] = dict(count=len(sizes), bytes=sum(sizes))
        return result

    groups = {}
    for root in roots:
        if not virtual(root).endswith(".vnmgraph_c") or root in external or root in groups:
            raise ValueError(f"Expected a unique, local animation root: {root}")
        pending, seen = {root}, set()
        while pending:
            rel = pending.pop()
            if rel in seen:
                continue
            if rel in external:
                used.add(rel)
                continue
            if rel not in files:
                read(rel)
            seen.add(rel)
            pending.update(edges[rel] - seen)
        groups[root] = stats(seen)
    for rel in sorted(used):
        for i, file in providers(rel):
            excluded_local[rel] = dict(layer=i, sha256=hashlib.sha256(file.read_bytes()).hexdigest())
            break
    return dict(roots=groups, combined=stats(files), external=sorted(used),
                excluded_local=excluded_local, resources=files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", action="append", required=True, help="compiled virtual graph path")
    parser.add_argument("--layer", action="append", required=True, help="loose directory, highest priority first")
    parser.add_argument("--external", type=Path, help="UTF-8 JSON array of confirmed external paths")
    parser.add_argument("--details", action="store_true", help="include path, provider index and SHA-256")
    args = parser.parse_args()
    try:
        skip = json.loads(args.external.read_text("utf-8-sig")) if args.external else []
        if not isinstance(skip, list):
            raise ValueError("External manifest must be an array")
        report = inventory(args.root, args.layer, {virtual(p) for p in skip})
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
    if not args.details:
        del report["resources"]
        report["external"] = len(report["external"])
    if report["excluded_local"]:
        import sys
        print("Check excluded_local. These external paths also have local copies.", file=sys.stderr)
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
