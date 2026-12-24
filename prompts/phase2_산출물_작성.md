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

## 2. 시스템아키텍처 구성도

> draw.io로 작성 — 작성 가이드: `docs/산출물규격/phase2_아키텍처/아키텍처_규격.md` §6.1.1
> 원본: `docs/design/diagrams/arch_system.drawio`

![시스템아키텍처](../../../design/diagrams/arch_system.png)

**구성도 설명**:
[Active/DR 이중화 구조, 보안 존(DMZ/내부망) 구분, 주요 서버·클러스터·저장소 배치 설명]

## 3. 소프트웨어아키텍처 구성도

> draw.io로 작성 — 작성 가이드: `docs/산출물규격/phase2_아키텍처/아키텍처_규격.md` §6.1.2
> 원본: `docs/design/diagrams/arch_software.drawio`

![소프트웨어아키텍처](../../../design/diagrams/arch_software.png)

**구성도 설명**:
[레이어 구조, 주요 모듈 역할, 의존 방향 설명]

## 4. 네트워크 구성도

> draw.io로 작성 — 작성 가이드: `docs/산출물규격/phase2_아키텍처/아키텍처_규격.md` §6.1.3
> 원본: `docs/design/diagrams/arch_network.drawio`

![네트워크구성도](../../../design/diagrams/arch_network.png)

**구성도 설명**:
[존 구분, L2/L3 스위치 계층, 대역폭, 관리망 설명]

## 5. 컴포넌트별 책임 명세
| 컴포넌트 | 책임 | Non-responsibility |
|---|---|---|

## 6. Step-by-Step 데이터 흐름
[단계별 Inputs·Outputs·Storage Path·API·State Transitions]

## 7. 비기능 요구사항
[성능·보안·운영 기준]

## 8. 요구사항 추적 매트릭스
| R-ID | G-ID | 아키텍처 컴포넌트 | 연결 근거 |
|---|---|---|---|

## 9. Out-of-Scope
```

> **draw.io 구성도 작성 선행 조건**: 아키텍처 정의서 PDF 변환 전 3개 구성도(`.drawio` + `.png`)가 `docs/design/diagrams/`에 모두 존재해야 합니다.

---

### 산출물 ② — 인터페이스 정의서

출력 파일: `docs/산출물/phase2/02_인터페이스_정의서.md`

`docs/agents/phase2-아키텍처/api_contract.md`를 기반으로 API별 호출 규격서를 작성합니다.

```markdown
# 인터페이스 정의서

## 1. 문서 정보
- 버전: v1.0 / 작성일: [오늘 날짜] / 작성자: Claude (오케스트레이터)
- 선행 산출물: `docs/agents/phase2-아키텍처/api_contract.md`

## 2. API 목록

| API-ID | Method | Path | 목적 |
|---|---|---|---|
| API-01 | GET | /api/... | ... |

---

## 3. API별 상세 규격

### API-01 — [API명]

#### 3.1 인터페이스 개요
- **목적**: ...
- **제공자**: ...
- **소비자**: ...
- **인증 방식**: Bearer Token / API Key / 없음

#### 3.2 호출 형식
```
Method: GET
URL: /api/v1/...
Content-Type: application/json
Authorization: Bearer {token}
```

#### 3.3 요청 파라미터
| 파라미터명 | 위치 | 타입 | 필수 | 설명 | 예시값 |
|---|---|---|---|---|---|
| id | path | string | ✅ | 리소스 ID | "abc123" |

#### 3.4 응답 규격
| 필드명 | 타입 | 설명 |
|---|---|---|
| code | string | 결과 코드 |
| data | object | 응답 데이터 |

정상 응답 예시:
```json
{
  "code": "SUCCESS",
  "data": { ... }
}
```

#### 3.5 예외 케이스
| HTTP 상태 | 에러코드 | 메시지 | 원인 |
|---|---|---|---|
| 400 | INVALID_PARAM | 파라미터 오류 | 필수 파라미터 누락 |
| 401 | UNAUTHORIZED | 인증 실패 | 토큰 만료 |
| 404 | NOT_FOUND | 리소스 없음 | ID 미존재 |

#### 3.6 호출 예제
```bash
curl -X GET "https://api.example.com/api/v1/..." \
  -H "Authorization: Bearer {token}"
```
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
| D2 | `02_인터페이스_정의서.md` (§6.2 API별 6개 항목 완비) | ✅ / ❌ |
| D3 | `03_ERD_스키마_정의서.md` (§6.3 필수항목 완비) | ✅ / ❌ |
| D4 | `04_메뉴_기능_목록.xlsx` 생성 | ✅ / ❌ |

전항목 ✅ 확인 후 아래 **PDF 변환**을 실행하고, `docs/agents/log.md`에 납품 문서 작성 완료를 기록합니다.

---

## PDF 변환 (필수 — 생략 불가)

```powershell
npx md-to-pdf "docs/산출물/phase2/01_아키텍처_정의서.md"
npx md-to-pdf "docs/산출물/phase2/02_인터페이스_정의서.md"
npx md-to-pdf "docs/산출물/phase2/03_ERD_스키마_정의서.md"
```

| 생성 PDF | 확인 |
|---|---|
| `01_아키텍처_정의서.pdf` | ✅ / ❌ |
| `02_인터페이스_정의서.pdf` | ✅ / ❌ |
| `03_ERD_스키마_정의서.pdf` | ✅ / ❌ |

> `04_메뉴_기능_목록.xlsx`는 XLSX로 PDF 변환 불필요.
> 감사 리포트·변경사유서는 `docs/agents/phase2-아키텍처/`에 에이전트 협업 도구로 별도 작성 (형식 자유, PDF 불필요).
