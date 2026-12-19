import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from romanurdulens import (
    analyze_batch, analyze_text, code_switch_stats, identify_tokens,
    load_batch, normalize, render_markdown, score_sentiment, transliterate,
)
from romanurdulens.cli import main as cli_main
from romanurdulens.normalize import collapse_elongation

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


class NormalizeTests(unittest.TestCase):
    def test_elongation_collapse(self):
        self.assertEqual(collapse_elongation("bohattt"), "bohat")
        self.assertEqual(collapse_elongation("achaaa"), "acha")
        self.assertEqual(collapse_elongation("acha"), "acha")

    def test_variant_mapping(self):
        self.assertEqual(normalize("ye hy"), "ye hai")
        self.assertEqual(normalize("nahin"), "nahi")
        self.assertEqual(normalize("boht acha"), "bohat acha")
        self.assertEqual(normalize("kia haal hy"), "kya haal hai")

    def test_lowercase_and_punctuation(self):
        self.assertEqual(normalize("Bohat ACHA!"), "bohat acha")

    def test_variant_expansion(self):
        self.assertEqual(normalize("parcel milgaya"), "parcel mil gaya")

    def test_empty_text(self):
        self.assertEqual(normalize(""), "")
        self.assertEqual(normalize("   "), "")


class LangIdTests(unittest.TestCase):
    def test_pure_roman_urdu(self):
        stats = code_switch_stats("ye bohat acha hai")
        self.assertEqual(stats["english_tokens"], 0)
        self.assertEqual(stats["code_switch_ratio"], 0.0)

    def test_pure_english(self):
        stats = code_switch_stats("the product quality is great")
        self.assertGreater(stats["english_tokens"], 0)
        self.assertGreater(stats["code_switch_ratio"], 0.5)

    def test_code_switch_ratio(self):
        stats = code_switch_stats("ye product bohat acha hai")
        self.assertGreater(stats["code_switch_ratio"], 0)
        self.assertLess(stats["code_switch_ratio"], 1)
        self.assertGreaterEqual(stats["switch_points"], 1)

    def test_ambiguous_resolved_by_context(self):
        items = {i.token: i for i in identify_tokens("main kal aaoon ga")}
        self.assertEqual(items["main"].lang, "ur")
        items_en = identify_tokens("the main product is good")
        main_en = [i for i in items_en if i.token == "main"][0]
        self.assertEqual(main_en.lang, "en")

    def test_char_cues_unknown_word(self):
        items = identify_tokens("khaana")
        self.assertEqual(items[0].lang, "ur")  # kh digraph + aa cue

    def test_unknown_counted(self):
        stats = code_switch_stats("xyzq")
        self.assertEqual(stats["unknown_tokens"], 1)


class SentimentTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(score_sentiment("bohat acha hai")["label"], "positive")

    def test_negative(self):
        self.assertEqual(score_sentiment("ye bilkul bekar hai")["label"], "negative")

    def test_roman_urdu_negation_flips(self):
        result = score_sentiment("ye acha nahi hai")
        self.assertEqual(result["label"], "negative")
        self.assertTrue(result["contributions"][0]["negated"])

    def test_english_negation_flips(self):
        self.assertEqual(score_sentiment("not good")["label"], "negative")
        self.assertEqual(score_sentiment("not very good")["label"], "negative")

    def test_negation_does_not_leak_across_clause(self):
        result = score_sentiment("delivery achi nahi thi, very slow service")
        slow = [c for c in result["contributions"] if c["token"] == "slow"][0]
        self.assertFalse(slow["negated"])

    def test_intensifier_amplifies(self):
        plain = score_sentiment("acha hai")["raw_score"]
        strong = score_sentiment("bohat acha hai")["raw_score"]
        self.assertGreater(strong, plain)

    def test_diminisher_reduces(self):
        plain = score_sentiment("kharab hai")["raw_score"]
        mild = score_sentiment("thora kharab hai")["raw_score"]
        self.assertGreater(mild, plain)  # less negative

    def test_neutral_no_sentiment_words(self):
        result = score_sentiment("kal subah daftar jana hai")
        self.assertEqual(result["label"], "neutral")
        self.assertEqual(result["score"], 0.0)

    def test_score_bounded(self):
        result = score_sentiment("zabardast behtareen shandaar lajawab kamal")
        self.assertLessEqual(result["score"], 1.0)
        self.assertGreater(result["score"], 0.5)


