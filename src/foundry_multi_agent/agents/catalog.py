"""Focused agent role definitions.

These definitions are intentionally framework-neutral at this milestone. Later
we will map each role to one Microsoft Agent Framework implementation instead
of creating all agents at once.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class AgentDefinition:
    """Describes one future agent and the boundary it should own."""

    name: str
    responsibility: str
    status: str = "planned"


AGENT_CATALOG: tuple[AgentDefinition, ...] = (
    AgentDefinition(
        name="coordinator",
        responsibility="Routes a request to the correct specialist and combines results.",
    ),
    AgentDefinition(
        name="researcher",
        responsibility="Collects and summarizes approved information sources.",
    ),
    AgentDefinition(
        name="writer",
        responsibility="Transforms approved research into a user-facing response.",
    ),
)