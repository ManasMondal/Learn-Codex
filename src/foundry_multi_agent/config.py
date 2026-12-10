"""Environment-based configuration boundary.

This module intentionally validates Azure configuration without creating Azure
clients. Azure AI Foundry connectivity will be added in a later milestone.
"""

from dataclasses import dataclass
import os


@dataclass(frozen=True, slots=True)
class FoundrySettings:
    """Settings required when the application connects to Azure AI Foundry."""

    project_endpoint: str
    model_deployment: str

    @classmethod
    def from_environment(cls) -> "FoundrySettings":
        """Load the minimum Azure AI Foundry settings from environment variables."""
        endpoint = os.environ.get("FOUNDRY_PROJECT_ENDPOINT", "").strip()
        model_deployment = os.environ.get("FOUNDRY_MODEL_DEPLOYMENT", "").strip()
        missing = [
            name
            for name, value in {
                "FOUNDRY_PROJECT_ENDPOINT": endpoint,
                "FOUNDRY_MODEL_DEPLOYMENT": model_deployment,
            }.items()
            if not value
        ]
        if missing:
            joined = ", ".join(missing)
            raise ValueError(f"Missing required Foundry configuration: {joined}")
        return cls(project_endpoint=endpoint, model_deployment=model_deployment)