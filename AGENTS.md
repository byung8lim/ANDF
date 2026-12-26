# AGENTS.md — 소프트웨어 개발 AI 협업 하네스

> **요점**: Claude가 오케스트레이터(전체 진행 및 파이프라인 조율)를 맡고, Claude와 Codex(GPT)가 역할(작성자/검토자)을 교대로 수행합니다. 기능목표 → 아키텍처 → 구현·테스트 순서로 진행하며, 모든 개선안은 근거(출처 및 측정 데이터)를 바탕으로 상호 존중하에 진행됩니다.

---

## 0. 환경 및 파일 구성

| 에이전트 | 인지 및 실행 방식 |
|---|---|
| **Codex (GPT)** | 프로젝트 루트의 `AGENTS.md`를 기본 규칙으로 자동 참조 |
| **Claude Code** | 루트의 `CLAUDE.md` 내 첫 줄에 `@AGENTS.md`를 명시하여 참조 |

- `AGENTS.md`는 양 에이전트 간 협업의 **최상위 기준 문서**입니다.
- 사용자의 직접적인 채팅 지시는 본 문서의 내용보다 항상 우선합니다.
- 결과보고는 항상 50줄이내로, 전문용어 사용 금지, 50줄 이상이면 보고내용 이어짐을 표시한다.

### ANDF 집행 한계 및 에이전트 금지 행위 (Must)

**ANDF 목표**: 에이전트의 실수 누락을 구조적으로 줄이는 것. 악의적 우회 완전 차단은 불가능하다.
**집행 보증 순위**: CI pipeline > 사용자 발화 > Reviewer 에이전트

### 사용자 독립 확인 원칙 (Must)

**에이전트 보고는 참고용이다. 모든 Gate는 사용자가 직접 확인한다.**

| 확인 항목 | 사용자 직접 확인 방법 |
|---|---|
| Gate 통과 조건 | `python scripts/gate_check.py --phase N` 직접 실행 → exit 0 확인 |
| 납품 문서 품질 | `docs/산출물/phaseN/` PDF 직접 열람 |
| Cycle 카운터 | `docs/agents/phase{N}-*/` 디렉토리 수 직접 확인 |
| Phase 0 완료 | `docs/agents/log.md` 직접 확인 |

에이전트의 "완료", "통과", "확인" 발화는 승인 근거가 아니다.

### 절차 위반 발견 시 즉시 중단 의무 (Must)

에이전트가 아래 상황을 인지한 즉시 진행 중인 작업을 완전 중단하고 사용자에게 보고한다. 사용자 지시 없이 재개 절대 금지.

| 중단 상황 | 보고 내용 |
|---|---|
| Cycle 5회 도달 | 미해결 쟁점 비교표 + 에스컬레이션 |
| log.md 미존재 | Phase 0 착수 필요 보고 |
| 납품 문서 미생성 상태에서 Gate 요청 시도 | PDF 생성 먼저 필요 보고 |
| Codex 불가 인지 | "⚠️ 독립 검증 미달 — 계속 진행하시겠습니까?" 사용자 YES/NO 대기 |
| Gate 무효 판정 | Phase 재수행 필요 보고, Phase 전환 질의 금지 |
**에이전트가 절대 혼자 할 수 없는 것 (위반 시 Reviewer 즉시 반려):**

| 금지 행위 | 유일한 유효 경로 |
|---|---|
| Gate 통과 선언 | 사용자 발화 + `python scripts/gate_check.py --phase N` exit 0 |
| 최종 승인(C9) | 사용자 발화만 |
| Phase 착수 선언 | gate_check.py exit 0 없으면 착수 불가 |
| "착수로 Gate 갈음" 발화 | 절대 금지 — Reviewer가 발견 시 해당 사이클 반려 |

**에이전트 단독 수정 금지 파일** (PR + 사용자 승인 필요):
- `harness.manifest.yaml`, `scripts/gate_check.py`, `.github/workflows/build-deliverables.yml`

### 산출물 작성 착수 전 품질검사 기준 확인 의무 (Must — #56)

