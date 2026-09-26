# -*- coding: utf-8 -*-
"""
sibawayh.lexicon
Farāhīdian Non-Concatenative Lexicon and Clitic Morphology Processor.
Indexes 9,015 classical Arabic roots (Kitāb al-ʿAyn) and core scholastic primitives.
"""

import os
import re
import json
import gzip
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any

DEFAULT_DATA_DIR = Path(__file__).parent / "data"

PRONOUN_MAP = {
    'ه': 'its',
    'ها': 'its',
    'هم': 'their',
    'كما': 'your',
    'كم': 'your',
    'نا': 'our',
    'ي': 'my'
}

class FarahidiSibawayhLexicon:
    """Indexes all 9,015 Farāhīdian roots and their direct classical glosses."""
    
    def __init__(self, master_roots_path: Optional[Path] = None):
        self.roots_map: Dict[str, Dict[str, Any]] = {}
        self.lemma_to_gloss: Dict[str, str] = {}
        self._init_closed_lexicon()
        
        path = master_roots_path
        if path is None or not path.exists():
            gz_path = DEFAULT_DATA_DIR / "roots.json.gz"
            jsonl_path = DEFAULT_DATA_DIR / "roots.jsonl"
            if gz_path.exists():
                path = gz_path
            elif jsonl_path.exists():
                path = jsonl_path
                
        if path and path.exists():
            self._load_master_lexicon(path)
        
    def _load_master_lexicon(self, path: Path):
        opener = gzip.open if str(path).endswith('.gz') else open
        with opener(path, 'rt', encoding='utf-8') as f:
            for line in f:
                if not line.strip():
                    continue
                d = json.loads(line)
                r = d.get('root')
                if not r:
                    continue
                self.roots_map[r] = d
                for deriv in d.get('derivations', []):
                    lemma = self._normalize_arabic(deriv.get('arabic_lemma', ''))
                    gloss = deriv.get('english_translation', '').strip()
                    if lemma and gloss:
                        primary_gloss = gloss.split(',')[0].split(';')[0].strip()
                        if lemma not in self.closed_vocabulary:
                            self.lemma_to_gloss[lemma] = primary_gloss

    def _init_closed_lexicon(self):
        """Classical philosophical, theological, ethical & grammatical lexicon primitives."""
        self.closed_vocabulary = {
            # Epistemic & Scholastic Nouns
            "العقل": "the intellect", "عقل": "intellect", "العلم": "knowledge", "علم": "knowledge",
            "الجهل": "ignorance", "جهل": "ignorance", "النور": "light", "نور": "light",
            "الظلام": "darkness", "ظلام": "darkness", "الجوهر": "substance", "جوهر": "substance",
            "العرض": "accident", "عرض": "accident", "الواجب": "the necessary", "واجب": "necessary",
            "الممتنع": "the impossible", "ممتنع": "impossible", "الممكن": "the contingent", "ممكن": "contingent",
            "الوجود": "existence", "وجود": "existence", "العدم": "non-existence", "عدم": "non-existence",
            "الماهية": "quiddity", "ماهية": "quiddity", "الحد": "the definition", "حد": "definition",
            "البرهان": "the demonstration", "برهان": "demonstration", "القياس": "the syllogism", "قياس": "syllogism",
            "الصفات": "the divine attributes", "صفات": "attributes", "الذات": "the essence", "ذات": "essence",
            "الصانع": "the creator", "صانع": "creator", "القديم": "the eternal", "قديم": "eternal",
            "المحدث": "the originated", "محدث": "originated", "التوحيد": "tawhid",
            "المناظرة": "the dialectical synthesis", "الشرع": "revelation", "شرع": "revelation",
            "الأشياء": "things", "أشياء": "things", "الشيء": "the thing", "شيء": "thing",
            "الحقائق": "realities", "حقائق": "realities", "الحقيقة": "truth", "حقيقة": "reality",
            "الخير": "good", "خير": "good", "الشر": "evil", "شر": "evil",
            "المحض": "pure", "محض": "pure", "البسيط": "simple", "بسيط": "simple",
            "المركب": "compound", "مركب": "composite", "الواحد": "one", "واحد": "one",
            "الشريك": "partner", "شريك": "partner", "الملك": "dominion", "ملك": "dominion",
            "الفرع": "subsidiary", "فرع": "subsidiary", "الأصل": "the foundational root", "أصل": "origin",
            "التصور": "conceptualization", "تصور": "conceptualization", "التصديق": "assent", "تصديق": "assent",
            "القائم": "subsisting", "قائم": "subsisting", "المستغني": "independent", "مستغني": "independent",
            "المحل": "locus", "محل": "locus", "نفس": "self", "النفس": "the soul",
            
            # Governance, Ethics & Wisdom
            "العدل": "justice", "عدل": "justice", "الظلم": "injustice", "ظلم": "injustice",
            "أساس": "foundation", "الأساس": "the foundation",
            "الحكمة": "wisdom", "حكمة": "wisdom",
            "الصبر": "patience", "صبر": "patience", "الفرج": "relief", "فرج": "relief",
            "مفتاح": "key", "المفتاح": "the key",
            "رأس": "head", "الرأس": "the head",
            "مخافة": "fear", "المخافة": "the fear",
            "الله": "God", "لله": "for God",
            "الأمور": "affairs", "أمور": "affairs", "أمر": "affair",
            "أوسط": "middle course", "وسط": "a mean",
            "الفضيلة": "virtue", "فضيلة": "virtue",
            "رذيلة": "vice", "الرذيلة": "the vice",
            "بين": "between",
            "حب": "love", "الحب": "the love",
            "الدنيا": "worldly life", "دنيا": "worldly life",
            "خطيئة": "sin", "الخطيئة": "the sin",
            
            # Medicine & Nature
            "المعدة": "the stomach", "معدة": "stomach",
            "بيت": "house", "البيت": "the house",
            "الداء": "illness", "داء": "illness",
            "الحمية": "diet", "حمية": "diet",
            "الدواء": "medicine", "دواء": "medicine",
            "سلامة": "safety", "السلامة": "the safety",
            "حفظ": "preservation", "الحفظ": "the preservation",
            "اللسان": "the tongue", "لسان": "the tongue",
            
            # Logic & Physics
            "الكل": "the whole", "كل": "every",
            "الجزء": "the part", "جزء": "part",
            "أعظم": "greater", "أكبر": "larger", "أفضل": "better", "أضر": "more harmful",
            "الشك": "doubt", "شك": "doubt",
            "اليقين": "certainty", "يقين": "certainty",
            "طريق": "path", "الطريق": "the path",
            "الزمان": "time", "زمان": "time",
            "مقدار": "measure", "المقدار": "the measure",
            "الحركة": "motion", "حركة": "motion",
            "الفلك": "the celestial sphere", "فلك": "celestial sphere",
            "انتقال": "transition", "الانتقال": "the transition",
            "القوة": "potency", "قوة": "potency",
            "الصورة": "form", "صورة": "form",
            "كمال": "perfection", "الكمال": "the perfection",
            "دوام": "permanence", "الدوام": "permanence",
            "الحال": "state", "حال": "state",
            "المحال": "the impossible", "محال": "impossible",
            
            # Rhetoric, Language & Verbs
            "الكلام": "speech", "كلام": "speech",
            "اسم": "noun", "الاسم": "the noun",
            "فعل": "verb", "الفعل": "the verb",
            "حرف": "particle", "الحرف": "the particle",
            "اللفظ": "the utterance", "لفظ": "utterance",
            "جسد": "body", "الجسد": "the body",
            "المعنى": "meaning", "معنى": "meaning",
            "روح": "soul", "الروح": "the soul",
            "الإنسان": "man", "إنسان": "man",
            "مدني": "social", "المدني": "social",
            "طبع": "nature", "الطبع": "nature", "طبيعة": "nature", "الطبيعة": "nature",
            "العالم": "the world", "عالم": "world",
            "حادث": "originated", "الحادث": "the originated",
            "مفتقر": "dependent", "المفتقر": "dependent",
            "روحاني": "spiritual", "الروحاني": "the spiritual",
            "المعقولات": "the intelligibles", "معقولات": "intelligibles", "معقول": "intelligible",
            "المحسوسات": "the sensibles", "محسوسات": "sensibles", "محسوس": "sensible",
            "بقاء": "continuation", "البقاء": "continuation",
            "طلب": "seeking", "الطلب": "seeking",
            "فريضة": "an obligation", "الفريضة": "the obligation",
            "مسلم": "believer", "المسلم": "the believer",
            "حق": "truth", "الحق": "truth",
            
            # Verbs
            "يدرك": "perceives", "أدرك": "perceived", "يعلم": "knows", "علم": "knew",
            "يقتضي": "necessitates", "اقتضى": "necessitated", "يلزم": "follows necessarily",
            "يقوم": "subsists", "قام": "subsisted", "يحتاج": "requires", "يستغني": "is independent",
            "يعلو": "prevails", "يعلى": "prevailed upon", "علا": "prevailed", "كان": "was",
            "يضاد": "contradict", "يوافق": "agrees with", "يوافقه": "agrees with it",
            "يشهد": "testifies", "يشهد له": "testifies for it",
            "قل": "is concise", "دل": "indicative",
            
            # Particles
            "هو": "is", "هي": "is", "هما": "are", "هم": "are",
            "لا": "no", "ليس": "is not", "ليست": "are not", "ما": "that which",
            "الذي": "that which", "التي": "that which", "الذين": "those who",
            "في": "in", "من": "from", "عن": "to", "إلى": "to", "على": "upon", "ب": "by", "ل": "for", "له": "for it",
            "و": "and", "ف": "thus", "ثم": "then", "بل": "rather", "أو": "or", "إلا": "except"
        }

    def _normalize_arabic(self, text: str) -> str:
        t = re.sub(r'[\u064B-\u065F\u0670]', '', text)
        t = t.replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
        t = t.replace('ة', 'ه').replace('ى', 'ي')
        return t.strip()

    def strip_clitics(self, word: str) -> Tuple[Optional[str], str, Optional[str]]:
        if word in ['الله', 'لله']:
            return None, word, None

        if word in self.closed_vocabulary:
            return None, word, None

        # Dual noun resolution: e.g. رذيلتين -> two vices
        if word.endswith('تين') and len(word) > 5:
            sing = word[:-3] + 'ة'
            if sing in self.closed_vocabulary:
                return None, f"two {self.closed_vocabulary[sing]}s", None

        prep = None
        w = word
        if w.startswith("لل") and len(w) > 4:
            prep = "for"
            w = w[2:]
        elif w.startswith('بال') and len(w) > 4:
            stem_candidate = w[3:]
            if stem_candidate in ['طبع', 'فعل', 'قوة', 'ذات']:
                prep = "by"
                w = stem_candidate
            elif stem_candidate in ['شيء', 'اشياء']:
                prep = "of the"
                w = stem_candidate
            else:
                prep = "by the"
                w = stem_candidate
        elif w.startswith('ب') and len(w) > 3 and not any(w.startswith(p) for p in ['برهان', 'بسيط', 'بقاء', 'بين', 'بيت']):
            prep = "by"
            w = w[1:]
        elif w.startswith('ل') and len(w) > 3 and not any(w.startswith(p) for p in ['لا', 'لو', 'لفظ', 'لسان']):
            prep = "for"
            w = w[1:]

        if w in self.closed_vocabulary:
            return prep, w, None

        pron = None
        if not (w.endswith("اني") or w.endswith("ني") or w.endswith("يي")):
            for sfx in ['هما', 'هن', 'هم', 'ها', 'نا', 'كم', 'ه']:
                if w.endswith(sfx) and len(w) > len(sfx) + 2:
                    pron = "its" if sfx in ["ه", "ها"] else "their" if sfx in ["هم", "هن", "هما"] else "our" if sfx == "نا" else "your"
                    w = w[:-len(sfx)]
                    break

        return prep, w, pron

    def get_gloss(self, word: str) -> Tuple[Optional[str], str, Optional[str]]:
        prep, stem, pron = self.strip_clitics(word)
        norm = self._normalize_arabic(stem)
        
        # Look up stem
        gloss = None
        if stem in self.closed_vocabulary:
            gloss = self.closed_vocabulary[stem]
        elif norm in self.closed_vocabulary:
            gloss = self.closed_vocabulary[norm]
        elif norm.endswith('ات') and len(norm) > 4 and norm[:-2] in self.closed_vocabulary:
            gloss = self.closed_vocabulary[norm[:-2]] + "s"
        elif norm.endswith('ات') and len(norm) > 4 and ('ال' + norm[:-2]) in self.closed_vocabulary:
            gloss = self.closed_vocabulary['ال' + norm[:-2]] + "s"
        elif norm.startswith('ال') and norm[2:].endswith('ات') and len(norm) > 6 and norm[2:-2] in self.closed_vocabulary:
            gloss = self.closed_vocabulary[norm[2:-2]] + "s"
        elif norm in self.lemma_to_gloss:
            gloss = self.lemma_to_gloss[norm]
        elif norm.startswith('ال') and norm[2:] in self.closed_vocabulary:
            gloss = "the " + self.closed_vocabulary[norm[2:]]
        elif norm.startswith('ال') and norm[2:] in self.lemma_to_gloss:
            gloss = "the " + self.lemma_to_gloss[norm[2:]]
        else:
            gloss = stem
                
        return prep, gloss, pron
