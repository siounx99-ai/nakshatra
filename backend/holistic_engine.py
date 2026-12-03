"""
Holistic Jothidar Verdict Engine (₹0 deterministic synthesis).

Synthesizes all computed chart & transit signals:
  1. Maha Dasa / Bhukti / Anthar (40% weight)
  2. Natal Graha Nilai, Maraivu (6/8/12), Drishti & Yogas (30% weight)
  3. Live Gocharam (Guru, Sani, Rahu from Moon Rasi) (20% weight)
  4. Birth Pancha Patchi / Nakshatra Lord & Sevvai Dosham (10% weight)

Produces a cohesive doctor-prescription summary:
  - score (35..95) + status_label
  - verdict (மொத்த பலன் — resolves contradictions across layers)
  - caution (எச்சரிக்கை — merges Maraivu, Sani/Mars Drishti, Gocharam, Dosham)
  - pariharam (ஒருங்கிணைந்த பரிகாரம் — unified non-conflicting weekly + daily routine)
  - factors_used (list of synthesized modules for UI transparency)
"""

from __future__ import annotations

from typing import Any


_PLANET_TA = {
    "Sun": "சூரியன்",
    "Moon": "சந்திரன்",
    "Mars": "செவ்வாய்",
    "Mercury": "புதன்",
    "Jupiter": "குரு",
    "Venus": "சுக்கிரன்",
    "Saturn": "சனி",
    "Rahu": "ராகு",
    "Ketu": "கேது",
}

_BENEFIC_PLANETS = {"Jupiter", "Venus", "Mercury", "Moon"}
_MALEFIC_PLANETS = {"Saturn", "Mars", "Rahu", "Ketu", "Sun"}

# Classical Gocharam favourable houses from Moon Rasi (Chandra Lagnam)
_GURU_GOOD_HOUSES = {2, 5, 7, 9, 11}
_SANI_GOOD_HOUSES = {3, 6, 11}
_RAHU_GOOD_HOUSES = {3, 6, 11}

# Birth Nakshatra -> Pancha Patchi (27 stars grouped into 5 birds)
_NAK_TO_BIRD = [
    "Vulture", "Vulture", "Vulture", "Vulture", "Vulture",
    "Owl", "Owl", "Owl", "Owl", "Owl", "Owl",
    "Crow", "Crow", "Crow", "Crow", "Crow",
    "Cock", "Cock", "Cock", "Cock", "Cock", "Cock",
    "Peacock", "Peacock", "Peacock", "Peacock", "Peacock",
]

_BIRD_LABELS = {
    "ta": {"Vulture": "வல்லூறு", "Owl": "ஆந்தை", "Crow": "காகம்", "Cock": "கோழி", "Peacock": "மயில்"},
    "en": {"Vulture": "Vulture", "Owl": "Owl", "Crow": "Crow", "Cock": "Cock", "Peacock": "Peacock"},
    "tanglish": {"Vulture": "Vallaaru", "Owl": "Aanthai", "Crow": "Kaagam", "Cock": "Kozhi", "Peacock": "Mayil"},
}


def _t(lang: str, ta: str, en: str, tanglish: str) -> str:
    if lang == "en":
        return en
    if lang == "tanglish":
        return tanglish
    return ta


def _planet_name(key: str, lang: str) -> str:
    if lang == "ta":
        return _PLANET_TA.get(key, key)
    return key


def _lagna_lords_for(lagnam_idx: int, rasis_data: list[dict[str, Any]]) -> dict[str, set[str]]:
    """Identify Yogakaraka/Trine/Kendra lords vs Dusthana (6/8/12) lords from Lagnam."""
    trikona = {1, 5, 9}
    kendra = {1, 4, 7, 10}
    dusthana = {6, 8, 12}

    planet_houses: dict[str, set[int]] = {}
    for h in range(1, 13):
        r_idx = (lagnam_idx + h - 1) % 12
        lord = rasis_data[r_idx].get("lord", "")
        if lord:
            planet_houses.setdefault(lord, set()).add(h)

    subhar: set[str] = set()
    maraivu_lords: set[str] = set()
    for p, hs in planet_houses.items():
        if hs & trikona or (p in _BENEFIC_PLANETS and (hs & kendra)):
            subhar.add(p)
        if hs <= dusthana or ((hs & dusthana) and not (hs & trikona)):
            maraivu_lords.add(p)
    return {"subhar": subhar, "maraivu_lords": maraivu_lords}


