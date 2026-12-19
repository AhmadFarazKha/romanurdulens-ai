"""Roman Urdu text normalization: elongation collapse + spelling variants."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

from .lexicons import VARIANTS

_TOKEN_RE = re.compile(r"[a-zA-Z']+|\d+(?:[.,]\d+)?|[^\s\w]")
_ELONGATION_RE = re.compile(r"(.)\1{2,}")


def collapse_elongation(token: str) -> str:
    """Collapse 3+ repeated letters to one: 'bohattt' -> 'bohat', 'achaaa' -> 'acha'."""
    return _ELONGATION_RE.sub(r"\1", token)


@dataclass(frozen=True)
class Token:
    original: str
    normalized: str
    is_word: bool


def tokenize(text: str) -> list[Token]:
    """Split text into tokens, normalizing word tokens.

    Normalization per word: Unicode NFC, lowercase, strip edge apostrophes,
    collapse letter elongation, then map known spelling variants to their
    canonical form (a variant may expand to two words, e.g. 'milgaya' ->
    'mil gaya', which yields two tokens).
    """
    text = unicodedata.normalize("NFC", text or "")
    tokens: list[Token] = []
    for raw in _TOKEN_RE.findall(text):
        if raw[0].isalpha():
            base = collapse_elongation(raw.lower().strip("'"))
            canonical = VARIANTS.get(base, base)
            for part in canonical.split():
                tokens.append(Token(original=raw, normalized=part, is_word=True))
        elif raw[0].isdigit():
            tokens.append(Token(original=raw, normalized=raw, is_word=False))
        else:
            tokens.append(Token(original=raw, normalized=raw, is_word=False))
    return tokens


def normalize(text: str) -> str:
    """Return the normalized word stream as a single space-joined string."""
    return " ".join(t.normalized for t in tokenize(text) if t.is_word)


def word_tokens(text: str) -> list[str]:
    return [t.normalized for t in tokenize(text) if t.is_word]
