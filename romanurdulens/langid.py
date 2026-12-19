"""Token-level language identification for Roman Urdu / English code-switching.

Lexicon lookup first; unknown words fall back to character cues (digraphs
and endings typical of Roman Urdu vs English morphology). Words that exist
in both languages ('main', 'is', 'to', ...) are resolved from neighbours.
"""
from __future__ import annotations

from dataclasses import dataclass

from .lexicons import AMBIGUOUS, ENGLISH, ROMAN_URDU
from .normalize import word_tokens

_UR_DIGRAPHS = ("kh", "gh", "bh", "dh", "chh", "jh", "th", "aa", "ee", "oo")
_UR_ENDINGS = ("ein", "on", "aan", "iyan", "ta", "ti", "te", "na", "ni", "kar", "wala", "wali")
_EN_ENDINGS = ("ing", "tion", "ness", "ly", "ed", "est", "ful", "less", "ment", "ity")


@dataclass(frozen=True)
class TokenLang:
    token: str
    lang: str        # 'ur' | 'en' | 'unknown'  (after ambiguous resolution)
    source: str      # 'lexicon' | 'ambiguous-context' | 'char-cues' | 'unknown'
    confidence: float


def _char_cue_lang(token: str) -> tuple[str, float]:
    ur = sum(1 for d in _UR_DIGRAPHS if d in token)
    ur += 2 if token.endswith(_UR_ENDINGS) else 0
    en = 2 if token.endswith(_EN_ENDINGS) else 0
    en += 1 if token.endswith("e") and len(token) > 3 else 0
    if ur > en and ur >= 1:
        return "ur", min(0.85, 0.55 + 0.1 * ur)
    if en > ur and en >= 2:
        return "en", min(0.85, 0.55 + 0.1 * en)
    return "unknown", 0.0


def identify_tokens(text: str) -> list[TokenLang]:
    words = word_tokens(text)
    raw: list[TokenLang] = []
    for w in words:
        if w in AMBIGUOUS:
            raw.append(TokenLang(w, "ambiguous", "ambiguous-context", 0.5))
        elif w in ROMAN_URDU:
            raw.append(TokenLang(w, "ur", "lexicon", 0.97))
        elif w in ENGLISH:
            raw.append(TokenLang(w, "en", "lexicon", 0.95))
        else:
            lang, conf = _char_cue_lang(w)
            raw.append(TokenLang(w, lang, "char-cues" if lang != "unknown" else "unknown", conf))
    # Resolve ambiguous tokens from the nearest unambiguous neighbours.
    resolved: list[TokenLang] = []
    for i, item in enumerate(raw):
        if item.lang != "ambiguous":
            resolved.append(item)
            continue
        votes = {"ur": 0, "en": 0}
        for j in range(max(0, i - 3), min(len(raw), i + 4)):
            if j != i and raw[j].lang in votes:
                votes[raw[j].lang] += 1
        lang = "ur" if votes["ur"] >= votes["en"] else "en"
        resolved.append(TokenLang(item.token, lang, "ambiguous-context", 0.7))
    return resolved


def code_switch_stats(text: str) -> dict:
    items = identify_tokens(text)
    ur = sum(1 for i in items if i.lang == "ur")
    en = sum(1 for i in items if i.lang == "en")
    unknown = sum(1 for i in items if i.lang == "unknown")
    known = ur + en
    switches = sum(
        1 for a, b in zip(items, items[1:])
        if a.lang in ("ur", "en") and b.lang in ("ur", "en") and a.lang != b.lang
    )
    return {
        "tokens": len(items),
        "roman_urdu_tokens": ur,
        "english_tokens": en,
        "unknown_tokens": unknown,
        "code_switch_ratio": round(en / known, 4) if known else 0.0,
        "roman_urdu_ratio": round(ur / known, 4) if known else 0.0,
        "switch_points": switches,
        "token_languages": [
            {"token": i.token, "lang": i.lang, "source": i.source,
             "confidence": i.confidence}
            for i in items
        ],
    }
