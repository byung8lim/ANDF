#!/usr/bin/env python3
"""
gate_check.py — ANDF Gate 집행 스크립트
사용: python scripts/gate_check.py --phase N [--agents-dir docs/agents] [--deliverables-dir docs/산출물]
exit 0: 모든 조건 충족 (Gate 통과 가능)
exit 1: 조건 미충족 (Gate 차단)

PROTECTED FILE: 에이전트 단독 수정 금지 (harness.manifest.yaml enforcement.protected_files)
"""
import sys
import re
import pathlib
import argparse
import subprocess


def check_artifacts(paths: list[str]) -> list[str]:
    """필수 산출물 존재 여부 확인. 빈 파일·디렉터리도 미존재로 처리."""
    missing = []
    for p in paths:
        path = pathlib.Path(p)
        if not path.exists() or path.is_dir() or path.stat().st_size == 0:
            missing.append(p)
    return missing


def check_quality(md_path: str, phase: int) -> list[str]:
    """산출물 품질 검수 (check_deliverable_quality.py 위임)."""
    result = subprocess.run(
        [sys.executable, "scripts/check_deliverable_quality.py",
         "--phase", str(phase), "--file", md_path],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        return [f"QUALITY FAIL [{md_path}]:\n{result.stdout.strip()}"]
    return []


def check_forbidden_patterns(deliverables_dir: str, patterns: list[str]) -> list[str]:
    """docs/산출물/ 하위에 금지 패턴 파일 존재 여부. 위반 경로 목록 반환."""
    root = pathlib.Path(deliverables_dir)
    violations = []
    if not root.exists():
        return violations
    for pattern in patterns:
        # glob 패턴을 rglob로 검색
        clean = pattern.strip("*")
        for f in root.rglob("*"):
            if clean in f.name:
                violations.append(str(f))
    return violations


def check_agent_declaration(agents_dir: str) -> list[str]:
    """에이전트가 Gate 통과를 선언하는 금지 패턴 감지. 위반 경로:줄번호 목록 반환."""
    invalid = [
        re.compile(r'Gate.*통과'),
        re.compile(r'착수로.*갈음'),
        re.compile(r'사실상.*완료'),
    ]
    root = pathlib.Path(agents_dir)
    warnings = []
    if not root.exists():
        return warnings
    for f in sorted(root.rglob("*.md")):
        try:
            for i, line in enumerate(f.read_text(errors="ignore").splitlines(), 1):
                for pat in invalid:
                    if pat.search(line):
                        warnings.append(f"WARN: {f}:{i} — 에이전트 Gate 선언 패턴 감지: {line.strip()[:80]}")
        except OSError:
            continue
    return warnings


PHASE_ARTIFACTS = {
    1: ["docs/산출물/phase0/02_요구사항_정의서.pdf",
        "docs/산출물/phase0/03_GAP_분석_결과서.pdf"],
    2: ["docs/산출물/phase1/02_기능목표_정의서.pdf"],
    3: ["docs/산출물/phase2/01_아키텍처_정의서.pdf"],
    4: [],   # phase3 OR skip record — checked separately
    5: ["docs/산출물/phase4/02_단위테스트_절차서.pdf",
        "docs/산출물/phase4/03_통합테스트_절차서.pdf"],
}

FORBIDDEN_PATTERNS = ["감사리포트", "변경사유서", "취합"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", type=int, required=True, help="착수하려는 Phase 번호 (1~5)")
    ap.add_argument("--agents-dir", default="docs/agents")
    ap.add_argument("--deliverables-dir", default="docs/산출물")
    ap.add_argument("--check-content", action="store_true",
                    help="산출물 품질 검수 활성화 (스텁·섹션·R-ID)")
    args = ap.parse_args()

    # M1: 범위 밖 Phase 오류 처리
    if args.phase < 1 or args.phase > 5:
        print(f"ERROR: --phase {args.phase} 범위 밖 (1~5만 유효)")
        sys.exit(1)

    errors: list[str] = []
    warnings: list[str] = []

    # 1. 선행 산출물 확인 + 품질 검수
    required = PHASE_ARTIFACTS.get(args.phase, [])
    if args.phase == 4:
        # Phase 3 산출물 OR skip 승인 기록 중 하나 필요
        pdf = pathlib.Path("docs/산출물/phase3/01_소프트웨어설계서.pdf")
        log = pathlib.Path("docs/agents/log.md")
        skip_logged = False
        if log.exists():
            content = log.read_text(errors="ignore")
            # "GATE-SKIP phase3" 가 승인 맥락에 있어야 함
            # "Rejected; do not approve GATE-SKIP phase3" 같은 거부 문구 제외
            for line in content.splitlines():
                if "GATE-SKIP phase3" in line:
                    # 거부/반려 맥락이면 무효
                    if not re.search(r'(reject|반려|거부|not approve|승인\s*안)', line, re.I):
                        skip_logged = True
                        break
        if not pdf.exists() and not skip_logged:
            errors.append("MISSING: docs/산출물/phase3/01_소프트웨어설계서.pdf 또는 log.md 'GATE-SKIP phase3' 기록")
    else:
        missing = check_artifacts(required)
        for m in missing:
            errors.append(f"MISSING ARTIFACT: {m}")
        # 품질 검수: .md 원본 파일 대상 (PDF 대신)
        if args.check_content and not missing:
            for pdf_path in required:
                md_path = pdf_path.replace(".pdf", ".md")
                if pathlib.Path(md_path).exists():
                    errors.extend(check_quality(md_path, args.phase - 1))

    # 2. Phase 4+ traceability 검증 (M3: --phase 명시 전달)
    if args.phase >= 4:
        result = subprocess.run(
            [sys.executable, "scripts/verify_traceability.py", "--phase", str(args.phase)],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            errors.append(f"TRACEABILITY FAIL:\n{result.stdout}\n{result.stderr}")
        else:
            print(f"  traceability: {result.stdout.strip()}")

    # 3. 금지 파일 패턴 확인
    violations = check_forbidden_patterns(args.deliverables_dir, FORBIDDEN_PATTERNS)
    for v in violations:
        errors.append(f"FORBIDDEN FILE IN 산출물: {v}")

    # 4. 에이전트 Gate 선언 패턴 경고
    decl_warns = check_agent_declaration(args.agents_dir)
    warnings.extend(decl_warns)

    # 출력
    for w in warnings:
        print(w)
    if errors:
        print(f"\nGATE BLOCKED — Phase {args.phase} 착수 불가 ({len(errors)}건):")
        for e in errors:
            print(f"  ✗ {e}")
        sys.exit(1)
    print(f"\nGATE OK — Phase {args.phase} 착수 조건 충족. 사용자 승인 후 착수 가능.")


if __name__ == "__main__":
    main()
