import os
import unittest

from foundry_multi_agent.agents.catalog import AGENT_CATALOG
from foundry_multi_agent.config import FoundrySettings


class AgentCatalogTests(unittest.TestCase):
    def test_agent_names_are_unique(self) -> None:
        names = [agent.name for agent in AGENT_CATALOG]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(names, ["coordinator", "researcher", "writer"])

    def test_foundry_settings_reject_missing_environment(self) -> None:
        previous_endpoint = os.environ.pop("FOUNDRY_PROJECT_ENDPOINT", None)
        previous_deployment = os.environ.pop("FOUNDRY_MODEL_DEPLOYMENT", None)
        try:
            with self.assertRaisesRegex(ValueError, "FOUNDRY_PROJECT_ENDPOINT"):
                FoundrySettings.from_environment()
        finally:
            if previous_endpoint is not None:
                os.environ["FOUNDRY_PROJECT_ENDPOINT"] = previous_endpoint
            if previous_deployment is not None:
                os.environ["FOUNDRY_MODEL_DEPLOYMENT"] = previous_deployment


if __name__ == "__main__":
    unittest.main()