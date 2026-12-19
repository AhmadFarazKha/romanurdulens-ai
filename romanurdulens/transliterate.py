"""Roman Urdu -> Urdu script transliteration for a curated core vocabulary.

Dictionary-based on purpose: Roman Urdu spelling is not phonemically
consistent, so a curated word list is more honest than letter-by-letter
guessing. Unknown words are kept in Latin script and counted in coverage,
never silently invented. Output uses Urdu in Arabic/Urdu script only.
"""
from __future__ import annotations

from .normalize import tokenize

URDU: dict[str, str] = {
    "hai": "ہے", "hain": "ہیں", "tha": "تھا", "thi": "تھی", "thay": "تھے",
    "ho": "ہو", "hon": "ہوں", "hoga": "ہوگا", "main": "میں", "mein": "میں",
    "ne": "نے", "ko": "کو", "ka": "کا", "ki": "کی", "ke": "کے", "se": "سے",
    "par": "پر", "aur": "اور", "ya": "یا", "lekin": "لیکن", "magar": "مگر",
    "kyunki": "کیونکہ", "is": "اس", "us": "اس", "ye": "یہ", "yeh": "یہ",
    "woh": "وہ", "wo": "وہ", "aap": "آپ", "tum": "تم", "hum": "ہم",
    "kya": "کیا", "kyun": "کیوں", "kaise": "کیسے", "kaisa": "کیسا",
    "kaisi": "کیسی", "kab": "کب", "kahan": "کہاں", "idhar": "ادھر",
    "udhar": "ادھر", "nahi": "نہیں", "na": "نہ", "mat": "مت", "bhi": "بھی",
    "to": "تو", "phir": "پھر", "abhi": "ابھی", "aaj": "آج", "kal": "کل",
    "subah": "صبح", "shaam": "شام", "raat": "رات", "din": "دن",
    "waqt": "وقت", "saal": "سال", "bohat": "بہت", "zyada": "زیادہ",
    "kam": "کم", "thora": "تھوڑا", "bilkul": "بالکل", "zaroor": "ضرور",
    "shayad": "شاید", "sirf": "صرف", "bas": "بس", "acha": "اچھا",
    "achi": "اچھی", "achay": "اچھے", "bura": "برا", "zabardast": "زبردست",
    "behtareen": "بہترین", "kharab": "خراب", "bekar": "بیکار",
    "pasand": "پسند", "maza": "مزہ", "khushi": "خوشی", "khush": "خوش",
    "pareshan": "پریشان", "udaas": "اداس", "gussa": "غصہ",
    "shukriya": "شکریہ", "meherbani": "مہربانی", "salaam": "سلام",
    "kaam": "کام", "kar": "کر", "karo": "کرو", "karna": "کرنا",
    "kiya": "کیا", "raha": "رہا", "rahi": "رہی", "rahe": "رہے",
    "gaya": "گیا", "gayi": "گئی", "aaya": "آیا", "aayi": "آئی",
    "mil": "مل", "mila": "ملا", "mili": "ملی", "diya": "دیا", "liya": "لیا",
    "dekha": "دیکھا", "suna": "سنا", "bola": "بولا", "samajh": "سمجھ",
    "chahiye": "چاہیے", "sakta": "سکتا", "sakti": "سکتی", "hona": "ہونا",
    "ghar": "گھر", "sheher": "شہر", "mulk": "ملک", "log": "لوگ",
    "dost": "دوست", "bhai": "بھائی", "behen": "بہن", "ammi": "امی",
    "abbu": "ابو", "bacha": "بچہ", "aadmi": "آدمی", "aurat": "عورت",
    "dukaan": "دکان", "bazaar": "بازار", "paisa": "پیسہ", "paise": "پیسے",
    "khana": "کھانا", "pani": "پانی", "chai": "چائے", "roti": "روٹی",
    "mohabbat": "محبت", "dil": "دل", "jaan": "جان", "zindagi": "زندگی",
    "duniya": "دنیا", "sach": "سچ", "jhoot": "جھوٹ", "ghalat": "غلط",
    "sahi": "صحیح", "mushkil": "مشکل", "asaan": "آسان", "naya": "نیا",
    "purana": "پرانا", "bara": "بڑا", "chota": "چھوٹا", "garam": "گرم",
    "thanda": "ٹھنڈا", "meetha": "میٹھا", "tez": "تیز", "mazboot": "مضبوط",
    "kamzor": "کمزور", "khoobsurat": "خوبصورت", "pyara": "پیارا",
    "sasta": "سستا", "mehnga": "مہنگا", "jaldi": "جلدی", "der": "دیر",
    "masla": "مسئلہ", "sawal": "سوال", "jawab": "جواب", "baat": "بات",
    "khabar": "خبر", "kahani": "کہانی", "kitaab": "کتاب",
    "umeed": "امید", "koshish": "کوشش", "mehnat": "محنت",
    "kamyabi": "کامیابی", "jeet": "جیت", "haar": "ہار", "khel": "کھیل",
    "film": "فلم", "gaana": "گانا", "awaaz": "آواز", "tasveer": "تصویر",
    "rang": "رنگ", "roshni": "روشنی", "hawa": "ہوا", "baarish": "بارش",
    "neend": "نیند", "sehat": "صحت", "dawa": "دوا", "dard": "درد",
    "suno": "سنو", "dekho": "دیکھو", "batao": "بتاؤ", "yaad": "یاد",
    "pehle": "پہلے", "baad": "بعد", "upar": "اوپر", "neeche": "نیچے",
    "andar": "اندر", "bahar": "باہر", "samne": "سامنے", "peeche": "پیچھے",
    "har": "ہر", "koi": "کوئی", "kuch": "کچھ", "sab": "سب",
    "pehla": "پہلا", "aakhri": "آخری", "wala": "والا", "wali": "والی",
    "liye": "لیے", "bina": "بنا", "saath": "ساتھ", "shikayat": "شکایت",
    "tareef": "تعریف", "mashwara": "مشورہ", "madad": "مدد",
    "bharosa": "بھروسہ", "dhoka": "دھوکا", "imaandar": "ایماندار",
    "theek": "ٹھیک", "behtar": "بہتر", "umda": "عمدہ", "sukoon": "سکون",
    "ganda": "گندا", "saaf": "صاف", "naram": "نرم", "sakht": "سخت",
    "toota": "ٹوٹا", "ghatiya": "گھٹیا", "fazool": "فضول",
    "afsos": "افسوس", "mayoos": "مایوس", "cheez": "چیز",
    "samaan": "سامان", "grahak": "گاہک", "nokri": "نوکری",
    "daftar": "دفتر", "parhai": "پڑھائی", "gaari": "گاڑی",
    "rasta": "راستہ", "safar": "سفر", "manzil": "منزل",
    "mohalla": "محلہ", "gali": "گلی", "sarak": "سڑک",
    "darwaza": "دروازہ", "kamra": "کمرہ", "khuda": "خدا",
    "hafiz": "حافظ", "inshallah": "ان شاء اللہ", "mashallah": "ماشاء اللہ",
    "alhamdulillah": "الحمد للہ", "pakistan": "پاکستان",
    "islamabad": "اسلام آباد", "rawalpindi": "راولپنڈی",
    "lahore": "لاہور", "karachi": "کراچی", "urdu": "اردو",
    "product": "پروڈکٹ", "delivery": "ڈیلیوری", "service": "سروس",
    "quality": "کوالٹی", "order": "آرڈر", "phone": "فون",
    "battery": "بیٹری", "charger": "چارجر", "screen": "اسکرین",
    "size": "سائز", "online": "آن لائن", "customer": "کسٹمر",
}


def transliterate(text: str) -> dict:
    """Transliterate known core-vocabulary words to Urdu script.

    Unknown words stay in Latin script (visible, countable) rather than
    being guessed. Returns the rendered text plus coverage statistics.
    """
    out: list[str] = []
    known = unknown = 0
    unknown_words: list[str] = []
    for tok in tokenize(text):
        if not tok.is_word:
            if tok.normalized in ".,!?":
                out.append(tok.normalized)
            continue
        urdu = URDU.get(tok.normalized)
        if urdu:
            out.append(urdu)
            known += 1
        else:
            out.append(tok.normalized)
            unknown += 1
            unknown_words.append(tok.normalized)
    total = known + unknown
    rendered = " ".join(out)
    for punct in ".,!?":
        rendered = rendered.replace(f" {punct}", punct)
    return {
        "urdu_text": rendered,
        "known_words": known,
        "unknown_words": unknown,
        "coverage": round(known / total, 4) if total else 0.0,
        "unknown": unknown_words,
    }
