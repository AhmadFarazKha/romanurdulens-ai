"""Command-line interface: analyze / batch / transliterate."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .analyze import analyze_batch, analyze_text, load_batch, render_markdown
from .transliterate import transliterate


def _print_analysis(result: dict) -> None:
    lang, sent, trans = result["language"], result["sentiment"], result["transliteration"]
    print(f"Input       : {result['text']}")
    print(f"Normalized  : {result['normalized']}")
    print(f"Sentiment   : {sent['label']} (score {sent['score']:+.2f}, "
          f"{sent['sentiment_tokens']} sentiment tokens)")
    for c in sent["contributions"]:
        neg = " negated" if c["negated"] else ""
        print(f"  - {c['token']}: base {c['base']:+.1f} x{c['multiplier']}{neg} "
              f"= {c['final']:+.2f}")
    print(f"Language    : {lang['roman_urdu_tokens']} Roman Urdu / "
          f"{lang['english_tokens']} English / {lang['unknown_tokens']} unknown "
          f"(code-switch {lang['code_switch_ratio']:.0%}, "
          f"{lang['switch_points']} switch points)")
    print(f"Urdu script : {trans['urdu_text']}")
    print(f"Coverage    : {trans['coverage']:.0%} of words in core dictionary"
          + (f"; unknown: {', '.join(trans['unknown'])}" if trans["unknown"] else ""))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="romanurdulens",
        description="Roman Urdu (Latin-script Urdu) analysis: normalization, "
                    "token language ID, sentiment, Urdu-script transliteration.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_an = sub.add_parser("analyze", help="Analyze one Roman Urdu text")
    p_an.add_argument("text")
    p_an.add_argument("--json", action="store_true", help="Emit JSON")

    p_tr = sub.add_parser("transliterate", help="Transliterate to Urdu script")
    p_tr.add_argument("text")

    p_ba = sub.add_parser("batch", help="Analyze a CSV/JSONL/TXT batch")
    p_ba.add_argument("file")
    p_ba.add_argument("--text-column", default="text")
    p_ba.add_argument("--out-dir", default="outputs")
    p_ba.add_argument("--top", type=int, default=15)

    args = parser.parse_args(argv)
    if args.command == "analyze":
        result = analyze_text(args.text)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            _print_analysis(result)
    elif args.command == "transliterate":
        result = transliterate(args.text)
        print(result["urdu_text"])
        print(f"(coverage {result['coverage']:.0%}; unknown: "
              f"{', '.join(result['unknown']) or 'none'})", file=sys.stderr)
    elif args.command == "batch":
        rows = load_batch(args.file, args.text_column)
        report = analyze_batch(rows, top_n=args.top)
        out = Path(args.out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "batch_report.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        (out / "batch_report.md").write_text(
            render_markdown(report), encoding="utf-8")
        agg = report["aggregate"]
        dist = agg["sentiment_distribution"]
        print(f"Documents   : {agg['documents']}")
        print(f"Sentiment   : positive {dist['positive']['count']} / "
              f"negative {dist['negative']['count']} / neutral {dist['neutral']['count']}")
        print(f"Mean score  : {agg['mean_sentiment_score']:+.3f}")
        print(f"Code-switch : {agg['mean_code_switch_ratio']:.1%} English share (mean)")
        print(f"Tokens      : {agg['total_tokens']} "
              f"(Roman Urdu {agg['roman_urdu_tokens']}, English {agg['english_tokens']}, "
              f"unknown {agg['unknown_tokens']})")
        print(f"Top terms   : {', '.join(t['term'] for t in agg['top_terms'][:8])}")
        print(f"Wrote {out / 'batch_report.json'} and {out / 'batch_report.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
