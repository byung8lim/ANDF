[단독 실행 — Reviewer 모드] Cycle-13-trace Round 1

# Status: BLOCKED (2 필수 지적)

| # | 지적 | 근거 | 등급 |
|---|---|---|---|
| R1 | `--phase` 인자가 CI 호출부(`build-deliverables.yml:38`)에 없음 → Phase 고정값 없이 여전히 `--phase 0` 기본값 → exit 0 | `.github/workflows/build-deliverables.yml:38` `python scripts/verify_traceability.py` | [필수] |
| R2 | harness.manifest.yaml `gates.phase4_entry.required_scripts.cmd` 도 `--phase 4` 없이 그대로 → harness와 CI 불일치 | `harness.manifest.yaml:32` | [필수] |
| R3 | AC-ID 자동 생성 절차 없음 — "의무"만 선언하면 에이전트가 임의 번호 사용 가능 → 충돌 위험 | 01_draft:C항 | [권장] 명명규칙 추가 |

## R3 세부 제안
AC-ID 명명 규칙: `RN-ACN` (R1-AC1, R1-AC2, …) — R번호 내 순번, 사이클 취합본에서 오케스트레이터가 발급.
G-ID 없는 Phase 1~2: AC→G 연결 검증 skip (G-ID는 Phase 2 RTM에서 처음 등장)
→ verify_traceability.py에 `--phase < 3`이면 AC→G 검증 건너뜀 추가 필요.
