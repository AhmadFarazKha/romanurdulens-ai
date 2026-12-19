#!/usr/bin/env python3
"""Regenerate demo outputs: batch report, measured.json, chart + CLI images.

The analysis itself is pure stdlib; Pillow is only used here to render the
demo images. The Urdu-script line in the CLI image is rendered with the
Noto Nastaliq Urdu font (libraqm shaping) when available; otherwise that
line falls back to a Latin note instead of tofu boxes.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from romanurdulens import analyze_batch, load_batch, render_markdown  # noqa: E402

OUT = ROOT / "outputs"
DEMO_TEXT = "Bohattt acha product hy, lekin delivery achi nahi thi. Very slow service!"


def render_chart(report: dict) -> Path:
    from PIL import Image, ImageDraw, ImageFont

    agg = report["aggregate"]
    dist = agg["sentiment_distribution"]
    W, H = 1600, 900
    img = Image.new("RGB", (W, H), (10, 15, 36))
    d = ImageDraw.Draw(img)
    fd = Path("/usr/share/fonts/truetype/dejavu")
    title = ImageFont.truetype(str(fd / "DejaVuSans-Bold.ttf"), 44)
    head = ImageFont.truetype(str(fd / "DejaVuSans-Bold.ttf"), 30)
    body = ImageFont.truetype(str(fd / "DejaVuSans.ttf"), 26)
    small = ImageFont.truetype(str(fd / "DejaVuSans.ttf"), 22)
    d.text((60, 40), "RomanUrduLens AI — sample batch analysis", font=title, fill=(248, 250, 252))
    d.text((60, 102), f"{agg['documents']} fictional Roman Urdu reviews/chats · "
                      f"{agg['total_tokens']} tokens · mean code-switch "
                      f"{agg['mean_code_switch_ratio']:.1%}",
           font=body, fill=(148, 163, 184))
    # Left: sentiment distribution
    d.text((60, 180), "Sentiment distribution", font=head, fill=(45, 212, 191))
    colors = {"positive": (52, 211, 153), "negative": (244, 63, 94), "neutral": (148, 163, 184)}
    max_count = max(v["count"] for v in dist.values()) or 1
    y = 250
    for label in ("positive", "negative", "neutral"):
        count = dist[label]["count"]
        d.text((60, y + 8), label, font=body, fill=(226, 232, 240))
        bar_w = int(430 * count / max_count)
        d.rounded_rectangle([230, y, 230 + bar_w, y + 52], 10, fill=colors[label])
        d.text((245 + bar_w, y + 8), f"{count} ({dist[label]['share']:.0%})",
               font=body, fill=(248, 250, 252))
        y += 95
    d.text((60, y + 20), f"Mean sentiment score: {agg['mean_sentiment_score']:+.3f}",
           font=body, fill=(226, 232, 240))
    d.text((60, y + 65), f"Roman Urdu tokens: {agg['roman_urdu_tokens']} · "
                         f"English: {agg['english_tokens']} · unknown: {agg['unknown_tokens']}",
           font=small, fill=(148, 163, 184))
    d.text((60, y + 105), f"Urdu-script coverage (mean): "
                          f"{agg['mean_transliteration_coverage']:.0%}",
           font=small, fill=(148, 163, 184))
    # Right: per-document code-switch ratio + sentiment score dots
    d.text((880, 180), "Per-document: code-switch % (bars)", font=head, fill=(45, 212, 191))
    results = report["results"]
    x0, y0, plot_w, plot_h = 900, 250, 620, 420
    d.line([(x0, y0 + plot_h), (x0 + plot_w, y0 + plot_h)], fill=(71, 85, 105), width=2)
    bar_slot = plot_w / max(len(results), 1)
    for i, r in enumerate(results):
        ratio = r["language"]["code_switch_ratio"]
        score = r["sentiment"]["score"]
        bh = max(4, int(plot_h * ratio))
        x = x0 + i * bar_slot + 3
        d.rounded_rectangle([x, y0 + plot_h - bh, x + bar_slot - 6, y0 + plot_h],
                            4, fill=(56, 189, 248))
        dot_y = y0 + plot_h // 2 - int(score * (plot_h // 2 - 10))
        d.ellipse([x + bar_slot / 2 - 6, dot_y - 6, x + bar_slot / 2 + 6, dot_y + 6],
                  fill=colors[r["sentiment"]["label"]])
    d.line([(x0, y0 + plot_h // 2), (x0 + plot_w, y0 + plot_h // 2)],
           fill=(71, 85, 105), width=1)
    d.text((x0, y0 + plot_h + 18), "dots = sentiment score (-1..1), coloured by label",
           font=small, fill=(148, 163, 184))
    d.text((60, H - 60), "Lexicon/rule-based baseline · zero runtime dependencies · "
                         "by Ahmad Faraz Khan",
           font=small, fill=(100, 116, 139))
    path = OUT / "sentiment_codeswitch_chart.png"
    img.save(path)
    return path


def render_cli_image(cli_text: str) -> Path:
    from PIL import Image, ImageDraw, ImageFont, features

    lines = cli_text.rstrip("\n").splitlines()
    W = 1600
    line_h = 44
    extra = 52 if any(l.startswith("Urdu script") for l in lines) else 0
    H = 110 + line_h * len(lines) + extra + 40
    img = Image.new("RGB", (W, H), (8, 12, 30))
    d = ImageDraw.Draw(img)
    fd = Path("/usr/share/fonts/truetype/dejavu")
    mono = ImageFont.truetype(str(fd / "DejaVuSansMono.ttf"), 27)
    mono_b = ImageFont.truetype(str(fd / "DejaVuSansMono-Bold.ttf"), 27)
    d.rounded_rectangle([24, 24, W - 24, H - 24], 18, outline=(45, 212, 191), width=3)
    d.text((56, 44), "$ python -m romanurdulens analyze \"...\"",
           font=mono_b, fill=(45, 212, 191))
    nastaliq_path = Path("/usr/share/fonts/truetype/noto/NotoNastaliqUrdu-Regular.ttf")
    use_urdu = features.check("raqm") and nastaliq_path.exists()
    urdu_font = (ImageFont.truetype(str(nastaliq_path), 32) if use_urdu else None)
    y = 110
    for line in lines:
        if line.startswith("Urdu script") and use_urdu:
            label, _, urdu = line.partition(":")
            d.text((56, y + 18), label + ":", font=mono, fill=(226, 232, 240))
            # Segmented RTL layout: Urdu-script runs in Nastaliq, Latin runs
            # in DejaVu (Nastaliq has no Latin glyphs -> tofu). Segments are
            # placed right-to-left in logical order.
            def is_urdu_word(w):
                return any("\u0600" <= ch <= "\u06ff" for ch in w)
            segments = []
            for word in urdu.strip().split():
                kind = "ur" if is_urdu_word(word) else "lat"
                if segments and segments[-1][0] == kind:
                    segments[-1][1] += " " + word
                else:
                    segments.append([kind, word])
            x_right = W - 70
            for kind, seg in segments:
                if kind == "ur":
                    w = d.textlength(seg, font=urdu_font, direction="rtl", language="ur")
                    d.text((x_right, y), seg, font=urdu_font,
                           fill=(248, 250, 252), anchor="ra",
                           direction="rtl", language="ur")
                else:
                    w = d.textlength(seg, font=mono)
                    d.text((x_right - w, y + 18), seg, font=mono, fill=(248, 250, 252))
                x_right -= w + 14
            y += line_h + extra
            continue
        if line.startswith("Urdu script"):
            d.text((56, y), "Urdu script : (see batch_report.json)",
                   font=mono, fill=(226, 232, 240))
        else:
            color = (248, 250, 252) if not line.startswith("  -") else (148, 163, 184)
            d.text((56, y), line, font=mono, fill=color)
        y += line_h
    path = OUT / "cli_output.png"
    img.save(path)
    return path


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    rows = load_batch(ROOT / "examples" / "sample_reviews.csv")
    report = analyze_batch(rows)
    runtime_ms = (time.perf_counter() - start) * 1000
    (OUT / "batch_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "batch_report.md").write_text(
        render_markdown(report, "RomanUrduLens AI — sample batch report"),
        encoding="utf-8")
    cli = subprocess.run(
        [sys.executable, "-m", "romanurdulens", "analyze", DEMO_TEXT],
        cwd=ROOT, capture_output=True, text=True, check=True)
    (OUT / "cli_output.txt").write_text(cli.stdout, encoding="utf-8")
    chart = render_chart(report)
    cli_img = render_cli_image(cli.stdout)
    agg = report["aggregate"]
    measured = {
        "sample": "examples/sample_reviews.csv (original fictional sample)",
        "documents": agg["documents"],
        "sentiment_distribution": agg["sentiment_distribution"],
        "mean_sentiment_score": agg["mean_sentiment_score"],
        "mean_code_switch_ratio": agg["mean_code_switch_ratio"],
        "total_tokens": agg["total_tokens"],
        "roman_urdu_tokens": agg["roman_urdu_tokens"],
        "english_tokens": agg["english_tokens"],
        "unknown_tokens": agg["unknown_tokens"],
        "mean_transliteration_coverage": agg["mean_transliteration_coverage"],
        "top_terms": agg["top_terms"][:8],
        "batch_runtime_ms": round(runtime_ms, 2),
        "runtime_dependencies": 0,
        "chart": chart.name,
        "cli_image": cli_img.name,
    }
    (OUT / "measured.json").write_text(
        json.dumps(measured, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(measured, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
