import logging

import pandas as pd


logger = logging.getLogger(__name__)


def analyze_metrics(file_path):
    logger.info("Metrics tool started")
    logger.info("Loading metrics file: %s", file_path)
    df = pd.read_csv(file_path)
    summary = {
        "avg_conversion": float(df["signup_conversion"].mean()),
        "avg_retention": float(df["retention_d1"].mean()),
        "max_crash_rate": float(df["crash_rate"].max()),
        "avg_latency": float(df["latency_p95"].mean()),
    }
    logger.info("Metrics summary: %s", summary)
    logger.info("Metrics tool completed")
    return summary


def detect_anomalies(file_path):
    logger.info("Anomaly detection started")
    logger.info("Loading metrics file: %s", file_path)
    df = pd.read_csv(file_path)
    anomalies = df[
        (df["crash_rate"] > 0.05) | (df["retention_d1"] < 0.25)
    ]
    anomaly_list = anomalies[["date", "crash_rate", "retention_d1"]].to_dict(orient="records")
    if anomaly_list:
        logger.info("Anomalies detected: %s", anomaly_list)
    else:
        logger.info("Anomalies detected: none")
    logger.info("Anomaly detection completed")
    return anomaly_list
