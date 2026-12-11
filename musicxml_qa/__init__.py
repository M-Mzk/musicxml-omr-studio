"""musicxml_qa — Stage 1 (read-only) MusicXML QA.

Stage 1 contract (Engineering Dossier Ver.4.0.1, Part I §§6-8, §12):
analyze only. This package never modifies the input file, never applies
a patch, and its AUTO whitelist is empty.
"""

from .analyze import analyze_file, analyze_string, parse_score

__all__ = ["analyze_file", "analyze_string", "parse_score"]
__version__ = "0.1.0"
