| B-ID | Decision | Round 3 Evidence |
|---|---|---|
| B1 | Maintain | `06_rebuttal_r3_author.md:10` calls for replacing the logic-design condition, but the proposed edit at lines 11–12 targets the separate file-existence row at `구현_테스트_AGENTS.md:37`. The fix must explicitly update both rows or replace them with one condition. |
| B2 | Accept | Round 3 provides a fresh Claude reviewer session when Codex is unavailable, requires both session IDs in the dispute record, and requires disclosure of the independence limitation before approval. |
| B3 | Accept | Round 3 applies the exceptions directly to the reviewer’s sampling checklist. Declaring no API or no UI at Phase 2 kickoff exempts the corresponding check. Without a declaration, the check remains mandatory. |
| B5 | Maintain | `구현_테스트_AGENTS.md:190` also requires sources for schema design and interface decisions. The proposed C-I8 list omits both. A search can find citation markers, but checking full coverage requires a list of decisions to compare against the citations. |

| Status | Items |
|---|---|
| RESOLVED | B2, B3, B4 |
| STILL BLOCKING | B1, B5 |