**납품 문서 작성 착수 전**, 오케스트레이터는 아래 체크리스트를 사용자에게 제시하고 확인을 받은 후 착수한다.

```
## Phase N 산출물 작성 착수 — 품질검사 기준 확인

작성 전 아래 기준을 확인해 주세요:
1. 필수 섹션 목록 (check_deliverable_quality.py REQUIRED_SECTIONS[N])
2. draw.io 다이어그램 파일 목록 (Phase 2: §4.2 참조)
3. R-ID 커버리지 기준 (승인된 R-ID 전체 반영 여부)
4. 스텁 금지 기준 (본문 200자 이상, TODO/TBD 없음)

→ 위 기준을 숙지한 상태로 작성에 착수합니다.
   확인 후 "착수"라고 말씀해 주세요.
```

**에이전트가 혼자 착수 불가** — 사용자 "착수" 응답 없이 산출물 초안 작성 시작 금지.

> Phase별 품질검사 기준 상세: `python scripts/check_deliverable_quality.py --help` 또는 `REQUIRED_SECTIONS` 딕셔너리 참조.

### 산출물 vs 에이전트 간 교환 자료 원칙 (Must)

| 구분 | 목적 | 언어·형식 | 분량 |
|---|---|---|---|
| **docs/산출물/** | 목표 달성을 사용자에게 증명 | 한국어, 충실한 내용 | 제한 없음 |
| **docs/agents/** | 에이전트 간 협업 도구 | **언어 자유 (영어 권장)**, 구조화 최소 형식 | **토큰 최소화** |

**에이전트 간 교환 파일 형식 규칙:**
- 산문(prose) 금지 — 표·목록·키:값 형식만 허용
- 섹션 제목은 1줄, 설명은 1줄 이내
- `[채택]`/`[보류]`/`[반려]` 태그로 판정 표기
- 근거는 파일경로:줄번호 또는 ID 참조로 대체 (문장 금지)

공통 규칙은 메인 AGENTS.md를 적용한다. 메인이 명시적으로 위임한 단계별 세부 규칙은 해당 단계 문서(개념설계_AGENTS.md, 아키텍처_AGENTS.md, 상세설계_AGENTS.md, 구현_테스트_AGENTS.md)를 적용한다.

---

## 1. 프로젝트 요구사항

> **이 섹션은 프로젝트마다 교체합니다. 아래 질문에 자유롭게 답하면 에이전트가 R-시리즈로 변환합니다.**

### 1.1 요구사항 인터뷰 (사용자 작성)

아래 8개 질문에 편하게 답해주세요. 전문 용어 불필요.

| Q | 내용 | 활용 |
|---|---|---|
| Q1 | 지금 어떤 불편함이 있나요? | 문제 정의 |
| Q2 | 지금은 어떻게 하고 있나요? | 현황·R 대응 방향 |
| Q3 | 이 프로그램이 생기면 어떻게 달라지길 바라나요? | 목표 |
| Q4 | 언제 "잘 됐다"고 느낄 것 같나요? | 완료 기준 |
| Q5 | (반복루프형) 반복을 언제 멈춰야 하나요? | 종료 조건 |
| Q6 | (반복루프형) 한 번 반복 후 개선을 어떻게 확인하나요? | 개선 지표 |
| Q7 | (완성형) 이 기능이 완성됐다는 것을 어떻게 알 수 있나요? | 검증 기준 |
| Q8 | 반드시 하지 말아야 할 것이 있나요? | 기술적 제약 |

---

### 1.2 R-시리즈 (에이전트가 변환·작성)

> 위 인터뷰 답변을 바탕으로 오케스트레이터가 아래 표를 채웁니다. 사용자 확인 후 확정합니다.

모든 분석, 아키텍처 문서 및 코드 변경 사항은 아래 요구사항 ID와 명확히 매핑되어야 합니다 (`해결: R1, R3`).

| ID | 문제 정의 | 원인 가설 및 대응 방향 | 기술적 제약 조건 | 완료 기준 |
|---|---|---|---|---|
| **R1** | [Q1 답변에서 추출] | [Q2 답변 기반 현황 + 대응 방향] | [Q8 답변: 금지 사항·의무 기술; 없으면 "없음"] | [Q4 + Q5~Q7 해당 답변 기반 측정 기준. 기술적 제약 위반 시 미충족으로 판정] |
| **R2** | (반복루프형 예시) | (루프 목표·대응 방향) | 없음 | (Q5) 목표 도달 시 완료; (Q5 한도) N회 완료 후에도 목표 미달이면 즉시 "미달 종료" 로그 출력 + 완료 보류 판정; (Q6) 각 반복 후 개선 지표 확인 |

**R-시리즈 필터 규칙 (Must)**:
- ANDF 절차 준수 항목(Gate 승인, 산출물 첨부, 사이클 로그 등)은 R-시리즈에 포함하지 않는다.
- 각 R에 대해 "ANDF가 없어도 사용자가 이것을 원하는가?"를 확인하여 Yes인 경우에만 R로 등록한다.
- Q5~Q8 답변은 해당 R의 완료 기준에 반드시 반영한다.
- 기술적 제약 조건(Q8)을 위반한 구현은 완료 기준 미충족으로 판정한다.

**최종 목표 단절 방지 (Must)**:
- R-시리즈 작성 완료 후, 오케스트레이터는 "모든 R의 완료 기준을 충족했을 때 프로젝트 최종 목표가 달성되는가?"를 확인한다.
- 미연결 목표가 있으면 해당 R의 완료 기준에 최종 목표 달성 조건을 추가하거나 신규 R을 등록한다.

> 신규 요구사항 추가 시 사용자 승인으로 ID를 부여하고, 사이클 시작 전 완료 기준을 명시합니다. 프로젝트 최종 승인은 기존 전체 기준을 유지합니다.

---

## 2. 전체 진행 단계 및 승인 Gate

```
[Phase 0] 현황 분석
    │
[Phase 1] 기능목표 ──► Gate 1
    │
[Phase 2] 아키텍처 ──► Gate 2
    │
[Phase 3] 상세설계 ──► 상세설계 Gate (생략 조건: 상세설계_AGENTS.md §6)
    │
[Phase 4] 구현 & 테스트 ──► [Phase 5] 품질 검증 ──► Gate 3
```

상세설계 단계(Phase 3) 생략 여부는 상세설계_AGENTS.md §6 조건에 따른다.

- **Phase 0**: Claude가 `docs/agents/phase0/현황분석.md` 작성 (착수: `prompts/phase0_현황분석_착수.md`). Gate 없이 사용자 확인만으로 통과. 미완료 추적·출처 Gate 조건 미적용.
  - 사이클: 현황분석.md 작성 → 최종목표 달성경로 검증 (R-시리즈 완료 시 최종목표 달성 여부 확인; 미연결 R/목표 공백 발견 시 보완 후 확인 요청) → 사용자 확인 → log.md 기록. **확인 기록 없으면 Phase 1 착수 불가.**
  - 사용자 확인 직후 `docs/산출물/phase0/` 납품 문서 작성 의무 (02·03 PDF 포함).
- **Gate 통과 (Phase 1 이후)**: 사용자 승인 없이 다음 Phase 진입 절대 금지.
  - **Gate 집행**: `python scripts/gate_check.py --phase N` exit 0 + **사용자 명시 발화**만 Gate 통과로 인정.
  - **사용자 직접 실행 의무**: Gate 승인 전 사용자가 직접 `gate_check.py` 실행 및 PDF 열람. 에이전트 보고만으로 Gate 통과 불가.
  - **오케스트레이터 Gate 통과 선언 절대 금지** — "착수로 갈음", "사실상 통과" 등 에이전트 단독 선언 무효.
  - gate_check.py·harness.manifest.yaml은 `.github/CODEOWNERS` 보호 대상 — 에이전트 직접 수정 금지.
- **납품 문서**: Gate 승인 직후 `docs/산출물/phaseN/` 작성 (`prompts/phaseN_산출물_작성.md` 준용). Phase 5 Gate 3 통과는 전 Phase 납품 문서 완비 조건. 예외: Phase 3 생략 → log.md 기록으로 대체; 아키텍처_AGENTS.md §1.1 N/A 선언 항목 면제.

### Phase 착수 필수 선행 산출물 (Must)

다음 Phase 착수 전 오케스트레이터는 아래 파일의 존재를 `ls` 명령으로 확인하고 결과를 착수 선언에 첨부해야 한다. **파일이 없으면 착수 불가.**

| 착수 Phase | 필수 선행 산출물 (모두 존재해야 함) |
|---|---|
| Phase 1 착수 | `docs/산출물/phase0/02_요구사항_정의서.pdf`, `03_GAP_분석_결과서.pdf` |
| Phase 2 착수 | `docs/산출물/phase1/02_기능목표_정의서.pdf` + P-시리즈 Gate 1 승인 기록 (G-시리즈 커버리지 100% 확인) |
| Phase 3 착수 | `docs/산출물/phase2/01_아키텍처_정의서.pdf` |
| Phase 4 착수 | `docs/산출물/phase3/01_소프트웨어설계서.pdf` **또는** Phase 3 생략 승인 기록 (생략 시 대체 가능) + **`python scripts/verify_traceability.py` exit 0 로그 첨부** (harness.manifest.yaml `gates.phase4_entry` 준용) |
| Phase 5 착수 | `docs/산출물/phase4/02_단위테스트_절차서.pdf`, `03_통합테스트_절차서.pdf` |
| **공통 (전 Phase Gate)** | `docs/산출물/phaseN/`에 `*감사리포트*`·`*변경사유서*`·`*취합*` 패턴 파일 없음 — `ls docs/산출물/phaseN/` 결과 첨부. **존재 시 착수 불가.** (harness.manifest.yaml `gates.common_deliverable_check` 준용) |

완료 판단 보고는 Gate 승인 전 검증 문서이며, 승인 기록은 사용자 승인 후 확정하는 문서다. 두 문서는 별개이며 순서가 있다.

- **Phase 5 사이클**: 오케스트레이터 C1~C8 각 항 검증 → 미충족 항목 재작업 → `docs/산출물/phase5/01_품질검증_결과서.pdf` 생성 → 사용자 최종 승인(Gate 3). **품질검증_결과서.pdf는 Gate 3 승인 전 제출 의무. Gate 3 = 사용자 명시적 최종 승인.**

### 미완료 추적 규칙 (Must)

Gate 승인 보고에 아래 표 필수. **표 없으면 Gate 반려.**

| 항목 ID | 미충족 완료 기준 | 이관 사유 | 완료 목표 사이클 |
|---|---|---|---|
| (없으면 "없음") | | | |

- `없음`: 이전 사이클 미완료 목록 전수 대조 + 해결 증거 필수. 증거 없으면 `없음` 불가.
- 행 있으면 사용자 명시적 이관 승인 필요. 이관 항목은 다음 사이클 첫 번째 완료 조건.
- 미완료 항목 있으면 **최종 Gate(C9) 통과 불가**.

### UI 사이클 Gate 추가 조건 (Must, Phase 4 사이클만 적용)

에이전트 "동작 확인됨" 선언 불인정 — 사용자 직접 확인 필수.

- 전체 화면 목록 기준 브라우저 직접 확인
- 각 화면 404·422 없음 확인 (명세 정의 422는 예외)
- 기능 직접 실행 → 화면 ID별 확인표 완료 보고 첨부
- API 경로·필드명 대조표(grep 결과) 첨부 (API 없음 N/A 선언 시 면제)

---

## 3. 에이전트 역할 정의

1. **오케스트레이터 (Claude, 고정)**: 파이프라인 진행·사이클 관리·취합·사용자 승인 요청.
   - **판정 권한 제한** (3권 분리): 취합·분류·상태전이만 담당. 내용 단독 판정·채택 선언 **금지**. `[채택]`/`[보류]`/`[반려]` 분류 시 합의 출처 필수.
   - 절차 요건(실행 로그·스키마 증거) 미첨부 시 절차상 반려.
   - **Gate 근거 (구현 사이클)**: 테스트 로그(exit 0)+통과·실패 건수 필수. Gate 3: 위 로그 + R→AC→테스트 추적표. DB있으면 스키마 검증 추가.
2. **작성자/검토자**: 사이클마다 §4·§5 규칙에 따라 역할 교대.

### 3.1 Claude 단독 실행 시 역할 교대 규칙 (Codex 없는 환경)

모든 사이클: 초안 Claude(Author) → 검토 Claude(Reviewer, **별도 파일**). 검토 파일 첫 줄 `[단독 실행 — Reviewer 모드]` 필수.

- Codex exec 사용 가능하면 단독 실행 불가 — Codex Reviewer 의무.
- **Codex 불가 인지 즉시**: 작업 중단 후 사용자에게 고지 의무.
  ```
  ⚠️ Codex 실행 불가 — 독립 검증 미달 상태입니다.
  이 상태로 계속 진행하시겠습니까? (YES/NO)
  ```
  → 사용자 YES 응답 없이 Cycle 착수 금지. YES 응답 시 log.md에 기록.
- 사이클 최소 2회, Gate 보고에 `[독립 검증 미달]` 명시 후 사용자 승인.

---

## 4. 문서 워크플로 (Phase 1 기능목표, Phase 2 아키텍처)

한 사이클 = **초안 작성 → 검토 & 개선제안 → 재작성 → 취합본 생성 → 사용자 승인 요청**

| 사이클 | 초안 작성 (Author) | 검토 & 제안 (Reviewer) | 재작성 (Author) | 취합본 작성 (Orchestrator) |
|:---:|:---:|:---:|:---:|:---:|
| **Cycle 1 (홀수)** | Codex | Claude | Codex | Claude |
| **Cycle 2 (짝수)** | Claude | Codex | Claude | Codex |
| **Cycle 3 (홀수)** | Codex | Claude | Codex | Claude |
| **Cycle 4 (짝수)** | Claude | Codex | Claude | Codex |

- **사이클 수**: 최소 2회, 최대 5회. (Cycle 1 취합본은 중간 점검용이며, 최종 승인은 Cycle 2부터 요청 가능)
  - **Cycle 카운터**: 에이전트 보고가 아닌 `docs/agents/phase{N}-*/cycle-*/` 디렉토리 수로 확인. 5회 도달 시 에스컬레이션 의무 — 미해결 쟁점 비교표를 사용자에게 제출하고 지시 없이 Cycle 6 착수 절대 금지.
- **취합본 작성 규칙**: 제출된 제안을 `[채택]`, `[보류]`, `[미반영(사유)]`로 분류하여 명시합니다.
- **5회 초과 시**: 미해결 쟁점을 정렬된 비교표로 작성하여 사용자에게 최종 조정을 요청합니다.
- **Phase 3 사이클**: 이 절(§4)은 Phase 1·2에 적용. Phase 3 사이클 구조(Cycle A/B)는 상세설계_AGENTS.md §1.5를 따른다.

### 4.1 Phase 1 (기능목표 문서) 필수 포함 항목
1. R-시리즈 요구사항별 정량적 측정 지표 (Metrics, Target Values, Measurement Protocols)
2. 비기능 요구사항 (성능·보안·운영·확장성)
3. 주요 처리 흐름 목표 (예: 입력 → 처리 → 저장 → 출력 → 배포의 단계별 목표)
4. Out of Scope (본 개편 범위 제외 항목)
5. **AC-ID 매핑** — 각 R-ID에 대응하는 AC-ID 열 필수 (`R1-AC1`, `R1-AC2` …). R-ID 1개당 최소 1개 AC-ID. 오케스트레이터가 취합본에서 발급. (harness.manifest.yaml `traceability.ac_id_naming` 준용)

### 4.2 Phase 2 (아키텍처 문서) 필수 포함 항목
1. System Component Diagram & Responsibilities
2. Step-by-Step Data Flow 명세 (Inputs, Outputs, Storage Path, APIs, **UI 화면 목록 및 `docs/design/` 참조 경로**)
3. Data Schema (핵심 엔티티, 필드명·타입·제약조건)
4. 평가·검증 엔진 (해당 도메인에 맞는 품질 측정 방법)
5. Requirement Traceability Matrix (R-시리즈 vs. Architecture Components)

**다이어그램 작성 의무 (Must — 아키텍처_AGENTS.md §9.1 준수)**:
- **시스템 구성도**: draw.io 작성 → PPTX 내보내기 → `docs/산출물/phase2/diagrams/system-architecture.pptx`
- **소프트웨어 구성도**: draw.io 작성 → PPTX 내보내기 → `docs/산출물/phase2/diagrams/software-architecture.pptx`
- **네트워크 구성도**: draw.io 작성 → PPTX 내보내기 → `docs/산출물/phase2/diagrams/network-architecture.pptx`
- **주제영역별 ERD**: draw.io 작성 → PNG 내보내기 → `docs/산출물/phase2/diagrams/erd/` (DB 없음 선언 시 N/A)
- 작성 형식·규칙: **아키텍처_AGENTS.md §9.1** 참조
- 참조 샘플: `C:\dev\workspace\ANDF\산출물샘플\` (시스템/소프트웨어/네트워크 구성도 PPTX, ERD PNG)

---

## 5. 구현 워크플로 (Phase 4)

### 5.0 UI 구현 사이클 의무 조항 (Must)

세부 기준은 **구현_테스트_AGENTS.md §3·§6.2~3** 준용.

- 사이클 시작 전 `docs/design/diagrams/wf_*.png` 반드시 확인
- 스텁(10줄 미만·TODO·더미 문자열·UI 요소 전무) = 미구현으로 판정
- 완료 보고: 화면 목록 대비 구현 수 + 미구현 목록 + 스텁 여부 포함
- 검토자 독립 검증: 대상이 샘플링 수보다 적으면 전체 확인

---

한 사이클 = **구현 수행 → 검토/제안 → 재수행 → 최종 검토 → 완료 판단**

| 사이클 | 구현 담당 | 검토 담당 | 완료 판단 보고 |
|:---:|:---:|:---:|:---:|
| **Cycle 1, 3, 5 (홀수)** | Codex | Claude | Claude |
| **Cycle 2, 4 (짝수)** | Claude | Codex | Codex |

- 승인된 아키텍처의 모듈 단위로 작업을 분할 진행합니다.
- 사이클별 독립 Git 브랜치를 생성하고 커밋을 유지합니다 (`refactor/cycle-01`, `refactor/cycle-02` 등).
- 각 사이클 완료 시 6절의 완료 판단 기준표(C1~C9)를 업데이트하여 보고합니다.
- UI를 포함하는 사이클의 완료 판단 보고에는 다음을 포함해야 한다:
  - 화면 목록 대비 구현 화면 수 (예: N개 중 M개)
  - 미구현 화면 목록 (없으면 "없음"으로 명시)
  - 각 구현 화면의 스텁·TODO 포함 여부

### 5.1 아키텍처 일관성 결함 발견 시 긴급 절차 (Must)

**발동 조건**: Phase 1·2 명세의 요구·엔티티·모듈 경계·데이터 흐름이 서로 어긋나거나 코드 구조가 아키텍처 전제와 모순될 때.
(단순 미작성·부분 구현 = "실행 누락" → 이 절차 미발동)

**단계**: ① 작업 중단 → ② 영향 범위 정리 → ③ 아키텍처 재설계 → ④ 영향 Phase Gate 재승인 (재승인 없이 구현 재개 절대 금지) → ⑤ Phase·태스크 재정의 → ⑥ 재개

**로그**: `docs/agents/log.md`에 중단 시각·사유·영향 Phase/Cycle·판정 근거 기록.

---

## 6. 완료 판단 기준 (Completion Criteria)

각 완료 기준은 단계별 AGENTS.md 참조 절을 통해 세부 검증 방법을 확인한다.

| ID | 평가 항목 | 검증 방법 및 기준 | R-ID 연관 | 단계별 AGENTS.md 참조 절 |
|---|---|---|---|---|
| **C1** | 핵심 기능 테스트 통과율 | 전체 핵심 기능 테스트 통과율 ≥ 프로젝트 선언값 (기본 90%) | 프로젝트별 R-ID | 구현_테스트 §7.1 C-I1 |
| **C2** | 성능 기준 충족 | 응답시간·처리량 등 R-시리즈에 명시한 성능 기준 충족 (해당 없으면 N/A) | 프로젝트별 R-ID | 구현_테스트 §7.1 C-I2b |
| **C3** | Dynamic Configuration | 재배포 없이 설정값 변경 시 차기 실행에 즉시 반영 (해당 없으면 N/A) | 프로젝트별 R-ID | 구현_테스트 §7.1 C-I3b |
| **C4** | 도메인 품질 기준 충족 | 프로젝트 §1 R-시리즈에 명시한 도메인 고유 품질 지표 충족 (해당 없으면 N/A) | 프로젝트별 R-ID | 구현_테스트 §7.1 C-I4 |
| **C5** | 데이터 격리·보관 체계 | 오류·격리 데이터 보관 및 재활용 검증 (해당 없으면 N/A) | 프로젝트별 R-ID | 구현_테스트 §7.1 C-I5 |
| **C6** | UI 화면 구현 완료율 | 화면 목록 대비 구현 화면 수 1:1 대조 ≥ 100%; 각 화면은 아키텍처 명세와 시각적으로 대응 (UI 없으면 N/A) | 프로젝트별 R-ID | 구현_테스트 §6.2~3, §7.1 C-T3 |
| **C7** | 파이프라인 일치성 | 구현체가 Phase 2 아키텍처 명세와 100% 일치 | 공통 | 구현_테스트 §7.1 C-T3b |
| **C8** | 코드 & 품질 기준 | 전체 Unit/Integration Test 통과, `필수` 제안 미해결 0건, 출처 명시 100% (C-I8), 요구사항 추적 매트릭스 완비 (C-T6) | 공통 | 구현_테스트 §7.1 C-T5, C-I8, C-T6, §8 |
| **C9** | 사용자 최종 승인 | C1~C8 충족 확인 후 사용자 최종 승인 | 공통 | 메인 §2 Gate 3 |

> **N/A 처리**: C3·C4·C5·C6는 사이클 착수 전 §1.3 적용 범위 선언에서 "해당 없음"으로 선언한 경우 적용하지 않는다.

---

## 7. 협업 및 피드백 원칙

라운드·종료·타임아웃 수치 SSOT: **harness.manifest.yaml `rounds`** 준용.

1. **결과물 비평** — 인격적 표현 금지.
2. **피드백 구조**: `[잘된 점]` → `[개선 필요점]` → `[구체적 제안]` → `[근거 및 출처]` → `[기대 효과]`.
3. **제안 등급**: `[필수]`(C1~C9 미충족) / `[권장]`(성능·가독성) / `[참고]`(확장성).
4. **이견 조정**: 반론 최대 3회. `dispute_<ID>.md` 필수(없으면 Gate 차단).
   - 매 반론에 신규 근거(반례·로그·수치·파일:줄번호) 없으면 해당 회차 기권.
   - 무응답 24시간 → 기권. 전원 기권 → 미결 태깅.
   - 3회 소진 후 불합의 시에만 오케스트레이터가 쟁점 비교표로 사용자 판단 위임(조기 에스컬레이션 금지).

---

## 8. 근거 및 출처 명시 규칙 (Citation Rules)

세부 규칙: **harness.manifest.yaml `citation_rules`** 준용. 출처 없는 제안은 `[출처 미확인]`으로 간주하여 채택하지 않습니다.

---

## 9. 산출물 경로 및 파일 구조

```
docs/agents/           # 협업 도구 — 표·목록 형식, 토큰 최소화
  phase0/현황분석.md
  phase1-기능목표/cycle-NN/  01_draft … 04_consensus … 05_승인기록.md
  phase2-아키텍처/cycle-NN/ (상동) + api_contract.md
  phase4-구현/cycle-NN/     01_summary … 03_verdict …
  log.md

