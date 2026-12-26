#!/usr/bin/env python3
"""
ai_review_deliverable.py — ANDF 산출물 AI 보조 검수 (반자동)
사용: python scripts/ai_review_deliverable.py \
        --deliverable docs/산출물/phase1/02_기능목표_정의서.md \
        --requirements docs/agents/phase0/현황분석.md \
        --phase 1

출력: docs/agents/phaseN/quality_review_{filename}.md
      (검수 기록: 커밋·파일 해시·모델·항목별 근거 포함)

ANTHROPIC_API_KEY 미설정 시: SKIP 기록 생성 후 exit 0
  → 사람이 직접 검토해야 함을 명시
"""
import sys
import os
import hashlib
import pathlib
import argparse
import datetime
import json
import subprocess

MODEL = "claude-haiku-5-5"  # 비용 절감용 Haiku 사용

REVIEW_PROMPT = """\
너는 ANDF 품질 검수 에이전트다.

[R-시리즈 요구사항]
{requirements}

[검수 대상 산출물]
{deliverable}

다음 항목을 검수하고 JSON으로만 답하라 (설명 없이 JSON만):
{{
  "r_coverage": [
    {{"r_id": "R1", "covered": true, "location": "섹션명 또는 줄번호", "note": ""}}
  ],
  "gaps": [
    {{"r_id": "R2", "issue": "완료 기준에 측정 단위 없음", "severity": "critical|major|minor"}}
  ],
  "stubs": [
    {{"section": "섹션명", "issue": "TODO 미작성"}}
  ],
  "verdict": "PASS or FAIL",
  "summary": "한 줄 요약"
}}
"""


def file_hash(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def git_commit() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], text=True
        ).strip()
    except Exception:
        return "unknown"


def run_ai_review(deliverable: pathlib.Path, requirements: pathlib.Path) -> dict:
    """Claude API 호출. 실패 시 None 반환."""
    try:
        import anthropic
    except ImportError:
        return None

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return None

    client = anthropic.Anthropic(api_key=api_key)
    prompt = REVIEW_PROMPT.format(
        requirements=requirements.read_text(errors="ignore")[:8000],
        deliverable=deliverable.read_text(errors="ignore")[:8000],
    )
    try:
        msg = client.messages.create(
            model=MODEL,
            max_tokens=2048,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = msg.content[0].text.strip()
        # JSON 파싱
        raw = raw.strip("```json").strip("```").strip()
        return json.loads(raw)
    except Exception as e:
        return {"error": str(e)}


def write_review(output_path: pathlib.Path, deliverable: pathlib.Path,
                 requirements: pathlib.Path, phase: int, result: dict | None,
                 skipped: bool) -> None:
    commit = git_commit()
    d_hash = file_hash(deliverable) if deliverable.exists() else "N/A"
    r_hash = file_hash(requirements) if requirements.exists() else "N/A"
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()

    lines = [
        f"# AI 품질 검수 기록 — Phase {phase}",
        f"",
        f"| 항목 | 값 |",
        f"|---|---|",
        f"| 검수 일시 | {now} |",
        f"| 커밋 | {commit} |",
        f"| 산출물 | {deliverable} (sha256:{d_hash}) |",
        f"| 요구사항 | {requirements} (sha256:{r_hash}) |",
        f"| 모델 | {MODEL} |",
        f"",
    ]

    if skipped:
        lines += [
            "## 상태: SKIP (AI 미실행)",
            "",
            "ANTHROPIC_API_KEY 미설정 — AI 검수 미실행.",
            "**사람이 직접 아래 항목을 확인해야 합니다:**",
            "",
            "- [ ] 모든 R-ID가 산출물에서 다뤄졌는가?",
            "- [ ] 각 R-ID의 완료 기준이 측정 가능하게 명시됐는가?",
            "- [ ] TODO/미작성 섹션이 없는가?",
            "",
            "> 이 파일이 사람 검토 완료 기록으로 대체되기 전까지 Gate 품질 검수는 미완료입니다.",
        ]
    elif result and "error" in result:
        lines += [
            "## 상태: ERROR (AI 호출 실패)",
            "",
            f"오류: {result['error']}",
            "",
            "**사람이 직접 검토해야 합니다.** (위 SKIP 체크리스트 참조)",
        ]
    else:
        # verdict 없거나 UNKNOWN이면 보수적으로 FAIL 처리
        verdict = result.get("verdict") or "FAIL"
        if verdict not in ("PASS", "FAIL"):
            verdict = "FAIL"
        lines += [
            f"## 판정: {verdict}",
            "",
            f"**요약**: {result.get('summary', '')}",
            "",
            "### R-ID 커버리지",
            "",
            "| R-ID | 반영 | 위치 | 비고 |",
            "|---|---|---|---|",
        ]
        for r in result.get("r_coverage", []):
            covered = "✅" if r.get("covered") else "❌"
            lines.append(f"| {r.get('r_id')} | {covered} | {r.get('location','')} | {r.get('note','')} |")

        lines += ["", "### GAP 목록", ""]
        gaps = result.get("gaps", [])
        if gaps:
            lines += ["| R-ID | 문제 | 심각도 |", "|---|---|---|"]
            for g in gaps:
                lines.append(f"| {g.get('r_id')} | {g.get('issue')} | {g.get('severity')} |")
        else:
            lines.append("없음")

        lines += ["", "### 스텁/미작성", ""]
        stubs = result.get("stubs", [])
        if stubs:
            for s in stubs:
                lines.append(f"- [{s.get('section')}] {s.get('issue')}")
        else:
            lines.append("없음")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"검수 기록 저장: {output_path}")


def main() -> None:
    ap = argparse.ArgumentParser(description="ANDF 산출물 AI 보조 검수")
    ap.add_argument("--deliverable", required=True)
    ap.add_argument("--requirements", required=True)
    ap.add_argument("--phase", type=int, required=True)
    ap.add_argument("--agents-dir", default="docs/agents")
    args = ap.parse_args()

    deliverable = pathlib.Path(args.deliverable)
    requirements = pathlib.Path(args.requirements)

    output_name = f"quality_review_{deliverable.stem}.md"
    output_path = pathlib.Path(args.agents_dir) / f"phase{args.phase}" / output_name

    result = run_ai_review(deliverable, requirements)
    skipped = result is None

    write_review(output_path, deliverable, requirements, args.phase, result, skipped)

    if skipped:
        print("WARN: AI 미실행 — 사람 검토 필요. exit 0으로 계속.")
        sys.exit(0)
    elif result and "error" in result:
        print(f"ERROR: AI 호출 실패 — {result['error']}")
        sys.exit(0)  # 오류여도 차단 안 함 — 사람이 기록 보고 판단
    else:
        verdict = result.get("verdict") or "FAIL"
        if verdict not in ("PASS", "FAIL"):
            verdict = "FAIL"
        if verdict == "FAIL":
            print(f"AI REVIEW FAILED: {result.get('summary', '(summary 없음)')}")
            sys.exit(1)
        print(f"AI REVIEW PASSED: {result.get('summary', '')}")


if __name__ == "__main__":
    main()
