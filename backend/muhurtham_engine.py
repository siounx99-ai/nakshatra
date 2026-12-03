"""Subha Muhurtham / Nalla Naal Finder using Swiss Ephemeris."""

from __future__ import annotations

import datetime as dt
from typing import Any, Optional

import swisseph as swe

from astrology_data import NAKSHATRAMS

_WEEKDAY_LABELS = {
    "ta": ["திங்கள்", "செவ்வாய்", "புதன்", "வியாழன்", "வெள்ளி", "சனி", "ஞாயிறு"],
    "en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "tanglish": ["Thingal", "Sevvai", "Budhan", "Viyazhan", "Velli", "Sani", "Nyayiru"],
}

_THITHI_NAMES_TA = [
    "பிரதமை", "துவிதியை", "திருதியை", "சதுர்த்தி", "பஞ்சமி",
    "சஷ்டி", "சப்தமி", "அஷ்டமி", "நவமி", "தசமி",
    "ஏகாதசி", "துவாதசி", "திரயோதசி", "சதுர்தசி", "பௌர்ணமி",
]

_GOOD_THITHIS_CORE = {2, 3, 5, 7, 10, 11, 13}
_GOOD_THITHIS_BIZ = {1, 2, 3, 5, 6, 7, 10, 11, 12, 13}

_CATEGORY_RULES = {
    "marriage": {
        "thithis": _GOOD_THITHIS_CORE,
        "naks": {3, 4, 6, 7, 11, 12, 14, 16, 20, 21, 22, 26},
        "weekdays": {0, 2, 3, 4},  # Mon, Wed, Thu, Fri
        "valarpirai_only": True,
    },
    "housewarming": {
        "thithis": _GOOD_THITHIS_CORE,
        "naks": {3, 4, 7, 11, 12, 20, 21, 22, 26},
        "weekdays": {0, 2, 3, 4},
        "valarpirai_only": True,
    },
    "business": {
        "thithis": _GOOD_THITHIS_BIZ,
        "naks": {0, 3, 6, 7, 12, 14, 16, 21, 22, 26},
        "weekdays": {0, 2, 3, 4, 6},
        "valarpirai_only": False,
    },
    "all": {
        "thithis": _GOOD_THITHIS_CORE,
        "naks": {0, 3, 4, 6, 7, 11, 12, 14, 16, 20, 21, 22, 26},
        "weekdays": {0, 2, 3, 4},
        "valarpirai_only": True,
    },
}

_NALLA_NERAM_BY_WD = {
    0: "06:15 – 07:15 AM · 04:45 – 05:45 PM",
    1: "07:45 – 08:45 AM · 04:45 – 05:45 PM",
    2: "09:15 – 10:15 AM · 04:45 – 05:45 PM",
    3: "10:45 – 11:45 AM · 04:45 – 05:45 PM",
    4: "09:15 – 10:15 AM · 04:45 – 05:45 PM",
    5: "07:45 – 08:45 AM · 04:45 – 05:45 PM",
    6: "07:45 – 08:45 AM · 03:15 – 04:15 PM",
}


def find_muhurtham_dates(
    start_date: Optional[str] = None,
    days: int = 35,
    category: str = "all",
    user_nak_idx: Optional[int] = None,
    tz_offset: float = 5.5,
    lang: str = "ta",
) -> dict[str, Any]:
    """Scan upcoming days using sidereal Moon/Sun positions to find Subha Muhurtham dates."""
    if start_date:
        base = dt.date.fromisoformat(start_date)
    else:
        base = dt.datetime.now(dt.timezone(dt.timedelta(hours=tz_offset))).date()

    days = max(7, min(60, int(days)))
    rule = _CATEGORY_RULES.get(category, _CATEGORY_RULES["all"])
    swe.set_sid_mode(swe.SIDM_LAHIRI)

    results: list[dict[str, Any]] = []
    tara_good_offsets = {0, 1, 3, 5, 7, 8}  # Janma, Sampat, Kshema, Sadhana, Mitra, Parama Mitra

    for i in range(days):
        d = base + dt.timedelta(days=i)
        wd = d.weekday()
        if wd not in rule["weekdays"]:
            continue

        # Evaluate at 08:30 local time
        local_hour = 8.5 - tz_offset
        jd = swe.julday(d.year, d.month, d.day, local_hour)
        moon_deg = swe.calc_ut(jd, swe.MOON, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)[0][0] % 360.0
        sun_deg = swe.calc_ut(jd, swe.SUN, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)[0][0] % 360.0

        diff = (moon_deg - sun_deg) % 360.0
        thithi_idx = int(diff // 12.0) + 1  # 1..30
        is_valar = thithi_idx <= 15
        thithi_num = thithi_idx if thithi_idx <= 15 else thithi_idx - 15

        if rule["valarpirai_only"] and not is_valar:
            continue
        if thithi_idx in (15, 30, 8, 9, 14, 23, 24, 29):
            continue
        if thithi_num not in rule["thithis"]:
            continue

        nak_idx = int(moon_deg // (360.0 / 27.0)) % 27
        if nak_idx not in rule["naks"]:
            continue

        nak_obj = NAKSHATRAMS[nak_idx]
        nak_name = nak_obj.get(lang, nak_obj["en"])
        wd_name = _WEEKDAY_LABELS.get(lang, _WEEKDAY_LABELS["ta"])[wd]
        paksha = (
            ("வளர்பிறை" if lang == "ta" else "Valarpirai" if lang == "tanglish" else "Waxing")
            if is_valar
            else ("தேய்பிறை" if lang == "ta" else "Theypirai" if lang == "tanglish" else "Waning")
        )
        thithi_name = _THITHI_NAMES_TA[(thithi_num - 1) % 15]

        tara_match = False
        if user_nak_idx is not None:
            tara_match = ((nak_idx - int(user_nak_idx)) % 9) in tara_good_offsets

        results.append({
            "date": d.isoformat(),
            "weekday": wd_name,
            "paksha": paksha,
            "thithi": thithi_name,
            "nakshatram": nak_name,
            "nalla_neram": _NALLA_NERAM_BY_WD.get(wd, "09:15 – 10:15 AM"),
            "tara_match": tara_match,
        })

    return {
        "category": category,
        "days_scanned": days,
        "dates": results[:12],
    }
