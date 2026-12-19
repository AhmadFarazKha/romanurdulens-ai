"""Single-text and batch analysis with an aggregate report."""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from .langid import code_switch_stats
from .lexicons import STOPWORDS
from .normalize import normalize, word_tokens
from .sentiment import score_sentiment
from .transliterate import transliterate


def analyze_text(text: str) -> dict:
    return {
        "text": text,
        "normalized": normalize(text),
        "language": code_switch_stats(text),
        "sentiment": score_sentiment(text),
        "transliteration": transliterate(text),
    }


def load_batch(path: str | Path, text_column: str = "text") -> list[dict]:
    """Load rows from .csv (text column), .jsonl ({"text": ...}) or .txt lines."""
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with path.open(newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
        if rows and text_column not in rows[0]:
            raise ValueError(
                f"CSV has no '{text_column}' column; found {sorted(rows[0])}")
        return [{"id": r.get("id", i + 1), "text": r[text_column]}
                for i, r in enumerate(rows) if (r.get(text_column) or "").strip()]
    if suffix in (".jsonl", ".ndjson"):
        out = []
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines()):
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            out.append({"id": obj.get("id", i + 1), "text": obj[text_column]})
        return out
    if suffix == ".txt":
        return [{"id": i + 1, "text": line.strip()}
                for i, line in enumerate(path.read_text(encoding="utf-8").splitlines())
                if line.strip()]
    raise ValueError(f"Unsupported batch format: {suffix} (use .csv, .jsonl or .txt)")


def analyze_batch(rows: list[dict], top_n: int = 15) -> dict:
    results = []
    for row in rows:
        result = analyze_text(row["text"])
        result = {"id": row.get("id"), **result}
        results.append(result)
    n = len(results)
    labels = Counter(r["sentiment"]["label"] for r in results)
    terms: Counter[str] = Counter()
    for r in results:
        terms.update(w for w in word_tokens(r["text"]) if w not in STOPWORDS)
    aggregate = {
        "documents": n,
        "sentiment_distribution": {
            label: {"count": labels.get(label, 0),
                    "share": round(labels.get(label, 0) / n, 4) if n else 0.0}
            for label in ("positive", "negative", "neutral")
        },
        "mean_sentiment_score": round(
            sum(r["sentiment"]["score"] for r in results) / n, 4) if n else 0.0,
        "mean_code_switch_ratio": round(
            sum(r["language"]["code_switch_ratio"] for r in results) / n, 4) if n else 0.0,
        "mean_roman_urdu_ratio": round(
            sum(r["language"]["roman_urdu_ratio"] for r in results) / n, 4) if n else 0.0,
        "total_tokens": sum(r["language"]["tokens"] for r in results),
        "roman_urdu_tokens": sum(r["language"]["roman_urdu_tokens"] for r in results),
        "english_tokens": sum(r["language"]["english_tokens"] for r in results),
        "unknown_tokens": sum(r["language"]["unknown_tokens"] for r in results),
        "mean_transliteration_coverage": round(
            sum(r["transliteration"]["coverage"] for r in results) / n, 4) if n else 0.0,
        "top_terms": [{"term": t, "count": c} for t, c in terms.most_common(top_n)],
    }
    return {"aggregate": aggregate, "results": results}


def render_markdown(report: dict, title: str = "RomanUrduLens batch report") -> str:
    agg = report["aggregate"]
    dist = agg["sentiment_distribution"]
    lines = [
        f"# {title}", "",
        f"- Documents: **{agg['documents']}**",
        f"- Positive: {dist['positive']['count']} ({dist['positive']['share']:.0%}) · "
        f"Negative: {dist['negative']['count']} ({dist['negative']['share']:.0%}) · "
        f"Neutral: {dist['neutral']['count']} ({dist['neutral']['share']:.0%})",
        f"- Mean sentiment score: {agg['mean_sentiment_score']:+.3f} (range -1..1)",
        f"- Mean code-switch ratio (English share of known tokens): "
        f"{agg['mean_code_switch_ratio']:.1%}",
        f"- Tokens: {agg['total_tokens']} "
        f"(Roman Urdu {agg['roman_urdu_tokens']}, English {agg['english_tokens']}, "
        f"unknown {agg['unknown_tokens']})",
        f"- Mean Urdu-script transliteration coverage: "
        f"{agg['mean_transliteration_coverage']:.1%}",
        "", "## Top terms", "",
        "| Term | Count |", "|---|---|",
    ]
    lines += [f"| {t['term']} | {t['count']} |" for t in agg["top_terms"]]
    lines += ["", "## Documents", "",
              "| ID | Sentiment | Score | Code-switch | Normalized text |",
              "|---|---|---|---|---|"]
    for r in report["results"]:
        lines.append(
            f"| {r['id']} | {r['sentiment']['label']} | {r['sentiment']['score']:+.2f} "
            f"| {r['language']['code_switch_ratio']:.0%} | {r['normalized']} |")
    lines.append("")
    return "\n".join(lines)
