"""Event-level comparison — compatibility facade.

Implementation: application.services.compare_scores (orchestration)
over domain.events (pure event extraction). An event matches only if
part index, measure ordinal, onset (Fraction), pitch and duration
(Fraction) are all equal; P/R/F1 are exact-multiset values.
"""

from __future__ import annotations

from .application.services import compare_scores as compare  # noqa: F401
from .application.services import extract_events  # noqa: F401
