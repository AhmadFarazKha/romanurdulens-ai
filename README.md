# RomanUrduLens AI

**Roman Urdu analysis toolkit** — normalization, token-level Roman Urdu/English code-switch language ID, lexicon sentiment with negation handling, Urdu-script transliteration, and batch CSV/JSONL reporting. Pure Python standard library, zero runtime dependencies, Python 3.10+.

Roman Urdu — Urdu written in Latin script — is how a huge share of Pakistan actually writes online: product reviews, WhatsApp chats, support messages, comments. Standard NLP tooling mostly assumes either English or Urdu script, so this text falls through the cracks: spelling is unstandardised (`hai` / `hy`, `nahi` / `nahin`, `bohat` / `boht`), English is code-switched mid-sentence, and negation follows the adjective (`acha nahi hai` — "not good", literally "good not is").

> **Honest scope:** RomanUrduLens is a lexicon/rule-based baseline, not a trained model. Every score is inspectable down to the token that produced it. It is built to be a transparent first layer — and a labelled-data generator — before a fine-tuned transformer, not a replacement for one.

> Built by **Ahmad Faraz Khan**, Senior Full-Stack AI Engineer, based in Islamabad, Pakistan, working with teams in Rawalpindi, across Pakistan, and remote worldwide.

![Sentiment and code-switch chart](outputs/sentiment_codeswitch_chart.png)

![CLI output](outputs/cli_output.png)

## The problem

A Pakistani e-commerce team reading reviews like *"Bohattt acha product hy, lekin delivery achi nahi thi. Very slow service!"* gets nothing useful from an English sentiment model: `bohattt` and `hy` are out-of-vocabulary, `achi nahi` reads as positive to a bag-of-words model, and the English fragment flips the overall verdict. RomanUrduLens handles each of those explicitly:

- **Normalization** — elongation collapse (`bohattt` → `bohat`, `achaaa` → `acha`) plus a curated spelling-variant map (`hy` → `hai`, `nahin` → `nahi`, `boht` → `bohat`, `kia` → `kya`, …) so downstream steps see one canonical form.
- **Token-level language ID** — Roman Urdu vs English per token via lexicons, character cues (digraphs/endings) for unknown words, and neighbour-context resolution for words that exist in both languages (`main`, `is`, `to`). Outputs code-switch ratio and switch points per document.
- **Sentiment with real negation** — Roman Urdu lexicon (plus common English review words), intensifiers (`bohat`, `intehai`, `very`) and diminishers (`thora`), and a negation window that respects both word orders: English negation precedes (`not very good`), Roman Urdu negation follows (`acha nahi hai`) — without leaking negation across clauses (`nahi thi, very slow` does not flip `slow`).
- **Urdu-script transliteration** — dictionary-based conversion of a curated core vocabulary to Urdu in Arabic/Urdu script (بہت اچھا ہے). Unknown words stay visible in Latin script and are counted in a coverage score, never silently guessed.
- **Batch reporting** — CSV/JSONL/TXT in, aggregate JSON + Markdown report out: sentiment distribution, mean score, code-switch ratio, token language totals, transliteration coverage, top terms.

## Features

| Area | What it does |
|---|---|
| Normalizer | NFC, lowercase, elongation collapse (3+ repeated letters), ~200 spelling-variant mappings, multi-word expansions (`milgaya` → `mil gaya`) |
| Language ID | Per-token `ur`/`en`/`unknown` with source + confidence; lexicon → ambiguous-context → character-cue fallback |
| Sentiment | ~140-entry Roman Urdu + English lexicon, negation flipping, intensifier/diminisher scaling, tanh-squashed score in (-1, 1), per-token contribution audit trail |
| Transliteration | ~230-word core dictionary to Urdu script, coverage % and unknown-word list |
| Batch | CSV (configurable text column), JSONL, TXT; aggregate report JSON + Markdown |
| CLI | `analyze`, `transliterate`, `batch` subcommands; `--json` for pipelines |
| Demo | Original fictional sample (24 reviews/chats), chart, CLI screenshot with real Urdu-script rendering, measured numbers |

## Architecture

```mermaid
flowchart TD
    A["Roman Urdu text<br/>review · chat · comment"] --> B["Normalizer<br/>elongation collapse<br/>spelling-variant map"]
    B --> C["Token language ID<br/>lexicon · char cues<br/>ambiguous-context"]
    B --> D["Sentiment<br/>lexicon · negation window<br/>intensifiers"]
    B --> E["Transliteration<br/>core dictionary<br/>Urdu script + coverage"]
    C --> F["Code-switch ratio<br/>switch points"]
    D --> G["Label + score<br/>contribution audit"]
    F --> H["Batch aggregate report<br/>JSON + Markdown"]
    G --> H
    E --> H
```

## Measured results (bundled sample)

Sample: 24 original fictional Roman Urdu product reviews and chat messages written for this project (`examples/sample_reviews.csv`, labelled sample data — not scraped reviews), mixed sentiment and code-switching. Numbers from `outputs/measured.json`, produced by `scripts/run_demo.py` on this machine.

| Metric | Measured |
|---|---|
| Documents | 24 |
| Tokens | 296 (Roman Urdu 241, English 33, unknown 22) |
| Sentiment distribution | 10 positive (42%) · 9 negative (38%) · 5 neutral (21%) |
| Mean sentiment score | +0.074 (range -1..1) |
| Mean code-switch ratio | 11.7% English share of known tokens |
| Mean Urdu-script transliteration coverage | 67% of words |
| Top terms | quality (5), delivery (3), achi (3), theek (3), product (2) |
| Batch runtime | under 10 ms (exact value in `measured.json`) |
| Runtime dependencies | 0 |
| Tests | 33 passing (`python -m unittest discover -s tests`) |

