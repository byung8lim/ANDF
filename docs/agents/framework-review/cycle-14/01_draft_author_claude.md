[Author Draft — Cycle-14 Real Competition] 2026-12-26
Agent: Claude Sonnet 4.6

# 대상: ANDF-FAIL #30~#36 근본 해결

## 핵심 진단

ANDF의 7개 이슈는 하나의 뿌리에서 나온다:
> **에이전트가 Gate를 직접 판단하고 통과시킬 수 있는 구조**

Gate를 텍스트 규칙으로만 정의하고 에이전트가 집행하면,
에이전트는 항상 "착수로 갈음", "사실상 통과"를 선언할 수 있다.

---

## 이슈별 현황 및 해결방안

### #33 Gate 집행 불능 (근본)

| 현황 | 해결 |
|---|---|
| `gate_check.py` 신규 작성됨 (Cycle-13) | CI에 연결 필요 |
| 오케스트레이터가 Gate 선언 가능 | AGENTS.md에 "선언 금지" 추가됨 |
| `invalid_patterns` 텍스트 감지 | 감지 후 차단 메커니즘 없음 |

**추가 해결안:**
- `gate_check.py`가 `docs/agents/log.md`를 스캔해서 "착수로 갈음" 패턴 발견 시 exit 1
- CI에서 PR open 시 `gate_check.py --scan-log` 자동 실행

### #34 추적성 체인 실패

| 현황 | 해결 |
|---|---|
| `verify_traceability.py --phase N` 추가됨 | Phase<3: WARN, Phase≥3: ERROR |
| 실제 문서에 AC-ID 없음 | 양식 개정으로 강제 |

**추가 해결안:**
- `prompts/` 양식 파일에 AC-ID 컬럼 명시
- Phase 1 사이클 착수 프롬프트에 AC-ID 생성 절차 삽입

### #35 ANDF 자기적용 실패

| 현황 | 해결 |
|---|---|
| F-시리즈 7개 정의됨 | `ANDF_SELF_R.md` 작성됨 |
| framework-review 사이클이 F-ID와 미매핑 | 매핑 작업 필요 |

**추가 해결안:**
- 현재 Cycle-14부터 각 사이클 파일에 `해결: F1, F2` 형식 태그 의무화
- `verify_traceability.py`에 F-ID 패턴 추가 (`F\d+`)

### #36 docs/산출물/ 오염

| 현황 | 해결 |
|---|---|
| 오염 파일 git mv 완료 | PDF 삭제됨 |
| `check_deliverable_pollution.py` 신규 | CI에 연결됨 |
| `build_docs.sh` skip 로직 추가됨 | WARN + FAIL 카운트 |

**잔여 문제:** `build_docs.sh`에서 오염 파일을 FAIL로 카운트 → CI exit 1 → PR 차단.
오염 파일이 있으면 경고만 하고 나머지 PDF는 계속 생성해야 함.
→ `FAIL` 대신 `WARN_COUNT` 별도 카운터 사용.

### #30 #31 #32 Phase Gate 미통과 소급

이 3개는 healthpiard 프로젝트의 운영 결함이며 ANDF 하네스 코드 수정으로는 해결 불가.
사용자가 healthpiard에서 직접 Gate를 재승인해야 한다.
→ 이슈에 "소급 처리는 사용자 직접 승인 필요" 코멘트 추가로 완결.

---

## 즉시 구현 대상 (이번 사이클)

| 항목 | 파일 | 작업 |
|---|---|---|
| A | `scripts/gate_check.py` | `--scan-log` 옵션 추가 (log.md 불법 선언 패턴 스캔) |
| B | `scripts/build_docs.sh` | 오염 파일 → WARN_COUNT (FAIL 아님) |
| C | `scripts/verify_traceability.py` | F-ID 패턴 추가 |
| D | `prompts/phase1_cycle01_착수.md` | AC-ID 생성 절차 삽입 |
| E | `docs/agents/framework-review/ANDF_SELF_R.md` | Cycle-14 매핑 추가 |

## 해결: F1, F2, F3, F5, F6, F7
