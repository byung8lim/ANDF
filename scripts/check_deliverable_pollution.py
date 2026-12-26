#!/usr/bin/env python3
"""
Deliverable pollution checker: scan docs/산출물/ for forbidden agent-only files.
Exit 0: clean. Exit 1: pollution found.
Usage: python scripts/check_deliverable_pollution.py [--deliverable-dir docs/산출물]
"""
import sys
import re
import pathlib
import argparse

FORBIDDEN_PATTERNS = [
    re.compile(r"감사리포트"),
    re.compile(r"변경사유서"),
    re.compile(r"취합"),   # M5: 취합 파일도 docs/agents/ 위치여야 함
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--deliverable-dir", default="docs/산출물")
    args = ap.parse_args()

    root = pathlib.Path(args.deliverable_dir)
    if not root.exists():
        print(f"SKIP: {root} not found")
        sys.exit(0)

    violations: list[str] = []
    for f in sorted(root.rglob("*")):
        if not f.is_file():
            continue
        name = f.name
        for pat in FORBIDDEN_PATTERNS:
            if pat.search(name):
                violations.append(str(f))
                break

    if violations:
        print("DELIVERABLE POLLUTION FOUND (move to docs/agents/):")
        for v in violations:
            print(f"  {v}")
        sys.exit(1)

    print(f"OK: no pollution in {root}")


if __name__ == "__main__":
    main()
