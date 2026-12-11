"""Adapter: homr OMR engine (subprocess, isolated venv).

homr (https://github.com/liebharc/homr, AGPL-3.0 code, CC BY-SA 4.0
weights) reads a score image/PDF and writes a .musicxml next to its
output. This adapter invokes the `homr` CLI from a dedicated venv —
it never imports homr into this package's environment, so the QA core
stays dependency-free (stdlib only).
"""

from __future__ import annotations

import subprocess
import time
from pathlib import Path

from ..ports.omr_engine import OMRResult


class HomrAdapter:
    engine_id = "homr"

    def __init__(self, homr_bin: str = "homr", version: str = "unknown"):
        self.homr_bin = homr_bin
        self.engine_version = version

    def recognize(self, image_path: Path, out_dir: Path) -> OMRResult:
        out_dir.mkdir(parents=True, exist_ok=True)
        # homr writes its .musicxml NEXT TO THE INPUT IMAGE, not into the
        # cwd — so stage a copy of the input inside out_dir and run there.
        import shutil
        staged = out_dir / Path(image_path).name
        start = time.time()
        try:
            if Path(image_path).resolve() != staged.resolve():
                shutil.copyfile(image_path, staged)
        except OSError as exc:
            return OMRResult(raw_musicxml=Path(""), engine_id=self.engine_id,
                             engine_version=self.engine_version,
                             elapsed_seconds=time.time() - start, status="fail",
                             warnings=[f"cannot stage input image: {exc}"], log=str(exc))
        try:
            proc = subprocess.run(
                [self.homr_bin, str(staged)],
                cwd=out_dir, capture_output=True, text=True,
            )
        except OSError as exc:
            return OMRResult(raw_musicxml=Path(""), engine_id=self.engine_id,
                             engine_version=self.engine_version,
                             elapsed_seconds=time.time() - start, status="fail",
                             warnings=[f"homr binary not runnable: {exc}"], log=str(exc))
        elapsed = time.time() - start
        log = (proc.stdout or "") + (proc.stderr or "")
        produced = sorted(out_dir.glob("*.musicxml")) + sorted(out_dir.glob("*.xml"))
        if proc.returncode != 0 or not produced:
            return OMRResult(raw_musicxml=Path(""), engine_id=self.engine_id,
                             engine_version=self.engine_version,
                             elapsed_seconds=elapsed, status="fail",
                             warnings=["homr produced no MusicXML"], log=log)
        return OMRResult(raw_musicxml=produced[0], engine_id=self.engine_id,
                         engine_version=self.engine_version,
                         elapsed_seconds=elapsed, status="success", log=log)
