[Author: Claude — Cycle-09 Remaining Gap Fix Draft]

## Target Issues

| Gap | Action | File | Location |
|---|---|---|---|
| G1 #7 structural enforcement | Add Gate 1 checklist item: "최종목표 달성경로 검증 결과 첨부" | 개념설계_AGENTS.md | G10 (new row after G9) + §6 체크리스트 |
| G2 healthpiard R9 removal | Remove R9 from R-시리즈 (ANDF 절차 항목) + update phase1 deliverable | healthpiard 02_기능목표_정의서.md | §5 R-시리즈 추적표 + §6 R9 규격 대조표 섹션 |

---

## Fix F1: 개념설계_AGENTS.md Gate 1 — G10 추가

Gate 1 체크리스트 표 (G9 다음 행):

```
| G10 | **최종목표 달성경로 검증 결과 첨부** | Phase 0 현황분석.md의 "최종 목표 달성경로 검증" 섹션(H7) 결과가 Gate 1 완료 판단 보고에 첨부됨. "미연결 R = 0건" OR "미연결 R 처리 계획 명시" 확인. 없으면 Gate 1 반려 |
```

§6 검토자 체크리스트에도 추가:
```
[ ] Phase 0 최종목표 달성경로 검증(H7) 결과가 첨부됐는가? → 없으면 [필수] 지적
[ ] 미연결 R이 있는 경우 처리 계획이 명시됐는가? → 없으면 [필수] 지적
```

---

## Fix F2: healthpiard R9 제거

현재 상태:
- docs/산출물/phase1/02_기능목표_정의서.md §5 추적표: R9 = "단계별 산출물 누락 → 프로세스 개선(ANDF §0 반영 완료)"
- docs/산출물/phase1/02_기능목표_정의서.md §6: "R9 규격 대조표" 섹션 존재

판단:
- R9 = "ANDF 절차 준수 항목" → 새 §1.2 필터 규칙("ANDF가 없어도 사용자가 원하는가?") 적용 → NO → R-시리즈 제외 대상
- §6 R9 규격 대조표는 Phase 0 산출물 현황 추적 목적으로 유용 → R9 행 삭제 후 "Phase 0 산출물 현황" 섹션으로 독립 유지

조치:
1. §5 추적표에서 R9 행 삭제
2. §6 섹션명: "R9 규격 대조표" → "Phase 산출물 현황 대조표" (내용 유지, R9 레이블만 제거)
3. §1 G-시리즈 표 주석에서 "R9" 참조 제거 (있는 경우)
4. PDF 재생성
