[단독 실행 — Author 모드] cycle-02

# ANDF Cycle-02 Author Draft — Changes Summary

## Context
- Cycle-01 consolidated 7 fixes (P1~P7)
- This session added: 프로세스 목록, 상세설계 사이클 구조, audit fixes
- Reviewer must assess: are these changes sufficient? any new gaps?

---

## Changes Made This Session

| ID | File | Change | Maps to |
|---|---|---|---|
| C-01 | 상세설계_AGENTS.md §1.5 | Added Cycle A (module decomp) + Cycle B (function-level) structure | P8: 상세설계 겉핥기 |
| C-02 | 상세설계_AGENTS.md §2.2 | 11-item "코딩 가능" checklist per function | P9: 사이클 통과 기준 부재 |
| C-03 | 상세설계_AGENTS.md §2.2 | 3-strikes escalation → user judgment | P9 |
| C-04 | 기능목표_규격.md §5.2 | 프로세스 목록 양식 추가 (P-시리즈) | P10: 프로세스 목록 부재 |
| C-05 | prompts/phase1_산출물_작성.md §7 | 프로세스 목록 필수 포함 | P10 |
| C-06 | 구현_테스트_AGENTS.md §7.1 | C-I4, C-I5 추가 | Audit #8 |
| C-07 | 상세설계_규격.md §2.5 | 납품문서 목록 + D10 완료조건 | Audit #7 |
| C-08 | prompts/phase2.5_산출물_작성.md | 신규 파일 생성 | Audit #1 |

## Author Assessment: Still Open Issues

| # | Issue | Severity | Author Proposed Fix |
|---|---|---|---|
| O-01 | AGENTS.md §4 does not mention Phase 2.5 cycle structure | Medium | Add 1-line ref to 상세설계_AGENTS.md §1.5 in §4 |
| O-02 | AGENTS.md §5.0.3 refs "§6.2~3" but 구현_테스트_AGENTS.md §6 is completion criteria, not UI checklist | High | Align §6.2~3 numbering in 구현_테스트_AGENTS.md |
| O-03 | No explicit rule that Phase 1 프로세스 목록 is prerequisite for Phase 2 diagram creation | Medium | Add to AGENTS.md §2 착수 선행 산출물 table |
| O-04 | 상세설계_AGENTS.md §1.5 does not specify minimum cycle count for Cycle B | Low | Add: "최소 2회, 무제한 상한" |
