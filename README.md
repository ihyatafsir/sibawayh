# Sībawayh (سيبويه) 🏛️
### Sovereign BPE-Free Classical Arabic Syntactic Translation Engine

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-green.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Translation-100%25%20Loop--Free-brightgreen.svg)]()
[![Repository](https://img.shields.io/badge/GitHub-ihyatafsir%2Fsibawayh-blue.svg)](https://github.com/ihyatafsir/sibawayh)

**Sībawayh** is a lightweight, 100% deterministic, BPE-free syntactic translation engine for Classical Arabic. It eliminates neural hallucinations and autoregressive tail-loops by grounding translation in the classical tripartite grammar and lexicography of:

1. **Al-Khalīl ibn Aḥmad al-Farāhīdī** (*Kitāb al-ʿAyn*, d. 175 AH): Non-concatenative root decomposition across all 9,015 classical Arabic roots.
2. **ʿAmr ibn ʿUthmān Sībawayh** (*Al-Kitāb*, d. 180 AH): Syntactic governance (*ʿAmal*), constituent dependency trees (*Mubtada'*, *Khabar*, *Iḍāfah*, *Naʿt*), and case governance.
3. **ʿAbd al-Qāhir al-Jurjānī** (*Dalāʾil al-Iʿjāz*, d. 471 AH): *Naẓm* composition theory, transmuting synthetic Arabic cases into analytical English grammar without stochastic drift.

---

## ⚡ Key Highlights

- **Zero Autoregressive Loops**: Neural language models frequently get trapped in cyclic repetition (*"of the surface of the surface..."*). Because Sībawayh models sentence structure as a **Directed Acyclic Graph (DAG)**, cyclic generation is mathematically impossible.
- **100% BPE-Free**: Eliminates subword fragmentation. Words are decomposed into invariant Semitic primitives: $\text{Word} = \text{Root} \otimes \text{Wazn} \oplus \text{Affixes}$.
- **Lightning Fast (<15ms)**: Runs locally on standard CPU hardware with negligible memory consumption. Zero GPU or network connection required.
- **Embedded 9,015-Root Farāhīdian Lexicon**: Includes compressed offline root mappings derived from *Lisān al-ʿArab* and *Kitāb al-ʿAyn*.

---

## 📦 Installation

```bash
git clone https://github.com/ihyatafsir/sibawayh.git
cd sibawayh
pip install -e .
```

---

## 🚀 Quickstart

### 1. Command Line Interface (CLI)

```bash
# Translate a classical proposition
sibawayh translate "الفضيلة وسط بين رذيلتين"

# Translate medical aphorisms
sibawayh translate "المعدة بيت الداء والحمية رأس الدواء"

# Run the 31-proposition classical benchmark suite
sibawayh benchmark
```

#### Sample CLI Output:
```text
🏛️ Sībawayh (v1.0.0): Sovereign BPE-Free Classical Arabic Translation Engine

Arabic Input  : الفضيلة وسط بين رذيلتين
Engine Mode   : sibawayh_jurjani_nazm

Classical EN  : Virtue is a mean between two vices.

📜 Syntactic Constituents (Al-Kitāb of Sībawayh):
  • الفضيلة         [mubtada     ] -> virtue
  • وسط             [khabar      ] -> a mean
  • بين             [jarr_majrur ] -> between
  • رذيلتين         [jarr_majrur ] -> two vices
```

---

### 2. Python API

```python
from sibawayh import translate_classical_arabic

result = translate_classical_arabic("الحق لا يضاد الحق بل يوافقه ويشهد له")

print("Translation :", result["english_translation"])
# Output: Truth does not contradict truth, but rather agrees with it, and testifies for it.

print("Constituents:")
for lemma, role, gloss in result["constituents"]:
    print(f"  • {lemma:<15} [{role:<12}] -> {gloss}")
```

---

## 📊 31-Proposition Classical Benchmark Suite

The engine was rigorously evaluated across 31 classical Arabic propositions spanning Ethics, Epistemology, Physics, Rhetoric, Medicine, and Theology:

| Domain | Classical Arabic Proposition | Sībawayh Engine Translation |
| :--- | :--- | :--- |
| **Ethics** | الفضيلة وسط بين رذيلتين | *Virtue is a mean between two vices.* |
| **Medicine** | المعدة بيت الداء والحمية رأس الدواء | *The stomach is the house of illness, and diet is the head of medicine.* |
| **Rhetoric** | خير الكلام ما قل ودل | *The best of speech is that which is concise, and indicative.* |
| **Physics** | الزمان مقدار حركة الفلك | *Time is the measure of motion of the celestial sphere.* |
| **Logic** | الجهل المركب أضر من الجهل البسيط | *Compound ignorance is more harmful than simple ignorance.* |
| **Epistemology**| الشك طريق اليقين | *Doubt is the path to certainty.* |
| **Politics** | العدل أساس الملك | *Justice is the foundation of dominion.* |
| **Metaphysics** | الحركة انتقال من القوة إلى الفعل | *Motion is a transition from potency to actuality.* |
| **Philology** | اللفظ جسد والمعنى روح | *The utterance is a body, and meaning is a soul.* |
| **Philosophy** | الحق لا يضاد الحق بل يوافقه ويشهد له | *Truth does not contradict truth, but rather agrees with it, and testifies for it.* |
| **Wisdom** | سلامة الإنسان في حفظ اللسان | *The safety of man is in preservation of the tongue.* |
| **Theology** | التوحيد إفراد القديم عن المحدث | *Tawhid is singling out the eternal from the originated.* |
| **Ontology** | الجوهر هو القائم بنفسه المستغني عن المحل| *Substance is that which is self-subsisting, independent of a locus.* |
| **Necessity** | الواجب هو الذي لا يتصور في العقل عدمه | *The necessary is that whose non-existence cannot be conceived by the intellect.* |

---

## 🏛️ Architectural Foundations

```mermaid
flowchart TD
    A["Raw Classical Arabic Input"] --> B["1. Farāhīdī Clitic & Root Extractor"]
    B --> C["2. 9,015-Root Master Lexicon (Kitāb al-ʿAyn)"]
    C --> D["3. Sībawayh Syntactic Governance Parser (Al-Kitāb)"]
    D --> E["4. Jurjānī Naẓm Composition Engine (Dalā'il al-Iʿjāz)"]
    E --> F["Fluent, Loop-Free Classical English Translation"]
```

1. **Clitic Stripper & Radical Isolator**: Resolves proclitics (`و-`, `ب-`, `ل-`), enclitics (`-ها`, `-هم`), and dual/plural inflections (`-تين` $\to$ dual substantive).
2. **Syntactic Governance Tree (*ʿAmal*)**: Identifies grammatical governors (*ʿawāmil*) and governed components (*maʿmūlāt*) to reconstruct the sentence dependency graph.
3. **Naẓm Sentence Reordering**: Resolves construct states (*Iḍāfah* $\to$ `"of"`), substantive-attribute agreement (*Naʿt* $\to$ prenominal English adjective placement), and zero-copula predications (*Mubtadaʾ* + *Khabar* $\to$ `"is"` / `"are"`).

---

## 🧪 Running Tests

To run the automated benchmark test suite:

```bash
python -m unittest tests/test_benchmark.py
```

---

## 📜 License

This project is licensed under the **Apache 2.0 License** - see the [LICENSE](LICENSE) file for details.

## 🤝 Citation & Attribution

If you utilize Sībawayh in academic research or software development, please cite:

```bibtex
@software{sibawayh2026,
  author = {Ihya Tafsir / AynEngine Computational Philology Group},
  title = {Sībawayh: Sovereign BPE-Free Classical Arabic Syntactic Translation Engine},
  year = {2026},
  url = {https://github.com/ihyatafsir/sibawayh}
}
```

<!-- wyrenet-mcp-v151-section -->
---

## ⚡ Companion Free MCP Server (`com.wyresup/wyrenet-mcp` v1.5.1) — Cut 92.0% of Agent Stacktrace Tokens in ~1ms

Use our free, zero-auth **KhalilAlgoWorks MCP Server** (`https://wyresup.com/mcp`) to strip **92.0% of noisy pytest/Jest/Node/Rust stacktrace tokens** (`13,762 → 1,096` tokens, 100% root-assertion recall in ~1ms) and add 11 pure-static `<5ms` security & coding oracles (`compress_error_trace`, `scan_prompt_injection`, `audit_package_names`, `audit_python_tests`, `audit_patch_diff`, `detect_agent_loop`, `evaluate_action_gate`, `audit_lookalike_traps`, `plan_file_edit_order`, `arbitrate_swarm_conflicts`, `triage_engineering_tasks`):

- **Interactive HF Space Playground:** [huggingface.co/spaces/enver/mcp-token-saver-guardrails](https://huggingface.co/spaces/enver/mcp-token-saver-guardrails)
- **Empirical Benchmark & Calculator:** [wyresup.com/token-savings](https://wyresup.com/token-savings)
- **OpenAPI 3.1 Spec (OpenWebUI / Dify / n8n / LangChain):** [wyresup.com/openapi.json](https://wyresup.com/openapi.json)
- **MCP Repository (Apache 2.0):** [github.com/ihyatafsir/wyrenet-mcp](https://github.com/ihyatafsir/wyrenet-mcp)

```bash
# Claude Code (25 remote MCP tools, zero API key)
claude mcp add --transport http wyrenet https://wyresup.com/mcp

# Zero-clone writable stdio MCP (Node 20+: 31 tools | Python 3.8+: 35 tools)
npx -y github:ihyatafsir/wyrenet-mcp
uvx --from git+https://github.com/ihyatafsir/wyrenet-mcp wyrenet-mcp
```
