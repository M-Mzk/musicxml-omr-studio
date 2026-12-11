"""Port: score renderer (notation rendering for review/demo).

A renderer turns a MusicXML file into a visual representation
(SVG/HTML/PDF). Rendering success never proves correctness — a
renderer is an interop/visualisation check only (dossier §5).
"""

from __future__ import annotations

from pathlib import Path
from typing import Protocol


class RendererPort(Protocol):
    renderer_id: str

    def render(self, musicxml_path: Path, out_path: Path) -> Path:
        ...
