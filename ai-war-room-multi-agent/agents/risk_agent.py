import logging


logger = logging.getLogger(__name__)


class RiskAgent:
    def assess_risk(self, data_output, marketing_output, support_output=None):
        logger.info("RiskAgent started")
        logger.info("Input received: data_output=%s", data_output)
        logger.info("Input received: marketing_output=%s", marketing_output)
        if support_output is not None:
            logger.info("Input received: support_output=%s", support_output)
        risks = []

        metrics_summary = data_output.get("metrics_summary", {})
        anomalies = data_output.get("anomalies", [])
        sentiment_summary = marketing_output.get("sentiment_summary", {})

        if metrics_summary.get("max_crash_rate", 0) > 0.05:
            risks.append("High crash rate")

        if anomalies:
            risks.append("Metric anomalies detected")

        if sentiment_summary.get("negative", 0) > sentiment_summary.get("positive", 0):
            risks.append("Negative sentiment")

        if support_output and support_output.get("escalations", 0) > 0:
            risks.append("Support escalations")

        result = {
            "risks": risks,
        }
        logger.info("RiskAgent output: %s", result)
        logger.info("RiskAgent completed")
        return result
