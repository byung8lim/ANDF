# docs/산출물 — 납품 문서 디렉터리

이 디렉터리의 `.pdf` 파일은 CI가 자동 생성하는 파생 아티팩트입니다.
`.md` 원본을 수정하면 `build-deliverables.yml` 워크플로가 PDF를 재생성합니다.

## 디렉터리 구조

```
phase0/   — 현황 분석·요구사항 정의·GAP 분석
phase1/   — 기능목표 정의서
phase2/   — 아키텍처·인터페이스·ERD·메뉴 기능 목록
phase3/   — 소프트웨어 설계서 (생략 조건 충족 시 없을 수 있음)
phase4/   — 구현 설계·단위테스트·통합테스트 절차서
phase5/   — 품질검증 결과서
```

## CI 동작 확인

```bash
# 로컬 빌드 테스트 (pandoc + texlive-xetex 필요)
bash scripts/build_docs.sh
# → PASS 건수 출력, exit 0 이면 정상

# 추적성 검증
python scripts/verify_traceability.py
# → "OK: N R-IDs, M AC-IDs, K G-IDs — all linked" exit 0 이면 정상
```

## 주의 사항

- `.pdf` 파일을 직접 git commit 하지 마세요 (`.gitignore`로 차단됨).
- `.md` 원본만 커밋하고 CI에 PDF 생성을 맡기세요.
- GitHub branch protection에서 `build-pdf` status check를 required로 설정하세요.
  (harness.manifest.yaml `ci.required_status_check` 참조)
