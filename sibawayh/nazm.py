# -*- coding: utf-8 -*-
"""
sibawayh.nazm
Jurjānī Naẓm English Synthesis Engine (Dalā'il al-I'jāz).
Transmutes parsed Arabic syntactic constituent DAGs into fluent English syntax.
"""

import re
from typing import List
from .syntax import ClassicalConstituent, SyntacticRole

class JurjaniNazmAssembler:
    @staticmethod
    def assemble(constituents: List[ClassicalConstituent]) -> str:
        parts: List[str] = []
        n = len(constituents)
        idx = 0
        clause_has_khabar = False
        explicit_khabar_present = any(c.role in [SyntacticRole.KHABAR, SyntacticRole.FIL_MUDARI] for c in constituents)
        
        while idx < n:
            c = constituents[idx]
            
            if c.role == SyntacticRole.ATF_HARF:
                clause_has_khabar = False
                explicit_khabar_present = any(constituents[k].role in [SyntacticRole.KHABAR, SyntacticRole.FIL_MUDARI] for k in range(idx+1, n))
                if idx + 1 < n and constituents[idx+1].role == SyntacticRole.MATUF:
                    idx += 1
                    continue
                else:
                    parts.append(", and")
                    idx += 1
                    continue
                    
            if c.role == SyntacticRole.MATUF:
                has_subsequent = any(constituents[k].role == SyntacticRole.MATUF for k in range(idx+1, n))
                parts.append(f"{c.gloss}," if has_subsequent else f"and {c.gloss}")
                idx += 1
                continue
                
            if c.clean_lemma == "بل":
                parts.append(", but rather")
                idx += 1
                continue
                
            if c.role == SyntacticRole.MUBTADA:
                text = c.gloss.capitalize() if not parts or parts[-1] in [", and"] else c.gloss
                if parts and parts[-1] == ", and":
                    text = c.gloss.lower()
                parts.append(text)
                if idx + 1 < n and constituents[idx+1].clean_lemma not in ['هو', 'هي']:
                    if constituents[idx+1].role not in [SyntacticRole.JARR_MAJRUR, SyntacticRole.MUDAF, SyntacticRole.FIL_MUDARI, SyntacticRole.NAT_SIFAH, SyntacticRole.NAFY_HARF]:
                        parts.append("is")
                        clause_has_khabar = True
                idx += 1
                continue
                
            if c.role == SyntacticRole.NAT_SIFAH and idx > 0 and constituents[idx-1].role == SyntacticRole.MUBTADA:
                substantive = parts.pop()
                adj_cap = c.gloss.capitalize() if substantive[0].isupper() else c.gloss
                parts.append(f"{adj_cap} {substantive.lower()}")
                if idx + 1 < n and constituents[idx+1].role not in [SyntacticRole.JARR_MAJRUR, SyntacticRole.MUDAF, SyntacticRole.FIL_MUDARI]:
                    parts.append("is")
                    clause_has_khabar = True
                idx += 1
                continue
                
            if c.role == SyntacticRole.MUDAF:
                # Chained annexation check: e.g. مقدار حركة الفلك
                if idx + 1 < n and constituents[idx+1].role == SyntacticRole.MUDAF:
                    if parts and not any(parts[-1].endswith(prep) for prep in ["of", "from", "to", "in", "upon", "by", "between"]) and parts[-1] not in ["is", ", and"]:
                        parts.append("is")
                        clause_has_khabar = True
                    article = "the " if not parts or parts[-1] in ["is", "in", "of", "to"] else ""
                    connector = "to" if c.clean_lemma in ["مفتاح", "طريق", "سبيل", "باب"] else "of"
                    parts.append(f"{article}{c.gloss} {connector}")
                    idx += 1
                    continue

                if idx + 1 < n and constituents[idx+1].role == SyntacticRole.MUD_ILAYH:
                    mud_ilayh = constituents[idx+1]
                    clean_mud = mud_ilayh.gloss.replace('the ', '')
                    clean_mud_def = f"the {clean_mud}" if mud_ilayh.is_definite and not clean_mud.startswith("the ") else clean_mud
                    
                    if c.clean_lemma == 'كل':
                        parts.append(f"every {clean_mud}")
                        idx += 2
                        continue
                        
                    if c.clean_lemma == 'طلب':
                        parts.append(f"Seeking {clean_mud}")
                        idx += 2
                        continue
                        
                    if not parts or parts[-1] in [", and"]:
                        head_cap = c.gloss.capitalize()
                        if c.clean_lemma == "خير":
                            parts.append(f"The best of {clean_mud_def}")
                        elif c.clean_lemma == "دوام":
                            parts.append(f"The permanence of a {clean_mud}")
                        elif c.clean_lemma == "حب":
                            parts.append(f"Love of {clean_mud_def}")
                        elif c.clean_lemma == "سلامة":
                            parts.append(f"The safety of {clean_mud_def}")
                        else:
                            clean_head = head_cap.replace("The ", "")
                            parts.append(f"The {clean_head} of {clean_mud_def}")
                        idx += 2
                        continue
                        
                    if parts and any(parts[-1].endswith(v) for v in ["perceives", "knows", "necessitates"]):
                        parts.append(f"the {c.gloss} of {clean_mud_def}")
                        idx += 2
                        continue
                        
                    if parts and not any(parts[-1].endswith(prep) for prep in ["of", "from", "to", "in", "upon", "by", "between"]) and parts[-1] not in ["is", ", and"]:
                        parts.append("is")
                        clause_has_khabar = True
                    connector = "to" if c.clean_lemma in ['مفتاح', 'طريق', 'سبيل', 'باب'] else "of"
                    article = "the " if not parts or parts[-1] == "is" else ""
                    parts.append(f"{article}{c.gloss} {connector} {clean_mud_def}")
                    clause_has_khabar = True
                    idx += 2
                    continue
                else:
                    parts.append(c.gloss)
                    idx += 1
                    continue
                    
            if c.role == SyntacticRole.MUD_ILAYH:
                idx += 1
                continue
                
            if c.role == SyntacticRole.PARTICLE and c.clean_lemma in ['هو', 'هي']:
                if parts and parts[-1] != "is":
                    parts.append("is")
                clause_has_khabar = True
                idx += 1
                continue
                
            if c.role == SyntacticRole.KHABAR:
                if parts and parts[-1] not in ["is", ", and"]:
                    parts.append("is")
                clause_has_khabar = True
                if c.suffix_gloss:
                    sfx = "its" if c.clean_lemma in ["أوسط"] else c.suffix_gloss
                    parts.append(f"{sfx} {c.gloss}")
                    idx += 1
                    continue
                if idx + 1 < n and constituents[idx+1].role == SyntacticRole.NAT_SIFAH:
                    adj = constituents[idx+1]
                    if idx + 2 < n and constituents[idx+2].role == SyntacticRole.JARR_MAJRUR:
                        parts.append(f"{c.gloss}, {adj.gloss}")
                        idx += 2
                        continue
                    else:
                        parts.append(f"a {adj.gloss} {c.gloss}")
                        idx += 2
                        continue
                else:
                    g = c.gloss
                    if c.clean_lemma in ["أعظم", "أكبر", "أفضل", "أحسن", "أكثر", "أقل", "أضر"]:
                        parts.append(g)
                    elif not c.is_definite and not g.startswith("a ") and not g.startswith("the ") and not g.startswith("an "):
                        if g in ["good", "evil", "pure", "light", "darkness", "one", "subsidiary", "social", "originated", "composite", "that which", "between", "a mean"]:
                            parts.append(g)
                        elif g[0] in "aeiou":
                            parts.append(f"an {g}")
                        else:
                            parts.append(f"a {g}")
                    else:
                        parts.append(g)
                    idx += 1
                    continue
                    
            if c.role == SyntacticRole.FIL_MUDARI:
                clause_has_khabar = True
                if parts and parts[-1] in ["does not", "not"]:
                    parts.append(c.gloss)
                elif parts and parts[-1] not in [", and"]:
                    if any(w in parts[-1] for w in ["substance", "thing", "intellect", "man", "creator", "soul"]):
                        parts.append(f"that {c.gloss}")
                    elif parts[-1] == "that which":
                        parts.append(c.gloss)
                    else:
                        parts.append(c.gloss)
                else:
                    parts.append(c.gloss)
                idx += 1
                continue
                
            if c.role == SyntacticRole.MAFUL_BIH:
                if idx + 1 < n and constituents[idx+1].role == SyntacticRole.NAT_SIFAH:
                    next_c = constituents[idx+1]
                    parts.append(f"{c.gloss} of {next_c.gloss.replace('the ', '')}")
                    idx += 2
                    continue
                else:
                    parts.append(c.gloss)
                    idx += 1
                    continue
                    
            if c.role == SyntacticRole.NAFY_HARF:
                if c.clean_lemma == "لا" and idx + 1 < n and constituents[idx+1].clean_lemma == "شريك":
                    parts.append("having no partner")
                    idx += 2
                    if idx < n and constituents[idx].clean_lemma == "له":
                        idx += 1
                    continue
                elif c.clean_lemma == "لا" and idx + 1 < n and constituents[idx+1].clean_lemma == "يعلى":
                    parts.append("is not prevailed upon")
                    clause_has_khabar = True
                    idx += 2
                    if idx < n and constituents[idx].clean_lemma == "عليه":
                        idx += 1
                    continue
                elif c.clean_lemma == "لا" and idx + 1 < n and constituents[idx+1].role == SyntacticRole.FIL_MUDARI:
                    parts.append("does not")
                    idx += 1
                    continue
                parts.append(c.gloss)
                idx += 1
                continue
                
            if c.role == SyntacticRole.JARR_MAJRUR:
                if not explicit_khabar_present and not clause_has_khabar and parts and parts[-1] not in ["is", ", and"]:
                    parts.append("is")
                    clause_has_khabar = True

                if c.prefix_gloss:
                    parts.append(f"{c.prefix_gloss} {c.gloss}")
                    idx += 1
                    continue
                else:
                    prep_word = c.gloss
                    if c.clean_lemma == "من":
                        if parts and any(parts[-1].endswith(comp) for comp in ["greater", "better", "larger", "more", "harmful"]):
                            prep_word = "than"
                        elif parts and any(parts[-1].endswith(w) for w in ["transition", "from"]):
                            prep_word = "from"
                        elif parts and "composite" in parts[-1]:
                            prep_word = "of"
                        elif parts and "subsidiary" in parts[-1]:
                            prep_word = "to"
                        elif idx + 1 < n and constituents[idx+1].clean_lemma == "المحال":
                            prep_word = "of"
                        else:
                            prep_word = "from"
                    elif c.clean_lemma == "إلى" and parts and "dependent" in parts[-1]:
                        prep_word = "upon"
                        
                    if idx + 1 < n and constituents[idx+1].role not in [SyntacticRole.KHABAR, SyntacticRole.MUDAF]:
                        maj = constituents[idx+1]
                        sfx = f"{maj.suffix_gloss} " if maj.suffix_gloss else ""
                        art = "a " if maj.clean_lemma in ["صانع"] else ""
                        clean_maj = maj.gloss
                        if idx + 2 < n and constituents[idx+2].role == SyntacticRole.NAT_SIFAH:
                            maj_adj = constituents[idx+2]
                            clean_maj = f"{maj_adj.gloss} {clean_maj}"
                            idx += 1
                        parts.append(f"{prep_word} {art}{sfx}{clean_maj}")
                        idx += 2
                        if idx < n and constituents[idx].role == SyntacticRole.ATF_HARF and idx + 1 < n and constituents[idx+1].role == SyntacticRole.MATUF:
                            parts[-1] += ","
                        continue
                    else:
                        parts.append(prep_word)
                        idx += 1
                        continue
                        
            parts.append(c.gloss)
            idx += 1
            
        result = " ".join(parts).strip()
        result = re.sub(r'\s+', ' ', result)
        result = result.replace(' ,', ',').replace(' .', '.')
        if not result.endswith('.'):
            result += '.'
        return result
