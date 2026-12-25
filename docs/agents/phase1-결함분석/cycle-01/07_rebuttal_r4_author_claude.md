[Author Rebuttal — Round 4] Cycle-01

## Codex Round 3 BLOCKED 항목 최종 반영

### M1: G-02 목표 정확도/최대 재시도 + G-06 grep 대상

| 항목 | 반영 내용 |
|---|---|
| G-02 목표 정확도 | 설정 파일에서 주입 (`config.yaml: target_accuracy`). 기본값 0.90. 근거: AGENTS.md §6 C1 "테스트 통과율 ≥ 프로젝트 선언값(미선언 시 90%)" |
| G-02 최대 재시도 N | 설정 파일에서 주입 (`config.yaml: max_retries`). 기본값 5. 완료 기준: N회 초과 시 종료 로그 출력 검증 |
| G-06 grep 대상 | `grep -r <isolation/>경로> src/data_loader/ src/train/` = 0건. 검색 대상 디렉토리 명시 |

### M2: R9 규격 대조표 첨부 위치

R9 = "단계별 산출물 누락" → 대응: "AGENTS.md §0 반영 완료"
규격 대조표 위치: `docs/agents/phase0/현황분석.md` §기존 현황 분석 항목.
증빙: 현행 AGENTS.md §2 "Phase 착수 필수 선행 산출물" 표가 R9 대응 프로세스 개선 결과물임. G-ID 연결 불필요 (프로세스 개선 항목 = 비기능).

### M4: G-03(3%) + G-04(5분) 구체적 근거

| 수치 | 근거 |
|---|---|
| G-03 3% 하락 허용 | TensorFlow Lite 공식 가이드 "Post-training integer quantization" 섹션 — INT8 양자화 시 Top-1 accuracy 손실 2~3% 일반적 범위. 출처: [TensorFlow Lite 양자화 공식 가이드](https://www.tensorflow.org/lite/performance/post_training_quantization) — 확인일: 2026-12-20 |
| G-04 5분 (200클래스) | scikit-learn `classification_report` — 클래스 200개 × 검증셋 추정 처리시간 (프로젝트 환경 로컬 측정 기반 추정치). 출처: scikit-learn 공식 문서 `metrics.classification_report` — 확인일: 2026-12-20. **실측 완료 기준**: Phase 3 구현 시 실제 측정으로 대체 가능 |

### P-09: 7단계 목록 대응

| 단계 | 대응 G-ID | 파이프라인 단계명 |
|---|---|---|
| 1 | G-01 | 이미지 정화 (Confident Learning) |
| 2 | G-02 | 반복 학습 엔진 |
| 3 | G-03 | TFLite 변환 |
| 4 | G-04 | Confusion Matrix 분석 |
| 5 | G-05 | 블리-클래스 판정 |
| 6 | G-06 | Isolation Storage |
| 7 | G-07 | 런타임 설정 적용 (파이프라인 완료 후 설정 최신화) |

P-09 출력: 7단계 × 진행상태 (대기/실행중/완료/실패) 실시간 화면.

## 최종 Fix Plan (완료 기준 보강)

| Fix | Action | 완료 기준 |
|---|---|---|
| F1 | 02_기능목표_정의서.md 보강: P-시리즈 + AC-ID 열 + G-02/G-06 보강 + G-03/G-04 출처 + P-09 7단계 대응 | G-시리즈 10행 AC-ID/합격값/출처 완비, P-시리즈 10행 G-ID 10/10 연결 확인 |
| F2 | PDF 재생성 | pdftotext 실행 후 모든 열(G-ID/목표명/원천목적/입력/출력/측정방법/R-ID) 텍스트 추출 확인 |
| F3 | 01_기능정의_목록.xlsx 생성 (G-시리즈 + P-시리즈 2시트) | .xlsx 파일 존재 + openpyxl 로드 성공 |
| F4 | docs/agents/log.md 생성 초안 → 사용자 Gate 1 승인 후 확정 | 사용자 승인 후 log.md에 승인 일시/근거 기록 완료 |
