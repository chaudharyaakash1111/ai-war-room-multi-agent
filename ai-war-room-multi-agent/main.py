import json
import argparse
import logging
import sys
from pathlib import Path

from orchestrator.orchestrator import Orchestrator


def setup_logging():
    project_root = Path(__file__).resolve().parent
    outputs_dir = project_root / "outputs"
    outputs_dir.mkdir(parents=True, exist_ok=True)
    trace_file = outputs_dir / "run_trace.log"
    trace_file.touch(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format='[%(levelname)s] %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler(trace_file, mode="w", encoding="utf-8"),
        ],
        force=True,
    )
    return trace_file


def parse_args():
    parser = argparse.ArgumentParser(description="Run the AI War Room pipeline.")
    parser.add_argument("--input", dest="metrics_path", default=None, help="Path to metrics CSV file.")
    parser.add_argument("--feedback", dest="feedback_path", default=None, help="Path to feedback text file.")
    parser.add_argument("--release-notes", dest="release_notes_path", default=None, help="Path to release notes text file.")
    return parser.parse_args()


def main():
    trace_file = setup_logging()
    args = parse_args()
    orchestrator = Orchestrator()
    result = orchestrator.run(
        metrics_path=args.metrics_path,
        feedback_path=args.feedback_path,
        release_notes_path=args.release_notes_path,
    )
    logging.info("Final output:\n%s", json.dumps(result["final_output"], indent=2))
    logging.info("Final decision: %s", result["final_output"]["decision"])
    logging.info("JSON saved to: %s", result["output_file"])
    logging.info("Trace log saved to: %s", trace_file)


if __name__ == "__main__":
    main()
