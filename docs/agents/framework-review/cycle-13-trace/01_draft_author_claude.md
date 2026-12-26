[Author Draft — Cycle-13-trace] 2026-12-26 — issue #34

# 현황

| 항목 | 상태 |
|---|---|
| `verify_traceability.py:53-55` | R-ID 없으면 SKIP exit 0 → Phase 3+ 착수도 통과됨 |
| `harness.manifest.yaml:25,42` | `gates:` 키 중복 → 두 번째가 첫 번째를 덮어씀 (YAML 버그) |
| `--phase` 인자 없음 | Phase별 엄격도 조절 불가 |
| AGENTS.md §4.1 | AC-ID 컬럼 의무화 없음 |

# 해결방안

## A. verify_traceability.py — `--phase` 인자 + Phase별 엄격도

```python
ap.add_argument("--phase", type=int, default=0,
                help="현재 Phase (3 이상이면 R-ID 없을 때 exit 1)")

if not r_map:
    if args.phase >= 3:
        print(f"ERROR: no R-IDs found (required for Phase {args.phase})")
        sys.exit(1)
    print("WARN: no R-IDs found (OK for Phase < 3)")
    sys.exit(0)
```

harness.manifest.yaml phase4_entry 스크립트:
```yaml
cmd: "python scripts/verify_traceability.py --phase 4"
```

## B. harness.manifest.yaml — 중복 gates 키 병합

두 `gates:` 블록을 하나로 병합:
```yaml
gates:
  phase4_entry: ...
  phase5_entry: ...
  common_deliverable_check: ...
```

traceability 섹션 추가:
```yaml
traceability:
  phase_strictness:
    "0": warn   # R-ID 없어도 OK
    "1": warn
    "2": warn
    "3": error  # R-ID 없으면 exit 1
    "4": error
    "5": error
  ac_id_required_from_phase: 1  # Phase 1 기능목표부터 AC-ID 의무
```

## C. AGENTS.md §4.1 — AC-ID 의무 추가

현행: 4개 항목 (Metrics, 비기능, 흐름, OOS)
추가: "5. 각 R-ID에 대응하는 AC-ID 열 (R1-AC1, R1-AC2 …) — R-시리즈 1개당 최소 1개 AC-ID 필수"
