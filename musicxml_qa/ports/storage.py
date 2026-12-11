"""Port: artifact storage for job workspaces.

Stores immutable raw artifacts, QA reports and manifests under a job
workspace. Implementations must never overwrite an existing artifact
at the same key (raw immutability, dossier workspace contract).
"""

from __future__ import annotations

from pathlib import Path
from typing import Protocol


class StoragePort(Protocol):
    def put_immutable(self, key: str, data: bytes) -> Path:
        """Store data under key; raise if key already exists."""
        ...

    def get(self, key: str) -> bytes:
        ...
