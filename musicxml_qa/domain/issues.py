"""Domain: issue records and their two-axis classification (pure, no I/O).

Every issue carries two independent axes (dossier §§6-8):
``review_priority`` (GREEN/AMBER/RED — how closely a human must look)
and ``repair_mode`` (AUTO/APPROVAL/MANUAL/UNCLASSIFIED — how a fix, if
any, would be made). They are never collapsed into one score.

The AUTO whitelist is EMPTY by contract (Stage 1/2): no rule in the
classification table ever yields repair_mode AUTO.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction

AUTO_WHITELIST: list[str] = []  # Stage 1/2 contract: empty by design.

# Rule -> (review_priority, repair_mode). AUTO never appears here.
RULE_CLASS = {
    "measure_fill_gap": ("RED", "MANUAL"),
    "measure_fill_overlap": ("RED", "MANUAL"),
    "dangling_tie": ("AMBER", "APPROVAL"),
    "tie_stop_without_start": ("AMBER", "APPROVAL"),
    "unclosed_slur": ("AMBER", "APPROVAL"),
    "slur_stop_without_start": ("AMBER", "APPROVAL"),
    "duration_type_mismatch": ("AMBER", "UNCLASSIFIED"),
    "missing_time_signature": ("RED", "UNCLASSIFIED"),
    "missing_key_signature": ("AMBER", "UNCLASSIFIED"),
    "missing_clef": ("AMBER", "UNCLASSIFIED"),
    "missing_divisions": ("RED", "UNCLASSIFIED"),
    # Arrangement (Phase 2 derivative branch): the tool flags, a human
    # arranger decides. An out-of-range note is never silently
    # octave-shifted, so its repair mode is MANUAL, never AUTO.
    "arrange_out_of_range": ("RED", "MANUAL"),
    "arrange_unplaceable_pitch": ("RED", "MANUAL"),
    "arrange_key_signature_out_of_range": ("RED", "MANUAL"),
}


def frac_str(value: Fraction) -> str:
    """Exact rational as '3' or '3/2' — never a float."""
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def make_issue(rule, part_id, measure, staff, voice, onset, evidence, message) -> dict:
    priority, mode = RULE_CLASS.get(rule, ("AMBER", "UNCLASSIFIED"))
    location = {
        "part": part_id, "measure": measure, "staff": staff, "voice": voice,
        "onset": frac_str(onset) if onset is not None else None,
    }
    raw = json.dumps({"rule": rule, "location": location, "evidence": evidence},
                     sort_keys=True, ensure_ascii=False)
    issue_id = "iss-" + hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]
    return {
        "id": issue_id, "rule": rule,
        "review_priority": priority, "repair_mode": mode,
        "location": location, "evidence": evidence, "message": message,
    }
