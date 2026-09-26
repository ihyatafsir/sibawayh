#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
examples/demo.py
Demonstration of the Sībawayh sovereign translation API.
"""

from sibawayh import translate_classical_arabic

def main():
    propositions = [
        "الفضيلة وسط بين رذيلتين",
        "المعدة بيت الداء والحمية رأس الدواء",
        "خير الكلام ما قل ودل",
        "الزمان مقدار حركة الفلك",
        "الحق لا يضاد الحق بل يوافقه ويشهد له"
    ]
    
    print("=" * 80)
    print("   SĪBAWAYH CLASSICAL ARABIC TRANSLATION DEMO")
    print("=" * 80)
    
    for s in propositions:
        res = translate_classical_arabic(s)
        print(f"\nArabic Input : {res['arabic_input']}")
        print(f"Classical EN : {res['english_translation']}")
        print(f"Engine Mode  : {res['engine']}")
        print("Constituents :")
        for lemma, role, gloss in res['constituents']:
            print(f"  • {lemma:<14} [{role:<12}] -> {gloss}")

if __name__ == '__main__':
    main()
