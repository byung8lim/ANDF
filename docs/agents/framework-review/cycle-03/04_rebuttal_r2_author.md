[Author Rebuttal — Round 2] Cycle-03

## B1 — Phase 2.5 skip → Phase 3 연결 모순

Codex 근거: 구현_테스트_AGENTS.md:37 — 상세설계 파일 없으면 Phase 3 착수 차단.
Author 수용: 타당. AGENTS.md:103은 수정했지만 구현_테스트_AGENTS.md §1.3 착수 선언표도 함께 수정 필요.

Fix R2: 구현_테스트_AGENTS.md §1.3 표에 행 추가:
"상세설계 파일 존재 OR Phase 2.5 생략 승인 기록 존재 | docs/agents/phase2.5-상세설계/ 파일 목록 OR docs/agents/log.md Phase 2.5 생략 승인 항목"

---

## B2 — 단독 실행 허점 + 에스컬레이션 충돌

Codex 근거: 상세설계_AGENTS.md:69 3회 트리거 vs 71–82 5회 충돌. 분쟁 기록에 작성자·검토자 신원 없음.
Author 수용 + 반론:

Fix R2-a: 상세설계_AGENTS.md §1.5 에스컬레이션 → 5회로 통일. 3회 언급 삭제.
Fix R2-b: dispute 파일 필수 항목에 추가: Author(에이전트명·모드), Reviewer(에이전트명·모드), Round 번호.
Fix R2-c: 단독 실행 시 "별도 세션 또는 최소 맥락 초기화" → 현실적으로 24시간은 과도. 대신 **별도 Codex exec 세션** 으로 검토 의무. 동일 Claude 세션 내 역할 전환은 반려 대상.

별도 Reviewer 필수 조건(반론):
단독 실행 대체 규칙은 "Codex 접근 불가 환경"에 한정. Codex exec 가능하면 단독 실행 불가 — AGENTS.md §3.1에 명시 필요.

근거: AGENTS.md:157–163(§3.1 단독 실행 규칙)

---

## B3 — Phase 4 순환 + 아키텍처 면제 기록

Codex 근거: C9 승인 후 PDF 위치 불명, Phase 4 예외 미반영, 아키텍처 7개 산출물 체크리스트 여전히 전부 필수.
Author 수용:

Fix R2:
- Phase 4: "품질검증_결과서.pdf는 Gate 3 승인 전 제출 의무. 승인 기록은 log.md에 타임스탬프로 기재."
- 아키텍처 면제: 아키텍처_AGENTS.md §1(착수 선언)에 "UI 없음/API 없음/ERD 없음" 선언 항목 추가. 선언된 항목은 Gate 2 체크리스트에서 N/A 처리 허용.

근거: AGENTS.md:92(납품 문서 작성 의무), AGENTS.md:272(C9), 아키텍처_AGENTS.md:149

---

## B4 — R-ID별 수용 기준 단위 추적 미흡

Codex 근거: R-ID당 수용 기준이 여러 개일 때 하나만 커버해도 통과 가능.
Author 수용: 정확한 지적.

Fix R2: 추적 단위를 R-ID → **수용 기준(Acceptance Criterion) ID** 로 세분화.
- 개념설계_AGENTS.md §3.1: R-ID당 수용 기준을 AC-ID로 분리 기록 의무.
- 구현_테스트_AGENTS.md C-T6: "모든 AC-ID별 테스트 케이스 ID + 통과 결과 + 검토 커밋 해시 명시. 미매핑 AC-ID = Gate 차단."

근거: 02_draft_author.md:30–32, 01_final_audit_codex.md:14

---

## B5 — C1~C9 직접 증거 요구 + C3·C5·C8 정의 오류

Codex 근거: C3 "다음 실행 반영" vs Author "재시작 없이 반영" 충돌. C5 재사용 미증명. C8 커버리지·필수 미해결 미포함.
Author 수용:

Fix R2:
- C3: "재배포(코드 재배포) 없이 설정 변경 → 차기 실행에서 반영됨을 로그로 증명" — AGENTS.md:264 C3 정의와 일치시킴.
- C5: "격리 데이터를 실제 재활용(재처리·재인입)하는 절차를 1회 이상 실행하고 로그 첨부."
- C8: 2개 항목 분리 — ①전체 테스트 통과 로그 ②[필수] 미해결 항목 = 0건 grep 결과 첨부.
- C1~C9 각 항목: "직접 증거(로그·grep·실행 화면) 첨부 없이 Gate 3 불가" 조항 C9에 추가.

근거: AGENTS.md:264–272, 구현_테스트_AGENTS.md:174–183
