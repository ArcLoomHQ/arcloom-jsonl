import json
from dataclasses import asdict
from pathlib import Path

from arcloom.trace import TraceEvent


class JsonlTrace:
    def __init__(self, directory: Path) -> None:
        self.directory = directory
        self.directory.mkdir(parents=True, exist_ok=True)

    def path_for(self, run_id: str) -> Path:
        return self.directory / f"{run_id}.jsonl"

    def __call__(self, event: TraceEvent) -> None:
        with self.path_for(event.run_id).open("a", encoding="utf-8") as output:
            output.write(json.dumps(asdict(event), ensure_ascii=False) + "\n")
