"""Deterministic Rare Yogas Scanner & Nakshatra Pada DNA engine (₹0 AI cost)."""

from __future__ import annotations

from typing import Any, Dict, List

# Standard Own + Exalted Rasi indices (0=Mesham .. 11=Meenam)
_OWN_OR_EXALTED: Dict[str, List[int]] = {
    "Mars": [0, 7, 9],
    "Mercury": [2, 5],
    "Jupiter": [3, 8, 11],
    "Venus": [1, 6, 11],
    "Saturn": [6, 9, 10],
}

_MAHAPURUSHA_NAMES: Dict[str, Dict[str, str]] = {
    "Mars": {"ta": "ருசக யோகம் (செவ்வாய்)", "en": "Ruchaka Yoga (Mars)", "tanglish": "Ruchaka Yoga (Sevvai)"},
    "Mercury": {"ta": "பத்ர யோகம் (புதன்)", "en": "Bhadra Yoga (Mercury)", "tanglish": "Bhadra Yoga (Budhan)"},
    "Jupiter": {"ta": "ஹம்ச யோகம் (குரு)", "en": "Hamsa Yoga (Jupiter)", "tanglish": "Hamsa Yoga (Guru)"},
    "Venus": {"ta": "மாளவ்ய யோகம் (சுக்கிரன்)", "en": "Malavya Yoga (Venus)", "tanglish": "Malavya Yoga (Sukkiran)"},
    "Saturn": {"ta": "சச யோகம் (சனி)", "en": "Sasa Yoga (Saturn)", "tanglish": "Sasa Yoga (Sani)"},
}

# Vimshottari Nakshatra Lords repeat every 9 stars
_NAK_LORDS = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]

_PADA_PURUSHARTHA = {
    1: {"ta": "தர்ம பாதம் (புதிய தொடக்கம் & கொள்கை)", "en": "Dharma Pada (Initiative & Purpose)", "tanglish": "Dharma Pada (Leadership & Purpose)"},
    2: {"ta": "அர்த்த பாதம் (பொருள், தொழில் & நிலைத்தன்மை)", "en": "Artha Pada (Wealth, Craft & Stability)", "tanglish": "Artha Pada (Money & Career Focus)"},
    3: {"ta": "காம பாதம் (தொடர்பு, வளர்ச்சி & ஆசை)", "en": "Kama Pada (Networking, Drive & Expansion)", "tanglish": "Kama Pada (Network & Growth)"},
    4: {"ta": "மோட்ச பாதம் (ஆழமான அறிவு & மாற்றம்)", "en": "Moksha Pada (Deep Insight & Transformation)", "tanglish": "Moksha Pada (Deep Wisdom & Shift)"},
}

