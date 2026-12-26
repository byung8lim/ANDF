#!/usr/bin/env python3
"""
Traceability verifier: R-ID → AC-ID → G-ID chain
Exit 0: OK or WARN. Exit 1: gaps found or phase>=3 with no R-IDs.
Usage: python scripts/verify_traceability.py [--agents-dir docs/agents] [--phase N]
  --phase N : current pipeline phase (default 0).
              Phase < 3 : missing R-IDs → WARN, exit 0
              Phase >= 3: missing R-IDs → ERROR, exit 1
              Phase < 3 : AC→G linkage check skipped (G-IDs appear from Phase 2 RTM)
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
    ap.add_argument("--phase", type=int, default=0,
                    help="Current pipeline phase. Phase>=3 treats missing R-IDs as ERROR.")
    args = ap.parse_args()

    root = pathlib.Path(args.agents_dir)
    if not root.exists():
        print(f"ERROR: {root} not found")
        sys.exit(1)

    r_map  = collect(R_PATTERN,  root)
    ac_map = collect(AC_PATTERN, root)
    g_map  = collect(G_PATTERN,  root)

    if not r_map:
        if args.phase >= 3:
            print(f"ERROR: no R-IDs found in {root} "
                  f"(required for Phase {args.phase} — define R-series before Phase 3)")
            sys.exit(1)
        print(f"WARN: no R-IDs found in {root} (OK for Phase {args.phase} < 3)")
        sys.exit(0)

    gaps: list[str] = []

    # R → AC 연결 검증 (Phase >= 1만 적용; Phase 0은 R-시리즈 초안 단계)
    if args.phase >= 1:
        for r_id in sorted(r_map):
            matched = [ac for ac in ac_map if ac.startswith(r_id + "-AC")]
            if not matched:
                if args.phase >= 3:
                    gaps.append(f"MISSING AC-ID for {r_id}  (defined at {r_map[r_id][0]})")
                else:
                    print(f"WARN: {r_id} has no AC-ID (OK for Phase {args.phase} < 3)")

    # AC → G 연결 검증 (Phase >= 3만 적용; Phase < 3은 G-ID 아직 미정의)
    if args.phase >= 3:
        for ac_id in sorted(ac_map):
            linked = False
            for f in sorted(root.rglob("*.md")):
                if any(part in EXCLUDE_DIRS for part in f.parts):
                    continue
                try:
                    for line in f.read_text(errors="ignore").splitlines():
                        # M3: ac_id in line은 AC1이 AC10에서 오탐. word boundary 사용
                        if re.search(r'\b' + re.escape(ac_id) + r'\b', line) and G_PATTERN.search(line):
                            linked = True
                            break
                except OSError:
                    continue
                if linked:
                    break
            if not linked:
                gaps.append(f"AC-ID {ac_id} not linked to any G-ID row")
    else:
        if ac_map:
            print(f"INFO: AC→G linkage check skipped (Phase {args.phase} < 3; "
                  f"{len(ac_map)} AC-IDs found)")

    if gaps:
        print("TRACEABILITY GAPS FOUND:")
        for g in gaps:
            print(f"  {g}")
        sys.exit(1)

    g_check = f", {len(g_map)} G-IDs linked" if args.phase >= 3 else " (G-ID check deferred)"
    print(
        f"OK: {len(r_map)} R-IDs, {len(ac_map)} AC-IDs{g_check}"
    )


if __name__ == "__main__":
    main()
