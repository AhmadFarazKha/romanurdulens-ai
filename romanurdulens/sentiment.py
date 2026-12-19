"""Lexicon sentiment for Roman Urdu with negation and intensifier handling.

Roman Urdu negation usually follows the adjective ('acha nahi hai'), while
English negation precedes it ('not good'), so the negation window looks
both backwards (3 tokens) and forwards (2 tokens) from a sentiment word.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

from .lexicons import DIMINISHERS, INTENSIFIERS, NEGATIONS, SENTIMENT
from .normalize import word_tokens


@dataclass(frozen=True)
class Contribution:
    token: str
    base: float
    multiplier: float
    negated: bool
    final: float


def score_sentiment(text: str) -> dict:
    words = word_tokens(text)
    contributions: list[Contribution] = []
    raw = 0.0
    for i, w in enumerate(words):
        if w not in SENTIMENT:
            continue
        base = SENTIMENT[w]
        multiplier = 1.0
        for j in (i - 1, i - 2):
            if j >= 0 and words[j] in INTENSIFIERS:
                multiplier = max(multiplier, INTENSIFIERS[words[j]])
            if j >= 0 and words[j] in DIMINISHERS:
                multiplier = min(multiplier, DIMINISHERS[words[j]])
        # English negation precedes ('not good', 'not very good'); Roman
        # Urdu negation follows ('acha nahi hai'). A wide backward window
        # would leak negation across clauses ('nahi thi, very slow'), so
        # backwards only an adjacent negation (or one separated by an
        # intensifier) counts.
        backward = (i >= 1 and words[i - 1] in NEGATIONS) or (
            i >= 2 and words[i - 2] in NEGATIONS and words[i - 1] in INTENSIFIERS)
        forward = any(t in NEGATIONS for t in words[i + 1:i + 3])
        negated = backward or forward
        final = base * multiplier * (-0.9 if negated else 1.0)
        raw += final
        contributions.append(Contribution(w, base, round(multiplier, 2), negated, round(final, 3)))
    # Saturating squash to (-1, 1) so long reviews cannot run away.
    score = math.tanh(raw / 2.5) if contributions else 0.0
    if not contributions:
        label = "neutral"
    elif score > 0.12:
        label = "positive"
    elif score < -0.12:
        label = "negative"
    else:
        label = "neutral"
    return {
        "label": label,
        "score": round(score, 4),
        "raw_score": round(raw, 3),
        "sentiment_tokens": len(contributions),
        "contributions": [
            {"token": c.token, "base": c.base, "multiplier": c.multiplier,
             "negated": c.negated, "final": c.final}
            for c in contributions
        ],
    }
