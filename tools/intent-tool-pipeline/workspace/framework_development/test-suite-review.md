# ITP test suite review decision

On 2026-11-30, the maintainer chose to retain the test audit as documentation only. The suggestions to strengthen 117 test functions and consolidate 29 are recorded for reference. No implementation work is scheduled from this review.

The audit covered ITP's own pytest suite at commit `e090d30` (PR #5). On Linux, pytest collected 730 cases from 373 functions in 26 files. It reported 723 passes and skipped seven Windows-specific cases. The audit assessed each function's assertions. Each input case inherits its function's assessment.

| Finding | Functions | Passed cases | Windows cases skipped |
| --- | ---: | ---: | ---: |
| Keep | 226 | 356 | 2 |
| Strengthen assertions | 117 | 331 | 5 |
| Consider consolidation | 29 | 35 | 0 |
| Consider classifying as a fixture test | 1 | 1 | 0 |

## Findings behind the decision

- **Round extension.** With one additional round approved, the runtime accepted the Boolean `true` in the review and approval documents when each was tested separately. The existing negative case compares `true` with an allowance of two, so it misses the type error at one. The defect was observed at the audited commit. [Continuation tests](../../tests/test_agent_continuation.py)
- **Distribution.** All 20 invalid-input cases still passed when a substitute builder raised the same unrelated `ValueError` for every input. Checking the expected reason would distinguish the failure modes. [Builder tests](../../tests/test_distribution.py)
- **Skill wording.** Rephrasing the module separation rule while preserving its meaning caused an exact-phrase assertion to fail. [Guidance tests](../../tests/test_build_tool_pipeline_skill.py)
- **Lifecycle coverage.** Five control 1.2 wrappers reuse existing round and continuation tests. A shared version parameter could reduce repetition while preserving the distinct control 1.2 executions. The report-derived transition wrapper covers only the `BLOCKED` outcome. [Integration tests](../../tests/test_procedure_integration.py)

The workbook records the rationale and suggested action for each function. Its separate case sheet preserves the pytest result for each input. [Full audit workbook](ITP-test-audit.xlsx)
