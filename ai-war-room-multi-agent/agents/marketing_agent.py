from pathlib import Path
import logging

from tools.sentiment_tool import analyze_sentiment


logger = logging.getLogger(__name__)


class MarketingAgent:
    def analyze_feedback(self, feedback_path=None):
        feedback_path = Path(feedback_path) if feedback_path else Path(__file__).resolve().parents[1] / "data" / "feedback.txt"
        logger.info("MarketingAgent started")
        logger.info("Input received: feedback_path=%s", feedback_path)
        logger.info("Calling analyze_sentiment()")
        sentiment_summary = analyze_sentiment(feedback_path)
        result = {
            "sentiment_summary": sentiment_summary,
        }
        logger.info("MarketingAgent output: %s", result)
        logger.info("MarketingAgent completed")
        return result
