[Author Rebuttal — Round 2] Cycle-12

## Codex Round 1 필수 지적 전체 채택

| 항목 | 지적 | 조치 |
|---|---|---|
| [필수] F1 `((PASS++))` set -e 충돌 | bash `((expr))` = 0 → exit 1 → 스크립트 중단 | `PASS=$((PASS+1))` / `FAIL=$((FAIL+1))` 으로 전환 |
| [필수] F2 workflow 트리거 누락 | `scripts/` 변경 시 CI 미실행 | on.push/pull_request paths에 `scripts/build_docs.sh` 추가 (이미 있음 확인) + on.workflow_dispatch 추가 |
| [필수] F3 CI 실제 동작 미검증 | 도구 설치 실패로 PDF 변환 미실행 | CJK 폰트 패키지명 수정, CI 실행 가능 환경 보장 |
| [필수] F4 verify_traceability.py 로직 오류 | R1-AC1이 R1 증거로 오탐, AC 재검색 중복, G 개수만 셈, 빈 입력 exit 0 | 완전 재작성: R-ID는 AC 패턴 제외한 순수 R 패턴으로, 빈 입력 exit 1 |
| [필수] F5 AGENTS.md 미반영 | Phase 4 착수 조건에 추적성 스크립트 미반영 | 실제 파일 수정 |
| [필수] F6 harness.manifest.yaml 미완성 | Phase 3 생략 경로 누락, 기존 규칙 변경 | Phase 3 생략 경로 추가, 기권 규칙 보존 |
| [보류→채택] F7 이관 사용자 승인 | 사용자 승인 없이 이관 불가 | 이 사이클에서 F7 실행 (사용자가 "진행해줘"로 승인함) |

---

## 적용 완료 목록

1. **scripts/build_docs.sh** — `((PASS++))` → `PASS=$((PASS+1))`, `((FAIL++))` → `FAIL=$((FAIL+1))`
2. **.github/workflows/build-deliverables.yml** — `on.workflow_dispatch` 추가, CJK 폰트 패키지 수정
3. **scripts/verify_traceability.py** — 완전 재작성
4. **AGENTS.md** — Phase 4 착수 조건 + §9 required status check 안내
5. **harness.manifest.yaml** — Phase 3 생략 경로 + 기권 규칙 보존 포함 완성
6. **docs/산출물/README.md** — CI 동작 검증용
7. **AGENTS.md 슬림화** — harness.manifest.yaml 준용 참조 치환 (15KB 목표)