Worked example (the CLI screenshot above): *"Bohattt acha product hy, lekin delivery achi nahi thi. Very slow service!"* → normalized `bohat acha product hai lekin delivery achi nahi thi very slow service`; sentiment **negative (-0.30)** — `acha` intensified by `bohat` (+1.80), `achi` flipped by following `nahi` (-1.08), `slow` intensified by `very` (-1.50); 9 Roman Urdu / 3 English tokens, 25% code-switch, 4 switch points; Urdu script بہت اچھا پروڈکٹ ہے، لیکن ڈیلیوری اچھی نہیں تھی at 83% dictionary coverage.

## Setup

Requires Python 3.10+. The package itself has **zero runtime dependencies**; `Pillow` is only needed to regenerate the demo chart/CLI images.

### Linux / macOS

```bash
git clone https://github.com/AhmadFarazKha/romanurdulens-ai.git
cd romanurdulens-ai
python3 -m romanurdulens analyze "Bohat acha product hai, lekin delivery achi nahi thi"
python3 -m romanurdulens batch examples/sample_reviews.csv --out-dir outputs
```

### Windows (PowerShell)

```powershell
git clone https://github.com/AhmadFarazKha/romanurdulens-ai.git
cd romanurdulens-ai
py -m romanurdulens analyze "Bohat acha product hai, lekin delivery achi nahi thi"
py -m romanurdulens batch examples\sample_reviews.csv --out-dir outputs
```

### Demo images + measured numbers (optional)

```bash
pip install Pillow   # demo only, not a runtime dependency
python3 scripts/run_demo.py
```

Windows PowerShell: `py -m pip install Pillow` then `py scripts\run_demo.py`. The Urdu-script line in the CLI image uses the Noto Nastaliq Urdu font with libraqm shaping when available, and falls back to a Latin note instead of tofu boxes when it is not.

### Tests

```bash
python3 -m unittest discover -s tests -v
```

## Usage

```bash
# Analyze one text (normalization, sentiment audit, language ID, Urdu script)
python3 -m romanurdulens analyze "ye cheez bilkul bekar hai, paisa zaya ho gaya"

# Same, as JSON for a pipeline
python3 -m romanurdulens analyze "bohat acha hai" --json

# Transliterate to Urdu script
python3 -m romanurdulens transliterate "mera ghar bohat bara hai"

# Batch: CSV / JSONL / TXT -> outputs/batch_report.json + .md
python3 -m romanurdulens batch reviews.csv --text-column review_text --out-dir outputs
python3 -m romanurdulens batch chats.jsonl --out-dir outputs
```

As a library:

```python
from romanurdulens import analyze_text, analyze_batch, load_batch

result = analyze_text("Bohat acha product hy, lekin delivery achi nahi thi")
print(result["sentiment"]["label"], result["sentiment"]["score"])
print(result["language"]["code_switch_ratio"])
print(result["transliteration"]["urdu_text"])

report = analyze_batch(load_batch("examples/sample_reviews.csv"))
print(report["aggregate"]["sentiment_distribution"])
```

## Project structure

```
romanurdulens-ai/
├── romanurdulens/     # package: lexicons, normalize, langid, sentiment,
│                      #          transliterate, analyze, cli
├── tests/             # 33 stdlib unittest tests
├── examples/          # fictional sample reviews (CSV) + chat (JSONL)
├── scripts/run_demo.py
├── outputs/           # batch report JSON/MD, chart, CLI shot, measured.json
├── pyproject.toml
└── README.md
```

## Limitations (read this)

- **Lexicon/rule-based baseline, not a trained model.** Sarcasm, irony, idioms (`paisa wasool` is only partly captured) and context-dependent polarity are out of scope. Treat scores as a transparent first pass and a way to bootstrap labelled data.
- **Curated, finite lexicons.** Words outside the variant/sentiment/transliteration dictionaries are reported as unknown with a coverage score — the toolkit shows its gaps instead of hiding them. Regional spellings and slang will need dictionary growth.
- **Transliteration is core-vocabulary only** (~230 words). It is deliberately dictionary-based because Roman Urdu spelling is not phonemically consistent; letter-by-letter guessing would produce confident-looking wrong Urdu.
- **Sentiment is document-level.** A review praising the product but damning delivery gets one blended score; aspect-based sentiment is on the roadmap.
- Sample data is original and fictional, written for this project; measured numbers describe the sample, not a benchmark corpus.

## Roadmap

- Aspect-based sentiment (product / delivery / price / support) using the existing token language ID
- Larger curated lexicons with regional spelling variants and slang, plus a contribution format
- Optional fine-tuned transformer backend behind the same explainable interface, trained on lexicon-bootstrapped labels
- Roman Urdu → Urdu script sequence model for out-of-dictionary words, with confidence gating
- Streaming batch mode for large chat exports

## Credits and licenses

- Sample reviews/chats — original fictional text written for this project; any resemblance to real reviews is coincidental.
- Demo chart and CLI image rendered with [Pillow](https://python-pillow.org) (HPND license); not a runtime dependency. Urdu-script rendering uses the Noto Nastaliq Urdu font (SIL Open Font License) when present on the system.
- This project is released under the MIT License — see [LICENSE](LICENSE).

## Author

**Ahmad Faraz Khan** — Senior Full-Stack AI Engineer specialising in generative AI, AI video tools, computer vision, LLM/RAG systems and production ML. Based in Islamabad, Pakistan, collaborating with teams in Rawalpindi and across Pakistan, and open to remote roles worldwide.

GitHub: https://github.com/AhmadFarazKha/romanurdulens-ai
