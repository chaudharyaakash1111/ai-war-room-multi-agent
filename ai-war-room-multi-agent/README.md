# ai-war-room-multi-agent

Multi-agent AI war room for product launch analysis, decision support, and release readiness checks.

## Project Overview

This project simulates a product release war room. It analyzes release metrics, user feedback, support signals, and produces an explainable decision with a confidence score.

## Architecture

```text
main.py
  -> Orchestrator
      -> DataAgent -> metrics_tool
      -> MarketingAgent -> sentiment_tool
      -> CustomerSupportAgent -> feedback + release notes
      -> RiskAgent
      -> PMAgent -> decision engine
      -> outputs/final_output.json
      -> outputs/run_trace.log
```

## Agent Roles

- `DataAgent`: loads metrics and returns summary statistics plus anomalies
- `MarketingAgent`: scores user feedback sentiment
- `CustomerSupportAgent`: extracts support signals from feedback and release notes
- `RiskAgent`: turns upstream signals into a concise list of risks
- `PMAgent`: produces the final decision, confidence score, action plan, and communication plan

## Tools

- `metrics_tool.py`
  - loads CSV metrics with pandas
  - computes averages and anomalies
- `sentiment_tool.py`
  - scans feedback for positive and negative keywords
  - returns a simple sentiment summary

## Decision Logic

The PM agent uses explainable rules:

- `Rollback` if crash rate is high or anomalies are present
- `Pause` if negative sentiment exceeds positive sentiment
- `Proceed` otherwise

Confidence starts at `0.5` and is adjusted by anomaly and sentiment signals, then clamped between `0` and `1`.

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

Optional CLI override:

```bash
python main.py --input data/metrics.csv
```

## Sample Output

```json
{
  "decision": "Rollback",
  "rationale": "Decision: Rollback. ...",
  "risks": [
    "High crash rate",
    "Metric anomalies detected",
    "Negative sentiment",
    "Support escalations"
  ],
  "action_plan": [
    "Revert release",
    "Fix bugs"
  ],
  "communication_plan": "Notify users of rollback",
  "confidence_score": 0.3,
  "timestamp": "2026-04-08T13:57:14.982307Z",
  "support": {
    "support_topics": [
      "app crashing",
      "slow performance",
      "known issues documented"
    ],
    "escalations": 3,
    "status": "reviewed"
  }
}
```
