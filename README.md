# Foundry Multi-Agent

A staged Python foundation for building a multi-agent application with
**Microsoft Agent Framework** and **Azure AI Foundry**.

> **Current milestone:** project foundation only. The repository contains agent
> roles, configuration boundaries, a local discovery command, and tests. It
> does not yet connect to Azure, create Foundry agents, call a model, or deploy
> resources.

## Planned implementation order

1. **Foundation** — repository structure, settings contract, agent-role catalog.
2. **First agent** — implement one focused Agent Framework agent locally.
3. **Orchestration** — add a coordinator and explicit hand-off contract.
4. **Azure integration** — authenticate with `DefaultAzureCredential` and
   connect the agent implementation to Azure AI Foundry.
5. **Evaluation and observability** — add traces, test datasets, and quality
   gates.
6. **Deployment** — provision and deploy only after the application is ready.

## Repository layout

```text
src/foundry_multi_agent/
  agents/           # Focused agent role definitions and later implementations
  orchestration/    # Routing, hand-offs, and workflow composition
  config.py         # Environment-based configuration boundary
  __main__.py       # Local scaffold/discovery command

tests/              # Fast, dependency-free unit tests
AGENTS.md           # Concise repository instructions for coding agents
docs/agent-context.md # Expanded project context and lifecycle
.agents/skills/     # Project-specific reusable Codex workflows
.codex/hooks.json   # Project-local, read-only session-start context hook
.codex/config.toml  # Project-scoped GitHub MCP (writes require approval)
.codex/hooks/       # Session-start hook script
.codex/             # Codex hook and MCP guidance
.env.example        # Azure Foundry environment-variable contract
```

## Codex context, skills, hooks, MCP

- `AGENTS.md` is the automatically discovered, concise repository guidance.
  See `docs/agent-context.md` for the longer context-engineering model.
- `.agents/skills/foundry-agent-workflow/SKILL.md` is a reusable workflow for
  adding one focused Microsoft Agent Framework agent.
- `.codex/hooks.json` registers a read-only session-start context hook. Review
  and trust the hook from Codex's hook review UI/command before it runs.
- `.codex/config.toml` adds project-scoped GitHub MCP for repositories; reads
  are available, writes require approval. See `docs/mcp.md` for token setup.
  Codex MCP is separate from runtime agent tools built with Agent Framework.

## Prerequisites

- Python 3.11+
- An Azure subscription and Azure AI Foundry project are **not needed yet** for
  the current local scaffold.
- Azure Developer CLI (`azd`) will be needed before Azure provisioning or
  deployment work.

## Local quick start (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m foundry_multi_agent
python -m unittest discover -s tests -v
```

Expected local output lists the intentionally small set of agent roles planned
for the first workflow.

## When we begin Azure AI Foundry integration

Install the integration dependencies:

```powershell
python -m pip install -e ".[foundry]"
```

Copy `.env.example` to `.env` and fill in only the values required by the
chosen Azure authentication approach. Prefer Microsoft Entra ID with
`DefaultAzureCredential`; do not put secrets in source files.

The first implementation task should be: **build one focused agent locally,
with a single input/output contract and unit tests, before adding a coordinator
or other agents.**



