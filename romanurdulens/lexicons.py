"""Curated lexicons for Roman Urdu analysis.

All entries are hand-curated for this project. Roman Urdu has no single
standard spelling, so the variant map folds common spellings onto one
canonical form before any downstream analysis.
"""
from __future__ import annotations

# Common spelling variants -> canonical Roman Urdu form.
VARIANTS: dict[str, str] = {
    "hy": "hai", "he": "hai", "hae": "hai", "h": "hai",
    "hen": "hain", "hainy": "hain",
    "nahin": "nahi", "nai": "nahi", "nhi": "nahi", "nahe": "nahi",
    "boht": "bohat", "bht": "bohat", "buhat": "bohat", "bohut": "bohat",
    "bahut": "bohat", "bhot": "bohat",
    "kia": "kya", "kiya": "kya", "kyaa": "kya",
    "me": "mein",
    "mujhy": "mujhe", "mujhay": "mujhe", "mjhy": "mujhe",
    "tm": "tum", "tumhain": "tumhein", "tumhay": "tumhein",
    "ap": "aap", "aapko": "aap ko",
    "kr": "kar", "kro": "karo", "krna": "karna", "kyaa": "kya",
    "rha": "raha", "rhi": "rahi", "rhe": "rahe",
    "gayaa": "gaya", "gya": "gaya", "gai": "gayi",
    "acha": "acha", "achaa": "acha", "achha": "acha", "accha": "acha",
    "theek": "theek", "thk": "theek", "thik": "theek",
    "zbrdst": "zabardast", "zabardst": "zabardast",
    "shukriyaa": "shukriya", "shukria": "shukriya",
    "q": "kyun", "kyu": "kyun", "kyunke": "kyunki", "kyun k": "kyunki",
    "phr": "phir", "phirbhi": "phir bhi",
    "sb": "sab", "sbb": "sab",
    "bhi": "bhi", "bi": "bhi",
    "or": "aur", "r": "aur",
    "lye": "liye", "liyea": "liye",
    "wla": "wala", "wali": "wali", "walay": "wale",
    "chahye": "chahiye", "chahiye": "chahiye", "chaiye": "chahiye",
    "milgaya": "mil gaya", "milgya": "mil gaya",
    "paisa": "paisa", "paise": "paise", "paisay": "paise",
    "sastaa": "sasta", "mehnga": "mehnga", "mahnga": "mehnga",
    "jaldi": "jaldi", "jldi": "jaldi",
    "dair": "der", "deer": "der",
    "khrb": "kharab", "khrab": "kharab",
    "bekr": "bekar", "bekaar": "bekar",
    "psnd": "pasand", "pasnd": "pasand",
    "mza": "maza", "mazaa": "maza",
    "dilchasp": "dilchasp",
    "wqt": "waqt", "waqat": "waqt",
    "aj": "aaj", "kl": "kal", "abhi": "abhi", "abhe": "abhi",
    "idhr": "idhar", "udhr": "udhar", "kdr": "kidhar", "kidhr": "kidhar",
    "kesy": "kaise", "kese": "kaise", "kaisay": "kaise",
    "kaisa": "kaisa", "kesi": "kaisi", "kaisi": "kaisi",
    "itna": "itna", "itni": "itni", "utna": "utna",
    "thora": "thora", "thoda": "thora", "thori": "thori",
    "zyada": "zyada", "ziada": "zyada", "ziyada": "zyada",
    "kam": "kam", "kamm": "kam",
    "bilkul": "bilkul", "bilkol": "bilkul",
    "shayad": "shayad", "shayd": "shayad",
    "zarur": "zaroor", "zaroor": "zaroor", "zror": "zaroor",
    "umeed": "umeed", "ummed": "umeed",
    "masla": "masla", "masala": "masla",
    "sawal": "sawal", "sawaal": "sawal",
    "jawab": "jawab", "jwb": "jawab",
    "dost": "dost", "dostt": "dost",
    "bhai": "bhai", "bhaii": "bhai",
    "ghar": "ghar", "ghr": "ghar",
    "kaam": "kaam",
    "khana": "khana", "khanaa": "khana",
    "pani": "pani", "paani": "pani",
    "chai": "chai", "chaai": "chai",
    "mohabbat": "mohabbat", "muhabbat": "mohabbat",
    "khushi": "khushi", "khushe": "khushi",
    "pareshan": "pareshan", "preshan": "pareshan",
    "thak": "thak", "thaka": "thaka",
    "neend": "neend", "nend": "neend",
    "subah": "subah", "subha": "subah",
    "raat": "raat", "rat": "raat",
    "din": "din", "dinn": "din",
    "saal": "saal", "sal": "saal",
    "sheher": "sheher", "shehr": "sheher", "shaher": "sheher",
    "mulk": "mulk", "mulkay": "mulk",
    "log": "log", "loog": "log",
    "bacha": "bacha", "bachay": "bachay",
    "aurat": "aurat", "orat": "aurat",
    "aadmi": "aadmi", "admi": "aadmi",
    "zindagi": "zindagi", "zindgi": "zindagi",
    "duniya": "duniya", "dunya": "duniya",
    "waqt": "waqt",
    "sach": "sach", "sachh": "sach",
    "jhoot": "jhoot", "jhooth": "jhoot",
    "galat": "ghalat", "ghalat": "ghalat",
    "sahi": "sahi", "sahee": "sahi",
    "mushkil": "mushkil", "mushkl": "mushkil",
    "asaan": "asaan", "asan": "asaan",
    "naya": "naya", "naii": "naya",
    "purana": "purana", "purani": "purani",
    "bara": "bara", "bada": "bara", "baray": "baray",
    "chota": "chota", "chhota": "chota",
    "lamba": "lamba", "lambi": "lambi",
    "garam": "garam", "garm": "garam",
    "thanda": "thanda", "thandi": "thandi",
    "meetha": "meetha", "mitha": "meetha",
    "karwa": "karwa", "kadwa": "karwa",
    "tez": "tez", "taiz": "tez",
    "ahista": "ahista", "aahista": "ahista",
    "mazboot": "mazboot", "mazbut": "mazboot",
    "kamzor": "kamzor", "kamzoor": "kamzor",
    "khoobsurat": "khoobsurat", "khubsurat": "khoobsurat",
    "pyara": "pyara", "piyara": "pyara",
    "bura": "bura", "buraa": "bura",
    "ganda": "ganda", "gandaa": "ganda",
    "saaf": "saaf", "saf": "saaf",
    "ganda": "ganda",
    "naram": "naram", "narm": "naram",
    "sakht": "sakht", "sakhat": "sakht",
}

