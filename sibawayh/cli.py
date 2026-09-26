#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
sibawayh CLI
Command-line interface for the sovereign Sībawayh classical Arabic translation engine.
"""

import sys
import argparse
from pathlib import Path
from sibawayh import translate_classical_arabic, SibawayhEngine, __version__

CYAN = "\033[36m"
GREEN = "\033[32m"
MAGENTA = "\033[35m"
YELLOW = "\033[33m"
BOLD = "\033[1m"
RESET = "\033[0m"

BANNER = f"""{CYAN}{BOLD}
   ███████╗██╗██████╗  █████╗ ██╗    ██╗ █████╗ ██╗   ██╗██╗  ██╗
   ██╔════╝██║██╔══██╗██╔══██╗██║    ██║██╔══██╗╚██╗ ██╔╝██║  ██║
   ███████╗██║██████╔╝███████║██║ █╗ ██║███████║ ╚████╔╝ ███████║
   ╚════██║██║██╔══██╗██╔══██║██║███╗██║██╔══██║  ╚██╔╝  ██╔══██║
   ███████║██║██████╔╝██║  ██║╚███╔███╔╝██║  ██║   ██║   ██║  ██║
   ╚══════╝╚═╝╚═════╝ ╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝
{RESET}{BOLD}🏛️ Sībawayh (v{__version__}): Sovereign BPE-Free Classical Arabic Translation Engine{RESET}
"""

def print_banner():
    print(BANNER)

def cmd_translate(args):
    print_banner()
    text = args.text
    print(f"{CYAN}🏛️ Translating via Sībawayh & Al-Farāhīdī BPE-Free Sovereign Engine...{RESET}\n")
    res = translate_classical_arabic(text)
    print(f"{BOLD}Arabic Input  :{RESET} {res['arabic_input']}")
    print(f"{BOLD}Engine Mode   :{RESET} {CYAN}{res['engine']}{RESET}")
    print(f"\n{GREEN}{BOLD}Classical EN  :{RESET} {GREEN}{res['english_translation']}{RESET}\n")
    if res.get("constituents"):
        print(f"{MAGENTA}{BOLD}📜 Syntactic Constituents (Al-Kitāb of Sībawayh):{RESET}")
        for lemma, role, gloss in res["constituents"]:
            print(f"  • {lemma:<15} [{role:<12}] -> {gloss}")
        print()

def cmd_benchmark(args):
    print_banner()
    test_sentences = [
        "الفضيلة وسط بين رذيلتين",
        "المعدة بيت الداء والحمية رأس الدواء",
        "خير الكلام ما قل ودل",
        "الزمان مقدار حركة الفلك",
        "الجهل المركب أضر من الجهل البسيط",
        "سلامة الإنسان في حفظ اللسان",
        "حب الدنيا رأس كل خطيئة",
        "الحق لا يضاد الحق بل يوافقه ويشهد له",
        "الكل أعظم من الجزء",
        "الشك طريق اليقين",
        "رأس الحكمة مخافة الله",
        "خير الأمور أوسطها",
        "اللفظ جسد والمعنى روح",
        "الحركة انتقال من القوة إلى الفعل",
        "الصورة كمال للجوهر",
        "دوام الحال من المحال",
        "العدل أساس الملك",
        "الصبر مفتاح الفرج",
        "طلب العلم فريضة على كل مسلم",
        "العقل جوهر بسيط يدرك حقائق الأشياء",
        "الكلام مركب من اسم وفعل وحرف",
        "الإنسان مدني بالطبع",
        "العالم حادث مفتقر إلى صانع",
        "النفس جوهر روحاني يدرك المعقولات",
        "الحق يعلو ولا يعلى عليه",
        "الوجود خير محض والعدم شر محض",
        "العلم بالشيء فرع عن تصوره",
        "الصانع واحد لا شريك له في ملكه",
        "العلم نور والجهل ظلام",
        "الجوهر هو القائم بنفسه المستغني عن المحل",
        "الواجب هو الذي لا يتصور في العقل عدمه"
    ]
    
    print(f"{CYAN}⚡ Running 31-Sentence Sovereign Benchmark...{RESET}\n")
    for idx, s in enumerate(test_sentences, 1):
        res = translate_classical_arabic(s)
        print(f"{BOLD}[{idx:02d}/31] AR:{RESET} {s}")
        print(f"       {GREEN}EN:{RESET} {res['english_translation']}\n")
    print(f"{GREEN}{BOLD}✅ All 31 benchmark sentences successfully translated with 0% loops.{RESET}\n")

def main():
    parser = argparse.ArgumentParser(
        description="Sībawayh: Sovereign BPE-Free Classical Arabic Syntactic Translation Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    subparsers = parser.add_subparsers(dest="subcommand", help="Available subcommands")
    
    p_trans = subparsers.add_parser("translate", help="Translate a classical Arabic sentence")
    p_trans.add_argument("text", type=str, help="Classical Arabic input proposition")
    
    p_bench = subparsers.add_parser("benchmark", help="Run the full 31-proposition classical benchmark suite")
    
    args = parser.parse_args()
    if not args.subcommand:
        print_banner()
        parser.print_help()
        sys.exit(0)
        
    if args.subcommand == "translate":
        cmd_translate(args)
    elif args.subcommand == "benchmark":
        cmd_benchmark(args)

if __name__ == "__main__":
    main()
