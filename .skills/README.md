# ATP Protocol Skills

This repo bundles repo-local skills for ATP-aware agents.

## Available Skills

- [atp-architect/SKILL.md](./atp-architect/SKILL.md): generate normal-granularity ATP plans with commit-sized execution nodes.
- [atp-micro-architect/SKILL.md](./atp-micro-architect/SKILL.md): generate independently verifiable fresh-context ATP micro-nodes.
- [atp-local-librarian/SKILL.md](./atp-local-librarian/SKILL.md): operate a local `.atp.json` plan without MCP by using the bundled Python CLI for activation, claim, read, complete, release, decompose, and ATP v1.4 future-patch flows.
- [atp-sol-orchestrator/SKILL.md](./atp-sol-orchestrator/SKILL.md): orchestrate ATP execution with Sol as the sole scheduler, judge, integrator, and delivery owner and one indivisible node per fresh Luna runner.

The architect skills produce plans; the local librarian owns file-based ATP state mutations; and the Sol skill governs execution and acceptance. The bundle does not include a hosted runner or agent runtime.

## Canonical Protocol Files

- [../README.md](../README.md)
- [../atp_schema.json](../atp_schema.json)
- [../prompts/atp_business_architect_prompt.md](../prompts/atp_business_architect_prompt.md)
- [../prompts/atp_decomposer_prompt.md](../prompts/atp_decomposer_prompt.md)
- [../prompts/atp_executor_prompt.md](../prompts/atp_executor_prompt.md)
- [../prompts/atp_refiner_prompt.md](../prompts/atp_refiner_prompt.md)
