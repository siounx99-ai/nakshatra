"""Verified Classical Vedic Graha Drishti (கிரகப் பார்வை) Engine."""

from __future__ import annotations

from typing import Any, Dict, List

_SPECIAL_ASPECTS: Dict[str, List[int]] = {
    "Sun": [7],
    "Moon": [7],
    "Mars": [4, 7, 8],
    "Mercury": [7],
    "Jupiter": [5, 7, 9],
    "Venus": [7],
    "Saturn": [3, 7, 10],
}

_PLANET_NAMES: Dict[str, Dict[str, str]] = {
    "Sun": {"ta": "சூரியன்", "en": "Sun", "tanglish": "Sooriyan"},
    "Moon": {"ta": "சந்திரன்", "en": "Moon", "tanglish": "Chandran"},
    "Mars": {"ta": "செவ்வாய்", "en": "Mars", "tanglish": "Sevvai"},
    "Mercury": {"ta": "புதன்", "en": "Mercury", "tanglish": "Budhan"},
    "Jupiter": {"ta": "குரு", "en": "Jupiter", "tanglish": "Guru"},
    "Venus": {"ta": "சுக்கிரன்", "en": "Venus", "tanglish": "Sukkiran"},
    "Saturn": {"ta": "சனி", "en": "Saturn", "tanglish": "Sani"},
    "Rahu": {"ta": "ராகு", "en": "Rahu", "tanglish": "Rahu"},
    "Ketu": {"ta": "கேது", "en": "Ketu", "tanglish": "Ketu"},
}

_HOUSE_NAMES: Dict[int, Dict[str, str]] = {
    1: {"ta": "1-ம் வீடு (லக்னம் / சுயம்)", "en": "H1 (Lagnam / Self)", "tanglish": "H1 (Lagnam / Self)"},
    2: {"ta": "2-ம் வீடு (தனம் / வாக்கு)", "en": "H2 (Wealth / Speech)", "tanglish": "H2 (Wealth / Speech)"},
    3: {"ta": "3-ம் வீடு (முயற்சி / தைரியம்)", "en": "H3 (Effort / Courage)", "tanglish": "H3 (Effort / Courage)"},
    4: {"ta": "4-ம் வீடு (சுகம் / வீடு)", "en": "H4 (Home / Peace)", "tanglish": "H4 (Home / Peace)"},
    5: {"ta": "5-ம் வீடு (புத்தி / பூர்வ புண்ணியம்)", "en": "H5 (Wisdom / Merit)", "tanglish": "H5 (Wisdom / Luck)"},
    6: {"ta": "6-ம் வீடு (உழைப்பு / போட்டி)", "en": "H6 (Service / Rivals)", "tanglish": "H6 (Service / Rivals)"},
    7: {"ta": "7-ம் வீடு (துணைவர் / கூட்டு)", "en": "H7 (Partner / Spouse)", "tanglish": "H7 (Partner / Spouse)"},
    8: {"ta": "8-ம் வீடு (மாற்றம் / ஆராய்ச்சி)", "en": "H8 (Change / Depth)", "tanglish": "H8 (Change / Depth)"},
    9: {"ta": "9-ம் வீடு (பாக்கியம் / தர்மம்)", "en": "H9 (Fortune / Dharma)", "tanglish": "H9 (Luck / Dharma)"},
    10: {"ta": "10-ம் வீடு (தொழில் / பதவி)", "en": "H10 (Career / Status)", "tanglish": "H10 (Career / Status)"},
    11: {"ta": "11-ம் வீடு (லாபம் / நட்பு)", "en": "H11 (Gains / Allies)", "tanglish": "H11 (Gains / Allies)"},
    12: {"ta": "12-ம் வீடு (வெளிநாடு / விரயம்)", "en": "H12 (Global / Expense)", "tanglish": "H12 (Abroad / Expense)"},
}


def _lagna_role(planet: str, lagnam_idx: int, rasis_data: List[Dict[str, Any]]) -> str:
    """Classify planet as functional benefic ('subhar'), caution ('paavar'), or 'mixed'."""
    owned = [((i - lagnam_idx) % 12) + 1 for i, r in enumerate(rasis_data) if r["lord"] == planet]
    is_trikona = any(h in (1, 5, 9) for h in owned)
    is_dusthana = any(h in (6, 8, 12) for h in owned)
    if is_trikona and not is_dusthana:
        return "subhar"
    if is_dusthana and not is_trikona:
        return "paavar"
    if planet in ("Jupiter", "Venus", "Mercury"):
        return "subhar" if not is_dusthana else "mixed"
    if planet == "Moon":
        return "subhar"
    return "mixed"


