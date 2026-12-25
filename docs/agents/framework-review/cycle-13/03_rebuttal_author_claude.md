[Author Rebuttal — Cycle-13 Round 1] 2026-12-25

# 필수 지적 채택 현황

| 지적 ID | 채택여부 | 반영 내용 |
|---|---|---|
| R8-1 | [채택] | `detect_cjk_font()` 삭제 → 환경변수 외부화 방식으로 교체 |
| R8-2 | [채택] | CI/로컬 분리 접근 채택 |
| R8-3 | [채택] | README.md 가이드 → 루트 README.md 또는 CLAUDE.md에 추가 (docs/산출물/README.md 제외) |
| R9-1 | [채택] | "확인" → "착수 불가 조건"으로 격상, grep 결과 첨부 의무화 |
| R9-2 | [채택] | harness.manifest.yaml `common_deliverable_check` Gate 조건 연결 |
| R9-3 | [채택] | Phase 착수 필수 선행 산출물 표에 공통 행 추가 |
| R0-1 | [채택] | §6 "단계별 AGENTS.md 참조 절" 열 유지 |
| R0-2 | [채택 조건부] | §8 harness 이관 + AGENTS.md 참조 1줄 추가 |
| R0-3 | [채택 조건부] | 용어집 → harness.manifest.yaml glossary 이관 |

---

# 최종 해결방안 (확정)

## F8: build_docs.sh 환경변수 외부화

```bash
# 로컬 override: export ANDF_CJK_FONT="맑은 고딕"
# CI: 환경변수 미설정 → Noto Serif CJK KR (CI에서 apt 설치됨)
CJK_FONT="${ANDF_CJK_FONT:-Noto Serif CJK KR}"

pandoc "$md" \
    --pdf-engine=xelatex \
    -V geometry:margin=2cm \
    -V mainfont="$CJK_FONT" \
    -V CJKmainfont="$CJK_FONT" \
    -V fontsize=11pt \
    --toc \
    -o "$pdf"
```

**루트 README.md에 로컬 빌드 가이드 추가** (docs/산출물/README.md 미수정):

```markdown
### 로컬 한글 PDF 빌드 (Windows)
- pandoc + MiKTeX(xelatex) 설치 필요
- 한글 폰트 설치 후: `export ANDF_CJK_FONT="맑은 고딕"` 또는 `"HY신명조"` 설정
- `bash scripts/build_docs.sh` 실행
```

## F9: AGENTS.md §2 + harness.manifest.yaml 개정

### AGENTS.md §2 "Phase 착수 필수 선행 산출물" 표에 공통 행 추가:

```
| 공통 (전 Phase Gate) | `docs/산출물/phaseN/`에 `*감사리포트*`, `*변경사유서*`, `*취합*` 패턴 파일 없음 — `ls docs/산출물/phaseN/ \| grep -E "감사리포트|변경사유서|취합"` 결과 빈 값 첨부. **존재 시 착수 불가.** | |
```

### harness.manifest.yaml 추가:

```yaml
gates:
  common_deliverable_check:
    forbidden_in: "docs/산출물/"
    patterns:
      - "*감사리포트*"
      - "*변경사유서*"
      - "*취합*"
    on_violation: block_gate
    check_cmd: "ls docs/산출물/phaseN/ | grep -E '감사리포트|변경사유서|취합' && exit 1 || exit 0"
```

## ORC-01: AGENTS.md 슬림화 (§8 이관 + 용어집 삭제)

§8 본문 삭제 → 1줄 대체:
```
출처 명시 규칙: **harness.manifest.yaml `citation_rules`** 준용.
```

harness.manifest.yaml에 추가:
```yaml
citation_rules:
  required_per_proposal: 1
  accepted_sources: [official_docs, peer_reviewed, project_data, oss_repo]
  format: "[문서명](URL) - 확인일: YYYY-MM-DD"
  unverified_tag: "[출처 미확인]"

glossary:
  AGENTS_md: "Multi-agent 협업 규칙 및 개발 컨텍스트 정의 표준 문서"
  confident_learning: "Label Noise 탐지·정화 통계적 확률 기법 (arxiv:1911.00068)"
```

예상 절감: §8(~1.5KB) + 용어집(~1KB) = ~2.5KB → 22KB → ~19.5KB (목표 15KB까지 ~4.5KB 잔여, Cycle-14 이관)
