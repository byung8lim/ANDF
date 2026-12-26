[Codex Reviewer — Cycle-14 Round 1]

## [잘된 점]

| 관찰 | 근거 |
|---|---|
| 과거 단계의 승인 복구에 사용자 판단이 필요하다고 명시 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:64–68 |
| 완료 기준 ID의 작성 시점과 자체 개선 요구사항의 추적 누락을 지적 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:30–50 |

## [개선 필요점]

| ID | 등급 | 판정 | 결함 |
|---|---|---|---|
| M1 | [필수] C8·C9 | [반려] | #33의 핵심은 금지 문구가 아니라 승인에 필요한 증거의 부재. 검사기는 사용자 승인과 대상 변경본의 일치를 확인하지 않으며, Phase 2는 PDF 존재만 확인하고 Phase 3 생략은 로그의 문자열 하나로 판단. 지원 범위 밖 단계도 인수로 받아 산출물 확인이 비어 있을 수 있음. |
| M2 | [필수] C8·C9 | [반려] | CI 미연결이라는 진단 오류. 기존 검사는 변경 경로와 제목·커밋 메시지에 종속되며 Phase 5 조건에서도 Phase 4만 검사. A에는 CI 변경이 빠져 있고, 텍스트 일치 실패를 차단하면 과거 기록·부정문·인용에 오탐이 생기는 반면 표현이 바뀌면 놓침. 기존 CLI는 단계 인수를 필수로 요구해 초안의 단독 실행 예도 그대로 구현할 수 없음. |
| M3 | [필수] C8 | [반려] | #34 양식 개정만으로는 검사 공백 지속. CI와 Gate가 단계 인수를 생략해 기본값 0으로 실행되고 R→AC와 AC→G 검사를 건너뜀. 엄격 모드에서도 승인 문서나 표의 열을 확인하지 않아 초안·예시가 증거로 섞이며, 부분 문자열 비교에서 AC1과 AC10이 혼동될 수 있음. 출력의 G 개수도 연결 검증을 거친 G 개수가 아님. |
| M4 | [필수] C8 | [반려] | #35의 정규식 추가 효과 없음. 대상 디렉터리가 두 수집 경로에서 제외되며, 예시나 검토문에 ID가 등장해도 실제 요구사항을 해결했다는 증거가 되지 않음. 초안의 해결 태그에는 #30~#32에 해당하는 F4도 없음. |
| M5 | [필수] C8 | [반려] | #36의 카운터 교체는 CI 동작을 바꾸지 못함. 빌드의 반복문은 이미 정상 문서를 계속 처리하지만, CI의 앞 단계가 금지 파일을 발견하면 빌드에 도달하지 못함. 정책상 금지된 ‘취합’이 검사기와 빌드에서 빠져 있으며, PDF만 추가된 변경은 현행 경로 조건에 포함되지 않음. |
| M6 | [필수] C8·C9 | [보류] | #30~#32를 댓글로 완결한다는 판단에 단계별 복구 증거 없음. 후속 단계의 선행 조건을 다시 확인해야 하며, 원래 누락 시점과 실제 복구 시점이 구분되어야 함. A 및 이를 CI에 연결하는 작업은 보호 파일 변경 경로도 누락. |
| R1 | [권장] | [보류] | 변경분 빌드는 한 커밋만 비교하며 Git의 한글 경로 인용에 의존. 대상이 비면 성공 종료하므로 변환 대상이 실제로 없었던 경우와 목록을 놓친 경우를 구분하기 어려움. |
| N1 | [참고] | [보류] | 변경 경로 인수의 적용 범위 불일치. 금지 파일 탐색과 문구 탐색만 인수를 사용하며, 필수 PDF와 생략 기록 및 추적 검사 경로는 기본 저장소에 고정. |

## [구체적 제안]