_LORD_DNA: Dict[str, Dict[str, Dict[str, str]]] = {
    "Ketu": {
        "strength": {
            "ta": "ஆழமான ஆராய்ச்சித் திறன், உள்ளுணர்வு மற்றும் நுட்பமான சிக்கல்களைத் தீர்க்கும் புத்தி.",
            "en": "Sharp intuition, research depth, and ability to spot hidden flaws others miss.",
            "tanglish": "Deep research skill, sharp intuition & mathavanga miss panra details-a catch panra ability.",
        },
        "blind_spot": {
            "ta": "அதிகம் சிந்திப்பதால் முடிவெடுப்பதில் தாமதம்; சில நேரங்களில் திடீர் மனச் சலிப்பு.",
            "en": "Over-analyzing can delay action, and sudden detachment slows momentum.",
            "tanglish": "Overthinking-aala decision delay aagalam; sila neram sudden interest drop varum.",
        },
        "money": {
            "ta": "தொழில்நுட்பம், ஆராய்ச்சி, ஆலோசனை மற்றும் நிபுணத்துவம் மூலம் நிலையான வருமானம்.",
            "en": "Specialized consulting, deep tech, analytics, or niche expertise brings top income.",
            "tanglish": "Deep tech, research, consulting or niche specialist work moolama high income varum.",
        },
    },
    "Venus": {
        "strength": {
            "ta": "மக்களைக் கவரும் பேச்சு, கலை ரசனை மற்றும் உறவுகளை இணைக்கும் இனிமையான ஆளுமை.",
            "en": "Natural charm, aesthetic sense, and ability to build loyal relationships.",
            "tanglish": "Natural charm, taste & people-a easy-aa connect panra personality.",
        },
        "blind_spot": {
            "ta": "சௌகரியத்திற்காகக் கடின முடிவுகளைத் தள்ளிப்போடுவது மற்றும் ஆடம்பரச் செலவுகள்.",
            "en": "Comfort-seeking can postpone tough calls, and lifestyle spending leaks savings.",
            "tanglish": "Comfort-kaga tough decisions delay panradhu & lifestyle expenses-la panam poguradhu.",
        },
        "money": {
            "ta": "பிராண்டிங், டிசைன், வாடிக்கையாளர் உறவு, கலை மற்றும் பார்ட்னர்ஷிப் மூலம் பண வரவு.",
            "en": "Client relations, design, branding, luxury/lifestyle, or partnerships multiply wealth.",
            "tanglish": "Client facing, branding, design, lifestyle or partnership business-la super money flow.",
        },
    },
    "Sun": {
        "strength": {
            "ta": "தன்னம்பிக்கை, சுயமரியாதை மற்றும் பொறுப்பேற்று வழிநடத்தும் இயல்பான தலைமைப் பண்பு.",
            "en": "Strong self-respect, clarity of authority, and natural leadership presence.",
            "tanglish": "Strong confidence, self-respect & natural leadership quality.",
        },
        "blind_spot": {
            "ta": "ஈகோ அல்லது 'நான் சொல்வதே சரி' என்ற பிடிவாதத்தால் கூட்டாளிகளுடன் உரசல்.",
            "en": "Pride or rigid authority can create unnecessary friction with seniors or partners.",
            "tanglish": "Konjam ego or rigid stand-aala seniors/partners kooda friction varalam.",
        },
        "money": {
            "ta": "நிர்வாகப் பதவி, அரசு/பெரிய நிறுவனத் தொடர்பு மற்றும் சுய தொழில் தலைமை மூலம் உயர்வு.",
            "en": "Leadership roles, government/enterprise ties, or owning a venture scales income.",
            "tanglish": "Leadership role, management, govt/enterprise links or own business-la periya growth.",
        },
    },
    "Moon": {
        "strength": {
            "ta": "பிறர் உணர்வுகளைப் புரிந்துகொள்ளும் திறன், கற்பனை வளம் மற்றும் நம்பிக்கைக்குரிய சுபாவம்.",
            "en": "High emotional intelligence, empathy, and ability to win public trust.",
            "tanglish": "People feelings-a purinjikura empathy, creativity & public trust win panra gunam.",
        },
        "blind_spot": {
            "ta": "மனநிலை மாற்றங்கள் (Mood swings) மற்றும் பிறர் வார்த்தைகளால் விரைவில் கலங்குவது.",
            "en": "Mood fluctuations and absorbing others' negativity can drain focus.",
            "tanglish": "Mood swings & mathavanga pesuradha manasula vachikittu focus lose panradhu.",
        },
        "money": {
            "ta": "சேவைத் துறை, உணவு/உபசரிப்பு, மக்கள் தொடர்பு மற்றும் பராமரிப்புத் துறைகள் சிறப்பு.",
            "en": "Public-facing roles, hospitality, wellness, teaching, or service brands thrive.",
            "tanglish": "Public-facing work, service, hospitality, teaching or care-based business nalla earn pannum.",
        },
    },
    "Mars": {
        "strength": {
            "ta": "துணிச்சல், வேகமான செயல்பாடு மற்றும் தடைகளை உடைத்து முன்னேறும் போர்க்குணம்.",
            "en": "Bold execution, courage under pressure, and unstoppable drive.",
            "tanglish": "Bold execution, pressure-la payapadaadha dhairiyam & fast action.",
        },
        "blind_spot": {
            "ta": "அவசரக் கோபம் மற்றும் முழுமையாகத் திட்டமிடும் முன் வேகமாகக் குதிப்பது.",
            "en": "Impatience and reacting too quickly before checking fine print.",
            "tanglish": "Avasaram, sudden kovam & full details check pannaama step edukkuradhu.",
        },
        "money": {
            "ta": "ரியல் எஸ்டேட், இன்ஜினியரிங், டெக் செயல்பாடு மற்றும் இலக்கு சார்ந்த விற்பனை.",
            "en": "Engineering, operations, real estate, sports, or target-driven execution.",
            "tanglish": "Engineering, operations, property/real estate or target-driven roles-la high income.",
        },
    },
    "Rahu": {
        "strength": {
            "ta": "வழக்கத்திற்கு மாறான சிந்தனை, புதிய தொழில்நுட்ப ஆர்வம் மற்றும் பெரிய இலக்குகள்.",
            "en": "Out-of-the-box thinking, trend spotting, and fearless ambition.",
            "tanglish": "Out-of-the-box thinking, tech/trend catch panra speed & big ambition.",
        },
        "blind_spot": {
            "ta": "விரைவு லாப ஆசையால் குழப்பம்; ஒரே நேரத்தில் பல திசைகளில் சிதறுவது.",
            "en": "Chasing shortcuts or scattering energy across too many shiny ideas.",
            "tanglish": "Fast result aasai-la shortcuts or ore nerathula 5 vishayam try panni confuse aaguradhu.",
        },
        "money": {
            "ta": "டிஜிட்டல், வெளிநாட்டுத் தொடர்பு, AI/டெக் மற்றும் புதுமையான வியாபாரங்கள்.",
            "en": "Digital platforms, global/foreign markets, emerging tech, and scalable startups.",
            "tanglish": "Digital, foreign/global clients, modern tech & scalable business-la big money.",
        },
    },
    "Jupiter": {
        "strength": {
            "ta": "நேர்மை, அறிவுத் தெளிவு, வழிகாட்டும் திறன் மற்றும் பெரியோர்களின் இயல்பான ஆசி.",
            "en": "Wisdom, ethical credibility, and natural ability to mentor and grow steadily.",
            "tanglish": "Nalla arivu, nambikkai, mentors support & steady-aa uyara koodiya gunam.",
        },
        "blind_spot": {
            "ta": "எல்லோரையும் எளிதில் நம்பிவிடுவது மற்றும் 'சரி பார்த்துக்கலாம்' என்ற தாமதம்.",
            "en": "Over-trusting people without checks, or delaying action due to idealism.",
            "tanglish": "Ellarayum seekiram namburadhu & ideal-aa irukkunu action delay panradhu.",
        },
        "money": {
            "ta": "நிதி ஆலோசனை, கல்வி, மேலாண்மை மற்றும் நீண்ட கால நிலையான முதலீடுகள்.",
            "en": "Finance, advisory, education, management, and long-term compounding wealth.",
            "tanglish": "Finance, advisory, education, management & long-term wealth building super-aa set aagum.",
        },
    },
    "Saturn": {
        "strength": {
            "ta": "அசராத உழைப்பு, பொறுமை மற்றும் சவாலான காலத்திலும் நிலைத்து நிற்கும் உறுதி.",
            "en": "Unmatched endurance, patience, and ability to build systems that last.",
            "tanglish": "Thalaraadha hard work, porumai & long-term strong system build panra power.",
        },
        "blind_spot": {
            "ta": "தன்னைத்தானே குறைத்து மதிப்பிடுவது அல்லது தேவையற்ற கவலையால் தயங்குவது.",
            "en": "Self-doubt, pessimism, or carrying heavy responsibilities all alone.",
            "tanglish": "Self-doubt, over-worry & ellaa bharathayum thaniyaa thookki kastappaduradhu.",
        },
        "money": {
            "ta": "கட்டமைப்பு, உற்பத்தி, நீண்ட காலப் பணி மற்றும் நிலையான சொத்து உருவாக்கம்.",
            "en": "Operations, infrastructure, steady compounding, and long-horizon assets.",
            "tanglish": "Operations, manufacturing, steady career & slow-and-solid assets build panradhu.",
        },
    },
    "Mercury": {
        "strength": {
            "ta": "வேகமான புத்தி, கணக்குத் திறன், தகவல் தொடர்பு மற்றும் சூழலுக்கு ஏற்ப மாறும் திறமை.",
            "en": "Fast analytical mind, communication skill, and sharp adaptability.",
            "tanglish": "Fast analytical brain, smart communication & situation-ku etha maadhiri adapt panra skill.",
        },
        "blind_spot": {
            "ta": "மன அலைச்சல் மற்றும் சிறிய விவரங்களில் சிக்கிப் பெரிய படத்தைத் தவறவிடுவது.",
            "en": "Mental restlessness and getting lost in minor details.",
            "tanglish": "Mind restlessness & chinna details-laye time waste panni big picture miss panradhu.",
        },
        "money": {
            "ta": "மென்பொருள், வியாபாரம், கணக்கியல், மார்க்கெட்டிங் மற்றும் டிரேடிங்/தகவல் துறை.",
            "en": "Software, commerce, finance, marketing, and communication-led ventures.",
            "tanglish": "Software, business, accounting, digital marketing & smart trade-la nalla varumaanam.",
        },
    },
}


