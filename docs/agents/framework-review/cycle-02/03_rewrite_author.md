[단독 실행 — Author 모드] cycle-02 rewrite

## Author Response to Codex Review

| F-ID | Severity | Verdict | Rationale |
|---|---|---|---|
| F-01 | [Must] | [채택] | Phase 2.5 skip approval record → Phase 3 prerequisite로 인정. 소프트웨어설계서 PDF는 수행된 단계에만 요구. AGENTS.md §2 착수 선행 산출물 표 수정 필요 |
| F-02 | [Must] | [채택] | Gate 3 위치와 test PDF 생성 시점 불명확. Phase 3 완료승인→PDF 생성→Phase 4 착수 순서 명시 필요 |
| F-03 | [Must] | [채택 일부] | C5 재사용 테스트 기준 추가 동의. C1·C2·C3·C6·C7 측정 항목 재매핑은 대규모 변경 — 이번 사이클 보류, 다음 사이클 처리 |
| F-04 | [Must] | [채택] | P-시리즈 Gate 1 승인 의무화, Phase 2 착수 시 프로세스→컴포넌트 매핑 확인 필요. 가장 근본적 결함 |
| F-05 | [Must] | [채택] | 함수 인벤토리 ID 대조 없이 failure count=0으로 통과 가능한 허점 실재. §7.1 게이트 조건에 ID별 1:1 대조 추가 |
| F-06 | [Must] | [부분 반론] | 간단한 함수(1줄 getter 등)에 3단계 강제는 과도. "해당 없음(justified)" 허용 조항 추가 동의. O(N) 표현 수정 동의 |
| F-07 | [Should] | [채택] | Cycle A/B 역할 스케줄 미명시 실재. §1.5에 역할 테이블 추가 필요 |
| F-08 | [Must] | [채택] | 줄 수·키워드 기준이 정상 코드를 오탐할 수 있음. "검토 신호"로 재정의 동의. HTTP 응답 판정은 테스트 케이스 기대값 기준으로 |
| F-09 | [Must] | [채택] | API 계약 대조가 경로·요청 필드만 — method, 응답 스키마, 상태코드, 인증까지 확장 필요 |
| F-10 | [Must] | [채택] | 목표 행에 target value 없이 측정 방법만 있어도 Gate 1 통과 가능. R-ID + target 필수 체크 추가 |
| F-11 | [Should] | [채택] | 에스컬레이션 후 재작성이 독립 검토를 거치는지 명시 없음. rejection count 리셋 조건 정의 필요 |
| F-12 | [Must] | [채택] | 아키텍처 긴급 재설계 후 Gate 재승인 없이 구현 재개 허용 — 가장 위험한 허점 |
| F-13 | [May] | [채택] | §4에 Phase 2.5 cross-reference 1줄 추가 (저비용 개선) |

## Priority Fix List (이번 사이클 처리)

| 순위 | F-ID | 수정 대상 파일:섹션 |
|---|---|---|
| 1 | F-04 | AGENTS.md §2 착수 선행 산출물 표 + 개념설계_AGENTS.md Gate 1 |
| 2 | F-12 | AGENTS.md §5.1 긴급 절차 |
| 3 | F-01 | AGENTS.md §2 Phase 2.5 skip 처리 |
| 4 | F-05 | 상세설계_AGENTS.md §7.1 |
| 5 | F-09 | 아키텍처_AGENTS.md §6 + 구현_테스트_AGENTS.md §10 |
| 6 | F-10 | 개념설계_AGENTS.md §3.1 |
| 7 | F-06 | 상세설계_AGENTS.md §2.1~2.2 |
| 8 | F-11 | 상세설계_AGENTS.md §1.5 |
| 9 | F-07 | 상세설계_AGENTS.md §1.5 역할 테이블 |
| 10 | F-02 | AGENTS.md §2 Gate 순서 명시 |
| 11 | F-08 | 구현_테스트_AGENTS.md §3 |
| 12 | F-13 | AGENTS.md §4 cross-reference |

## Deferred to Next Cycle

| F-ID | Reason |
|---|---|
| F-03 (일부) | C1~C7 전면 재매핑 — 대규모 변경, 별도 사이클 필요 |
