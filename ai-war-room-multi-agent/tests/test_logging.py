from pathlib import Path
import unittest
import logging

import main


class TestLoggingSetup(unittest.TestCase):
    def setUp(self):
        self.project_root = Path(__file__).resolve().parents[1]
        self.trace_path = self.project_root / "outputs" / "run_trace.log"
        if self.trace_path.exists():
            self.trace_path.unlink()

    def tearDown(self):
        logging.shutdown()
        if self.trace_path.exists():
            self.trace_path.unlink()

    def test_setup_logging_creates_trace_file(self):
        trace_file = main.setup_logging()

        self.assertTrue(trace_file.exists())
        self.assertEqual(trace_file, self.trace_path)


if __name__ == "__main__":
    unittest.main()
