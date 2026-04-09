from pathlib import Path
import logging

from tools.metrics_tool import analyze_metrics, detect_anomalies


logger = logging.getLogger(__name__)


class DataAgent:
    def analyze(self, metrics_path=None):
        data_path = Path(metrics_path) if metrics_path else Path(__file__).resolve().parents[1] / "data" / "metrics.csv"
        logger.info("DataAgent started")
        logger.info("Input received: metrics_path=%s", data_path)
        logger.info("Calling analyze_metrics()")
        metrics_summary = analyze_metrics(data_path)
        logger.info("Calling detect_anomalies()")
        anomalies = detect_anomalies(data_path)
        result = {
            "metrics_summary": metrics_summary,
            "anomalies": anomalies,
        }
        logger.info("DataAgent output: %s", result)
        logger.info("DataAgent completed")
        return result
