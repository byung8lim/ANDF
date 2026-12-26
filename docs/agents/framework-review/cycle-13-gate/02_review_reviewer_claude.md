[단독 실행 — Reviewer 모드] Cycle-13-gate Round 1

# Status: BLOCKED

## 필수 지적

| # | 지적 | 근거 | 등급 |
|---|---|---|---|
| R1 | gate_check.py를 에이전트가 직접 수정하면 Gate 우회 가능 — "코드 집행"도 에이전트가 수정할 수 있으면 의미 없음 | 현재 write 권한이 에이전트에게 있음 | [필수] |
| R2 | harness.manifest.yaml gates 키 중복 — YAML은 중복 키에서 마지막 값만 유효. phase4_entry/phase5_entry가 덮어씌워짐 | harness.manifest.yaml:25-45 현행 | [필수] |
| R3 | CI gate_check step 조건이 "브랜치명에 phase4 포함"으로 설계됨 — 브랜치명은 임의로 지을 수 있어 우회 가능 | 01_draft:D항 | [필수] |
| R4 | required_one_of "생략 승인 기록"이 텍스트 검색으로 구현되면 에이전트가 log.md에 임의 삽입 가능 | 01_draft:B항 phase4_entry | [필수] |

## R1 대안: Gate 우회 불가 구조
- gate_check.py를 **읽기 전용**으로 설계하고 harness.manifest.yaml도 변경 감지
- 근본 해결: gate_check.py + harness.manifest.yaml을 **git protected** 파일로 선언
  - `.github/CODEOWNERS` 에 `scripts/gate_check.py @byung8lim` 등록
  - `harness.manifest.yaml @byung8lim` 등록
  - PR 없이는 수정 불가 → 에이전트 단독 수정 불가
- AGENTS.md에 "gate_check.py·harness.manifest.yaml 에이전트 직접 수정 금지" 명시

## R2 대안: harness.manifest.yaml gates 단일 블록
```yaml
gates:
  phase1_entry: ...
  phase2_entry: ...
  phase3_entry: ...
  phase4_entry: ...
  phase5_entry: ...
  common:
    forbidden_patterns: [...]
```

## R3 대안: CI gate_check는 src 파일 경로 기반
PR에서 `docs/산출물/phase4/**` 또는 `src/**` 변경 시 gate_check --phase 4 실행.

## R4 대안: 생략 승인 기록 → 사용자 발화 타임스탬프
log.md에 `# GATE-SKIP phase3 approved by: user YYYY-MM-DD` 고정 형식 필수.
gate_check.py는 이 패턴 grep. 에이전트가 직접 삽입 시 CODEOWNERS PR 필요.

## 판정 요약
| 항목 | 판정 |
|---|---|
| gate_check.py 개념 | [채택] — 방향 맞음 |
| R1 에이전트 수정 허점 | [필수] CODEOWNERS 추가 필요 |
| R2 YAML 중복 키 | [필수] 즉시 수정 |
| R3 브랜치명 조건 | [필수] 경로 기반으로 교체 |
| R4 생략 승인 기록 형식 | [필수] 고정 패턴 정의 |
