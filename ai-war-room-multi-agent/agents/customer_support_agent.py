from pathlib import Path
import logging


logger = logging.getLogger(__name__)


class CustomerSupportAgent:
    def summarize_support(self, feedback_path=None, release_notes_path=None):
        feedback_path = Path(feedback_path) if feedback_path else Path(__file__).resolve().parents[1] / "data" / "feedback.txt"
        release_notes_path = Path(release_notes_path) if release_notes_path else Path(__file__).resolve().parents[1] / "data" / "release_notes.txt"

        logger.info("CustomerSupportAgent started")
        logger.info("Input received: feedback_path=%s", feedback_path)
        logger.info("Input received: release_notes_path=%s", release_notes_path)

        feedback_lines = feedback_path.read_text(encoding="utf-8").lower().splitlines()
        release_notes_text = release_notes_path.read_text(encoding="utf-8").lower()

        support_topics = []
        if any("crash" in line for line in feedback_lines):
            support_topics.append("app crashing")
        if any("slow" in line or "lag" in line for line in feedback_lines):
            support_topics.append("slow performance")
        if "known issues" in release_notes_text:
            support_topics.append("known issues documented")

        result = {
            "support_topics": support_topics,
            "escalations": len(support_topics),
            "status": "reviewed",
        }

        logger.info("CustomerSupportAgent output: %s", result)
        logger.info("CustomerSupportAgent completed")
        return result
