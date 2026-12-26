#!/usr/bin/env python3
"""
check_deliverable_quality.py — ANDF 산출물 품질 자동 검수
사용: python scripts/check_deliverable_quality.py --phase N --file path/to/doc.md
exit 0: 품질 기준 충족
exit 1: 스텁·필수 섹션 누락·R-ID 미반영 등 품질 결함

검수 항목:
  - 스텁 감지 (줄수 < MIN_LINES, TODO/TBD 패턴, 빈 헤딩)
  - Phase별 필수 섹션 존재
  - R-ID 커버리지 (승인된 R-ID 목록 기준)
  - 파일 실질 존재 (빈 파일·디렉터리 구분)
"""
import sys
import re
import pathlib
import argparse

WARN_LINES = 30         # 이 미만이면 경고 (WARN) — 차단 아님
MIN_CONTENT_CHARS = 200 # 본문(헤딩 제외) 이 미만이면 스텁 판정

STUB_PATTERNS = [
    re.compile(r'\bTODO\b', re.I),
    re.compile(r'\bTBD\b', re.I),
    re.compile(r'\[작성\s*예정\]'),
    re.compile(r'\[미작성\]'),
    re.compile(r'^\s*#{1,6}\s*$', re.M),  # 빈 헤딩
]

# Phase별 필수 섹션 패턴 (1개라도 없으면 ERROR)
REQUIRED_SECTIONS: dict[int, list[tuple[str, re.Pattern]]] = {
    0: [
        ("요구사항/현황", re.compile(r'(현황|요구사항|R\d+)', re.I)),
        ("완료 기준", re.compile(r'완료.{0,4}기준')),
    ],
    1: [
        ("R-ID/AC-ID 매핑", re.compile(r'R\d+-AC\d+')),
        ("완료 기준", re.compile(r'완료.{0,4}기준')),
        ("측정 지표", re.compile(r'(측정|지표|metric)', re.I)),
    ],
    2: [
        ("R-ID/AC-ID 매핑", re.compile(r'R\d+-AC\d+')),
        ("컴포넌트/아키텍처", re.compile(r'(컴포넌트|component|아키텍처|architecture)', re.I)),
        ("데이터 흐름", re.compile(r'(데이터.{0,4}흐름|data.{0,4}flow|step.{0,10}data|input.{0,10}output)', re.I)),
        # §4.2: 다이어그램 (mermaid 코드블록 또는 이미지 링크)
        ("구성도 다이어그램", re.compile(r'(```mermaid|!\[.*구성|!\[.*diagram)', re.I)),
        # §4.2: 데이터 스키마/ERD
        ("데이터 스키마/ERD", re.compile(r'(erDiagram|ER\s*diagram|데이터.{0,4}스키마|schema|ERD|엔티티)', re.I)),
        # §4.2: UI 화면 목록 또는 N/A 선언
        ("UI 화면 목록 또는 N/A", re.compile(r'(화면.{0,6}목록|UI.{0,6}목록|wf_\d+|N\/A.*UI|UI.*N\/A)', re.I)),
        # §4.2: 요구사항 추적 매트릭스
        ("추적 매트릭스", re.compile(r'(추적|traceability|matrix|R\d+.*컴포넌트|컴포넌트.*R\d+)', re.I)),
    ],
    3: [
        ("설계 명세", re.compile(r'(설계|design|명세|spec)', re.I)),
        ("R-ID/AC-ID", re.compile(r'R\d+-AC\d+')),
        # 프로그램설계서 §2.5 필수 섹션 (#58)
        ("프로그램 개요", re.compile(r'(프로그램.{0,4}개요|program.{0,4}overview|역할.{0,4}한\s*줄|실행.{0,4}환경)', re.I)),
        ("부트스트랩 시퀀스", re.compile(r'(부트스트랩|bootstrap|초기화.{0,4}순서|sequenceDiagram)', re.I)),
        ("처리 시퀀스", re.compile(r'(정상.{0,4}흐름|예외.{0,4}흐름|sequenceDiagram|처리.{0,4}시퀀스)', re.I)),
        ("테스트 케이스", re.compile(r'(TC-|테스트.{0,4}케이스|test.{0,4}case)', re.I)),
        ("디플로이 설계", re.compile(r'(디플로이|deploy|환경변수|헬스체크|health.{0,4}check)', re.I)),
    ],
    4: [
        ("테스트 케이스", re.compile(r'(테스트|test)', re.I)),
        ("통과 기준", re.compile(r'(통과|pass|exit\s*0)', re.I)),
    ],
    5: [
        ("품질 검증 결과", re.compile(r'(품질|quality|검증|verification)', re.I)),
        ("C1~C8 항목", re.compile(r'C[1-8]')),
    ],
}

R_PATTERN = re.compile(r'\b(R\d+)\b(?!-AC)')


APPROVED_R_SOURCES = [
    # 승인된 R-ID 출처 파일만 (폐기 초안·검토 파일 제외)
    "phase0/현황분석.md",
    "log.md",
]


def collect_approved_r_ids(agents_dir: pathlib.Path) -> set[str]:
    """승인된 R-ID만 수집. 초안·검토·취합·폐기 파일 제외.
    APPROVED_R_SOURCES 목록 파일만 읽음 — 전체 폴더 스캔 금지."""
    ids: set[str] = set()
    for rel in APPROVED_R_SOURCES:
        f = agents_dir / rel
        if not f.exists():
            continue
        try:
            for m in R_PATTERN.finditer(f.read_text(errors="ignore")):
                ids.add(m.group(1))
        except OSError:
            continue
    return ids


