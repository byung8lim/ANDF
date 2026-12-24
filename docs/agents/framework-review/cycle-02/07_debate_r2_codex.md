| F-ID | Round | Author Position | Reviewer Decision (Accept/Maintain) | New Evidence (if Maintain) |
|---|---|---|---|---|
| F-03 | 2 | Revise C1, C2, C3, C6, and C7. Keep C4 and C5 as written. Set the C1 pass threshold at 90%. | Maintain | `docs/agents/framework-review/cycle-02/06_rebuttal_r2_author.md:11` makes 90% a fixed threshold. `AGENTS.md:262` uses 90% as the default and requires the project’s declared threshold when one exists. A 92% pass rate would satisfy the proposal even if the project requires 95%. |
| F-04 | 2 | Include the P-series list in Gate 1 approval and require 100% process-to-component mapping at Gate 2. | Accept | |
| F-06 | 2 | Cover every actual flow, exception, and edge case. Allow “not applicable” when the runtime rules out an exception, and require independent review of each declaration. | Maintain | `docs/agents/framework-review/cycle-02/06_rebuttal_r2_author.md:37` cites Python type annotations as a runtime guarantee. A local check passed `'text'` to a parameter annotated `int` and returned `text` without raising an exception. The annotation alone cannot justify “not applicable.” |

| Status | Items |
|---|---|
| RESOLVED | F-04 |
| STILL UNRESOLVED | F-03, F-06 |