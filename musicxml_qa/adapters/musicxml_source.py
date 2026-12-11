"""Adapter: MusicXML score source (secure parsing).

Implements the score-source port for files/bytes. Security policy:
DOCTYPE / ENTITY declarations are rejected outright, so no external
entity can ever be resolved (XXE-safe). ElementTree itself does not
fetch external entities.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path


def parse_score(xml_bytes: bytes) -> ET.Element:
    """Parse MusicXML bytes, rejecting DTDs / entities (XXE-safe)."""
    head = xml_bytes[:8192].upper()
    if b"<!DOCTYPE" in head or b"<!ENTITY" in head:
        raise ValueError("DOCTYPE/ENTITY declarations are rejected (secure parsing policy)")
    root = ET.fromstring(xml_bytes)
    if root.tag not in ("score-partwise", "score-timewise"):
        raise ValueError(f"not a MusicXML score (root element: {root.tag!r})")
    if root.tag != "score-partwise":
        raise ValueError("only score-partwise MusicXML is supported in Stage 1")
    return root


def load_score_root(path) -> ET.Element:
    return parse_score(Path(path).read_bytes())


def child_text(el, path, default=None):
    """Text of a child element, stripped; shared XML helper."""
    node = el.find(path) if el is not None else None
    return node.text.strip() if node is not None and node.text else default
