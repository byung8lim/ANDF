[Author Draft — Cycle-13] 2026-12-25

# 대상 결함

| ID | 결함 | 발견 경위 |
|---|---|---|
| F8 | 한글 깨짐 — build_docs.sh CJK 폰트명 하드코딩, 로컬 환경 미설치 시 PDF 한글 깨짐 | healthpiard Phase 1 PDF 생성 후 사용자 직접 확인 |
| F9 | Gate 승인 요청 시 §9 납품 문서 체크리스트 대조 단계 없음 → Phase 1 산출물 누락 | healthpiard Phase 1 운영 중 결함 |
| ORC-01 | AGENTS.md 22KB > 15KB 슬림화 목표 미달 (Cycle-12 이관) | Cycle-12 Reviewer 판정 |

---

# F8: 한글 깨짐 근본 원인 및 해결방안

## 원인 분석

| 계층 | 원인 |
|---|---|
| 직접 | `build_docs.sh:43` `mainfont="Noto Serif CJK KR"` — CI(ubuntu-latest)에서는 설치됨, 로컬 Windows에서는 미설치 |
| 구조적 | 폰트 미설치 시 pandoc xelatex가 fallback 없이 한글 tofu(□) 출력 |
| 하네스 | 로컬 빌드 환경 가이드 없음; CI 성공 ≠ 로컬 성공 보장 |

## 해결방안

### A. build_docs.sh: 폰트 fallback 체인 추가

```bash
# 폰트 우선순위: Noto Serif CJK KR → Noto Sans CJK KR → UnBatang → 시스템 기본
detect_cjk_font() {
    for f in "Noto Serif CJK KR" "Noto Sans CJK KR" "UnBatang" "NanumGothic"; do
        fc-list | grep -qi "$(echo $f | sed 's/ /./g')" && echo "$f" && return
    done
    echo ""
}
CJK_FONT=$(detect_cjk_font)
if [[ -z "$CJK_FONT" ]]; then
    echo "WARN: no CJK font found — Korean may not render" | tee -a "$LOG_FILE"
    CJK_FONT="Noto Sans CJK KR"  # best-effort
fi
```

pandoc 호출 시:
```bash
-V mainfont="$CJK_FONT" \
-V CJKmainfont="$CJK_FONT" \
```

### B. docs/산출물/README.md: 로컬 한글 PDF 빌드 가이드 추가

```
## 로컬 환경 한글 PDF 빌드 (Windows)
1. pandoc 설치: https://pandoc.org/installing.html
2. MiKTeX 또는 TeX Live 설치 (xelatex 포함)
3. Noto CJK 폰트 설치: https://fonts.google.com/noto/fonts
   - 설치 후 fc-cache -f 실행
4. bash scripts/build_docs.sh
```

### C. CI: 폰트 검증 step 추가

```yaml
- name: Verify CJK font available
  run: fc-list | grep -i "noto.*cjk" | head -3
```

---

# F9: Gate 납품 문서 체크리스트 누락 해결방안

## 원인 분석

| 계층 | 원인 |
|---|---|
| 직접 | AGENTS.md §2 Gate 착수 조건 = 파일 존재 여부만 (`ls` 확인) |
| 구조적 | §9 필수 문서 목록이 주석에만 있고 Gate 차단 조건과 연결 없음 |
| 하네스 | 취합본 → Gate 승인 요청 사이에 납품 문서 완비 검증 단계 없음 |

## 해결방안

### A. AGENTS.md §2 Gate 승인 요청 조건에 납품 문서 체크리스트 추가

```markdown
#### Gate 승인 요청 전 오케스트레이터 필수 확인 (Phase 1~4 공통)
1. `docs/산출물/phaseN/` 파일 목록을 `ls`로 확인
2. §9 필수 납품 문서 전수 대조 (누락 시 Gate 요청 불가)
3. 감사리포트·취합변경사유서가 `docs/산출물/`에 없는지 확인
   → 존재 시 `docs/agents/`로 이동 후 재확인
4. 위 3항 완료 후 아래 완비 확인표를 Gate 보고에 첨부

| 필수 파일 | 존재 | 비고 |
|---|---|---|
| (Phase별 §9 필수 목록) | ✅/❌ | |
| 감사리포트 docs/산출물/ 미존재 | ✅/❌ | |
```

### B. harness.manifest.yaml deliverables 섹션 추가

```yaml
deliverables:
  forbidden_in_산출물:
    - "*감사리포트*"
    - "*변경사유서*"
    - "*취합*"
  violation: block_gate
```

---

# ORC-01: AGENTS.md 슬림화 추가 방안

22KB → 15KB 목표. 현재 7KB 초과.

| 대상 섹션 | 현재 | 압축 방안 | 절감 추정 |
|---|---|---|---|
| §4.1/4.2 필수 포함 항목 | 목록 형식 | 단일 표로 압축 | ~1KB |
| §6 완료 판단 기준 C1~C9 | 5열 표 | 3열(ID·항목·기준)으로 압축, 참조 절 삭제 | ~2KB |
| §8 출처 명시 규칙 | 목록+예시 | harness.manifest.yaml에 citation_rules 항목으로 이관 | ~1.5KB |
| §용어집 | 2개 항목 | 삭제 (harness.manifest.yaml glossary로 이관) | ~1KB |
| 합계 | | | ~5.5KB 절감 |

이관 항목은 harness.manifest.yaml에 `citation_rules`·`glossary` 섹션 신설.
