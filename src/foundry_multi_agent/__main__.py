"""Entry point for the local project foundation."""

from .agents.catalog import AGENT_CATALOG


def main() -> None:
    """Display the planned agent boundaries without contacting Azure."""
    print("Foundry Multi-Agent: local project foundation")
    print("Azure connectivity: not configured or invoked in this milestone.\n")
    print("Planned agent roles:")
    for agent in AGENT_CATALOG:
        print(f"- {agent.name} [{agent.status}]: {agent.responsibility}")


if __name__ == "__main__":
    main()