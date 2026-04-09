import logging


logger = logging.getLogger(__name__)


class PMAgent:
    def evaluate(self, data_output, marketing_output, risk_output, support_output=None):
        logger.info("PMAgent started")
        logger.info("Input received: data_output=%s", data_output)
        logger.info("Input received: marketing_output=%s", marketing_output)
        logger.info("Input received: risk_output=%s", risk_output)
        if support_output is not None:
            logger.info("Input received: support_output=%s", support_output)

        metrics_summary = data_output.get("metrics_summary", {})
        anomalies = data_output.get("anomalies", [])
        sentiment_summary = marketing_output.get("sentiment_summary", {})
        risks = risk_output.get("risks", [])

        high_crash_rate = metrics_summary.get("max_crash_rate", 0) > 0.05
        many_anomalies = len(anomalies) >= 2
        negative_sentiment = sentiment_summary.get("negative", 0) > sentiment_summary.get("positive", 0)

        if high_crash_rate or many_anomalies:
            decision = "Rollback"
            action_plan = ["Revert release", "Fix bugs"]
            communication_plan = "Notify users of rollback"
        elif negative_sentiment:
            decision = "Pause"
            action_plan = ["Investigate issues", "Improve performance"]
            communication_plan = "Inform users of temporary issues"
        else:
            decision = "Proceed"
            action_plan = ["Continue rollout", "Monitor metrics"]
            communication_plan = "Announce successful rollout"

        confidence_score = 0.5
        if not anomalies:
            confidence_score += 0.2
        if sentiment_summary.get("positive", 0) > sentiment_summary.get("negative", 0):
            confidence_score += 0.2
        if high_crash_rate:
            confidence_score -= 0.2
        confidence_score = max(0.0, min(1.0, confidence_score))

        summary = (
            f"Decision: {decision}. "
            f"Crashes high: {high_crash_rate}. "
            f"Anomalies: {len(anomalies)}. "
            f"Positive sentiment: {sentiment_summary.get('positive', 0)}. "
            f"Negative sentiment: {sentiment_summary.get('negative', 0)}. "
            f"Risks identified: {len(risks)}."
        )

        result = {
            "decision": decision,
            "confidence_score": confidence_score,
            "action_plan": action_plan,
            "communication_plan": communication_plan,
            "summary": summary,
        }
        logger.info("PM summary: %s", summary)
        logger.info("PMAgent output: %s", result)
        logger.info("PMAgent completed")
        return result
