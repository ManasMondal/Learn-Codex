"""Safe, read-only Codex SessionStart hook for this repository."""


def main() -> None:
    # SessionStart treats plain text on stdout as additional developer context.
    # Keep this static and short; never print environment variables or secrets.
    print(
        "Workspace: Python multi-agent foundation using Microsoft Agent "
        "Framework and planned Azure AI Foundry integration. Current milestone "
        "is local-only: do not assume Azure connectivity, deployed agents, or "
        "container services exist. Follow AGENTS.md and docs/agent-context.md."
    )


if __name__ == "__main__":
    main()
