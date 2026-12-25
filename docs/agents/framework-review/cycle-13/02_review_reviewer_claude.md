[단독 실행 — Reviewer 모드] Cycle-13 Round 1
Session: claude-sonnet-4-6 / 2026-12-25

# Status: BLOCKED

## F8 한글 깨짐 — 필수 지적

| # | 지적 | 근거 | 등급 |
|---|---|---|---|
| R8-1 | `fc-list \| grep -qi` 는 Windows에서 작동 안 함 — `fc-list`가 fontconfig 도구로 Linux 전용 | Windows: `Get-Font` 없음, fontconfig 미설치 → `detect_cjk_font()` 로컬 Windows에서 항상 실패 | [필수] |
| R8-2 | CI는 Ubuntu이므로 `detect_cjk_font()`가 항상 "Noto Serif CJK KR" 반환 → 로컬 Windows 문제 미해결 | CI 환경과 로컬 환경의 근본적 분리 필요 | [필수] |
| R8-3 | `docs/산출물/README.md` 로컬 가이드 추가는 "CLAUDE.md 이미 문서화 항목" — 에이전트 협업 도구 범위 초과, `docs/산출물/README.md`는 CI 안내 파일 | docs/산출물/README.md:1-15 (기존 CI 용도) | [필수] |

### R8-1/R8-2 대안 (Reviewer 제안):

**올바른 접근**: CI는 현행 유지, 로컬 빌드는 별도 Makefile/스크립트로 분리

```bash
# build_docs.sh: CI 전용 (Ubuntu fontconfig 사용)
# scripts/build_docs_local.sh: 로컬 Windows/Mac 가이드
```

또는 **pandoc `--variable CJKmainfont` 를 환경변수로 외부화**:

```bash
CJK_FONT="${ANDF_CJK_FONT:-Noto Serif CJK KR}"
```

사용자가 `ANDF_CJK_FONT="맑은 고딕"` 등으로 로컬 override 가능. CI는 환경변수 미설정 → 기본값 사용.

## F9 Gate 납품 문서 체크리스트 — 필수 지적

| # | 지적 | 근거 | 등급 |
|---|---|---|---|
| R9-1 | AGENTS.md §2 추가안 중 "감사리포트·변경사유서 grep 확인"이 에이전트 의무로 명시되지 않음 — "확인" 수준으로는 Gate 차단 불가 | AGENTS.md §2 현행: `ls` 확인만 의무 | [필수] |
| R9-2 | harness.manifest.yaml `forbidden_in_산출물`이 현재 Gate 조건(phase4_entry, phase5_entry)과 연결되지 않음 — 독립 섹션으로는 Gate 차단 메커니즘 없음 | harness.manifest.yaml:25-45 | [필수] |
| R9-3 | Phase 1 Gate(1)~Gate(2) 착수 조건 표에 "감사리포트 미존재 확인" 행 추가 의무화가 명시되지 않음 | AGENTS.md §2 "Phase 착수 필수 선행 산출물" 표 | [필수] |

### R9 대안:
AGENTS.md §2 "Phase 착수 필수 선행 산출물" 표에 모든 Gate에 공통 행 추가:

```
| 공통 | `docs/산출물/phaseN/`에 감사리포트·변경사유서 없음 (grep 결과 첨부) | 존재 시 착수 불가 |
```

harness.manifest.yaml Gate 조건에 `forbidden_check` 연결:

```yaml
gates:
  common_deliverable_check:
    forbidden_in: "docs/산출물/"
    patterns: ["*감사리포트*", "*변경사유서*", "*취합*"]
    on_violation: block_gate
```

## ORC-01 슬림화 — 조건부 채택

| # | 지적 | 등급 |
|---|---|---|
| R0-1 | §6 C1~C9 표 "단계별 AGENTS.md 참조 절" 열 삭제는 추적성 단절 — 해당 열이 Gate 근거로 사용됨 | [필수] 삭제 불가 |
| R0-2 | §8 출처 규칙 harness.manifest.yaml 이관 가능 — 단 AGENTS.md에 "harness.manifest.yaml §citation_rules 준용" 1줄 참조 필수 | [권장] |
| R0-3 | 용어집 삭제 가능 — Glossary 2개 항목 중 "AGENTS.md" 정의는 자기참조로 삭제, "Confident Learning"은 harness.manifest.yaml glossary로 이관 | [권장] |

## 판정 근거

| 항목 | 판정 | 사유 |
|---|---|---|
| F8 `detect_cjk_font()` | [반려] | Windows 로컬 호환 없음; 환경변수 외부화 방식으로 대체 필요 |
| F8 README.md 가이드 | [보류] | 위치 재검토 (루트 README.md 또는 CLAUDE.md 추가) |
| F9 AGENTS.md 추가안 | [보류] | Gate 차단 연결 명시 필요 |
| F9 harness.manifest.yaml | [보류] | Gate 조건과 연결 필요 |
| ORC-01 §6 열 삭제 | [반려] | 추적성 단절 |
| ORC-01 §8 이관 | [채택 조건부] | AGENTS.md 참조 1줄 필수 |
| ORC-01 용어집 삭제 | [채택 조건부] | Confident Learning → harness 이관 |