def _resolve_dasa_key(val: Any) -> str:
    if not val:
        return ""
    s = str(val).strip()
    for k, ta_name in _PLANET_TA.items():
        if s == k or s == ta_name or s.lower() == k.lower():
            return k
    return s


def build_holistic_verdict(
    *,
    name: str,
    lagnam_idx: int,
    moon_rasi_idx: int,
    nak_idx: int,
    pada: int,
    grahas: list[dict[str, Any]],
    dasa_info: dict[str, Any],
    drishti: dict[str, Any],
    rare_yogas: dict[str, Any],
    nakshatra_dna: dict[str, Any],
    pariharam: str,
    sevvai_dosham: dict[str, Any] | bool | None,
    rasis_data: list[dict[str, Any]],
    transit_houses: dict[str, int] | None = None,
    birth_is_valarpirai: bool = True,
    lang: str = "ta",
) -> dict[str, Any]:
    """Synthesize every computed astrology module into 1 verdict, 1 caution, 1 pariharam."""
    clean_name = (name or "").strip() or _t(lang, "நீங்கள்", "You", "Neenga")
    lord_roles = _lagna_lords_for(lagnam_idx, rasis_data)
    subhar_set = lord_roles["subhar"]

    # Map natal grahas by key
    graha_by_key: dict[str, dict[str, Any]] = {}
    maraivu_planets: list[dict[str, Any]] = []
    strong_planets: list[dict[str, Any]] = []
    for g in grahas:
        k = g.get("key") or g.get("planet", "")
        if not k or k == "Ascendant":
            continue
        graha_by_key[k] = g
        h = int(g.get("house") or 0)
        dig = str(g.get("dignity") or "").lower()
        if h in (6, 8, 12):
            maraivu_planets.append(g)
        if any(tok in dig for tok in ("exalted", "own", "உச்சம்", "ஆட்சி", "moolatrikona", "மூலதிரிகோணம்")):
            strong_planets.append(g)

    # ── 1. Dasa / Bhukti / Anthar Score (40 pts base around 24) ───────────────
    maha_raw = dasa_info.get("maha_lord") or dasa_info.get("current_maha") or ""
    bhukti_raw = dasa_info.get("bhukti_lord") or dasa_info.get("current_bhukti") or ""
    anthar_raw = dasa_info.get("anthar_lord") or dasa_info.get("current_anthar") or ""

    maha_key = _resolve_dasa_key(maha_raw)
    bhukti_key = _resolve_dasa_key(bhukti_raw)
    anthar_key = _resolve_dasa_key(anthar_raw)

    dasa_score = 24
    maha_g = graha_by_key.get(maha_key, {})
    bhukti_g = graha_by_key.get(bhukti_key, {})
    maha_h = int(maha_g.get("house") or 0)
    bhukti_h = int(bhukti_g.get("house") or 0)

    if maha_key in subhar_set:
        dasa_score += 7
    elif maha_key in _BENEFIC_PLANETS:
        dasa_score += 4
    elif maha_h in (6, 8, 12):
        dasa_score -= 5

    if bhukti_key in subhar_set or bhukti_key in _BENEFIC_PLANETS:
        dasa_score += 5
    elif bhukti_h in (6, 8, 12):
        dasa_score -= 4

    if anthar_key in subhar_set or anthar_key in _BENEFIC_PLANETS:
        dasa_score += 3
    elif anthar_key in _MALEFIC_PLANETS:
        dasa_score -= 2

    # ── 2. Natal Graha Nilai + Drishti + Yogas + Maraivu (30 pts base around 18)
    natal_score = 18
    active_yogas = [y for y in (rare_yogas.get("yogas") or []) if y.get("active_now")]
    all_yogas = rare_yogas.get("yogas") or []
    if active_yogas:
        natal_score += 7
    elif all_yogas:
        natal_score += 4

    highlights = drishti.get("highlights") or []
    pos_drishti = [d for d in highlights if d.get("tone") == "positive"]
    cau_drishti = [d for d in highlights if d.get("tone") == "caution"]
    natal_score += min(4, len(pos_drishti) * 2)
    natal_score -= min(4, len(cau_drishti) * 2)

    # Maraivu penalty tempered if Vipareeta or benefic
    malefic_maraivu = [g for g in maraivu_planets if g.get("key") in _MALEFIC_PLANETS]
    benefic_maraivu = [g for g in maraivu_planets if g.get("key") in _BENEFIC_PLANETS]
    natal_score -= min(4, len(benefic_maraivu) * 2)
    if malefic_maraivu and len(strong_planets) >= 2:
        natal_score += 1  # strong chart offsets dusthana placement

    # ── 3. Live Gocharam (Guru / Sani / Rahu from Moon Rasi) (20 pts base 12) ─
    transit_houses = transit_houses or {}
    guru_tr = int(transit_houses.get("Jupiter") or 0)
    sani_tr = int(transit_houses.get("Saturn") or 0)
    rahu_tr = int(transit_houses.get("Rahu") or 0)

    gocharam_score = 12
    if guru_tr in _GURU_GOOD_HOUSES:
        gocharam_score += 5
    elif guru_tr in (6, 8, 12):
        gocharam_score -= 3

    if sani_tr in _SANI_GOOD_HOUSES:
        gocharam_score += 4
    elif sani_tr in (12, 1, 2):  # Ezharai Sani (Sade Sati)
        gocharam_score -= 4
    elif sani_tr in (4, 8):  # Ardhastama / Ashtama Sani
        gocharam_score -= 4

    if rahu_tr in _RAHU_GOOD_HOUSES:
        gocharam_score += 2
    elif rahu_tr in (1, 7, 8):
        gocharam_score -= 2

    # ── 4. Birth Pancha Patchi & Dosham (10 pts base 7) ───────────────────────
    patchi_score = 7
    has_sevvai = bool(sevvai_dosham.get("has_dosham")) if isinstance(sevvai_dosham, dict) else bool(sevvai_dosham)
    if has_sevvai:
        patchi_score -= 2
    if birth_is_valarpirai:
        patchi_score += 2

    raw_score = dasa_score + natal_score + gocharam_score + patchi_score
    score = max(35, min(95, int(round(raw_score))))

    if score >= 75:
        status_label = _t(lang, "மிகச் சாதகமான காலம்", "Highly Favourable Phase", "Romba Saadhagamaana Kaalam")
        tone = "strong"
    elif score >= 58:
        status_label = _t(lang, "சீரான வளர்ச்சி (கலப்பு பலன்)", "Balanced Growth (Mixed Signals)", "Seeraana Valarchi (Mixed Signals)")
        tone = "balanced"
    else:
        status_label = _t(lang, "கவனமுடன் செயல்படும் காலம்", "Steady & Cautious Phase", "Kavanamaaga Seyalpadum Kaalam")
        tone = "cautious"

    # ── Build Cohesive Verdict (மொத்த பலன்) ──────────────────────────────────
    maha_disp = _planet_name(maha_key, lang)
    bhukti_disp = _planet_name(bhukti_key, lang)
    anthar_disp = _planet_name(anthar_key, lang) if anthar_key else ""
    dasa_str = f"{maha_disp} - {bhukti_disp}" + (f" - {anthar_disp}" if anthar_disp else "")

    bird_en = _NAK_TO_BIRD[nak_idx % 27]
    bird_disp = _BIRD_LABELS.get(lang, _BIRD_LABELS["ta"]).get(bird_en, bird_en)
    paksha_disp = _t(lang, "வளர்பிறை" if birth_is_valarpirai else "தேய்பிறை",
                     "Waxing Moon" if birth_is_valarpirai else "Waning Moon",
                     "Valarpirai" if birth_is_valarpirai else "Theypirai")

    yoga_names = [y.get("name", "") for y in active_yogas] or [y.get("name", "") for y in all_yogas[:1]]
    yoga_snippet = yoga_names[0] if yoga_names else ""

    guru_tr_note = ""
    if guru_tr:
        if guru_tr in _GURU_GOOD_HOUSES:
            guru_tr_note = _t(
                lang,
                f"தற்போதைய கோச்சார குரு (ராசிக்கு {guru_tr}-ம் இடம்) நன்மை தருவதால்",
                f"with live transit Jupiter in house {guru_tr} from Moon supporting growth",
                f"ippo Gocharam Guru (Rasi-kku {guru_tr}-m veedu) support panradhaala",
            )
        else:
            guru_tr_note = _t(
                lang,
                f"கோச்சார குரு (ராசிக்கு {guru_tr}-ம் இடம்) சற்று நிதானம் காட்டுவதால்",
                f"while transit Jupiter in house {guru_tr} from Moon calls for steady pacing",
                f"Gocharam Guru (Rasi-kku {guru_tr}-m veedu) konjam slow-aa irukkuradhaala",
            )

    if tone == "strong":
        verdict = _t(
            lang,
            f"{clean_name}, தற்போது நடக்கும் {dasa_str} காலம் மற்றும் ஜாதக சுபப் பார்வைகள் ஒருசேர வலுவாக உள்ளன. "
            + (f"குறிப்பாக {yoga_snippet} இப்போது நேரடியாக இயங்குவதாலும், " if yoga_snippet else "")
            + f"{guru_tr_note} தொழில், நிதி மற்றும் புதிய முயற்சிகளில் தைரியமாக முன்னேறலாம். "
            f"உங்கள் பிறப்பு பஞ்சபட்சி ({bird_disp} · {paksha_disp}) அரசு/ஊண் நேரங்களில் எடுக்கும் முடிவுகள் கைகூடும்.",
            f"{clean_name}, your active {dasa_str} period aligns strongly with natal planetary aspects. "
            + (f"Especially with {yoga_snippet} supporting you, and " if yoga_snippet else "")
            + f"{guru_tr_note}, this is a constructive window for career, finances, and key decisions. "
            f"Time important moves during your birth Pancha Patchi ({bird_disp} · {paksha_disp}) peak hours.",
            f"{clean_name}, ippo nadakkura {dasa_str} kaalamum natal graha paarvaigalum strong-aa align aagudhu. "
            + (f"Mukkiyamaa {yoga_snippet} work aaguradhaala, " if yoga_snippet else "")
            + f"{guru_tr_note} career & finance decisions-la thairiyamaa munneralaam. "
            f"Unga birth Pancha Patchi ({bird_disp} · {paksha_disp}) peak time-la major work mudinga.",
        )
    elif tone == "balanced":
        verdict = _t(
            lang,
            f"{clean_name}, உங்கள் ஜாதகத்தில் {dasa_str} காலம் மிதமான பலன்களைத் தருகிறது — "
            + (f"ஒருபுறம் {yoga_snippet} & சுபப் பார்வைகள் வாய்ப்புகளைத் திறந்தாலும், " if yoga_snippet else "ஒருபுறம் சுப கிரகங்கள் வாய்ப்புகளைத் திறந்தாலும், ")
            + f"மறுபுறம் {guru_tr_note} உடனடி ரிஸ்க் எடுப்பதை விடத் திட்டமிட்ட வளர்ச்சியே சிறந்தது. "
            f"உங்கள் பிறப்பு பஞ்சபட்சி ({bird_disp} · {paksha_disp}) வலுப் பெறும் பகல்/அரசு நேரங்களில் முக்கியப் பேச்சுவார்த்தைகளை வையுங்கள்.",
            f"{clean_name}, your {dasa_str} cycle delivers balanced, two-sided results — "
            + (f"while {yoga_snippet} and positive aspects open opportunities, " if yoga_snippet else "while supportive natal aspects open opportunities, ")
            + f"{guru_tr_note}, structured execution beats impulsive risk-taking. "
            f"Anchor key meetings during your birth Pancha Patchi ({bird_disp} · {paksha_disp}) ruling hours.",
            f"{clean_name}, unga {dasa_str} period ippo balanced mixed results tharudhu — "
            + (f"oru pakkam {yoga_snippet} & subha paarvai opportunities open pannalum, " if yoga_snippet else "")
            + f"marupakkam {guru_tr_note} immediate risk edukkama planned-aa move panradhu best. "
            f"Unga birth Pancha Patchi ({bird_disp} · {paksha_disp}) strong hours-la key calls/meetings podunga.",
        )
    else:
        verdict = _t(
            lang,
            f"{clean_name}, தற்போது {dasa_str} தசை-புத்தி சற்று சவாலான கோணத்தில் செல்வதால், "
            f"பெரிய முதலீடுகள் அல்லது அவசர மாற்றங்களைத் தவிர்த்து நிலைத்தன்மையைக் காப்பதே புத்திசாலித்தனம். "
            + (f"{yoga_snippet} உள்ளதால் விடாமுயற்சி கைவிடாது; " if yoga_snippet else "")
            + f"உங்கள் பிறப்பு பஞ்சபட்சி ({bird_disp} · {paksha_disp}) சாதகமான நேரங்களில் மட்டும் முக்கிய வேலைகளைத் தொடங்குங்கள்.",
            f"{clean_name}, with {dasa_str} currently passing through a testing alignment, prioritizing stability over sudden leaps is wise. "
            + (f"Your natal {yoga_snippet} ensures steady effort pays off; " if yoga_snippet else "")
            + f"rely on your birth Pancha Patchi ({bird_disp} · {paksha_disp}) favourable windows for critical tasks.",
            f"{clean_name}, ippo nadakkura {dasa_str} konjam testing phase-la irukkuradhaala, sudden risks avoid panni stability maintain panradhu smart. "
            + (f"Natal {yoga_snippet} irukkuradhaala steady effort waste aagaadhu; " if yoga_snippet else "")
            + f"unga Pancha Patchi ({bird_disp} · {paksha_disp}) positive time-la mattum major actions edunga.",
        )

    # ── Build Synthesized Caution (எச்சரிக்கை) ────────────────────────────────
    caution_parts: list[str] = []
    if maraivu_planets:
        m_names = ", ".join(
            f"{_planet_name(g.get('key', ''), lang)} ({g.get('house')})"
            for g in maraivu_planets[:3]
        )
        caution_parts.append(_t(
            lang,
            f"மறைவு ஸ்தானங்களில் (6/8/12) {m_names} இருப்பதால் மறைமுகத் தடைகள், தேவையற்ற விவாதங்கள் மற்றும் கடன்/செலவுகளில் எச்சரிக்கை தேவை.",
            f"Planets in 6/8/12 houses ({m_names}) warn against hidden friction, impulsive spending, and avoidable arguments.",
            f"Maraivu sthanangal (6/8/12)-la {m_names} irukkuradhaala hidden obstacles, unnecessary arguments & expenses-la kavanam venum.",
        ))

    if cau_drishti:
        first_cau = cau_drishti[0]
        caution_parts.append(_t(
            lang,
            f"{first_cau.get('planet')} {first_cau.get('aspect')} ({first_cau.get('target_house')}) பார்வையால் உணர்ச்சிவசப்பட்டு முடிவெடுப்பதைத் தவிர்க்கவும்.",
            f"Due to {first_cau.get('planet')}'s {first_cau.get('aspect')} on {first_cau.get('target_house')}, avoid reactive emotional decisions.",
            f"{first_cau.get('planet')} {first_cau.get('aspect')} ({first_cau.get('target_house')}) paarvaiyaala emotional-aa quick decision edukkaadheenga.",
        ))

    if sani_tr in (12, 1, 2):
        caution_parts.append(_t(
            lang,
            f"தற்போதைய கோச்சார சனி ராசிக்கு {sani_tr}-ல் (ஏழரைச் சனி) சஞ்சரிப்பதால் பொறுமையும் உடல்நலக் கவனமும் அவசியம்.",
            f"Transit Saturn in house {sani_tr} from Moon (Sade Sati) demands patience, legal clarity, and rest.",
            f"Gocharam Sani Rasi-kku {sani_tr}-la (Ezharai Sani) irukkuradhaala porumai & health care romba mukkiyam.",
        ))
    elif sani_tr in (4, 8):
        caution_parts.append(_t(
            lang,
            f"கோச்சார சனி ராசிக்கு {sani_tr}-ம் வீட்டில் உள்ளதால் முக்கிய ஆவணங்கள் மற்றும் பயணங்களில் கூடுதல் கவனம் தேவை.",
            f"Transit Saturn in house {sani_tr} from Moon calls for extra care with contracts, vehicles, and health.",
            f"Gocharam Sani {sani_tr}-m veetla irukkuradhaala documents, travel & health-la extra caution venum.",
        ))

    if has_sevvai:
        caution_parts.append(_t(
            lang,
            "செவ்வாய் தோஷ அமைப்பு உள்ளதால் குடும்ப/கூட்டாளி உரையாடலில் கோபத்தைக் கட்டுப்படுத்துவது நல்லது.",
            "With Mars Dosham present, keep tone calm in family and partnership discussions.",
            "Sevvai Dosham irukkuradhaala family/partner talks-la kovatha control panradhu nalladhu.",
        ))

    if not caution_parts:
        caution_parts.append(_t(
            lang,
            "பெரிய தோஷத் தடைகள் இல்லை; எனினும் செவ்வாய்/சனி ஓரைகள் மற்றும் 'சாவு' பஞ்சபட்சி நேரத்தில் அவசர முடிவுகள் வேண்டாம்.",
            "No severe planetary blocks detected; simply avoid major commitments during 'Saavu' Pancha Patchi hours.",
            "Periya dosham illai; aana 'Saavu' Pancha Patchi & late night hours-la avasara mudivu edukkaadheenga.",
        ))

    caution_text = " ".join(caution_parts[:3])

    # ── Build Unified Pariharam (ஒருங்கிணைந்த பரிகாரம்) ───────────────────────
    dna_remedy = str(nakshatra_dna.get("simple_remedy") or "").strip()
    dasa_remedy = str(pariharam or "").strip()

    if dna_remedy and dasa_remedy:
        unified_pariharam = _t(
            lang,
            f"1) தசைப் பரிகாரம் ({maha_disp}): {dasa_remedy}  2) நட்சத்திர பலம்: {dna_remedy}  3) தினமும் முக்கிய வேலைகளை உங்கள் 'அரசு/ஊண்' பஞ்சபட்சி நேரத்தில் தொடங்குங்கள்.",
            f"1) Dasa Remedy ({maha_disp}): {dasa_remedy}  2) Birth Star Habit: {dna_remedy}  3) Schedule key actions inside your daily 'Arasu/Oon' Pancha Patchi windows.",
            f"1) Dasa Pariharam ({maha_disp}): {dasa_remedy}  2) Nakshatra Habit: {dna_remedy}  3) Daily important works-ai unga 'Arasu/Oon' Pancha Patchi time-la start pannunga.",
        )
    elif dasa_remedy or dna_remedy:
        unified_pariharam = dasa_remedy or dna_remedy
    else:
        unified_pariharam = _t(
            lang,
            "வியாழன் மற்றும் சனிக்கிழமைகளில் எளிய தியானம், அன்னதானம் மற்றும் நெய் தீப வழிபாடு செய்வது கிரக சமநிலையைத் தரும்.",
            "Practice calm meditation, charity on Thursdays/Saturdays, and lamp prayer to keep planetary energies balanced.",
            "Thursday & Saturday simple meditation, annadhanam & lamp prayer panradhu graha balance tharum.",
        )

    factors_used = [
        _t(lang, f"{maha_disp}-{bhukti_disp} தசை", f"{maha_disp}-{bhukti_disp} Dasa", f"{maha_disp}-{bhukti_disp} Dasa"),
        _t(lang, f"பார்வைகள் ({len(highlights)})", f"Drishti ({len(highlights)})", f"Drishti ({len(highlights)})"),
        _t(lang, f"மறைவு ({len(maraivu_planets)})", f"Maraivu 6/8/12 ({len(maraivu_planets)})", f"Maraivu ({len(maraivu_planets)})"),
        _t(lang, f"கோச்சார குரு {guru_tr or '-'} / சனி {sani_tr or '-'}", f"Transit Jup {guru_tr or '-'} / Sat {sani_tr or '-'}", f"Gocharam Jup {guru_tr or '-'} / Sat {sani_tr or '-'}"),
        _t(lang, f"பஞ்சபட்சி ({bird_disp})", f"Patchi ({bird_disp})", f"Patchi ({bird_disp})"),
    ]
    if yoga_snippet:
        factors_used.append(yoga_snippet)

    return {
        "score": score,
        "tone": tone,
        "status_label": status_label,
        "verdict": verdict,
        "caution": caution_text,
        "pariharam": unified_pariharam,
        "factors_used": factors_used,
    }
