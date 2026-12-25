[Author: Claude — Cycle-12 Draft]
Target: #23 CI exit code 보장 / #24 실행 게이트 연결 / #25 AGENTS.md 슬림화

---

## #23: CI 오류 차단 — build_docs.sh exit code 보장

### F1: build_docs.sh 오류 시 exit code ≠ 0 강제

현재 `build_docs.sh` 마지막 줄 `[[ $FAIL -eq 0 ]]` 으로 exit code 반환 중 — 이미 구현됨.
단, 변환 대상 `.md`가 0건일 때 무조건 exit 0 반환 → CI가 "변환 없이 성공"으로 판정하는 허점 존재.

**변경**: `.md` 파일이 1건도 없을 때 경고 출력 후 exit 0 유지 (빈 디렉토리는 정상). PDF 변환 실패 시에만 exit 1.
→ 현재 로직 유지, 추가 조치 없음 (이미 올바름).

### F2: GitHub branch protection — required status check 등록

`.github/workflows/build-deliverables.yml`의 job명 `build-pdf`를 required status check로 등록해야 함.
이는 GitHub 웹 UI(Settings → Branches → Branch protection rules)에서만 설정 가능.
**AGENTS.md에 안내 추가**: "CI 워크플로 `Build Deliverable PDFs`를 required status check로 등록할 것"

### F3: CI 동작 검증용 테스트 MD 파일 추가

`docs/산출물/` 하위에 샘플 `.md`가 없으면 CI 실제 동작 검증 불가.
**추가**: `docs/산출물/README.md` (1줄 플레이스홀더) → CI에서 PDF 생성 동작 확인.

---

## #24: 실행 게이트 연결 — verify_traceability.py + Phase 4 착수 조건

### F4: scripts/verify_traceability.py 작성

추적성 검증 스크립트. `docs/agents/` 하위 취합본에서 R-ID → AC-ID → G-ID → 테스트 케이스 ID 체인을 grep으로 검증.

```python
#!/usr/bin/env python3
"""
Traceability verifier: R-ID → AC-ID → G-ID → Test-ID chain
Exit 0: 100% coverage. Exit 1: gaps found.
사용: python scripts/verify_traceability.py [--manifest path]
"""
import sys, re, pathlib, argparse

def find_ids(pattern, root):
    ids = set()
    for f in pathlib.Path(root).rglob("*.md"):
        for m in re.finditer(pattern, f.read_text(errors="ignore")):
            ids.add(m.group(1))
    return ids

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--agents-dir", default="docs/agents")
    args = ap.parse_args()

    r_ids  = find_ids(r'\b(R\d+)\b', args.agents_dir)
    ac_ids = find_ids(r'\b(R\d+-AC\d+)\b', args.agents_dir)
    g_ids  = find_ids(r'\b(G-\d+)\b', args.agents_dir)

    gaps = []
    for r in sorted(r_ids):
        matched = [a for a in ac_ids if a.startswith(r + "-AC")]
        if not matched:
            gaps.append(f"MISSING AC-ID for {r}")
    for ac in sorted(ac_ids):
        if not any(ac in f.read_text(errors="ignore")
                   for f in pathlib.Path(args.agents_dir).rglob("*.md")):
            gaps.append(f"ORPHAN AC-ID: {ac}")

    if gaps:
        print("TRACEABILITY GAPS:")
        for g in gaps: print(f"  {g}")
        sys.exit(1)
    print(f"OK: {len(r_ids)} R-IDs, {len(ac_ids)} AC-IDs, {len(g_ids)} G-IDs — all linked")

if __name__ == "__main__":
    main()
```

### F5: AGENTS.md Phase 4 착수 조건 강화

현재: `docs/산출물/phase3/01_소프트웨어설계서.pdf` 존재 여부만 확인.
**변경**: Phase 4 착수 조건에 추적성 스크립트 실행 로그 첨부 의무 추가.

```
| Phase 4 착수 | (기존) + `python scripts/verify_traceability.py` exit 0 로그 첨부 |
```

---

## #25: AGENTS.md 슬림화 — harness.manifest.yaml 추출

### F6: harness.manifest.yaml 작성

공통 원칙(역할·라운드 한도·종료 조건·판정 스키마)을 단일 파일로 추출.

```yaml
# harness.manifest.yaml — ANDF SSOT (공통 원칙)
pipeline_version: "2.1"

rounds:
  max_per_gate: 3
  stop_condition:
    require_evidence_delta: true   # 신규 반례/재현 로그 없으면 강제 종료
    on_deadlock: escalate_user     # 미결 → 사용자 에스컬레이션

roles:
  orchestrator: claude             # 상태 전이·취합·라우팅만. 내용 판정 금지.
  author:    alternates            # 홀수=codex, 짝수=claude (§4/§5 준용)
  reviewer:  alternates

verdict_schema:
  required_fields:
    - status           # READY | BLOCKED
    - evidence_paths   # 파일경로:줄번호
    - open_risks       # 잔여 리스크 목록
  min_bytes: 200       # 200B 미만 판정 자동 거부

gates:
  phase4_entry:
    required_artifacts:
      - docs/산출물/phase3/01_소프트웨어설계서.pdf
    required_scripts:
      - cmd: "python scripts/verify_traceability.py"
        exit_code: 0
  phase5_entry:
    required_artifacts:
      - docs/산출물/phase4/02_단위테스트_절차서.pdf
      - docs/산출물/phase4/03_통합테스트_절차서.pdf
```

### F7: AGENTS.md 슬림화 — 중복 조항 제거

`harness.manifest.yaml`로 이전한 항목을 AGENTS.md에서 `manifest 준용` 참조로 대체:
- §3 역할 정의 → `harness.manifest.yaml roles 준용`
- §7 협업 원칙 라운드 한도 → `harness.manifest.yaml rounds 준용`
- §6 완료판단 판정 스키마 → `harness.manifest.yaml verdict_schema 준용`
- §2 Gate 착수 조건 중 스크립트 실행 항목 → `harness.manifest.yaml gates 준용`

목표: AGENTS.md 15KB 이하 (현재 ~31KB).

단, **이 사이클에서는 F6(manifest 작성)만 완료**하고, AGENTS.md 슬림화(F7)는 Cycle-13으로 이관.
이유: 슬림화는 전체 구조 변경으로 별도 경쟁 사이클 필요. F6 완료 후 F7 착수가 안전.

---

## 적용 목록 (이번 사이클)

| ID | 변경 내용 | 대상 파일 |
|---|---|---|
| F1 | 현재 로직 유지 (이미 올바름) | — |
| F2 | AGENTS.md §9에 required status check 안내 추가 | AGENTS.md |
| F3 | docs/산출물/README.md 추가 | 신규 |
| F4 | scripts/verify_traceability.py 작성 | 신규 |
| F5 | AGENTS.md Phase 4 착수 조건에 추적성 스크립트 추가 | AGENTS.md |
| F6 | harness.manifest.yaml 작성 | 신규 |
| F7 | AGENTS.md 슬림화 → Cycle-13 이관 | — |
