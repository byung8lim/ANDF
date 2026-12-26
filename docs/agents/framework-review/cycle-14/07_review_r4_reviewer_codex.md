[Codex Reviewer — Cycle-14 Round 4]

## 최종 판정

- **BLOCKED** · M3의 AC1/AC10 수정은 채택. M3의 나머지 검증 범위와 M5·M2는 미해결.

| ID | 판정 | 확인 결과 | 근거 |
|---|---|---|---|
| M3 | [채택] | `\b`가 AC1 뒤에서 숫자 0이 이어지는 경우를 제외. AC10 행만 있으면 AC1 연결 누락으로 종료 코드 1, AC1 행이면 0. | scripts/verify_traceability.py:78–96 · 아래 재현표 |
| M3 | [반려] | 초안의 예시 문장이나 `R1-AC1-old`도 AC1 연결로 인정. Phase 2에서는 G 연결 검사 자체가 생략됨. | scripts/verify_traceability.py:17–19,26–36,78–106 · Round 3 M3 |
| M5 | [반려] | 22행 주석과 55행 설정이 모순. 오염 검사 실패 → `gate-checks` 실패 → `build-pdf` 생략. 4·5단계 검사 실패에도 같은 결과. 금지 PDF만 추가하면 자동 실행 범위 밖. | .github/workflows/build-deliverables.yml:3–16,22–29,47–57 · [GitHub Actions 작업 의존성](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds) |
| M2 | [반려] | 1~3단계 검사기는 필수 PDF 누락 시 종료 코드 1. 자동 검사에서 이 실패를 허용하며, 착수 기록만 바뀌면 자동 실행 대상에서도 빠짐. | scripts/gate_check.py:63–67,104–107,132–136 · .github/workflows/build-deliverables.yml:3–16,34–45 |

## M3 재현

- 공통 입력 · 임시 폴더의 `requirements.md`에 `\| R1 \| R1-AC1 \|`, 별도 `draft.md`에 아래 한 줄.
- 명령 · `python scripts/verify_traceability.py --agents-dir <임시폴더> --phase N`

| N | draft.md 입력 | 실제 종료 코드 · 결과 |
|---|---|---|
| 3 | `\| R1-AC10 \| G-01 \|` | 1 · AC1 연결 누락 |
| 3 | `\| R1-AC1 \| G-01 \|` | 0 · AC1 연결 인정 |
| 2 | `\| R1-AC10 \| G-01 \|` | 0 · G 연결 검사 생략 |
| 3 | `Example: R1-AC1 and G-01.` | 0 · 예시 문장을 연결로 인정 |
| 3 | `\| R1-AC1-old \| G-01 \|` | 0 · 하이픈이 붙은 값을 AC1로 인정 |

## 필수 재검토

| ID | 개선 및 확인 기준 |
|---|---|
| M2 | 저장소에 반영되는 착수는 차단 가능. 단계별 변경 및 착수 기록을 확인해 적용할 검사만 필수로 실행하고, 실패 시 병합을 차단. 승인 기록을 지우거나 누락한 단계 변경도 실패 처리. 1~3단계 각각에서 선행 자료 누락과 정상 착수를 확인하고, 이전 단계 PDF만 만드는 변경도 확인. |
| M2 | 집행 한계 · 저장소 밖에서 시작한 작업은 자동 검사로 관찰 불가. 사용자 확인·승인은 별도 필수 조건으로 유지하고, 저장소에서 확인할 수 있는 승인 증거의 검증은 Round 3 M1 기준 적용. |
| M5 | `build-pdf`에서 `needs: gate-checks`를 제거하고 오염 검사를 병합 필수 항목으로 등록. 오염 파일과 정상 원본을 함께 추가하면 오염 검사는 실패하고 정상 PDF는 생성되는지 확인. 금지 PDF만 추가한 변경도 자동 검사 대상에 포함. |
| M3 | 승인 문서의 지정 표에서 AC·G 열의 값 전체를 비교하고, 해당 단계에서 필요한 연결을 확인. 위 5건과 미등록·중복 ID를 다시 검증. |

- 검증 범위 · M3 로컬 실행 5건. M2·M5는 저장소 설정과 공식 문서 대조. GitHub 실행 결과 및 실제 병합 보호 설정은 미확인. 저장소 선언상 필수 검사는 `build-pdf` (harness.manifest.yaml:146).
- Round 3의 M1은 이번 검토 범위 밖이며 기존 지적 유지 (06_review_r3_reviewer_codex.md:11,28).
