[Orchestrator] cycle-02 Final Consolidated

## Consensus Items (10개) — 즉시 반영

| F-ID | 수정 내용 | 대상 파일:섹션 |
|---|---|---|
| F-01 | Phase 2.5 skip 승인 기록 → Phase 3 착수 선행 조건으로 인정 | AGENTS.md §2 |
| F-02 | Phase 3 완료승인→PDF→Phase 4 착수 순서 명시 | AGENTS.md §2 |
| F-05 | 함수 인벤토리 ID별 1:1 PASS 대조 의무 | 상세설계_AGENTS.md §7.1 |
| F-07 | Cycle A/B 역할 스케줄 테이블 추가 | 상세설계_AGENTS.md §1.5 |
| F-08 | 스텁 판정 기준을 "검토 신호"로 재정의, HTTP 응답은 기대값 기준 판정 | 구현_테스트_AGENTS.md §3 |
| F-09 | API 계약 대조 범위: method·응답스키마·상태코드·인증까지 확장 | 아키텍처_AGENTS.md §6 + 구현_테스트_AGENTS.md §10 |
| F-10 | 목표 행 필수: R-ID + target value + 측정 방법 모두 존재 | 개념설계_AGENTS.md §3.1 |
| F-11 | 에스컬레이션 후 선택안도 동일 체크리스트 재검토 의무, rejection count 리셋 조건 정의 | 상세설계_AGENTS.md §1.5 |
| F-12 | 긴급 재설계 후 Gate 재승인 없이 구현 재개 금지 | AGENTS.md §5.1 |
| F-13 | AGENTS.md §4에 Phase 2.5 cross-reference 1줄 추가 | AGENTS.md §4 |

## Unresolved Items — Orchestrator 조정안

### F-03 (C1~C7 측정 항목 불일치)
- **Codex**: C1~C7 전면 재매핑 필요 (즉시)
- **Author**: 대규모 변경 — 다음 사이클
- **Orchestrator 결정**: [채택 — 단계적 적용]
  - 이번 사이클: C5 재사용 테스트 기준 추가 + §1.3 scope table에 C3·C5 행 추가
  - 다음 사이클: C1~C7 전면 재매핑 (별도 Cycle-03 작업)

### F-04 (P-시리즈 Gate 1 승인 + Phase 2 mapping 검증 시점)
- **Author**: Phase 2 착수 시 프로세스→컴포넌트 매핑 확인
- **Codex**: Phase 2 착수 시 승인된 프로세스 목록 존재 확인, 매핑 완료 검증은 Gate 2에서
- **Orchestrator 결정**: [Codex 안 채택 — 더 정밀함]
  - Phase 2 착수: 승인된 P-시리즈 목록 존재 + G-시리즈 커버리지 100% 확인
  - Gate 2: 프로세스→컴포넌트 매핑 완료 검증

### F-06 (간단한 함수의 최소 기준 과도 적용)
- **Author**: justified inapplicability 허용
- **Codex**: 실제 흐름·예외·경계값이 1개라도 있으면 그것을 모두 커버해야 함
- **Orchestrator 결정**: [양안 통합]
  - "최소 기준(3단계, 2예외, 2경계값)"은 목표값 — 함수에 실제로 존재하는 경우에만 적용
  - 존재하지 않으면 "해당 없음 + 사유" 명시 필수
  - "해당 없음" 남용 방지: Reviewer가 사유 타당성 독립 판정

## Final Action Items

| 우선순위 | F-ID | 담당 | 목표 |
|---|---|---|---|
| 1 | F-04 (조정안) | Orchestrator | AGENTS.md §2 + 개념설계_AGENTS.md Gate 1 수정 |
| 2 | F-12 | Orchestrator | AGENTS.md §5.1 수정 |
| 3 | F-05, F-06, F-07, F-11 | Orchestrator | 상세설계_AGENTS.md §1.5, §2.1~2.2, §7.1 수정 |
| 4 | F-08 | Orchestrator | 구현_테스트_AGENTS.md §3 수정 |
| 5 | F-09 | Orchestrator | 아키텍처_AGENTS.md §6 + 구현_테스트_AGENTS.md §10 수정 |
| 6 | F-10 | Orchestrator | 개념설계_AGENTS.md §3.1 수정 |
| 7 | F-01, F-02, F-13 | Orchestrator | AGENTS.md §2, §4, §5.1 수정 |
| 8 | F-03 (부분) | Orchestrator | 구현_테스트_AGENTS.md §1.3 C3·C5 scope 행 추가 |
