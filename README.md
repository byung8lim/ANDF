# ANDF — Agent Native Developing Framework

Claude + Codex(GPT) 두 AI 에이전트가 역할을 나눠 소프트웨어를 함께 개발하는 협업 프레임워크입니다.
요구사항 분석부터 설계·구현·테스트까지 전 단계를 단계별 Gate로 관리하며, 허구 보고와 미완료 누락을 구조적으로 방지합니다.

---

## 디렉토리 구조

```
AI-개발지침/
├── AGENTS.md                        ← 최상위 협업 규칙 (Claude·Codex 공통 기준)
├── CLAUDE.md                        ← Claude Code 세션 참조 파일 (프로젝트별 수정)
├── 개념설계_AGENTS.md               ← Phase 0·1 가이드
├── 아키텍처_AGENTS.md               ← Phase 2 가이드
├── 상세설계_AGENTS.md               ← Phase 2.5 가이드
├── 구현_테스트_AGENTS.md            ← Phase 3·4 가이드
├── docs/
│   └── 산출물규격/                  ← Phase별 산출물 작성 규격·체크리스트
│       ├── README.md
│       ├── phase0_현황분석/
│       ├── phase1_기능목표/
│       ├── phase2_아키텍처/
│       ├── phase2.5_상세설계/
│       └── phase3_구현테스트/
└── prompts/
    ├── README.md                    ← 프롬프트 명명 규칙·실행 방법
    └── templates/                   ← Codex 실행용 프롬프트 템플릿
        ├── phase1_기능목표_작성.md
        ├── phase2_아키텍처_작성.md
        └── phase3_구현_착수.md
```

---

## 핵심 개념

### 두 AI의 역할 분담

| 에이전트 | 고정 역할 | 교대 역할 |
|---|---|---|
| **Claude** | 오케스트레이터 (전체 진행·조율) | 작성자 ↔ 검토자 (짝수 사이클) |
| **Codex** | — | 작성자 ↔ 검토자 (홀수 사이클) |

홀수 사이클은 Codex가 초안을 쓰고 Claude가 검토합니다.
짝수 사이클은 Claude가 초안을 쓰고 Codex가 검토합니다.
역할을 교대하면 같은 사람이 작성·검토를 겸하는 오류를 막습니다.

### 전체 진행 흐름

```
[Phase 0] 현황 분석
    │
[Phase 1] 기능목표 ──► Gate 1 (사용자 승인)
    │
[Phase 2] 아키텍처 ──► Gate 2 (사용자 승인)
    │
[Phase 2.5] 상세설계 ──► 상세설계 Gate  ※ 소규모 프로젝트는 생략 가능
    │
[Phase 3] 구현 & 테스트 ──► Gate 3 (사용자 최종 승인)
```

**Gate 원칙**: 사용자 승인 없이 다음 Phase 진입 절대 금지.

### 품질 보증 메커니즘

- **미완료 추적 표**: Gate 승인 요청마다 미완료 항목 표를 첨부해야 하며, 표가 없으면 Gate 승인 요청 자체를 반려합니다.
- **근거 허구성 차단**: 모든 기술적 제안에 공식 출처(문서 URL 또는 파일 경로)를 명시해야 합니다. 출처 없는 제안은 채택하지 않습니다.
- **독립 검증**: 검토자는 작성자의 보고를 그대로 믿지 않고 파일을 직접 열어 확인합니다.

---

## 새 프로젝트에 적용하는 방법

### 1단계: 하네스 복사

이 디렉토리 전체를 새 프로젝트 루트에 복사합니다.

```bash
cp -r C:/dev/workspace/AI-개발지침/* C:/dev/workspace/[내-프로젝트]/
```

### 2단계: CLAUDE.md 수정

`CLAUDE.md`를 열어 아래 두 줄을 프로젝트에 맞게 교체합니다.

```
- 로컬 경로: `[프로젝트 로컬 경로]`
- 원격 저장소: `[GitHub 저장소 URL]`
```

### 3단계: AGENTS.md §1 요구사항 작성

`AGENTS.md`를 열어 §1의 R-시리즈 테이블을 채웁니다.

```markdown
| ID  | 문제 정의                  | 원인 가설 및 대응 방향 | 비고 및 기술 지표 |
|-----|--------------------------|-------------------|----------------|
| R1  | 로그인 응답이 3초 이상 걸림  | DB 쿼리 미최적화     | 응답시간 ≤ 1초  |
| R2  | 배포 후 환경별 설정 적용 불가 | 하드코딩된 설정값    | 무중단 설정 변경 |
```