def scan_rare_yogas(
    lagnam_idx: int,
    grahas: List[Dict[str, Any]],
    dasa_info: Dict[str, Any],
    rasis_data: List[Dict[str, Any]],
    lang: str = "ta",
) -> Dict[str, Any]:
    """Scan natal chart deterministically for 6 classic Rajayogas / Dhana Yogas."""
    rasi_of = {g["key"]: g["rasi_idx"] for g in grahas}
    house_of = {g["key"]: ((g["rasi_idx"] - lagnam_idx) % 12) + 1 for g in grahas}
    maha_key = dasa_info["maha_dasa"]["key"]
    bhukti_key = dasa_info["bhukti"]["key"]

    def _is_active(planets: List[str]) -> bool:
        return maha_key in planets or bhukti_key in planets

    items: List[Dict[str, Any]] = []

    # 1. Gajakesari Yoga (Jupiter in 1, 4, 7, 10 from Moon)
    moon_r = rasi_of.get("Moon", 0)
    jup_r = rasi_of.get("Jupiter", 0)
    jup_from_moon = ((jup_r - moon_r) % 12) + 1
    gajakesari_ok = jup_from_moon in (1, 4, 7, 10)
    items.append({
        "key": "gajakesari",
        "name": {"ta": "கஜகேசரி யோகம்", "en": "Gajakesari Yoga", "tanglish": "Gajakesari Yoga"}[lang],
        "unlocked": gajakesari_ok,
        "active_now": gajakesari_ok and _is_active(["Jupiter", "Moon"]),
        "summary": {
            "ta": f"குரு சந்திரனுக்கு {jup_from_moon}-ம் இடத்தில் உள்ளார் — சமூக மதிப்பு, அறிவுத் தெளிவு மற்றும் பெரியோர் ஆதரவு தரும் யோகம்." if gajakesari_ok else "குரு-சந்திரன் கேந்திர அமைப்பு இல்லை (மற்ற யோகங்கள் துணை நிற்கும்).",
            "en": f"Jupiter is in Kendra (H{jup_from_moon}) from Moon — grants reputation, wisdom, and resilience." if gajakesari_ok else "Jupiter is not in Kendra from natal Moon.",
            "tanglish": f"Guru Moon-la irundhu H{jup_from_moon} (Kendra)-la irukku — respect, wisdom & strong support tharum!" if gajakesari_ok else "Moon-la irundhu Guru Kendra-la illa.",
        }[lang],
    })

    # 2. Budha-Aditya Yoga (Sun + Mercury in same sign)
    sun_r = rasi_of.get("Sun", 0)
    merc_r = rasi_of.get("Mercury", 0)
    budha_aditya_ok = sun_r == merc_r
    items.append({
        "key": "budha_aditya",
        "name": {"ta": "புத-ஆதித்ய யோகம்", "en": "Budha-Aditya Yoga", "tanglish": "Budha-Aditya Yoga"}[lang],
        "unlocked": budha_aditya_ok,
        "active_now": budha_aditya_ok and _is_active(["Sun", "Mercury"]),
        "summary": {
            "ta": f"சூரியன் + புதன் {house_of.get('Sun', 1)}-ம் இடத்தில் இணைந்துள்ளனர் — கூர்மையான புத்தி, நிர்வாகத் திறன் மற்றும் பேச்சால் வெற்றி." if budha_aditya_ok else "சூரியன்-புதன் ஒரே ராசியில் இணையவில்லை.",
            "en": f"Sun & Mercury conjunct in H{house_of.get('Sun', 1)} — sharp intellect, communication, and analytical edge." if budha_aditya_ok else "Sun and Mercury are in different signs.",
            "tanglish": f"Sooriyan + Budhan H{house_of.get('Sun', 1)}-la serndhirukku — sharp brain & communication success!" if budha_aditya_ok else "Sooriyan-Budhan same sign-la illa.",
        }[lang],
    })

    # 3. Guru-Mangala Yoga (Jupiter & Mars conjunct or mutual 7th)
    mars_r = rasi_of.get("Mars", 0)
    jm_diff = (mars_r - jup_r) % 12
    guru_mangala_ok = jm_diff in (0, 6)
    items.append({
        "key": "guru_mangala",
        "name": {"ta": "குரு-மங்கள யோகம்", "en": "Guru-Mangala Yoga", "tanglish": "Guru-Mangala Yoga"}[lang],
        "unlocked": guru_mangala_ok,
        "active_now": guru_mangala_ok and _is_active(["Jupiter", "Mars"]),
        "summary": {
            "ta": "குரு-செவ்வாய் சேர்க்கை/பார்வை — தைரியமும் தர்ம சிந்தனையும் இணைந்து சொத்து மற்றும் தொழில் உயர்வு தரும்." if guru_mangala_ok else "குரு-செவ்வாய் சேர்க்கை அல்லது சமசப்தமம் இல்லை.",
            "en": "Jupiter-Mars alignment — blends courage with wisdom for property and career breakthroughs." if guru_mangala_ok else "No direct Jupiter-Mars conjunction or opposition.",
            "tanglish": "Guru-Sevvai connection irukku — boldness + wisdom serndhu property & career growth tharum." if guru_mangala_ok else "Direct Guru-Sevvai yoga illa.",
        }[lang],
    })

    # 4. Dhana / Chandra-Mangala Yoga (2nd & 11th lords linked OR Moon-Mars 1/7)
    lord_2 = rasis_data[(lagnam_idx + 1) % 12]["lord"]
    lord_11 = rasis_data[(lagnam_idx + 10) % 12]["lord"]
    cm_diff = (mars_r - moon_r) % 12
    dhana_ok = (rasi_of.get(lord_2) == rasi_of.get(lord_11)) or (house_of.get(lord_2, 1) in (1, 2, 5, 9, 11) and house_of.get(lord_11, 1) in (1, 2, 5, 9, 11)) or (cm_diff in (0, 6))
    items.append({
        "key": "dhana_yoga",
        "name": {"ta": "தன யோகம் (பண வரவு)", "en": "Dhana Yoga (Wealth)", "tanglish": "Dhana Yoga (Wealth)"}[lang],
        "unlocked": dhana_ok,
        "active_now": dhana_ok and _is_active([lord_2, lord_11, "Moon", "Mars"]),
        "summary": {
            "ta": "2, 11-ம் அதிபதிகள் அல்லது சந்திர-மங்கள பலம் — வாழ்க்கையில் பல வழிகளில் சேமிப்பும் தன லாபமும் சேரும்." if dhana_ok else "படிப்படியான உழைப்பால் மட்டுமே செல்வம் சேரும் அமைப்பு (திட்டமிட்ட சேமிப்பு முக்கியம்).",
            "en": "Strong 2nd/11th wealth links — supports asset building and multi-stage financial gains." if dhana_ok else "Wealth grows steadily through disciplined savings rather than windfalls.",
            "tanglish": "2nd & 11th wealth sthanam strong — life-la solid savings & assets build pannuveenga." if dhana_ok else "Steady hard work & disciplined saving dhaan wealth tharum.",
        }[lang],
    })

    # 5. Pancha Mahapurusha Yoga (Mars/Mercury/Jupiter/Venus/Saturn in Own/Exalted in Kendra 1,4,7,10)
    maha_found: List[str] = []
    maha_planets: List[str] = []
    for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn"):
        if house_of.get(p, 0) in (1, 4, 7, 10) and rasi_of.get(p, -1) in _OWN_OR_EXALTED[p]:
            maha_found.append(_MAHAPURUSHA_NAMES[p][lang])
            maha_planets.append(p)
    mahapurusha_ok = len(maha_found) > 0
    items.append({
        "key": "mahapurusha",
        "name": {"ta": "பஞ்ச மகாபுருஷ யோகம்", "en": "Pancha Mahapurusha Yoga", "tanglish": "Pancha Mahapurusha Yoga"}[lang],
        "unlocked": mahapurusha_ok,
        "active_now": mahapurusha_ok and _is_active(maha_planets),
        "summary": {
            "ta": f"அபூர்வ {', '.join(maha_found)} உள்ளது! தனிப்பட்ட ஆளுமையும் உயர்ந்த நிலைப்பாடும் தரும்." if mahapurusha_ok else "கேந்திரத்தில் ஆட்சி/உச்ச பஞ்ச மகாபுருஷ கிரகம் இல்லை.",
            "en": f"Rare {', '.join(maha_found)} detected in Kendra — grants standout stature and mastery." if mahapurusha_ok else "No Pancha Mahapurusha planet in Kendra own/exalted sign.",
            "tanglish": f"Rare {', '.join(maha_found)} irukku! Unique stature & long-term authority tharum." if mahapurusha_ok else "Kendra-la Mahapurusha planet illa.",
        }[lang],
    })

    # 6. Vipareeta Rajayoga (6th, 8th, or 12th lord placed in 6th, 8th, or 12th)
    dusthana_lords = [
        rasis_data[(lagnam_idx + 5) % 12]["lord"],
        rasis_data[(lagnam_idx + 7) % 12]["lord"],
        rasis_data[(lagnam_idx + 11) % 12]["lord"],
    ]
    vip_planets = [p for p in dusthana_lords if house_of.get(p, 1) in (6, 8, 12)]
    vip_ok = len(vip_planets) > 0
    items.append({
        "key": "vipareeta",
        "name": {"ta": "விபரீத ராஜயோகம்", "en": "Vipareeta Rajayoga", "tanglish": "Vipareeta Rajayoga"}[lang],
        "unlocked": vip_ok,
        "active_now": vip_ok and _is_active(vip_planets),
        "summary": {
            "ta": "சவால் மற்றும் நெருக்கடிக்குப் பிறகு திடீர் அதிர்ஷ்டமும் பெரிய உயர்வும் தரும் விபரீத ராஜயோகம் உள்ளது." if vip_ok else "துஸ்தானாதிபதிகள் துஸ்தானத்தில் இணையவில்லை.",
            "en": "Vipareeta Rajayoga present — turns setbacks or tough phases into unexpected breakthroughs." if vip_ok else "No Dusthana lord placed in 6/8/12.",
            "tanglish": "Vipareeta Rajayoga irukku — tough situations-a thaandi sudden breakthroughs & rise kedaikkum!" if vip_ok else "Vipareeta Rajayoga illa.",
        }[lang],
    })

    unlocked_count = sum(1 for it in items if it["unlocked"])
    return {
        "unlocked_count": unlocked_count,
        "total_count": len(items),
        "items": items,
    }


def compute_nakshatra_pada_dna(
    nak_idx: int,
    pada: int,
    nakshatrams_data: List[Dict[str, Any]],
    lang: str = "ta",
) -> Dict[str, str]:
    """Compute 108-combination Nakshatra + Pada Blind-Spot & Money DNA profile."""
    lord = _NAK_LORDS[nak_idx % 9]
    nak_name = nakshatrams_data[nak_idx].get(lang, nakshatrams_data[nak_idx]["en"])
    pada_safe = pada if pada in (1, 2, 3, 4) else 1
    pada_label = _PADA_PURUSHARTHA[pada_safe][lang]
    dna = _LORD_DNA[lord]

    return {
        "title": f"{nak_name} · {pada_label}" if lang != "tanglish" else f"{nak_name} · {pada_label}",
        "lord": lord,
        "hidden_strength": dna["strength"][lang],
        "blind_spot": dna["blind_spot"][lang],
        "money_dna": dna["money"][lang],
    }
