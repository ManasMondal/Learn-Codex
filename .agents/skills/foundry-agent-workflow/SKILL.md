---
name: foundry-agent-workflow
description: Use when designing or implementing a focused Python agent with Microsoft Agent Framework for this Azure AI Foundry project. Covers contracts, local testability, security boundaries, implementation sequence, and verification. Not for provisioning or deploying Azure resources.
---

# Foundry Agent Workflow

Use this workflow for one agent capability at a time.

1. Read root `AGENTS.md`, `docs/agent-context.md`, and the relevant source,
   tests, and project dependency definitions.
2. Confirm the business use case, user outcome, input/output schema, allowed
   tools/data, trust boundaries, and acceptance criteria. Ask if a missing
   decision materially changes the design; otherwise document a conservative
   assumption.
3. Check current Microsoft Agent Framework and Azure AI Foundry documentation
   before choosing APIs or dependency pins. Do not rely on stale SDK examples.
4. Propose a small plan naming files, tests, validation commands, and risks.
   Keep the change local and avoid cloud/resource creation unless separately
   requested and approved.
5. Implement one focused agent. Prefer the framework's supported primitives;
   do not create custom agent loops or a multi-agent coordinator prematurely.
6. Keep model/provider construction behind a small seam so contract and
   behavior tests can run without Azure credentials or network access.
7. Validate inputs and outputs, bound tool effects, and treat prompts, retrieved
   content, and tool results as untrusted. Do not expose secrets in prompts or
   logs. Require explicit approval for external side effects.
8. Add/update deterministic unit tests; keep model-quality evaluations separate
   from ordinary unit tests and clearly mark any live integration test.
9. Run focused tests and applicable lint/type/build checks. Report exact
   commands and results, changed files, assumptions, and remaining risks.

This skill describes the workflow, not a specific business agent. Do not infer
that the planned `researcher`, `writer`, or `coordinator` roles are implemented.
