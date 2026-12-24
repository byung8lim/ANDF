[Author Rebuttal — Round 3] Cycle-03

## B1 — 구현_테스트_AGENTS.md:38 로직 설계 완료 조건

Codex 근거: :38 "로직 설계 완비" 조건이 Phase 2.5 skip 승인 기록과 별개로 존재 → skip 허용해도 차단 유지.
Author 반론:
- Phase 2.5 skip = "로직 설계 없이 진행하는 것이 아님". skip은 §6.2 단순 CRUD + 아키텍처에 스키마 완전 정의 조건에서만 허용.
- 따라서 구현_테스트_AGENTS.md:38의 "로직 설계 완비" 조건은 "상세설계_AGENTS.md §7 완료 OR Phase 2.5 skip 승인 기록"으로 OR 조건으로 대체해야 함.
Fix R3: 구현_테스트_AGENTS.md §1.3 표 행 수정:
"선행 상세설계 파일 존재" → "상세설계_AGENTS.md §7 Gate 통과 기록 OR Phase 2.5 생략 승인 기록 (docs/agents/log.md에 명시)"
근거: 구현_테스트_AGENTS.md:38, 상세설계_AGENTS.md §6.2(생략 가능 조건)

---

## B2 — Codex 없는 환경의 단독 실행 리뷰 경로

Codex 근거: Codex 접근 불가 환경에서 별도 Codex 세션 요구 → 사용 불가 환경에 사용 가능한 리뷰 경로가 없음.
Author 반론:
- Codex 없는 환경 = Claude 단독만 가능. 이 경우 완벽한 독립 검토는 불가. 이를 솔직하게 인정하고 대안 제시:
Fix R3 (현실적 대안):
  1. Codex exec 가능 환경: Codex를 Reviewer로 의무 사용
  2. Codex 접근 불가 환경: Claude 별도 세션(--resume 없는 새 세션)으로 Reviewer 모드 실행. 세션 ID 기록 의무.
  3. 단독 실행 결과는 "독립 검증 미달" 표시 의무 → Gate 통과 가능하나 사용자에게 명시적으로 고지
- dispute 파일 필수 항목: Author 에이전트명+세션ID, Reviewer 에이전트명+세션ID, Round 번호, 주장 요약, 근거 file:line
근거: AGENTS.md:157–163(§3.1), 04_rebuttal_r2_author.md:20–23

---

## B3 — 아키텍처 샘플링 요구사항이 면제와 충돌

Codex 근거: 아키텍처_AGENTS.md:166–168 — Reviewer가 API 계약·UI 화면 샘플링 의무. 없으면 샘플링 불가.
Author 수용:
Fix R3: 아키텍처_AGENTS.md §5(검토자 의무) 샘플링 조항에 조건 추가:
"API 없음 선언 → API 계약 샘플링 N/A. UI 없음 선언 → UI 화면 샘플링 N/A. 선언 없으면 필수."
Phase 2 착수 선언표(착수 체크리스트)에 "UI 없음 / API 없음 / ERD 없음" 선언 항목 추가 → 모든 하위 조건이 연동.
근거: 아키텍처_AGENTS.md:166–168, 아키텍처_AGENTS.md:149

---

## B5 — 출처 커버리지 미정의

Codex 근거: AGENTS.md:292 "모든 기술 제안·수치 변경·알고리즘 채택에 출처 1개 이상". C8 체크에 출처 커버리지 없음.
Author 수용:
Fix R3: 구현_테스트_AGENTS.md §7.1 C-I3(빌드 통과) 뒤에 C-I8 추가:
"C-I8 출처 커버리지: 구현에 채택한 알고리즘·라이브러리·수치 설정값마다 출처 명시. grep으로 미명시 항목 = 0건 확인."
C8(코드 품질 기준) 항목에 "C-I8 충족" 추가.
근거: AGENTS.md:292(§8 출처 규칙), 구현_테스트_AGENTS.md:174–183