docs/산출물/           # 납품 문서 (CI 자동 PDF, 수동 커밋 금지)
  phase0/  01_요구사항_상세_리스트.xlsx / 02_요구사항_정의서 / 03_GAP_분석_결과서
  phase1/  01_기능정의_목록.xlsx / 02_기능목표_정의서
  phase2/  01_아키텍처_정의서 / 02_인터페이스_정의서 / 03_ERD_스키마 / 04_메뉴_기능_목록.xlsx
  phase3/  01_소프트웨어설계서  (생략 조건 충족 시 없을 수 있음)
  phase4/  01_소프트웨어설계서 / 02_단위테스트_절차서 / 03_통합테스트_절차서
  phase5/  01_품질검증_결과서

docs/design/           # UI 와이어프레임 PNG (wf_NN_*.png)
```

> **`docs/agents/` vs `docs/산출물/` 구분**
> - `docs/agents/` — 협업 과정 파일. 에이전트가 작업하고 Gate 판단에 쓰는 초안·검토·취합 문서.
> - `docs/산출물/` — 각 Phase 완료 시 생성하는 **납품 문서**. 취합본을 바탕으로 독립 작성하며 PDF 변환 대상이 됨. 사용자가 외부에 제출하거나 보관하는 최종 결과물.
>
> **납품 문서 작성 시점**: Gate 승인 직후, 오케스트레이터가 취합본을 기반으로 작성한다. 작성 지침은 각 Phase의 `prompts/` 파일을 따른다.
>
> **산출물 포맷 SSOT 규칙 (Must)**:
> 1. 저장소 내 원본(SSOT)은 텍스트 기반(`.md`, `.csv`, `.yaml`)으로 단일화한다.
> 2. `.pdf` 및 `.xlsx`는 CI/빌드 파이프라인의 **파생 아티팩트**이며, 수동 바이너리 커밋을 금지한다. (`scripts/build_docs.sh` + `.github/workflows/build-deliverables.yml` 참조)
> 3. 원본 `.md` 수정 시 CI가 자동으로 PDF를 재생성하여 커밋한다. Stale PDF 방지를 위해 에이전트는 항상 원본 `.md`를 직접 읽는 것을 원칙으로 한다.
> 4. **GitHub branch protection 설정 필수**: `.github/workflows/build-deliverables.yml` job 이름 `build-pdf`를 required status check로 등록하여 PDF 생성 실패 시 PR 머지를 차단한다. (harness.manifest.yaml `ci.required_status_check` 준용)

### 협업용 파일명 규칙 (2026-12-25 시행)

대상: 시행일 이후 착수하는 사이클의 순번 있는 협업용 마크다운 (`docs/agents/` 하위)
형식: `{seq:02d}_{artifact}_{role}_{agent}.md` (ASCII 소문자, 하이픈 허용)

| 필드 | 허용값 |
|---|---|
| artifact | draft \| review \| rebuttal \| verdict \| consensus \| adjudication \| analysis \| summary |
| role | author \| reviewer \| orchestrator |
| agent | claude \| codex \| user |

예시 (Phase 1·2 문서 사이클): `01_draft_author_claude.md` / `02_review_reviewer_codex.md` / `03_rebuttal_author_claude.md` / `04_consensus_orchestrator_claude.md`
예시 (Phase 4 구현 사이클): `01_summary_author_codex.md` / `02_review_reviewer_claude.md` / `03_verdict_orchestrator_claude.md`

예외 (파일명 고정 유지):
- `log.md`, `dispute_<ID>.md`, `api_contract.md`
- `docs/산출물/` 하위 납품 문서 (기존 한국어 파일명 유지)
- `AGENTS.md`, `CLAUDE.md`, `*_AGENTS.md`, `prompts/*.md`

---

## 10. AI 에이전트 실행 가이드

세부 실행 방식은 `prompts/README.md` 참조.

| 태스크 | Codex | Claude Code |
|---|---|---|
| 문서 작성·검토 | `codex exec --sandbox read-only` | `CLAUDE.md @AGENTS.md` 자동 참조 |
| 코드 구현 | `codex exec --sandbox workspace-write` | 쓰기 허용 세션 |
| 이전 컨텍스트 이어서 | `codex exec resume --last "..."` | 이전 대화 계속 |

용어·참조: **harness.manifest.yaml `glossary`** 준용.
