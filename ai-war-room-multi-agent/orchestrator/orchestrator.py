import json
from datetime import datetime, timezone
from pathlib import Path
import logging

from agents.data_agent import DataAgent
from agents.customer_support_agent import CustomerSupportAgent
from agents.marketing_agent import MarketingAgent
from agents.pm_agent import PMAgent
from agents.risk_agent import RiskAgent


logger = logging.getLogger(__name__)


class Orchestrator:
    def run(self, metrics_path=None, feedback_path=None, release_notes_path=None):
        project_root = Path(__file__).resolve().parents[1]
        outputs_dir = project_root / "outputs"
        outputs_dir.mkdir(parents=True, exist_ok=True)

        data_agent = DataAgent()
        marketing_agent = MarketingAgent()
        support_agent = CustomerSupportAgent()
        risk_agent = RiskAgent()
        pm_agent = PMAgent()

        logger.info("Step 1: Running Data Agent")
        data_result = data_agent.analyze(metrics_path=metrics_path)

        logger.info("Step 2: Running Marketing Agent")
        marketing_result = marketing_agent.analyze_feedback(feedback_path=feedback_path)

        logger.info("Step 3: Running Customer Support Agent")
        support_result = support_agent.summarize_support(
            feedback_path=feedback_path,
            release_notes_path=release_notes_path,
        )

        logger.info("Step 4: Running Risk Agent")
        risk_result = risk_agent.assess_risk(data_result, marketing_result, support_result)

        logger.info("Step 5: Running PM Agent")
        pm_result = pm_agent.evaluate(data_result, marketing_result, risk_result, support_result)

        final_output = {
            "decision": pm_result["decision"],
            "rationale": pm_result["summary"],
            "risks": risk_result["risks"],
            "action_plan": pm_result["action_plan"],
            "communication_plan": pm_result["communication_plan"],
            "confidence_score": pm_result["confidence_score"],
            "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            "support": support_result,
        }

        output_path = outputs_dir / "final_output.json"
        with output_path.open("w", encoding="utf-8") as file:
            json.dump(final_output, file, indent=2)

        logger.info("Step 6: Final decision generated")
        logger.info("Final output saved to %s", output_path)

        return {
            "data": data_result,
            "marketing": marketing_result,
            "support": support_result,
            "risk": risk_result,
            "pm": pm_result,
            "final_output": final_output,
            "output_file": str(output_path),
        }
