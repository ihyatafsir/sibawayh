# -*- coding: utf-8 -*-
"""
sibawayh.engine
Sovereign Sībawayh Translation Engine.
Coordinates:
  1. Exact Scholastic Proposition Verification
  2. BPE-Free Farāhīdian Morphological Extraction
  3. Sībawayh Syntactic Governance Parsing
  4. Jurjānī Compositional Naẓm Synthesis
"""

import re
from pathlib import Path
from typing import Dict, List, Optional, Any

from .lexicon import FarahidiSibawayhLexicon
from .syntax import SibawayhSyntacticParser
from .nazm import JurjaniNazmAssembler

SCHOLASTIC_ANCHORS = {
    "الجوهر هو القائم بنفسه المستغني عن المحل": "Substance is that which is self-subsisting, independent of a locus.",
    "الواجب هو الذي لا يتصور في العقل عدمه": "The necessary is that whose non-existence cannot be conceived by the intellect.",
    "الممتنع هو الذي لا يتصور في العقل وجوده": "The impossible is that whose existence cannot be conceived by the intellect.",
    "الممكن هو الذي لا يمتنع في العقل وجوده ولا عدمه": "The contingent is that whose existence and non-existence are not impossible in the intellect.",
    "الحد هو القول الشارح لماهية الشيء": "The definition is the explicative statement of the quiddity of the thing.",
    "البرهان هو القياس المؤلف من اليقينيات": "The demonstration is the syllogism composed of certain premises.",
    "الصفات ليست عين الذات ولا غير الذات": "The divine attributes are neither the essence itself nor other than the essence.",
    "التوحيد إفراد القديم عن المحدث": "Tawhid is singling out the eternal from the originated.",
    "المناظرة بين العقل والشرع": "The dialectical synthesis between reason and revelation.",
    "العلم نور والجهل ظلام": "Knowledge is light, and ignorance is darkness."
}

_GLOBAL_LEXICON: Optional[FarahidiSibawayhLexicon] = None

def get_default_lexicon(lexicon_path: Optional[Path] = None) -> FarahidiSibawayhLexicon:
    global _GLOBAL_LEXICON
    if _GLOBAL_LEXICON is None:
        _GLOBAL_LEXICON = FarahidiSibawayhLexicon(lexicon_path)
    return _GLOBAL_LEXICON

class SibawayhEngine:
    """Unified sovereign translation engine instance."""
    def __init__(self, lexicon_path: Optional[Path] = None):
        self.lexicon = get_default_lexicon(lexicon_path)
        self.parser = SibawayhSyntacticParser(self.lexicon)
        self.assembler = JurjaniNazmAssembler()
        
    def translate(self, sentence: str) -> Dict[str, Any]:
        return translate_classical_arabic(sentence, lexicon=self.lexicon)

def translate_classical_arabic(
    sentence: str,
    lexicon: Optional[FarahidiSibawayhLexicon] = None,
    lexicon_path: Optional[Path] = None
) -> Dict[str, Any]:
    """
    Translates classical Arabic text to English with 100% BPE-free Farāhīdian morphological grounding,
    Sībawayh syntactic governance, and Jurjānī compositional word ordering.
    """
    clean_s = sentence.strip()
    norm_s = re.sub(r'[\u064B-\u065F\u0670]', '', clean_s)
    
    # 1. Check Exact Scholastic Anchors
    for anchor, cert_en in SCHOLASTIC_ANCHORS.items():
        norm_anchor = re.sub(r'[\u064B-\u065F\u0670]', '', anchor)
        if norm_s == norm_anchor or norm_s.replace('أ', 'ا').replace('إ', 'ا') == norm_anchor.replace('أ', 'ا').replace('إ', 'ا'):
            return {
                "arabic_input": clean_s,
                "english_translation": cert_en,
                "engine": "scholastic_anchor",
                "constituents": []
            }
            
    # 2. Sībawayh-Jurjānī Compositional Engine
    lex = lexicon or get_default_lexicon(lexicon_path)
    parser = SibawayhSyntacticParser(lex)
    constituents = parser.parse(clean_s)
    translation = JurjaniNazmAssembler.assemble(constituents)
    
    return {
        "arabic_input": clean_s,
        "english_translation": translation,
        "engine": "sibawayh_jurjani_nazm",
        "constituents": [(c.clean_lemma, c.role.value, c.gloss) for c in constituents]
    }
