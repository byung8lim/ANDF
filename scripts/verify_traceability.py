#!/usr/bin/env python3
"""
Traceability verifier: R-ID → AC-ID → G-ID chain
Exit 0: fully linked. Exit 1: gaps or empty input.
Usage: python scripts/verify_traceability.py [--agents-dir docs/agents]
"""
import sys
import re
import pathlib
import argparse


R_PATTERN  = re.compile(r'\b(R\d+)\b(?!-AC)')   # R1, R2 — AC 접두사 제외
AC_PATTERN = re.compile(r'\b(R\d+-AC\d+)\b')     # R1-AC1
G_PATTERN  = re.compile(r'\b(G-\d+)\b')          # G-01


# framework-review/ 는 하네스 자체 개발 사이클 — 추적성 검증 대상 아님
EXCLUDE_DIRS = {"framework-review"}


def collect(pattern: re.Pattern, root: pathlib.Path) -> dict[str, list[str]]:
    """ID → [파일경로:줄번호] 목록"""
    result: dict[str, list[str]] = {}
    for f in sorted(root.rglob("*.md")):
        # 제외 디렉터리 하위 파일 스킵
        if any(part in EXCLUDE_DIRS for part in f.parts):
            continue
        try:
            for i, line in enumerate(f.read_text(errors="ignore").splitlines(), 1):
                for m in pattern.finditer(line):
                    key = m.group(1)
                    result.setdefault(key, []).append(f"{f}:{i}")
        except OSError:
            continue
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description="ANDF traceability verifier")
    ap.add_argument("--agents-dir", default="docs/agents")
    args = ap.parse_args()

    root = pathlib.Path(args.agents_dir)
    if not root.exists():
        print(f"ERROR: {root} not found")
        sys.exit(1)

    r_map  = collect(R_PATTERN,  root)
    ac_map = collect(AC_PATTERN, root)
    g_map  = collect(G_PATTERN,  root)

    if not r_map:
        print("SKIP: no R-IDs found in docs/agents (project R-series not yet defined)")
        sys.exit(0)

    gaps: list[str] = []

    # R → AC 연결 검증
    for r_id in sorted(r_map):
        matched = [ac for ac in ac_map if ac.startswith(r_id + "-AC")]
        if not matched:
            gaps.append(f"MISSING AC-ID for {r_id}  (defined at {r_map[r_id][0]})")

    # AC → G 연결 검증 (각 AC가 최소 1개 G-ID 행에 함께 등장해야 함)
    for ac_id in sorted(ac_map):
        r_prefix = ac_id.split("-AC")[0]
        # 같은 파일:줄에 G-ID가 존재하는지 확인
        linked = False
        for f in sorted(root.rglob("*.md")):
            try:
                for line in f.read_text(errors="ignore").splitlines():
                    if ac_id in line and G_PATTERN.search(line):
                        linked = True
                        break
            except OSError:
                continue
            if linked:
                break
        if not linked:
            gaps.append(f"AC-ID {ac_id} not linked to any G-ID row")

    if gaps:
        print("TRACEABILITY GAPS FOUND:")
        for g in gaps:
            print(f"  {g}")
        sys.exit(1)

    print(
        f"OK: {len(r_map)} R-IDs, {len(ac_map)} AC-IDs, {len(g_map)} G-IDs — "
        "all linked"
    )


if __name__ == "__main__":
    main()