| ID | 재작성 조건 |
|---|---|
| M1 | 단계별 필수 증거를 명시하고, 사용자 명시 승인 출처를 대상 단계와 심사한 변경본에 연결. 검사 결과와 승인 여부를 각각 확인하고 범위 밖 단계는 오류 처리. CI가 세션 내부 착수 자체를 제한할 수 있는지와 저장소 반영을 제한하는 지점을 구분. 승인 누락·이전 변경본 승인·생략 승인 누락은 차단 사례로 검증. |
| M2 | PR 제목과 커밋 문구에 독립적인 필수 검사 경로 및 Phase 1~5 호출표 제시. 실제 단계 번호를 전달하고 단계의 판정 근거를 명시. 자유문 스캔은 검토 신호로 유지하고 차단은 정해진 증거의 검증 결과로 결정. 로그만 바뀐 PR과 Phase 5 PR의 실행 결과 확인. |
| M3 | 단계 진입 검사는 해당 단계 번호를 추적 검사에 전달. Gate 1의 R→AC와 Phase 2 착수의 G 목표 커버리지를 각각 요구 시점에 검증. 승인된 문서와 지정 표에서 정확한 ID 및 연결만 읽고 미등록 ID·중복 정의·누락 연결을 보고. 과거 초안에만 존재하는 링크 및 AC1/AC10 사례 포함. |
| M4 | 프로젝트 검사와 자체 개선 검사의 입력을 명시적으로 선택. F 목록과 변경·검증 근거의 매핑을 읽고 미등록 ID·근거 누락·승인된 이관을 구분. F4를 별도 복구 항목으로 추적하고, 사례별 담당과 완료 판정 근거를 지정. |
| M5 | 세 금지 이름과 적용 경로·파일 종류를 하나의 정책으로 맞춤. 정상품 PDF 생성과 금지 파일이 있는 PR의 실패를 독립적으로 보장할 경우 별도 작업으로 구성하고 각각의 결과를 표시. 혼합 변경, 금지 PDF만 추가한 변경, 변환 실패, 이동 후 남은 PDF를 검증. |
| M6 | #30~#32별로 영향 단계·누락 증거·복구 순서·확인 담당을 제시. 증거 재확인과 사용자 승인 기록이 남을 때까지 미완료로 추적. 보호 파일 변경은 PR과 사용자 승인이 필요한 작업으로 표시. |
| R1 | 빌드 호출에 비교 기준을 명시하고 전체 변경 범위와 한글 경로를 처리. 여러 커밋에 걸친 변경·이름 변경·목록 생성 실패의 결과 확인. |
| N1 | 검사 경로를 동일한 저장소 루트에서 해석해 별도 작업 폴더에서도 같은 검사 수행. |

## [근거 및 출처]

| ID | 초안 | 구현·규칙 |
|---|---|---|
| M1 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:8–12,18–28 | scripts/gate_check.py:17–23,63–102,120–132 · AGENTS.md:16–24 |
| M2 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:22–28,76–80 | .github/workflows/build-deliverables.yml:3–11,40–51 · scripts/gate_check.py:41–60,76–81,120–132 |
| M3 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:30–39,79 | .github/workflows/build-deliverables.yml:40–41 · scripts/gate_check.py:104–113 · scripts/verify_traceability.py:26–39,42–46,58–109 |
| M4 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:41–50,78–82 | scripts/verify_traceability.py:22–36,78–87 · docs/agents/framework-review/ANDF_SELF_R.md:4–12 |
| M5 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:52–62,77 | scripts/build_docs.sh:36–45,60–69 · scripts/check_deliverable_pollution.py:12–15,28–44 · scripts/gate_check.py:73,115–118 · .github/workflows/build-deliverables.yml:3–11,37–38,53–80 |
| M6 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:64–80 | docs/agents/framework-review/ANDF_SELF_R.md:9 · AGENTS.md:16–28 · scripts/gate_check.py:8 |
| R1 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:60–62 | scripts/build_docs.sh:17–27 · .github/workflows/build-deliverables.yml:21–24,53–59 |
| N1 | docs/agents/framework-review/cycle-14/01_draft_author_claude.md:76–78 | scripts/gate_check.py:63–73,79–80,87–108,115–122 |

## [기대 효과]

| ID | 확인할 결과 |
|---|---|
| M1–M2 | 승인 증거 없는 상태 전이 거부, 과거 문구 인용과 실제 승인 판단 구분 |
| M3–M4 | 승인된 문서의 연결 누락과 자체 개선 근거 누락 검출 |
| M5 | 정상 PDF 생성과 금지 파일 반영 차단을 각각 확인 |
| M6 | 이슈별 복구 완료의 근거 확보 |
| R1–N1 | 변경 목록과 검사 경로에 따른 누락 감소 |
