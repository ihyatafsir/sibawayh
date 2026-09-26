# -*- coding: utf-8 -*-
"""
sibawayh.syntax
Sībawayh Syntactic Governance Parser (ʿAmal & Iʿrāb).
Implements the Basran syntactic dependency framework from Sībawayh's Al-Kitāb.
"""

from dataclasses import dataclass
from enum import Enum
from typing import List, Optional
from .lexicon import FarahidiSibawayhLexicon

class SyntacticRole(str, Enum):
    MUBTADA = "mubtada"              # Subject / Topic (Marfūʿ)
    KHABAR = "khabar"                # Predicate Head (Marfūʿ)
    MUDAF = "mudaf"                  # Annexed Head (Muḍāf)
    MUD_ILAYH = "mudaf_ilayh"        # Genitive Annexation Term (Muḍāf Ilayh)
    NAT_SIFAH = "nat_sifah"          # Adjective / Attribute (Naʿt)
    FIL_MADI = "fil_madi"            # Past Verb
    FIL_MUDARI = "fil_mudari"        # Present/Imperfect Verb
    FAIL = "fail"                    # Nominative Agent
    MAFUL_BIH = "maful_bih"          # Accusative Patient / Object
    JARR_MAJRUR = "jarr_majrur"      # Prepositional Phrase
    ATF_HARF = "atf_harf"            # Coordinating Conjunction (wāw, fa, thumma)
    MATUF = "matuf"                  # Conjoined Term (Maʿṭūf)
    NAFY_HARF = "nafy_harf"          # Negation Particle (lā, lam, lan, mā, laysa)
    PARTICLE = "particle"            # General Invariant Particle

@dataclass
class ClassicalConstituent:
    surface_form: str
    clean_lemma: str
    root: str
    wazn: str
    is_definite: bool
    role: SyntacticRole
    gloss: str
    prefix_gloss: Optional[str] = None
    suffix_gloss: Optional[str] = None

class SibawayhSyntacticParser:
    def __init__(self, lexicon: FarahidiSibawayhLexicon):
        self.lexicon = lexicon

    def parse(self, sentence: str) -> List[ClassicalConstituent]:
        raw_words = sentence.strip().split()
        constituents: List[ClassicalConstituent] = []
        
        i = 0
        in_prep_list = False
        
        while i < len(raw_words):
            raw = raw_words[i]
            w = raw
            
            # 1. Coordinate Conjunction 'و'
            is_coord = False
            root_w = ['واجب', 'واحد', 'وجود', 'وسط', 'وصل', 'وصف', 'وضع', 'وقف', 'وقت', 'وهم', 'وجه']
            if w.startswith('و') and len(w) > 2 and w not in root_w:
                is_coord = True
                w = w[1:]
                constituents.append(ClassicalConstituent(
                    surface_form="و",
                    clean_lemma="و",
                    root="و",
                    wazn="حَرْف",
                    is_definite=False,
                    role=SyntacticRole.ATF_HARF,
                    gloss="and"
                ))
                
            prep, gloss, pron = self.lexicon.get_gloss(w)
            is_def = w.startswith('ال')
            is_verb = w in ['يدرك', 'أدرك', 'يعلم', 'علم', 'يقوم', 'قام', 'يقتضي', 'يلزم', 'يعلو', 'يعلى', 'يضاد', 'يوافق', 'يوافقه', 'يشهد', 'قل', 'دل']
            is_prep = w in ['في', 'من', 'عن', 'إلى', 'على', 'بين'] or prep is not None
            
            # Sībawayh's Clausal Partition (Bāb al-ʿAṭf)
            current_clause = []
            for past_c in reversed(constituents):
                if past_c.role == SyntacticRole.ATF_HARF:
                    break
                current_clause.append(past_c)
            has_khabar = any(past_c.role == SyntacticRole.KHABAR for past_c in current_clause)
            
            # Sībawayh's Law of Annexation (Bāb al-Iḍāfah)
            is_idafah_head = (
                not is_def
                and not is_verb
                and not is_prep
                and i + 1 < len(raw_words)
                and (raw_words[i+1].startswith('ال') or raw_words[i+1] == "الله" or w in ["كل", "مقدار", "رأس"] or raw_words[i+1] in ["حركة", "كل"])
                and raw_words[i+1] not in ['الذي', 'التي']
                and w not in ['هو', 'هي', 'لا', 'ليس', 'ما', 'و', 'أعظم', 'أضر', 'بين', 'وسط', 'بل']
            )

            if w == "الفعل" and any(past_c.clean_lemma == "القوة" for past_c in constituents):
                gloss = "actuality"

            # Sībawayh Role Determination (Al-Kitāb)
            if constituents and constituents[-1].role == SyntacticRole.MUDAF and not is_idafah_head:
                role = SyntacticRole.MUD_ILAYH
            elif is_idafah_head:
                role = SyntacticRole.MUDAF
            elif constituents and constituents[-1].role == SyntacticRole.JARR_MAJRUR and constituents[-1].prefix_gloss is None:
                role = SyntacticRole.NAT_SIFAH
            elif is_coord and in_prep_list and not is_verb and w not in ['لا', 'ليس']:
                role = SyntacticRole.MATUF
            elif (i == 0 and not is_coord) or (is_coord and not in_prep_list and w not in ['لا', 'ليس', 'هو', 'هي', 'بل']):
                if is_verb:
                    role = SyntacticRole.FIL_MUDARI
                else:
                    role = SyntacticRole.MUBTADA
            elif w in ['هو', 'هي']:
                role = SyntacticRole.PARTICLE
            elif is_verb:
                role = SyntacticRole.FIL_MUDARI
            elif w in ['لا', 'ليس', 'ليست', 'لم', 'لن']:
                role = SyntacticRole.NAFY_HARF
            elif is_prep:
                role = SyntacticRole.JARR_MAJRUR
                in_prep_list = True
            elif constituents and constituents[-1].role == SyntacticRole.FIL_MUDARI:
                role = SyntacticRole.MAFUL_BIH
            elif not has_khabar:
                if is_def and constituents and constituents[-1].role == SyntacticRole.MUBTADA and constituents[-1].is_definite:
                    role = SyntacticRole.NAT_SIFAH
                else:
                    role = SyntacticRole.KHABAR
            else:
                role = SyntacticRole.NAT_SIFAH
                
            c = ClassicalConstituent(
                surface_form=raw,
                clean_lemma=w,
                root="",
                wazn="",
                is_definite=is_def,
                role=role,
                gloss=gloss,
                prefix_gloss=prep,
                suffix_gloss=pron
            )
            constituents.append(c)
            i += 1
            
        return constituents
