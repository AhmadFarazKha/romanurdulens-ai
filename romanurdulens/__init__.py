"""RomanUrduLens AI — Roman Urdu analysis toolkit (pure stdlib)."""
from .analyze import analyze_batch, analyze_text, load_batch, render_markdown
from .langid import code_switch_stats, identify_tokens
from .normalize import normalize, tokenize, word_tokens
from .sentiment import score_sentiment
from .transliterate import transliterate

__version__ = "1.0.0"
__all__ = [
    "analyze_batch", "analyze_text", "code_switch_stats", "identify_tokens",
    "load_batch", "normalize", "render_markdown", "score_sentiment",
    "tokenize", "transliterate", "word_tokens",
]
