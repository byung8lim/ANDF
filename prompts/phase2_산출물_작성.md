# Phase 2 — 납품 문서 작성 프롬프트

> **이 파일은 실행용입니다.** Gate 2 승인 후 오케스트레이터가 실행합니다.

---

## 역할 및 임무

당신은 **오케스트레이터(Claude)**입니다. Gate 2 승인된 취합본을 바탕으로 납품 문서를 작성합니다.

**준수 의무:**
- `docs/산출물규격/phase2_아키텍처/아키텍처_규격.md` §6 납품 문서 목록 준수
- `docs/agents/phase2-아키텍처/cycle-NN/04_취합_<orchestrator>.md` 최종 취합본 기반으로 작성
- 결과 보고는 50줄 이내 (초과 시 "이어짐" 표시)

---

## 작성 대상

### 산출물 ① — 아키텍처 정의서

출력 파일: `docs/산출물/phase2/01_아키텍처_정의서.md`

```markdown
# 아키텍처 정의서

## 1. 문서 정보
- 버전: v1.0 / 작성일: [오늘 날짜] / 작성자: Claude (오케스트레이터)
- 선행 산출물: 취합본 `04_취합_<orchestrator>.md`, `docs/산출물/phase1/02_기능목표_정의서.pdf`

## 2. 시스템 컴포넌트 다이어그램
[ASCII 또는 Mermaid 다이어그램]

## 3. 컴포넌트별 책임 명세
| 컴포넌트 | 책임 | Non-responsibility |
|---|---|---|

## 4. Step-by-Step 데이터 흐름
[단계별 Inputs·Outputs·Storage Path·API·State Transitions]

## 5. 비기능 요구사항
[성능·보안·운영 기준]

## 6. 요구사항 추적 매트릭스
| R-ID | G-ID | 아키텍처 컴포넌트 | 연결 근거 |
|---|---|---|---|

## 7. Out-of-Scope
```

---

### 산출물 ② — 인터페이스 정의서 (XLSX)

출력 파일: `docs/산출물/phase2/02_인터페이스_정의서.xlsx`

`docs/agents/phase2-아키텍처/api_contract.md`를 XLSX로 변환합니다.

```
API-ID,Method,Path,RequestFields,ResponseFields,ErrorCodes,Auth
```

---

### 산출물 ③ — ERD 스키마 정의서

출력 파일: `docs/산출물/phase2/03_ERD_스키마_정의서.md`

```markdown
# ERD 스키마 정의서

## 1. 문서 정보
## 2. 엔티티 관계 다이어그램
[Mermaid ERD 또는 ASCII]

## 3. 엔티티별 필드 명세
| 필드명 | 타입 | Nullable | 인덱스/키 | 설명 |
|---|---|---|---|---|

## 4. PK/FK 관계
| 테이블 | FK 필드 | 참조 테이블 | 참조 필드 |
|---|---|---|---|
```

---

### 산출물 ④ — 메뉴 기능 목록 (XLSX)

출력 파일: `docs/산출물/phase2/04_메뉴_기능_목록.xlsx`

```
화면ID,화면명,라우트,주요기능,사용API-ID,와이어프레임경로
```

---

## 완료 조건

| # | 항목 | 충족 여부 |
|---|---|---|
| D1 | `01_아키텍처_정의서.md` (§6.1 필수항목 완비) | ✅ / ❌ |
| D2 | `02_인터페이스_정의서.xlsx` 생성 | ✅ / ❌ |
| D3 | `03_ERD_스키마_정의서.md` (§6.2 필수항목 완비) | ✅ / ❌ |
| D4 | `04_메뉴_기능_목록.xlsx` 생성 | ✅ / ❌ |

전항목 ✅ 확인 후 아래 **PDF 변환**을 실행하고, `docs/agents/log.md`에 납품 문서 작성 완료를 기록합니다.

---

## PDF 변환 (필수 — 생략 불가)

```powershell
npx md-to-pdf "docs/산출물/phase2/01_아키텍처_정의서.md"
npx md-to-pdf "docs/산출물/phase2/03_ERD_스키마_정의서.md"
```

| 생성 PDF | 확인 |
|---|---|
| `01_아키텍처_정의서.pdf` | ✅ / ❌ |
| `03_ERD_스키마_정의서.pdf` | ✅ / ❌ |

> `02_인터페이스_정의서.xlsx`, `04_메뉴_기능_목록.xlsx`는 XLSX로 변환 불필요.
> 감사 리포트·변경사유서는 `docs/agents/phase2-아키텍처/`에 에이전트 협업 도구로 별도 작성 (형식 자유, PDF 불필요).
