# -*- coding: utf-8 -*-
"""
Sībawayh (سيبويه)
The Sovereign Classical Arabic Syntactic Translation Engine.
Grounding Authorities:
  - Al-Khalīl ibn Aḥmad al-Farāhīdī: Kitāb al-ʿAyn (Root Decomposition & Permutations)
  - ʿAmr ibn ʿUthmān Sībawayh: Al-Kitāb (ʿAmal, Iʿrāb, Governance & Dependency AST)
  - ʿAbd al-Qāhir al-Jurjānī: Dalā'il al-Iʿjāz (Naẓm / Syntactic Synthesis Theory)
"""

from .engine import (
    SibawayhEngine,
    translate_classical_arabic,
    SCHOLASTIC_ANCHORS
)
from .lexicon import FarahidiSibawayhLexicon
from .syntax import SibawayhSyntacticParser, SyntacticRole, ClassicalConstituent
from .nazm import JurjaniNazmAssembler

__version__ = "1.0.0"
__all__ = [
    "SibawayhEngine",
    "translate_classical_arabic",
    "FarahidiSibawayhLexicon",
    "SibawayhSyntacticParser",
    "SyntacticRole",
    "ClassicalConstituent",
    "JurjaniNazmAssembler",
    "SCHOLASTIC_ANCHORS"
]
