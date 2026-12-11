"""Port: OMR engine.

An OMR engine adapter takes a score image (or PDF) and produces a raw
MusicXML file plus provenance. Adapters have no QA, judgement, or
write authority over anything except their own raw output directory:
raw output is immutable once produced (dossier adapter contract).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol


@dataclass
class OMRResult:
    raw_musicxml: Path
    engine_id: str
    engine_version: str
    elapsed_seconds: float
    status: str  # success | partial | fail
    warnings: list[str] = field(default_factory=list)
    log: str = ""


class OMREnginePort(Protocol):
    engine_id: str

    def recognize(self, image_path: Path, out_dir: Path) -> OMRResult:
        """Run recognition; never raises for an engine failure —
        return status='fail' with the log instead."""
        ...
