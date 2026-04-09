import json
from pathlib import Path
import unittest

from orchestrator.orchestrator import Orchestrator


class TestOrchestrator(unittest.TestCase):
    def setUp(self):
        self.project_root = Path(__file__).resolve().parents[1]
        self.output_path = self.project_root / "outputs" / "final_output.json"
        if self.output_path.exists():
            self.output_path.unlink()

    def tearDown(self):
        if self.output_path.exists():
            self.output_path.unlink()

    def test_run_writes_final_output_json(self):
        orchestrator = Orchestrator()
        result = orchestrator.run()

        self.assertTrue(self.output_path.exists())
        self.assertEqual(Path(result["output_file"]), self.output_path)

        with self.output_path.open("r", encoding="utf-8") as file:
            saved_output = json.load(file)

        self.assertIn("decision", saved_output)
        self.assertIn("rationale", saved_output)
        self.assertIn("risks", saved_output)
        self.assertIsInstance(saved_output["risks"], list)
        self.assertIn("action_plan", saved_output)
        self.assertIn("communication_plan", saved_output)
        self.assertIn("confidence_score", saved_output)
        self.assertIn("timestamp", saved_output)
        self.assertIn("support", saved_output)
        self.assertEqual(saved_output["decision"], result["final_output"]["decision"])


if __name__ == "__main__":
    unittest.main()
