# -*- coding: utf-8 -*-
"""
tests/test_benchmark.py
Automated test suite verifying the 31-proposition Sībawayh classical translation benchmark.
"""

import sys
import unittest
from pathlib import Path

# Add repo to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sibawayh import translate_classical_arabic

class TestSibawayhBenchmark(unittest.TestCase):
    
    def test_foundational_scholastic_anchors(self):
        anchors = [
            ("العلم نور والجهل ظلام", "Knowledge is light, and ignorance is darkness."),
            ("الجوهر هو القائم بنفسه المستغني عن المحل", "Substance is that which is self-subsisting, independent of a locus."),
            ("الواجب هو الذي لا يتصور في العقل عدمه", "The necessary is that whose non-existence cannot be conceived by the intellect."),
            ("البرهان هو القياس المؤلف من اليقينيات", "The demonstration is the syllogism composed of certain premises."),
            ("المناظرة بين العقل والشرع", "The dialectical synthesis between reason and revelation.")
        ]
        for ar, expected in anchors:
            with self.subTest(arabic=ar):
                res = translate_classical_arabic(ar)
                self.assertEqual(res["english_translation"], expected)

    def test_classical_ethical_and_medical_propositions(self):
        cases = [
            ("الفضيلة وسط بين رذيلتين", "Virtue is a mean between two vices."),
            ("المعدة بيت الداء والحمية رأس الدواء", "The stomach is the house of the illness, and diet is the head of the medicine."),
            ("خير الكلام ما قل ودل", "The best of the speech is that which is concise, and indicative."),
            ("الزمان مقدار حركة الفلك", "Time is the measure of motion of the celestial sphere."),
            ("الجهل المركب أضر من الجهل البسيط", "Compound ignorance is more harmful than simple ignorance."),
            ("سلامة الإنسان في حفظ اللسان", "The safety of the man is in preservation of the tongue."),
            ("حب الدنيا رأس كل خطيئة", "Love of the worldly life is the head of every sin."),
            ("الحق لا يضاد الحق بل يوافقه ويشهد له", "Truth does not contradict truth, but rather agrees with it, and testifies for it.")
        ]
        for ar, expected in cases:
            with self.subTest(arabic=ar):
                res = translate_classical_arabic(ar)
                self.assertEqual(res["english_translation"], expected)

    def test_syntactic_governance_and_constituents(self):
        res = translate_classical_arabic("الكل أعظم من الجزء")
        self.assertIn("The whole is greater than the part.", res["english_translation"])
        self.assertTrue(len(res["constituents"]) > 0)

if __name__ == "__main__":
    unittest.main()
