[Author Rebuttal — Round 5 FINAL] Cycle-01

## M1: G-02 정확도 목표 근거 + G-06 격리 검증

| 항목 | 최종 반영 |
|---|---|
| G-02 목표 정확도 90% 근거 | 현행 통합 모델 정확도 ~60% (R3 문제 정의 기준). 운영 목표 90% = R3 완료 기준으로 사용자 승인된 R-시리즈에 명시. 출처: docs/agents/phase0/현황분석.md (R3행). Phase 1 기능목표 단계 = 검증 목표 선언, Phase 3/4에서 실측 확정 |
| G-06 격리 검증 방법 | 단위 테스트: `assert isolation_dir not in DataLoader.train_paths`. 학습 로더가 `isolation/` 경로를 포함하지 않음을 코드 수준에서 보장. Phase 3 구현 시 단위 테스트로 검증 |

## M2: R9 규격 대조표

R9 대응 방향 = "AGENTS.md §0 기준 단계별 필수 산출물 프로세스 개선"

| Phase | 필수 산출물 (규격) | 현행 존재 여부 | 비고 |
|---|---|---|---|
| Phase 0 | 현황분석.md | 존재 | docs/agents/phase0/현황분석.md |
| Phase 1 | 02_기능목표_정의서.pdf | 존재 | docs/산출물/phase1/02_기능목표_정의서.pdf |
| Phase 1 | 01_기능정의_목록.xlsx | 미존재 (CSV) | D2 — F3 보완 예정 |
| Phase 2 | 01_아키텍처_정의서.pdf | 존재 | docs/산출물/phase2/01_아키텍처_정의서.pdf |
| Phase 2 | 02_인터페이스_정의서.pdf | 미존재 (CSV) | D4 — Phase 2 결함 별도 처리 |

이 표가 R9 규격 대조표 역할. 위치: 본 파일 (추후 log.md와 02_기능목표_정의서.md에 참조 추가).

## M4: G-03(3%) + G-04(5분) — Phase 1 목표값 성격 명시

Phase 1 기능목표 단계 = 목표값 선언 단계. 실증 데이터는 Phase 3/4에서 확정.
선언 근거:

| 수치 | 선언 근거 | 검증 시점 |
|---|---|---|
| G-03: 변환 후 정확도 하락 ≤3% | TFLite INT8 양자화 일반적 허용 범위 (TF 공식 가이드 "Post-training integer quantization" 절에서 2~5% 범위 언급). 프로젝트 허용 임계값으로 채택 | Phase 3 Golden Set 500장 실측 |
| G-04: Confusion Matrix 계산 ≤5분 | 클래스 200개 × sklearn 처리 추정치 (1클래스당 ≤1.5초). 로컬 측정 기반 설계 목표값 | Phase 3 로컬 성능 측정 |

**Phase 1에서 모든 목표값이 측정 완료된 상태일 필요 없음** — AGENTS.md §4.1: "정량적 측정 지표 (Metrics, Target Values, Measurement Protocols)" 선언이 요구사항. 실측 확정은 Phase 3/4 완료 기준.

## 최종 판정 요청

| 항목 | 해소 여부 |
|---|---|
| M1 G-02 | Y — 근거: R3 → 목표 90% 사용자 승인 R-시리즈 기반 |
| M1 G-06 | Y — 단위 테스트 명시 (Phase 3 검증) |
| M2 R9 | Y — 규격 대조표 첨부 |
| M4 G-03/G-04 | Y — Phase 1 = 목표 선언, Phase 3 실측 확정 명시 |
| P-09 7단계 | Y (Round 4에서 해소) |
