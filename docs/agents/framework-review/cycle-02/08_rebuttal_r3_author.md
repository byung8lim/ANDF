[Author Rebuttal — Round 3] cycle-02 Unresolved: F-03, F-06

## F-03 — C1 임계값 고정 문제

**Codex 근거**: 06_rebuttal_r2_author.md:11 에서 90% 고정 → 프로젝트 선언값 95% 초과 시 오통과.
AGENTS.md:262 "기본 90%, 프로젝트 선언값 우선" 조항 존재.

**Author 수용**: Codex 지적 정확함. 90% 고정이 아니라 "프로젝트 §1 R-시리즈에 선언한 값, 미선언 시 90%"로 명시해야 함.

**Author 수정안 (R3)**:
- C1 체크 항목: "핵심기능 테스트 통과율 ≥ 프로젝트 §1 선언값 (미선언 시 90%)"
- 구현_테스트_AGENTS.md §7.1 C-I1 행에 위 문구 반영
- **근거**: AGENTS.md:262(C1 정의 "기본 90%"), 구현_테스트_AGENTS.md:170(C-I1 현행)

**이 수정으로 F-03의 C1 쟁점 해소됨. C2·C3·C6·C7도 동일 원칙 적용.**

---

## F-06 — Python type annotation 런타임 보장 여부

**Codex 근거**: 로컬 테스트에서 `int` 타입 파라미터에 `'text'` 전달 시 예외 없이 통과 → annotation은 런타임 보장 아님.
Evidence: 06_rebuttal_r2_author.md:37

**Author 수용**: Codex 반증 타당. CPython은 런타임에 type annotation 강제하지 않음 (PEP 484).
단, Author는 "런타임 보장"을 "언어 명세상 불가능한 경우"로 범위를 좁혀 재제안:

**Author 수정안 (R3)**:
"해당 없음" 허용 조건을 다음 2가지로 한정:
1. **언어 명세상 불가능**: 예) 순수 함수에 부작용 예외 조건 — 애초에 외부 상태 없으므로 I/O 오류 발생 불가
2. **아키텍처 계약으로 사전 차단**: 예) 호출 전 단계에서 이미 검증 완료되어 이 함수에 도달 시 해당 조건은 존재 불가

Python type annotation 같은 "관례적 보장"은 "해당 없음" 불가.
모든 "해당 없음" 선언은 위 2가지 중 하나에 해당함을 Reviewer가 파일경로:줄번호로 확인.

**근거**: PEP 484 (Python type hints are not enforced at runtime), 상세설계_AGENTS.md:117–119
