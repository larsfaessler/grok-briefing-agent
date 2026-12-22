import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from grok_briefing.agent import briefing, summarize
from grok_briefing.client import GrokAPIError, GrokClient


class FakeClient(GrokClient):
    def __init__(self):
        super().__init__(api_key="test")
        self.seen = []

    def chat(self, messages, temperature=0.4):
        self.seen.append(messages)
        return "## TL;DR\nFake brief."


class AgentTests(unittest.TestCase):
    def test_briefing_includes_topic_and_audience(self):
        client = FakeClient()
        result = briefing(client, "AI agents in retail", audience="retail executives")
        self.assertIn("Fake brief", result)
        user_message = client.seen[0][1]["content"]
        self.assertIn("AI agents in retail", user_message)
        self.assertIn("retail executives", user_message)

    def test_summarize_passes_document_text(self):
        client = FakeClient()
        summarize(client, "Quarterly results were strong.")
        self.assertIn("Quarterly results", client.seen[0][1]["content"])

    def test_from_env_requires_api_key(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(GrokAPIError):
                GrokClient.from_env()

    def test_from_env_reads_model_override(self):
        env = {"XAI_API_KEY": "xai-test", "XAI_MODEL": "grok-4.3"}
        with patch.dict(os.environ, env, clear=True):
            client = GrokClient.from_env()
        self.assertEqual(client.model, "grok-4.3")


if __name__ == "__main__":
    unittest.main()
