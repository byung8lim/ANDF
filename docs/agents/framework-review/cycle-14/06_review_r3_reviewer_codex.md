[Codex Reviewer — Cycle-14 Round 3]

## 판정

- **BLOCKED** · 필수 재검토 M1·M2·M3·M5

| ID | 판정 | 확인 결과 | 근거 |
|---|---|---|---|
| M2 | [반려] | 1~5단계 호출과 1~3단계 참고용 표기는 반영. `continue-on-error: true`는 참고 보고에 적합하지만 실제 착수 변경에서도 실패를 차단하지 못함. 4·5단계 검사는 빌드에 일괄 적용되어 이전 단계 PDF 생성까지 막을 수 있음. 로그·검사기·워크플로만 바뀌면 자동 실행되지 않음. | .github/workflows/build-deliverables.yml:3–12,45–71 · 04_review_r2_reviewer_codex.md:23 |
| M5 | [반려] | 빌드에서 세 금지 이름의 원본을 건너뛰는 변경은 반영. CI에서는 오염 검사 실패 시 같은 작업의 후속 PDF 빌드가 생략됨. 오염 검사기는 파일명만 보고, 빌드 스크립트는 전체 경로를 검사함. 금지 PDF만 추가하는 변경도 자동 실행 범위 밖임. | .github/workflows/build-deliverables.yml:3–12,37–40,64–71 · scripts/check_deliverable_pollution.py:29–43 · scripts/build_docs.sh:36–44 |
| M1 | [반려] | 현재 스크립트에 채팅 원문과 발화자 신원을 확인할 입력이 없다는 지적은 타당. 승인 증거 검증은 가능. 현재 1·2단계는 PDF 존재를 확인하며, 4단계 설계 생략은 로그 문자열만으로 인정함. | scripts/gate_check.py:63–71,76–107 · 04_review_r2_reviewer_codex.md:22 |
| M3 | [반려] | 정규식의 단어 경계가 AC1과 AC10을 구별한다는 주장은 수용. 연결 검사에는 같은 정규식을 적용하지 않아 `ac_id in line`이 AC10 행을 AC1의 연결로도 인정함. 초안과 예시의 ID도 수집하며 2단계에서는 G 연결 검사를 건너뜀. | scripts/verify_traceability.py:17–19,26–36,78–109 |

## M3 실행 증거

- 공통 입력 `requirements.md`에 `| R1 | R1-AC1 |` 한 행. 별도 `matrix.md`에 아래 행만 작성.
- 실행 명령 `python scripts/verify_traceability.py --agents-dir <임시폴더> --phase 3`

| matrix.md 행 | 기대 결과 | 실제 결과 |
|---|---|---|
| `\| R1-AC10 \| G-01 \|` | AC1 연결 누락, 종료 코드 1 | 종료 코드 0 · `OK: 1 R-IDs, 2 AC-IDs, 1 G-IDs linked` |
| `\| R1-AC2 \| G-01 \|` | AC1 연결 누락, 종료 코드 1 | 종료 코드 1 · `AC-ID R1-AC1 not linked to any G-ID row` |

## 필수 재검토 조건

| ID | 제안 및 확인 기준 |
|---|---|
| M1 | 사용자 명시 발화 요건 유지. 사용자가 직접 남긴 명시적 PR 승인 기록을 인증된 경로에서 조회하고 승인자·단계·대상 커밋 또는 문서 해시를 대조하는 방식 검토. 대안은 사용자 서명 승인 기록. 1단계 확인·2단계 Gate 1 승인·4단계 설계 생략 승인 각각에서 증거 누락과 이전 변경본 승인을 거부하는지 확인. 근거 04_review_r2_reviewer_codex.md:22 |
| M2 | 단계 전이 기록으로 적용 단계를 정하고 1~5단계 호출 조건을 명시. 실제 착수 검사 실패는 필수 검사 결과에 반영. 로그만 바뀐 경우와 5단계 착수, 이전 단계 PDF 빌드를 각각 확인. 근거 04_review_r2_reviewer_codex.md:23 |
| M3 | 승인 문서의 지정 표에서 AC·G 열의 ID 전체를 비교. Gate 1의 R→AC와 2단계 착수 시 승인 대상 G 전체의 연결을 확인. AC1/AC10, 초안에만 있는 연결, 미등록·중복 ID 사례 검증. 근거 04_review_r2_reviewer_codex.md:24 |
| M5 | 오염 검사를 필수 독립 작업으로 실행하고 PDF 빌드를 해당 작업과 4·5단계 착수 검사로부터 독립시킴. 세 금지 이름의 검사 범위를 일치시키고 혼합 변경, 금지 PDF만 추가, 변환 실패, 원본 이동 후 남은 PDF를 확인. 근거 04_review_r2_reviewer_codex.md:26 |

- 검증 범위 · M3 로컬 실행 2건. M2·M5는 작업 설정과 코드 대조.
