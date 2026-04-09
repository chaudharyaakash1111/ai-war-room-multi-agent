from pathlib import Path
import logging


POSITIVE_WORDS = {"good", "great", "love", "fast", "easy", "helpful", "smooth", "excellent", "nice"}
NEGATIVE_WORDS = {"bad", "slow", "crash", "crashing", "broken", "bug", "issue", "lag", "terrible"}

logger = logging.getLogger(__name__)


def analyze_sentiment(file_path):
    logger.info("Sentiment tool started")
    logger.info("Loading feedback file: %s", file_path)
    lines = Path(file_path).read_text(encoding="utf-8").lower().splitlines()
    total = len([line for line in lines if line.strip()])
    positive_count = 0
    negative_count = 0

    for line in lines:
        if not line.strip():
            continue
        positive_count += sum(1 for word in POSITIVE_WORDS if word in line)
        negative_count += sum(1 for word in NEGATIVE_WORDS if word in line)

    neutral_count = max(total - (positive_count + negative_count), 0)
    summary = {
        "positive": positive_count,
        "negative": negative_count,
        "neutral": neutral_count,
    }
    logger.info("Sentiment summary: %s", summary)
    logger.info("Sentiment tool completed")
    return summary
