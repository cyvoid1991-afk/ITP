# Historical Workflow A fixture

`historical_a_finalize.tar.xz` contains a synthetic control 1.2 run generated on
2026-11-29 from commit `223bf8528eca98c7036e319ba12ee8887b38a7d4`, before Workflow A
retired. It contains an intake, two committed Realizer submissions and one
uncommitted assignment. The archive preserves the exact recorded submission,
procedure, audit, transaction and run state bytes.

The pre-retirement test helpers `test_procedure_binding.selected` and
`test_procedure_binding.submitted` created the run and the `brief-v1`,
`brief-v2` and `brief-pending` assignments. The pre-retirement
`finalize_semantic_return` committed the first two submissions.
The archive contains regular files sorted by relative path with normalized tar
ownership, permissions and modification times. The fixture loader recreates
the empty stage directories.

SHA-256 `608913dfeec93cff43f1f380744b5bfa237f601622af3fffa2c4f729e291d38d`