PHASE2_DIAGRAM_FILES = [
    # (상대경로, DB없음N/A여부) — file_path의 부모를 기준으로 diagrams/ 검색
    ("diagrams/system-architecture.pptx", False),
    ("diagrams/software-architecture.pptx", False),
    ("diagrams/network-architecture.pptx", False),
    ("diagrams/erd/00_주제영역_개요.png", True),  # DB없음 선언 시 N/A
]


def check_phase2_diagrams(deliverable_dir: pathlib.Path) -> list[str]:
    """Phase 2 아키텍처_AGENTS.md §9.1: draw.io 다이어그램 파일 존재 확인"""
    errors: list[str] = []
    for rel, db_optional in PHASE2_DIAGRAM_FILES:
        target = deliverable_dir / rel
        if not target.exists():
            note = " (DB없음 선언 시 N/A)" if db_optional else ""
            errors.append(f"DIAGRAM MISSING: {target}{note} — 아키텍처_AGENTS.md §9.1")
    # ERD 디렉토리에 주제영역 PNG가 1개 이상 있는지
    erd_dir = deliverable_dir / "diagrams" / "erd"
    if erd_dir.exists():
        pngs = [f for f in erd_dir.iterdir() if f.suffix.lower() == ".png"]
        if len(pngs) < 2:  # 개요도 + 최소 1개 주제영역
            errors.append(f"ERD MISSING: diagrams/erd/ 에 주제영역 PNG 1개 이상 필요 (현재 {len(pngs)}개) — 아키텍처_AGENTS.md §9.1")
    return errors


def check_file(file_path: pathlib.Path, phase: int, agents_dir: pathlib.Path) -> list[str]:
    errors: list[str] = []
    warnings: list[str] = []

    # 파일 실질 존재 확인
    if not file_path.exists():
        return [f"FILE NOT FOUND: {file_path}"]
    if file_path.is_dir():
        return [f"PATH IS DIRECTORY: {file_path}"]
    if file_path.stat().st_size == 0:
        return [f"EMPTY FILE: {file_path}"]

    text = file_path.read_text(errors="ignore")
    lines = text.splitlines()

    # 줄수는 경고만 (내용 좋은 짧은 문서를 차단하지 않음)
    if len(lines) < WARN_LINES:
        warnings.append(f"WARN: {len(lines)}줄 (권장 {WARN_LINES}줄 이상) — {file_path}")
        print(warnings[-1])

    # 스텁: 본문 글자수 (헤딩·공백 제외)
    body = re.sub(r'^#{1,6}.*$', '', text, flags=re.M)
    body = re.sub(r'\s+', ' ', body).strip()
    if len(body) < MIN_CONTENT_CHARS:
        errors.append(f"STUB: 본문 {len(body)}자 (최소 {MIN_CONTENT_CHARS}자) — {file_path}")

    # 스텁: TODO/TBD 패턴 (인용 블록 제외)
    non_quote = re.sub(r'^>.*$', '', text, flags=re.M)
    for pat in STUB_PATTERNS:
        m = pat.search(non_quote)
        if m:
            errors.append(f"STUB MARKER: '{m.group().strip()}' 발견 — {file_path}")
            break  # 첫 번째 발견만 보고

    # Phase별 필수 섹션
    for label, pat in REQUIRED_SECTIONS.get(phase, []):
        if not pat.search(text):
            errors.append(f"MISSING SECTION [{label}]: Phase {phase} 필수 — {file_path}")

    # R-ID 커버리지 (Phase >= 1 산출물만)
    if phase >= 1 and agents_dir.exists():
        approved = collect_approved_r_ids(agents_dir)
        if approved:
            doc_r_ids = set(R_PATTERN.findall(text))
            missing_r = approved - doc_r_ids
            if missing_r:
                errors.append(
                    f"R-ID MISSING IN DOC: {sorted(missing_r)} — "
                    f"{file_path} 에서 미언급"
                )

    # Phase 2: draw.io 다이어그램 파일 존재 확인 (아키텍처_AGENTS.md §9.1)
    if phase == 2:
        deliverable_dir = file_path.parent
        errors.extend(check_phase2_diagrams(deliverable_dir))

    return errors


def main() -> None:
    ap = argparse.ArgumentParser(description="ANDF 산출물 품질 자동 검수")
    ap.add_argument("--phase", type=int, required=True, help="산출물이 속한 Phase (0~5)")
    ap.add_argument("--file", required=True, help="검수할 산출물 파일 경로 (.md)")
    ap.add_argument("--agents-dir", default="docs/agents", help="R-ID 수집 기준 디렉토리")
    args = ap.parse_args()

    file_path = pathlib.Path(args.file)
    agents_dir = pathlib.Path(args.agents_dir)

    errors = check_file(file_path, args.phase, agents_dir)

    if errors:
        print(f"QUALITY CHECK FAILED ({len(errors)}건):")
        for e in errors:
            print(f"  ✗ {e}")
        sys.exit(1)

    print(f"QUALITY OK: {file_path} (Phase {args.phase})")


if __name__ == "__main__":
    main()
