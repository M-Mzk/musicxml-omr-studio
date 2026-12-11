"""Stage 1 read-only MusicXML analysis — compatibility facade.

The implementation now lives in clean-architecture layers:
- adapters.musicxml_source : secure parsing (score-source adapter)
- domain.issues            : issue records + two-axis classification
- domain.rules             : deterministic QA rules (pure functions)
- application.services     : analyze/compare use cases

This module re-exports the public names so existing callers
(``from musicxml_qa.analyze import parse_score, analyze_file, ...``)
keep working with identical behaviour and output.
"""

from __future__ import annotations

from .adapters.musicxml_source import child_text as _text  # noqa: F401
from .adapters.musicxml_source import parse_score  # noqa: F401
from .application.services import analyze_file, analyze_string, render_json  # noqa: F401
from .domain.issues import AUTO_WHITELIST  # noqa: F401
from .domain.rules import _analyze_root  # noqa: F401