# Canonical Roman Urdu vocabulary (function words + everyday content words).
ROMAN_URDU: frozenset[str] = frozenset("""
hai hain tha thi thay ho hon hoga hogi main mein ne ko ka ki ke se par aur
ya lekin magar kyunki is us ye woh yeh wo aap tum hum wohi yahi kya kyun
kaise kaisa kaisi kab kahan kidhar idhar udhar kabhi kabhi nahi na mat bhi
to phir abhi aaj kal parso subah shaam raat din waqt saal mahina hafta
bohat zyada kam thora thori bilkul zaroor shayad sirf bas hi bhi tak
acha achi achay bura buri zabardast behtareen kharab bekar ganda saaf
pasand napasand maza mazay khushi khush pareshan udaas gussa naraz
shukriya meherbani salaam khuda hafiz inshallah mashallah alhamdulillah
kaam kar karo karna kiya karte karta karti raha rahi rahe gaya gayi gaye
aaya aayi aaye gaya jao jata jati jate aao aata aati mil mila mili mile
diya diya di diye liya li liye rakha rakhi dekha dekhi suna suni bola boli
kaha kahi samajh samjha aata chahiye chahte chahta chahti sakta sakti
hona hota hoti hote raha rehna rehta rehti lagta lagti lagay
ghar sheher mulk log dost bhai behen ammi abbu beta beti bacha bachay
aadmi aurat larka larki ustad shagird dukaan bazaar paisa paise rupay
khana pani chai roti chawal gosht sabzi phal doodh cheeni namak
mohabbat dil jaan zindagi duniya sach jhoot ghalat sahi mushkil asaan
naya purana bara chota lamba garam thanda meetha karwa tez ahista
mazboot kamzor khoobsurat pyara naram sakht sasta mehnga jaldi der
masla sawal jawab baat baatein khabar kahani kitaab parhai school college
daftar nokri tankhwah karobar customer grahak cheez cheezein samaan
quality service delivery order parcel phone mobile computer gaari rasta
safar manzil sheher gaon mohalla gali sarak pul darwaza khirki kamra
umeed koshish mehnat kamyabi nakami jeet haar khel khiladi match
film gaana awaaz tasveer rang roshni andhera hawa baarish dhoop sardi garmi
neend thaka thakawat bimaar sehat dawa doctor ilaaj dard bukhar
suno dekho batao bataiye samjho socho yaad bhool gaya waapis dobara
pehle baad darmiyan upar neeche andar bahar samne peeche dayein bayein
har koi kuch koi sab dono teen chaar paanch chhe saat aath nau dus
pehla dusra teesra aakhri agla pichla isi usi jaisa waisa aisa kaisa
wala wali wale liye bina saath taraf baaray mutabiq wajah sabab
intehai nihayat had hadd se zyada kam az kam zyada se zyada
shikayat shikayatein tareef tareefein mashwara mashwaray madad madadgar
bharosa aitbaar dhoka dhokay jhoota sacha imaandar beimaan
hoon ga gi ge karen dein loon jaoon aaoon pare karwana dikha dikhaya
assalam alaikum yaar wah ji haan zaya wasool khatam hal bijli mahol
size wala doosra teen pehle baar wala wali
""".split())

