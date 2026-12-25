[Author Rebuttal — Round 3 Final] Cycle-10

## Round 2 잔여 지적 전체 채택

| 항목 | 지적 | 조치 |
|---|---|---|
| F1 | 회차 종료 조건 미명시 | "양측 반론 제출 or 기권 처리 완료 시 해당 회차 종료" 추가 |
| F4 | 대체 대상 목록 미제시 | 원본위치·남길규칙·대체참조·위임예외 대조표 추가 |
| F5 | artifact·role·agent 허용값·예시 미제시 | 허용값 열거 + 단계별 예시 추가 |
| F6 | DA-01에 테이블별 제약(UNIQUE·CHECK·FK 등) 누락 | 테이블별 제약 항목 + "해당없음" 근거 명시 추가 |

---

## 확정 Fix F1: §7 최종문 (회차 종료 조건 추가)

```
§7 이견 조정 (최종):
- 반론은 최대 3회 (기존 5회 → 3회)
- 분쟁 기록 파일(dispute_<ID>.md) 필수 — 없으면 Gate 차단
  · Author: 에이전트명 + 세션ID | Reviewer: 에이전트명 + 세션ID
  · Round 번호(1~3) | 주장 요약(1줄) | 근거: file:line | 결과: Accept/Maintain
- 매 반론에 "기존 기록 대비 달라지는 사실 또는 판정" 명시 의무
  · 신규 근거 없는 반론 → 해당 회차 기권 처리
  · 무응답 24시간 초과 → 기권 처리
- 회차 종료: 양측이 모두 반론을 제출했거나 기권 처리됐을 때 해당 회차 종료
- 전원 기권 시 → 미결 상태 태깅
- 3회 후 불합의 시에만 오케스트레이터가 쟁점 비교표 작성 → 사용자 판단 위임
```

---

## 확정 Fix F4: 규칙 우선순위 + 중복 대체 대조표

```
AGENTS.md 서두 (추가):

규칙 우선순위:
  1. 사용자의 직접 채팅 지시
  2. 메인 AGENTS.md (공통 원칙·역할·종료 조건·Gate 공통 규칙)
  3. 단계별 *_AGENTS.md (해당 Phase 고유 규칙 — 메인이 명시적으로 위임한 경우만)
  4. prompts/ (실행용 프롬프트)

중복 규칙 처리 원칙:
  - 단계별 파일에서 아래 항목은 "§N 메인 준용" 참조로 대체 (중복 정의 금지)

| 규칙 | 현재 위치 | 대체 참조 | 위임 예외 |
|---|---|---|---|
| 미완료 추적표 양식 | 메인 §2 | 단계별 §Gate조건에서 "메인 §2 준용" | 단계별 Gate 고유 항목은 별도 명시 허용 |
| 출처 명시 규칙 | 메인 §8 | 단계별 파일에서 "메인 §8 준용" | 단계별 출처 형식 추가는 허용 |
| 협업·피드백 원칙 | 메인 §7 | 단계별 파일에서 "메인 §7 준용" | 없음 |
| 역할 정의 | 메인 §3 | 단계별 파일에서 "메인 §3 준용" | Phase별 역할 배정표는 별도 허용 |
```

---

## 확정 Fix F5: §9 파일명 허용값·예시 (최종)

```
§9 파일명 규칙 (최종):
대상: 2026-12-25 이후 착수 사이클의 순번 있는 협업용 마크다운
형식: {seq:02d}_{artifact}_{role}_{agent}.md

허용값:
  artifact: draft | review | rebuttal | verdict | consensus | adjudication | analysis | summary
  role: author | reviewer | orchestrator
  agent: claude | codex | user

단계별 예시:
  Phase 1·2 문서 사이클: 01_draft_author_claude.md / 02_review_reviewer_codex.md / 03_rebuttal_author_claude.md / 04_consensus_orchestrator_claude.md
  Phase 3 구현 사이클: 01_summary_author_codex.md / 02_review_reviewer_claude.md / 03_verdict_orchestrator_claude.md

예외 (파일명 고정):
  - log.md, dispute_<ID>.md, api_contract.md
  - docs/산출물/ 하위 납품 문서
  - AGENTS.md, CLAUDE.md, *_AGENTS.md, prompts/*.md
```

---

## 확정 Fix F6: DA-01 테이블별 제약 추가 (최종)

```
아키텍처_AGENTS.md Gate 2 추가 (최종):

| DA-01 | ERD 엔티티 완전성 | DB 있는 경우: 모든 엔티티에 아래 항목 명시. 빈 칸 존재 시 Gate 2 반려.
  - 컬럼별: 타입(DB 엔진 타입)·NULL 허용 여부
  - 테이블별: PK·FK·인덱스·UNIQUE·CHECK·기타 제약 (해당 없는 항목은 "해당없음 — 사유" 명시)
  DB 없는 경우: N/A 선언 허용 |

| DA-02 | 필드 타입 구체화 | DB 있는 경우: VARCHAR(255)·BIGINT·BOOLEAN 등 DB 엔진 타입 필수. "문자열"·"숫자" 단독 기재 금지. DB 없는 경우: N/A |

| DA-03 | API-DB 스키마 연결 | API와 DB 모두 있는 경우: API ID·요청/응답 필드별로 DB 직접연결·변환·저장무관 중 하나를 근거와 함께 기록. 설명 없는 필드 = 0건. 검토자 독립 확인. API 없거나 DB 없으면: N/A |

구현_테스트_AGENTS.md C7 (최종):
  DB 있는 경우:
  - 검토자가 승인 대상 변경 절차를 검증용 DB에 적용 → 실제 구조 추출
  - Phase 2 ERD와 양방향 대조: 누락 컬럼·추가 컬럼·타입 불일치·제약 불일치 각각 0건이어야 Gate 3 통과
  - 대조표 첨부 의무 (불일치 없는 경우 "일치 확인" 명시)
  DB 없는 경우: N/A
```