**작성 팁**: 문제 ID는 R1, R2, R3… 순서로 부여합니다. 모든 코드·문서 변경 사항은 이 ID와 매핑해야 합니다 (`해결: R1, R3`).

### 4단계: Phase 0 착수

Claude Code 세션에서 아래를 입력합니다.

```
Phase 0 현황 분석을 시작해줘
```

Claude가 `docs/agents/phase0/현황분석.md`를 생성하고 사용자 확인을 요청합니다.

---

## 단계별 가이드 요약

| 파일 | 담당 Phase | 주요 내용 |
|---|---|---|
| `개념설계_AGENTS.md` | Phase 0·1 | 현황 분석 방법, 기능 목표 작성 규칙, Gate 1 조건 |
| `아키텍처_AGENTS.md` | Phase 2 | 컴포넌트 다이어그램, API 계약, Gate 2 조건 |
| `상세설계_AGENTS.md` | Phase 2.5 | 화면 목록, API 명세, 생략 조건 |
| `구현_테스트_AGENTS.md` | Phase 3·4 | 구현 체크리스트, 완료 기준 C1~C9, Gate 3 조건 |

---

## 산출물 규격

`docs/산출물규격/` 디렉토리에 각 Phase별 산출물 필수 항목과 작성 체크리스트가 있습니다.
새로운 산출물을 작성하기 전에 해당 규격 파일을 먼저 확인하세요.

| 규격 파일 | 대상 산출물 |
|---|---|
| `phase0_현황분석/현황분석_규격.md` | 현황분석.md |
| `phase1_기능목표/기능목표_규격.md` | 기능목표_정의서.md |
| `phase2_아키텍처/아키텍처_규격.md` | 아키텍처_정의서.md, api_contract.md |
| `phase2.5_상세설계/상세설계_규격.md` | 상세설계서.md |
| `phase3_구현테스트/구현테스트_규격.md` | 완료판단.md, 테스트결과.md |

---

## Codex 프롬프트 사용법

`prompts/templates/` 에 Codex 실행용 프롬프트 템플릿이 있습니다.
대괄호 `[...]` 항목을 채운 뒤 Codex에 전달합니다.

```bash
# 예시: Phase 1 기능목표 초안 작성
codex exec --sandbox read-only \
  -o docs/agents/phase1-기능목표/cycle-01/01_초안_codex.md \
  - < prompts/templates/phase1_기능목표_작성.md
```

실행 환경별 명령어 차이는 `prompts/README.md`를 참조하세요.

---

## 완료 기준 (C1~C9)

| ID | 기준 | 적용 |
|---|---|---|
| C1 | 핵심 기능 테스트 통과율 ≥ 선언값 (기본 90%) | 전 프로젝트 |
| C2 | 성능 기준 충족 (R-시리즈 명시 기준) | 전 프로젝트 |
| C3 | 런타임 설정 변경 즉시 반영 | 해당 시 적용 |
| C4 | 도메인 품질 기준 충족 (R-시리즈 품질 지표) | 전 프로젝트 |
| C5 | 데이터 격리·보관 체계 | 해당 시 적용 |
| C6 | UI 화면 구현 완료율 ≥ 100% | UI 포함 시 적용 |
| C7 | 파이프라인 구현체가 아키텍처 명세와 100% 일치 | 전 프로젝트 |
| C8 | 전체 테스트 통과, 필수 제안 미해결 0건, 출처 명시 100% | 전 프로젝트 |
| C9 | 사용자 최종 승인 | 전 프로젝트 |

C3·C5·C6는 프로젝트 특성에 따라 N/A 처리 가능합니다.

---

## 로컬 한글 PDF 빌드

CI(GitHub Actions)는 `Noto Serif CJK KR` 폰트를 자동 설치합니다.
로컬(Windows/Mac)에서 한글이 깨질 경우:

1. pandoc 설치: https://pandoc.org/installing.html
2. xelatex 설치: MiKTeX(Windows) 또는 TeX Live
3. 한글 폰트 설치 후 환경변수 설정:
   ```bash
   export ANDF_CJK_FONT="맑은 고딕"      # Windows
   # export ANDF_CJK_FONT="Apple SD Gothic Neo"  # macOS
   ```
4. `bash scripts/build_docs.sh` 실행

사용 가능한 폰트명 확인: `fc-list | grep -i korean` (Linux/Mac) 또는 Windows 폰트 설정

---

## 참고 링크

- [AGENTS.md 표준](https://agents.md/) — 멀티 에이전트 협업 규칙 문서 표준
- [Cleanlab (Confident Learning)](https://arxiv.org/abs/1911.00068) — 레이블 노이즈 탐지 기법
- 단계별 가이드 상세: 각 `*_AGENTS.md` 파일 참조
