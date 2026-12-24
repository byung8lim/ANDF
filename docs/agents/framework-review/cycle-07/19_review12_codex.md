| ID | verdict | reason |
|---|---|---|
| Build-Cmd | REJECT | §1.3의 선언을 C-I3에서 직접 참조하므로 어떤 명령을 실행할지 명확합니다. 다만 §1.3의 예시인 `python -m pytest --collect-only`는 테스트 목록만 수집하므로, 빌드 없이도 C-I3을 통과할 수 있습니다. |
| final | NOT READY | §1.3에서 테스트 수집 예시를 제거하고, 빌드 단계가 없으면 `없음`으로 선언하도록 예시를 맞추면 됩니다. |