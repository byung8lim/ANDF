[Author Draft — Cycle-13-gate] 2026-12-26

# Issues: #33 Gate 집행 불능 / #30 #31 #32 Phase Gate 미통과

## 근본 문제
Gate = 텍스트 규칙. 오케스트레이터가 스스로 "착수로 갈음" 선언 가능.
해결: Gate 집행을 **코드 exit code**로 격상. 텍스트 선언 무효.

---

## 해결방안

### A. scripts/gate_check.py

harness.manifest.yaml의 gates 섹션을 읽어 Phase N 착수 조건 자동 검증.

```
gate_check.py --phase N [--project-root PATH]
  exit 0: 모든 조건 충족
  exit 1: 하나라도 미충족 (사유 출력)
```

검증 항목:
1. required_artifacts: 파일 존재 여부
2. required_one_of: OR 조건 (소프트웨어설계서 or 생략 승인 기록)
3. forbidden_patterns: docs/산출물/phaseN/ 내 금지 패턴 파일
4. required_scripts: verify_traceability.py exit 0 등 외부 스크립트 실행

### B. harness.manifest.yaml gates 완전 정의

현재: gates 키 중복 (phase4_entry+phase5_entry / common_deliverable_check)
수정: 단일 gates 블록으로 통합, Phase 1~5 착수 조건 전체 정의

| Phase | 착수 조건 | 금지 파일 |
|---|---|---|
| phase1_entry | phase0 02·03 PDF | 감사리포트·변경사유서·취합 |
| phase2_entry | phase1 02 PDF | 상동 |
| phase3_entry | phase2 01 PDF | 상동 |
| phase4_entry | phase3 01 PDF or 생략 기록 + traceability exit 0 | 상동 |
| phase5_entry | phase4 02·03 PDF | 상동 |

### C. AGENTS.md §2 Gate 조항 추가

현행: "사용자 승인 없이 다음 Phase 진입 절대 금지" (텍스트)
추가: "오케스트레이터 Gate 통과 선언 불인정. python scripts/gate_check.py --phase N exit 0 + 사용자 발화만 유효."

### D. CI gate_check step (Phase 4+ PR 대상)

PR 브랜치명에 phase4/phase5 포함 시 gate_check.py 실행.
단순 조건: phase4+ 관련 파일 변경 시 gate_check --phase 4 실행.