ENGLISH: frozenset[str] = frozenset("""
the a an and or but if then else when while of at by for with about into
through after over between out against during without before under around
is are was were be been being have has had do does did will would shall
should can could may might must i you he she it we they me him her us them
my your his its our their this that these those what which who whom whose
where why how all any both each few more most other some such no nor not
only own same so than too very just also now here there once again further
product quality service delivery price order online store shop customer
review rating value money worth buy bought purchase item items package
shipping arrived late early fast slow good great excellent amazing awesome
bad poor terrible worst broken damaged refund return exchange support team
response helpful rude polite professional experience recommend recommended
happy satisfied disappointed angry frustrated pleased glad sorry thanks
thank please hello hi dear sir madam team regards best wishes
phone mobile laptop computer screen battery camera charger cable cover
color colour size weight design material fabric cotton leather plastic
metal wooden glass steel quality finish look looks feel feels working works
stopped started charging heating lagging smooth bright clear loud quiet
cheap expensive affordable overpriced discount sale offer deal free paid
cash card payment invoice receipt warranty guarantee original fake copy
brand model version update software app application website page link
account login password email message chat call number address city
""".split())

# Words that exist in both languages; resolved from neighbouring tokens.
AMBIGUOUS: frozenset[str] = frozenset({"main", "is", "to", "me", "a", "or", "he", "do", "par", "band", "kal"})

NEGATIONS: frozenset[str] = frozenset({
    "nahi", "na", "mat", "not", "no", "never", "dont", "don't", "cant",
    "can't", "wont", "won't", "isnt", "isn't", "bilkul nahi", "kabhi nahi",
})

INTENSIFIERS: dict[str, float] = {
    "bohat": 1.5, "intehai": 1.8, "nihayat": 1.7, "had": 1.4,
    "very": 1.5, "really": 1.4, "super": 1.6, "extremely": 1.8,
    "bilkul": 1.3, "zaroor": 1.2, "so": 1.3, "too": 1.2,
}
DIMINISHERS: dict[str, float] = {"thora": 0.5, "thori": 0.5, "slightly": 0.5, "somewhat": 0.6}

