[Author Draft — Cycle-15] 2026-12-26
Agent: Claude Sonnet 4.6

# 목표: 산출물 품질 검수 자동화 + 반자동화

## 현재 헛점

gate_check.py는 파일 존재만 확인 → 빈 파일·스텁·엉터리 내용도 통과

---

## 해결 방안

### A. 자동 검수 (gate_check.py --check-content)

scripts/check_deliverable_quality.py 신규 작성.
gate_check.py가 선행 산출물 확인 후 이 스크립트를 호출.

#### A-1. 스텁 감지

| 조건 | 판정 |
|---|---|
| 파일 50줄 미만 | STUB |
| `TODO`, `TBD`, `[작성 예정]`, `###` 단독 헤딩만 | STUB |
| 본문 텍스트 100자 미만 | STUB |

#### A-2. 필수 섹션 검수 (Phase별)

| Phase | 필수 섹션 패턴 |
|---|---|
| Phase 0 산출물 | `R\d+`, `완료 기준`, `현황` |
| Phase 1 산출물 | `R\d+-AC\d+`, `완료 기준`, `측정 지표` |
| Phase 2 산출물 | `R\d+-AC\d+`, `컴포넌트`, `데이터 흐름` |
| Phase 4 산출물 | `테스트`, `통과율`, `exit` |

#### A-3. R-ID 커버리지

docs/agents/ 에서 수집한 R-ID 목록 vs 산출물 내 언급 R-ID 대조.
미언급 R-ID → ERROR.

#### A-4. TODO/미완성 감지

```python
STUB_PATTERNS = [
    re.compile(r'\bTODO\b', re.I),
    re.compile(r'\bTBD\b', re.I),
    re.compile(r'\[작성 예정\]'),
    re.compile(r'\[미작성\]'),
    re.compile(r'^\s*#{1,3}\s*$', re.M),  # 빈 헤딩
]
```

---

### B. 반자동 검수 (AI 보조)

scripts/ai_review_deliverable.py 신규 작성.
Claude API를 호출해서 산출물과 R-시리즈를 대조하고 GAP 리포트 생성.

```
python scripts/ai_review_deliverable.py \
  --deliverable docs/산출물/phase1/02_기능목표_정의서.md \
  --requirements docs/agents/phase0/현황분석.md \
  --phase 1
```

출력: `docs/agents/phaseN/quality_review.md` (구조화된 GAP 리포트)

#### B-1. AI 검수 프롬프트 구조

```
[시스템] 너는 ANDF 품질 검수 에이전트다.
[입력1] R-시리즈 요구사항: {requirements}
[입력2] 산출물: {deliverable}
[질문]
1. 모든 R-ID가 산출물에서 다뤄졌는가? 미반영 R-ID 목록을 출력하라.
2. 각 R-ID의 완료 기준이 측정 가능하게 명시됐는가?
3. 스텁·미작성 섹션이 있는가?
[출력 형식] JSON: {r_coverage: [], gaps: [], stubs: [], verdict: PASS|FAIL}
```

#### B-2. CI 연동

- Phase Gate에서 AI 검수는 선택(--ai-review 플래그)
- 로컬: `python scripts/ai_review_deliverable.py ...`
- CI: ANTHROPIC_API_KEY secret 필요 → 없으면 SKIP (경고만)

---

## gate_check.py 변경

```python
# 선행 산출물 확인 후 품질 검수 추가
if args.check_content:
    quality_errors = check_deliverable_quality(required_files, args.phase)
    errors.extend(quality_errors)
```

기본값: `--check-content` OFF (기존 동작 유지)
CI: Phase 4/5 Gate에서 `--check-content` ON

---

## 파일 구조

```
scripts/
  check_deliverable_quality.py   # 자동 검수 (스텁·섹션·R-ID)
  ai_review_deliverable.py       # 반자동 검수 (Claude API)
```

## 해결: F1, F2, F6