class TransliterateTests(unittest.TestCase):
    def test_core_vocabulary(self):
        result = transliterate("bohat acha hai")
        self.assertEqual(result["urdu_text"], "بہت اچھا ہے")
        self.assertEqual(result["coverage"], 1.0)

    def test_variants_normalized_first(self):
        self.assertEqual(transliterate("boht acha hy")["urdu_text"], "بہت اچھا ہے")

    def test_unknown_kept_visible(self):
        result = transliterate("bohat xyzq hai")
        self.assertIn("xyzq", result["urdu_text"])
        self.assertEqual(result["unknown"], ["xyzq"])
        self.assertLess(result["coverage"], 1.0)

    def test_no_devanagari(self):
        result = transliterate("mera ghar bohat bara hai aur dil khush hai")
        self.assertFalse(any("\u0900" <= ch <= "\u097f" for ch in result["urdu_text"]))


class BatchTests(unittest.TestCase):
    def test_load_csv_sample(self):
        rows = load_batch(EXAMPLES / "sample_reviews.csv")
        self.assertEqual(len(rows), 24)

    def test_load_jsonl_sample(self):
        rows = load_batch(EXAMPLES / "sample_chat.jsonl")
        self.assertEqual(len(rows), 4)

    def test_load_txt_and_bad_format(self):
        with tempfile.TemporaryDirectory() as tmp:
            txt = Path(tmp) / "x.txt"
            txt.write_text("bohat acha hai\nye bekar hai\n", encoding="utf-8")
            self.assertEqual(len(load_batch(txt)), 2)
            with self.assertRaises(ValueError):
                load_batch(Path(tmp) / "x.docx")

    def test_csv_missing_column_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.csv"
            with bad.open("w", newline="", encoding="utf-8") as fh:
                writer = csv.writer(fh)
                writer.writerow(["comment"])
                writer.writerow(["bohat acha"])
            with self.assertRaises(ValueError):
                load_batch(bad)

    def test_aggregate_shape(self):
        report = analyze_batch(load_batch(EXAMPLES / "sample_reviews.csv"))
        agg = report["aggregate"]
        self.assertEqual(agg["documents"], 24)
        total = sum(d["count"] for d in agg["sentiment_distribution"].values())
        self.assertEqual(total, 24)
        self.assertTrue(agg["top_terms"])
        self.assertGreater(agg["roman_urdu_tokens"], agg["english_tokens"])

    def test_markdown_report(self):
        report = analyze_batch([{"id": 1, "text": "bohat acha hai"}])
        md = render_markdown(report)
        self.assertIn("Documents: **1**", md)
        self.assertIn("Top terms", md)

    def test_analyze_text_shape(self):
        result = analyze_text("bohat acha product hai, highly recommended")
        for key in ("normalized", "language", "sentiment", "transliteration"):
            self.assertIn(key, result)

    def test_cli_batch_writes_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = cli_main(["batch", str(EXAMPLES / "sample_chat.jsonl"),
                             "--out-dir", tmp])
            self.assertEqual(code, 0)
            data = json.loads((Path(tmp) / "batch_report.json").read_text(encoding="utf-8"))
            self.assertEqual(data["aggregate"]["documents"], 4)
            self.assertTrue((Path(tmp) / "batch_report.md").exists())

    def test_cli_analyze_and_transliterate(self):
        self.assertEqual(cli_main(["analyze", "bohat acha hai"]), 0)
        self.assertEqual(cli_main(["transliterate", "bohat acha hai"]), 0)


if __name__ == "__main__":
    unittest.main()
