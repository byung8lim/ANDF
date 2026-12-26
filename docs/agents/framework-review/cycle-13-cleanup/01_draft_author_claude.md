[Author Draft — Cycle-13-cleanup] 2026-12-26

# Target: #36 docs/산출물/ 오염 정리

## 오염 현황

| 오염 파일 | 올바른 위치 |
|---|---|
| docs/산출물/phase1/03_기능목표_감사리포트.md | docs/agents/phase1-기능목표/ |
| docs/산출물/phase1/03_기능목표_감사리포트.pdf | 삭제 (CI 재생성) |
| docs/산출물/phase1/04_취합_변경사유서.md | docs/agents/phase1-기능목표/ |
| docs/산출물/phase1/04_취합_변경사유서.pdf | 삭제 (CI 재생성 불필요 — agents/ 대상 아님) |
| docs/산출물/phase2/05_아키텍처_감사리포트.md | docs/agents/phase2-아키텍처/ |
| docs/산출물/phase2/05_아키텍처_감사리포트.pdf | 삭제 |
| docs/산출물/phase2/06_취합_변경사유서.md | docs/agents/phase2-아키텍처/ |
| docs/산출물/phase2/06_취합_변경사유서.pdf | 삭제 |

## 해결방안

### A. 파일 정리
- MD: git mv → docs/agents/
- PDF: git rm (CI에서 산출물 대상만 재생성; agents/ 파일은 PDF 불필요)

### B. build_docs.sh 방어 로직
금지 패턴 파일 발견 시 경고 + skip:
```bash
if echo "$md" | grep -qE "감사리포트|변경사유서|취합"; then
    echo "WARN: $md 는 docs/agents/ 위치여야 함 — skip" | tee -a "$LOG_FILE"
    continue
fi
```

### C. scripts/check_deliverable_pollution.py
- docs/산출물/ 하위 금지 패턴 검색
- 발견 시 목록 출력 + exit 1
- CI step으로 추가

### D. CI step 추가
build-deliverables.yml에:
```yaml
- name: Check deliverable pollution
  run: python scripts/check_deliverable_pollution.py
```
