import json
import tempfile
import unittest
from pathlib import Path

from arcloom.trace import TraceEvent
from arcloom_jsonl import JsonlTrace


class JsonlTests(unittest.TestCase):
    def test_separate_runs_preserve_event_order(self):
        with tempfile.TemporaryDirectory() as directory:
            sink = JsonlTrace(Path(directory))
            for run_id, sequence in (("a", 1), ("b", 1), ("a", 2)):
                sink(TraceEvent(run_id, "task", sequence, "time", "event", {}))
            rows = sink.path_for("a").read_text(encoding="utf-8").splitlines()
            self.assertEqual([json.loads(row)["sequence"] for row in rows], [1, 2])
