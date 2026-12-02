# Current framework
- Runtime/project root: `tools/intent-tool-pipeline/`; interpreter: repository-root `.venv/`.
- [Repository common rules](../../../AGENTS.md)
- [Tool rules](../AGENTS.md)
- [Review intent before build intake](../../../.agents/skills/intent-tool-pipeline/SKILL.md)
- [Authority](governance/Root_Autonomy_Instruction_v0.3.md)
- [Delegation](governance/Root_Delegation_and_Delta_Procedure_v0.3.md)
- [Task boundary](governance/Task_Delegation_Contract_Template_v0.3.md)
- [Current workflow and intake routes](workflows.md)
- [Artifact contract and templates](contracts/README.md)
- [Control plane](../pipeline_control/README.md)
- [Local delivery checks and intake contract](../../../.agents/skills/minor-tool-revision/references/local-delivery.md)
- [Source provenance](provenance.md)
- [Pipeline history](../CHANGELOG.md) and [repository history](../../../CHANGELOG.md)

**New runs default to control `1.2`** with registry-owned assignments and bound
results. The initializer accepts explicit `1.1` and `1.0` selectors. Preserve
recorded selectors, receipts and round history. See the
[run setup and recovery procedure](contracts/agent-rollout.md).