def compute_graha_drishti(
    lagnam_idx: int,
    grahas: List[Dict[str, Any]],
    rasis_data: List[Dict[str, Any]],
    lang: str = "ta",
) -> Dict[str, Any]:
    """Compute classical Graha Drishti (4/8 Mars, 5/9 Jupiter, 3/10 Saturn, 7th all) and house-lord synthesis."""
    house_of: Dict[str, int] = {
        g["key"]: ((g["rasi_idx"] - lagnam_idx) % 12) + 1
        for g in grahas
        if g["key"] != "Ascendant"
    }
    occupants_by_house: Dict[int, List[str]] = {h: [] for h in range(1, 13)}
    for p_key, h_num in house_of.items():
        occupants_by_house[h_num].append(p_key)

    moon_h = house_of.get("Moon", 1)
    # Focus on key life houses: 1 (Self), 10 (Career), 11 (Gains), 7 (Partner), and Moon's house
    priority_targets: List[int] = []
    for h in (1, 10, 11, 7, 2, moon_h):
        if h not in priority_targets:
            priority_targets.append(h)

    all_aspects: List[Dict[str, Any]] = []
    for p_key, aspects in _SPECIAL_ASPECTS.items():
        from_h = house_of.get(p_key)
        if not from_h:
            continue
        role = _lagna_role(p_key, lagnam_idx, rasis_data)
        for asp in aspects:
            target_h = ((from_h + asp - 2) % 12) + 1
            occ = occupants_by_house.get(target_h, [])
            lord_of_target = rasis_data[(lagnam_idx + target_h - 1) % 12]["lord"]
            lord_h = house_of.get(lord_of_target, target_h)
            all_aspects.append({
                "planet": p_key,
                "from_house": from_h,
                "aspect_num": asp,
                "target_house": target_h,
                "occupants": occ,
                "target_lord": lord_of_target,
                "target_lord_house": lord_h,
                "role": role,
            })

    # Rank highlights: Jupiter/Saturn/Mars special aspects & aspects hitting Moon or key houses (1, 10, 11, 7)
    def _rank(a: Dict[str, Any]) -> float:
        score = 0.0
        if a["target_house"] in (1, 10, 11, 7, moon_h):
            score += 4.0
        if a["planet"] in ("Jupiter", "Saturn", "Mars"):
            score += 2.5
        if a["aspect_num"] in (5, 9, 10, 4, 8):
            score += 1.5
        if a["occupants"]:
            score += 2.0
        return score

    ranked = sorted(all_aspects, key=_rank, reverse=True)
    highlights: List[Dict[str, str]] = []
    seen_pairs = set()

    for a in ranked:
        pair_key = (a["planet"], a["target_house"])
        if pair_key in seen_pairs:
            continue
        seen_pairs.add(pair_key)

        p_name = _PLANET_NAMES[a["planet"]][lang]
        t_house_name = _HOUSE_NAMES[a["target_house"]][lang]
        t_lord_name = _PLANET_NAMES[a["target_lord"]][lang]
        occ_names = ", ".join(_PLANET_NAMES[o][lang] for o in a["occupants"])

        if a["planet"] == "Jupiter":
            tone = "emerald"
            effect = {
                "ta": "குரு பார்வை சுப பலத்தையும் பாதுகாப்பையும் வளர்ச்சியையும் தரும்.",
                "en": "Jupiter's aspect brings protection, wisdom, and steady growth to this area.",
                "tanglish": "Guru paarvai suba balam, protection & steady growth tharum.",
            }[lang]
        elif a["planet"] == "Saturn":
            tone = "amber"
            effect = {
                "ta": "சனி பார்வையால் பொறுமையும் கடின உழைப்பும் தேவைப்படும்; தாமதத்திற்குப் பின் நிலையான பலன் கிடைக்கும்.",
                "en": "Saturn's aspect asks for patience and discipline — steady results come after persistence.",
                "tanglish": "Sani paarvaiyaala porumai & hard work venum; slow-aa irundhaalum solid result kedaikkum.",
            }[lang]
        elif a["planet"] == "Mars":
            tone = "amber" if a["role"] != "subhar" else "gold"
            effect = {
                "ta": "செவ்வாய் பார்வை வேகத்தையும் துணிச்சலையும் தரும்; அவசரத்தையும் வாக்குவாதத்தையும் தவிர்ப்பது நலம்.",
                "en": "Mars' aspect adds drive and urgency — avoid hasty reactions or friction.",
                "tanglish": "Sevvai paarvai speed & boldness tharum; avasaram & argument avoid pannunga.",
            }[lang]
        else:
            tone = "gold" if a["role"] == "subhar" else "amber"
            effect = {
                "ta": f"{p_name} பார்வை இந்த வீட்டின் செயல்பாட்டைத் தூண்டிப் பலன் தரும்.",
                "en": f"{p_name}'s aspect activates themes of this house.",
                "tanglish": f"{p_name} paarvai indha house vishayangala activate pannum.",
            }[lang]

        occ_note = ""
        if occ_names:
            occ_note = {
                "ta": f" (அங்குள்ள {occ_names} கிரகத்தின் மீதும் பார்வை விழுகிறது)",
                "en": f" (directly aspecting natal {occ_names} there)",
                "tanglish": f" (anga irukkura {occ_names} melayum paarvai vizhugudhu)",
            }[lang]

        lord_note = {
            "ta": f" இந்த {a['target_house']}-ம் வீட்டு அதிபதி {t_lord_name} ({a['target_lord_house']}-ம் இடத்தில்) மூலம் பலன் வெளிப்படும்.",
            "en": f" Results manifest through {a['target_house']}th lord {t_lord_name} placed in H{a['target_lord_house']}.",
            "tanglish": f" Indha {a['target_house']}-th lord {t_lord_name} (H{a['target_lord_house']}) vazhiyaa palan nadakkum.",
        }[lang]

        reading = {
            "ta": f"{p_name} ({a['from_house']}-ம் இடத்திலிருந்து {a['aspect_num']}-ம் பார்வை) → {t_house_name}{occ_note}: {effect}{lord_note}",
            "en": f"{p_name} (from H{a['from_house']}, {a['aspect_num']}th aspect) → {t_house_name}{occ_note}: {effect}{lord_note}",
            "tanglish": f"{p_name} (H{a['from_house']}-la irundhu {a['aspect_num']}-th paarvai) → {t_house_name}{occ_note}: {effect}{lord_note}",
        }[lang]

        highlights.append({
            "planet": p_name,
            "from_house": f"H{a['from_house']}",
            "aspect": f"{a['aspect_num']}",
            "target_house": f"H{a['target_house']}",
            "tone": tone,
            "reading": reading,
        })
        if len(highlights) >= 5:
            break

    ai_lines = "; ".join(h["reading"] for h in highlights[:4])
    return {
        "highlights": highlights,
        "ai_summary": ai_lines,
    }
