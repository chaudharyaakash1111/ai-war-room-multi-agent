import unittest

from agents.pm_agent import PMAgent


class TestPMAgent(unittest.TestCase):
    def setUp(self):
        self.agent = PMAgent()

    def test_rollback_when_crash_rate_is_high(self):
        data_output = {
            "metrics_summary": {"max_crash_rate": 0.08},
            "anomalies": [{"date": "2026-04-07"}],
        }
        marketing_output = {
            "sentiment_summary": {"positive": 10, "negative": 8, "neutral": 2},
        }
        risk_output = {"risks": ["High crash rate"]}

        result = self.agent.evaluate(data_output, marketing_output, risk_output)

        self.assertEqual(result["decision"], "Rollback")
        self.assertEqual(result["action_plan"], ["Revert release", "Fix bugs"])
        self.assertEqual(result["communication_plan"], "Notify users of rollback")
        self.assertGreaterEqual(result["confidence_score"], 0.0)
        self.assertLessEqual(result["confidence_score"], 1.0)

    def test_pause_when_negative_sentiment_dominates(self):
        data_output = {
            "metrics_summary": {"max_crash_rate": 0.02},
            "anomalies": [],
        }
        marketing_output = {
            "sentiment_summary": {"positive": 2, "negative": 5, "neutral": 1},
        }
        risk_output = {"risks": ["Negative sentiment"]}

        result = self.agent.evaluate(data_output, marketing_output, risk_output)

        self.assertEqual(result["decision"], "Pause")
        self.assertEqual(result["action_plan"], ["Investigate issues", "Improve performance"])
        self.assertEqual(result["communication_plan"], "Inform users of temporary issues")

    def test_proceed_when_signals_are_positive(self):
        data_output = {
            "metrics_summary": {"max_crash_rate": 0.01},
            "anomalies": [],
        }
        marketing_output = {
            "sentiment_summary": {"positive": 8, "negative": 2, "neutral": 5},
        }
        risk_output = {"risks": []}

        result = self.agent.evaluate(data_output, marketing_output, risk_output)

        self.assertEqual(result["decision"], "Proceed")
        self.assertEqual(result["action_plan"], ["Continue rollout", "Monitor metrics"])
        self.assertEqual(result["communication_plan"], "Announce successful rollout")


if __name__ == "__main__":
    unittest.main()