# Sentiment lexicon: Roman Urdu first, common English review words included.
SENTIMENT: dict[str, float] = {
    # Roman Urdu positive
    "acha": 1.2, "achi": 1.2, "achay": 1.2, "zabardast": 2.0,
    "behtareen": 2.0, "shandaar": 1.9, "lajawab": 2.0, "kamal": 1.8,
    "maza": 1.4, "mazay": 1.4, "pasand": 1.3, "khush": 1.5,
    "khushi": 1.5, "pyara": 1.4, "khoobsurat": 1.7, "mazboot": 1.3,
    "sasta": 0.9, "tez": 0.9, "saaf": 1.0, "meetha": 0.9,
    "shukriya": 1.2, "meherbani": 1.1, "kamyab": 1.6, "kamyabi": 1.6,
    "bharosa": 1.2, "imaandar": 1.4, "sacha": 1.1, "sahi": 0.9,
    "asaan": 0.9, "naram": 0.7, "dilchasp": 1.2, "umeed": 0.7,
    "mohabbat": 1.6, "jeet": 1.4, "tareef": 1.3, "madadgar": 1.2,
    "waqt par": 1.0, "theek": 0.8, "durust": 1.0, "behtar": 1.1,
    "umda": 1.7, "aala": 1.7, "nafees": 1.4, "khushbu": 1.0,
    "roshni": 0.7, "sukoon": 1.3, "chain": 1.1, "rahat": 1.1,
    # Roman Urdu negative
    "bura": -1.3, "buri": -1.3, "kharab": -1.6, "bekar": -1.8,
    "ganda": -1.5, "mehnga": -1.0, "pareshan": -1.5, "udaas": -1.4,
    "gussa": -1.5, "naraz": -1.5, "shikayat": -1.2, "dhoka": -1.9,
    "jhoot": -1.5, "jhoota": -1.6, "ghalat": -1.2, "mushkil": -1.0,
    "kamzor": -1.3, "der": -0.7, "thaka": -0.8, "dard": -1.3,
    "bimaar": -1.2, "nakami": -1.5, "haar": -1.2, "napasand": -1.4,
    "beimaan": -1.7, "sakht": -0.6, "karwa": -0.9, "andhera": -0.8,
    "toota": -1.5, "tooti": -1.5, "phata": -1.3, "ghatiya": -1.9,
    "fazool": -1.7, "bakwas": -1.9, "wahiyat": -1.9, "afsos": -1.3,
    "mayoos": -1.6, "mayoosi": -1.6, "tang": -1.1, "boriyat": -1.2,
    "sust": -0.9, "dhila": -0.8, "naqis": -1.4, "kham": -0.8,
    # English review words (code-switched text)
    "good": 1.2, "great": 1.7, "excellent": 2.0, "amazing": 1.9,
    "awesome": 1.9, "best": 1.7, "happy": 1.5, "satisfied": 1.5,
    "helpful": 1.3, "polite": 1.2, "fast": 0.9, "smooth": 1.1,
    "bright": 0.8, "clear": 0.8, "affordable": 1.0, "recommend": 1.3,
    "recommended": 1.3, "love": 1.7, "loved": 1.7, "perfect": 1.9,
    "bad": -1.3, "poor": -1.4, "terrible": -2.0, "worst": -2.0,
    "broken": -1.7, "damaged": -1.6, "late": -0.9, "slow": -1.0,
    "rude": -1.6, "disappointed": -1.7, "angry": -1.6, "fake": -1.7,
    "overpriced": -1.4, "useless": -1.9, "waste": -1.6, "sorry": -0.6,
    "frustrated": -1.6, "heating": -0.8, "lagging": -1.0, "cheap": -0.4,
}

STOPWORDS: frozenset[str] = frozenset("""
hai hain tha thi ho main mein ne ko ka ki ke se par aur ya is us ye woh
aap tum hum kya nahi bhi to phir bohat the a an and or of to in is are was
for with on it this that i you he she we they my your
ga gi ge wala wali lekin aa gaya gayi ho gaya raha rahi kar kiya
""".split())
