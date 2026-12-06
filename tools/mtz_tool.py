#!/usr/bin/env python3
"""Small, conservative MTZ archive helper for Linux.

This tool treats an MTZ as an outer ZIP archive and deliberately leaves
nested theme components untouched. It does not rewrite MAML, XML, APK, or
compiled Android resources.
"""
from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path, PurePosixPath


def safe_name(name: str) -> bool:
    path = PurePosixPath(name)
    return not path.is_absolute() and ".." not in path.parts and "\\" not in name


def inspect(path: Path) -> int:
    if not zipfile.is_zipfile(path):
        print(f"ERROR: {path} is not a readable ZIP/MTZ archive", file=sys.stderr)
        return 2
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            print(f"ERROR: CRC failure in {bad}", file=sys.stderr)
            return 2
        for item in archive.infolist():
            kind = "DIR " if item.is_dir() else "FILE"
            print(f"{kind:4} {item.file_size:>10}  {item.filename}")
    return 0


def extract(source: Path, destination: Path) -> int:
    if not zipfile.is_zipfile(source):
        print(f"ERROR: {source} is not a readable ZIP/MTZ archive", file=sys.stderr)
        return 2
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(source) as archive:
        for item in archive.infolist():
            if not safe_name(item.filename):
                print(f"ERROR: unsafe archive path: {item.filename}", file=sys.stderr)
                return 2
        archive.extractall(destination)
    print(f"Extracted {source} -> {destination}")
    print("Nested theme components were left unchanged.")
    return 0


def build(source: Path, output: Path) -> int:
    if not source.is_dir():
        print(f"ERROR: source directory does not exist: {source}", file=sys.stderr)
        return 2
    output.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in source.rglob("*") if p.is_file())
    if not files:
        print("ERROR: source directory is empty", file=sys.stderr)
        return 2
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for file in files:
            relative = file.relative_to(source).as_posix()
            if not safe_name(relative):
                print(f"ERROR: unsafe path: {relative}", file=sys.stderr)
                return 2
            archive.write(file, relative)
    with zipfile.ZipFile(output) as archive:
        bad = archive.testzip()
        if bad:
            print(f"ERROR: output CRC failure in {bad}", file=sys.stderr)
            return 2
    print(f"Built {output} ({output.stat().st_size} bytes)")
    print("ZIP integrity passed; this does NOT prove MIUI theme compatibility.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect, extract, and repack MTZ ZIP containers.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_inspect = sub.add_parser("inspect", help="list entries and check archive CRCs")
    p_inspect.add_argument("mtz", type=Path)
    p_extract = sub.add_parser("extract", help="safely extract the outer MTZ archive")
    p_extract.add_argument("mtz", type=Path)
    p_extract.add_argument("destination", type=Path)
    p_build = sub.add_parser("build", help="build an MTZ-like ZIP from a directory")
    p_build.add_argument("source", type=Path)
    p_build.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.command == "inspect":
        return inspect(args.mtz)
    if args.command == "extract":
        return extract(args.mtz, args.destination)
    return build(args.source, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
