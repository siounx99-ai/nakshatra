"""Deterministic Rare Yogas Scanner & Detailed Personalised Nakshatra Pada DNA engine (₹0 AI cost)."""

from __future__ import annotations

from typing import Any, Dict, List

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

_NAK_LORDS = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]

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

_HOUSE_THEME: Dict[int, Dict[str, str]] = {
    1: {"ta": "சுய அடையாளம் மற்றும் ஆரோக்கிய ஸ்தானம்", "en": "self-identity and vitality", "tanglish": "self-identity & health"},
    2: {"ta": "குடும்பம், பேச்சு மற்றும் தன ஸ்தானம்", "en": "family, speech, and wealth", "tanglish": "family, speech & savings"},
    3: {"ta": "முயற்சி, தைரியம் மற்றும் தொடர்பு ஸ்தானம்", "en": "courage, skills, and communication", "tanglish": "effort, courage & communication"},
    4: {"ta": "சுகம், வீடு மற்றும் அமைதி ஸ்தானம்", "en": "home, property, and peace of mind", "tanglish": "home, property & peace"},
    5: {"ta": "புத்தி, படைப்பாற்றல் மற்றும் பூர்வ புண்ணிய ஸ்தானம்", "en": "creativity, wisdom, and merit", "tanglish": "wisdom, creativity & luck"},
    6: {"ta": "உழைப்பு, சேவை மற்றும் போட்டி வெற்றி ஸ்தானம்", "en": "service, persistence, and overcoming rivals", "tanglish": "hard work, service & winning competition"},
    7: {"ta": "துணைவர், கூட்டாளி மற்றும் மக்கள் தொடர்பு ஸ்தானம்", "en": "partnerships, spouse, and public dealings", "tanglish": "spouse, partnerships & clients"},
    8: {"ta": "ஆராய்ச்சி மற்றும் ஆழமான மாற்ற ஸ்தானம்", "en": "deep research and hidden resilience", "tanglish": "research, deep change & hidden strength"},
    9: {"ta": "பாக்கியம், வழிகாட்டல் மற்றும் தர்ம ஸ்தானம்", "en": "fortune, mentors, and higher purpose", "tanglish": "luck, mentors & dharma"},
    10: {"ta": "தொழில், பதவி மற்றும் கர்ம ஸ்தானம்", "en": "career, authority, and public stature", "tanglish": "career, authority & status"},
    11: {"ta": "லாபம், நட்பு மற்றும் விருப்ப நிறைவு ஸ்தானம்", "en": "gains, networks, and fulfilled ambitions", "tanglish": "gains, friends & big goals"},
    12: {"ta": "வெளிநாடு, தனிமை மற்றும் ஆன்மீக ஸ்தானம்", "en": "global ties, solitude, and spiritual release", "tanglish": "abroad/remote work & inner peace"},
}

_PADA_PURUSHARTHA = {
    1: {"ta": "தர்ம பாதம் (புதிய தொடக்கம் & கொள்கை)", "en": "Dharma Pada (Initiative & Purpose)", "tanglish": "Dharma Pada (Leadership & Purpose)"},
    2: {"ta": "அர்த்த பாதம் (பொருள், தொழில் & நிலைத்தன்மை)", "en": "Artha Pada (Wealth, Craft & Stability)", "tanglish": "Artha Pada (Money & Career Focus)"},
    3: {"ta": "காம பாதம் (தொடர்பு, வளர்ச்சி & ஆசை)", "en": "Kama Pada (Networking, Drive & Expansion)", "tanglish": "Kama Pada (Network & Growth)"},
    4: {"ta": "மோட்ச பாதம் (ஆழமான அறிவு & மாற்றம்)", "en": "Moksha Pada (Deep Insight & Transformation)", "tanglish": "Moksha Pada (Deep Wisdom & Shift)"},
}

_LORD_DNA: Dict[str, Dict[str, Dict[str, str]]] = {
    "Ketu": {
        "strength": {
            "ta": "ஆழமான ஆராய்ச்சித் திறன், உள்ளுணர்வு மற்றும் மற்றவர்கள் கவனிக்கத் தவறும் நுட்பமான சிக்கல்களைத் தீர்க்கும் புத்தி உங்களுக்கு இயல்பாகவே உள்ளது.",
            "en": "You naturally possess sharp intuition, research depth, and an eye for subtle details others miss.",
            "tanglish": "Deep research skill, sharp intuition & mathavanga miss panra subtle details-a catch panra ability ungalukku natural-aa irukku.",
        },
        "blind_spot": {
            "ta": "எதையும் அதிகமாக அலசி ஆராய்வதால் முடிவெடுப்பதில் தாமதம் ஏற்படலாம்; சில நேரங்களில் திடீர் மனச் சலிப்பால் தொடங்கிய வேலையைப் பாதியில் விடும் பழக்கத்தைக் கவனிக்க வேண்டும்.",
            "en": "Over-analyzing can delay action, and sudden detachment can stall projects midway unless you set clear milestones.",
            "tanglish": "Overthinking-aala decision delay aagalam; sila neram sudden interest drop vandhu work slow aaguradha avoid pannanum.",
        },
        "money": {
            "ta": "பொதுவான வேலைகளை விடத் தொழில்நுட்பம், ஆராய்ச்சி, ஆலோசனை (Consulting) மற்றும் தனித்துவமான நிபுணத்துவம் மூலம் நிலையான உயர் வருமானம் ஈட்டுவீர்கள்.",
            "en": "Specialized consulting, deep tech, analytics, or niche mastery brings far higher income than generic roles.",
            "tanglish": "Generic work-a vida deep tech, research, consulting or niche specialist role moolama high income varum.",
        },
    },
    "Venus": {
        "strength": {
            "ta": "மக்களைக் கவரும் இனிமையான பேச்சு, அழகியல் ரசனை மற்றும் எத்தகைய சூழலையும் சுமுகமாக்கும் உறவுத் திறன் உங்கள் பெரிய பலம்.",
            "en": "Natural charm, aesthetic taste, and the gift of turning tense situations into loyal partnerships.",
            "tanglish": "Natural charm, taste & people-a easy-aa connect panni loyal relationship build panra skill unga periya balam.",
        },
        "blind_spot": {
            "ta": "சௌகரியத்திற்காகக் கடினமான ஆனால் அவசியமான முடிவுகளைத் தள்ளிப்போடுவதும், உணர்ச்சிவசப்பட்டு ஆடம்பரச் செலவுகள் செய்வதும் சேமிப்பைக் குறைக்கலாம்.",
            "en": "Comfort-seeking can postpone tough calls, and impulse lifestyle spending quietly leaks savings.",
            "tanglish": "Comfort-kaga tough decisions delay panradhu & lifestyle expenses-la panam poguradha control pannanum.",
        },
        "money": {
            "ta": "பிராண்டிங், டிசைன், வாடிக்கையாளர் உறவு, கலை/மீடியா மற்றும் நம்பிக்கையான பார்ட்னர்ஷிப் மூலம் பல மடங்கு பண வரவு கிடைக்கும்.",
            "en": "Client-facing leadership, design, branding, lifestyle ventures, or aligned partnerships multiply your wealth.",
            "tanglish": "Client facing, branding, design, lifestyle or partnership business-la super money flow irukkum.",
        },
    },
    "Sun": {
        "strength": {
            "ta": "தன்னம்பிக்கை, சுயமரியாதை மற்றும் சிக்கலான நேரத்திலும் பொறுப்பேற்று வழிநடத்தும் இயல்பான தலைமைப் பண்பு உங்களிடம் உள்ளது.",
            "en": "Strong self-respect, clarity of authority, and a natural presence people look up to in crises.",
            "tanglish": "Strong confidence, self-respect & tough time-layum lead panra natural leadership quality ungalukku irukku.",
        },
        "blind_spot": {
            "ta": "சில சமயம் 'நான் சொல்வதே சரி' என்ற பிடிவாதம் அல்லது ஈகோ காரணமாக மேலதிகாரிகள் மற்றும் கூட்டாளிகளுடன் தேவையற்ற உரசல் வரலாம்.",
            "en": "Rigid pride or wanting full control can create avoidable friction with seniors or partners.",
            "tanglish": "Konjam ego or rigid stand-aala seniors/partners kooda friction varalam — flexibility romba mukkiyam.",
        },
        "money": {
            "ta": "நிர்வாகப் பதவி, பெரிய நிறுவனத் தலைமை அல்லது சொந்த முயற்சியில் அதிகாரமுள்ள பொறுப்புகளை ஏற்பதன் மூலம் வருமானம் உயரும்.",
            "en": "Leadership roles, enterprise management, or owning your own venture scales income fastest.",
            "tanglish": "Leadership role, management or own business-la authority edukkurappo income fast-aa uyarum.",
        },
    },
    "Moon": {
        "strength": {
            "ta": "பிறர் உணர்வுகளை ஆழமாகப் புரிந்துகொள்ளும் திறன், கற்பனை வளம் மற்றும் வாடிக்கையாளர்களின் நம்பிக்கையை எளிதில் வெல்லும் சுபாவம்.",
            "en": "High emotional intelligence, creative warmth, and an ability to earn deep public trust.",
            "tanglish": "People feelings-a purinjikura empathy, creativity & public trust win panra gunam unga strength.",
        },
        "blind_spot": {
            "ta": "அடிக்கடி மாறும் மனநிலை (Mood swings) மற்றும் பிறர் எதிர்மறை வார்த்தைகளை மனதில் போட்டுக் குழம்புவது உங்கள் வேகத்தைக் குறைக்கலாம்.",
            "en": "Mood fluctuations and absorbing others' negativity can drain focus and delay execution.",
            "tanglish": "Mood swings & mathavanga pesuradha manasula vachikittu focus lose panradhu dhaan main obstacle.",
        },
        "money": {
            "ta": "மக்கள் தொடர்பு, சேவைத் துறை, கல்வி, உணவு/உபசரிப்பு மற்றும் நம்பிக்கை சார்ந்த பிராண்டுகள் உங்களுக்குச் சிறந்த வருமானம் தரும்.",
            "en": "Public-facing roles, hospitality, wellness, teaching, or trust-led service brands thrive for you.",
            "tanglish": "Public-facing work, service, hospitality, teaching or trust-based brands-la nalla earn pannuveenga.",
        },
    },
    "Mars": {
        "strength": {
            "ta": "துணிச்சல், வேகமான செயல்பாடு மற்றும் எவ்வளவு பெரிய தடையையும் நேருக்கு நேர் நின்று உடைக்கும் போர்க்குணம் உங்கள் அடையாளம்.",
            "en": "Bold execution, courage under pressure, and unstoppable drive when others hesitate.",
            "tanglish": "Bold execution, pressure-la payapadaadha dhairiyam & fast action unga real power.",
        },
        "blind_spot": {
            "ta": "அவசரக் கோபம் மற்றும் முழு விவரங்களைச் சரிபார்க்கும் முன் வேகமாக முடிவெடுப்பது சில நேரங்களில் நஷ்டத்தையோ மனக்கசப்பையோ தரலாம்.",
            "en": "Impatience and jumping in before checking fine print can cause avoidable friction or rework.",
            "tanglish": "Avasaram, sudden kovam & full details check pannaama step edukkuradha avoid pannunga.",
        },
        "money": {
            "ta": "ரியல் எஸ்டேட், இன்ஜினியரிங், டெக் செயல்பாடு மற்றும் இலக்கு சார்ந்த (Target-driven) துறைகளில் உங்கள் வேகம் பணமாக மாறும்.",
            "en": "Engineering, operations, real estate, or target-driven execution turns your speed into wealth.",
            "tanglish": "Engineering, operations, property/real estate or target-driven roles-la high income varum.",
        },
    },
    "Rahu": {
        "strength": {
            "ta": "வழக்கத்திற்கு மாறான சிந்தனை, புதிய தொழில்நுட்பங்களை விரைவில் கற்கும் திறன் மற்றும் பெரிய இலக்குகளைத் துணிந்து எட்டும் ஆற்றல்.",
            "en": "Out-of-the-box thinking, rapid trend spotting, and fearless ambition beyond traditional paths.",
            "tanglish": "Out-of-the-box thinking, new tech fast-aa catch panra speed & big ambition unga DNA.",
        },
        "blind_spot": {
            "ta": "விரைவு லாப ஆசையால் குழப்பம் வரலாம்; ஒரே நேரத்தில் பல விஷயங்களில் கவனத்தைச் சிதறவிடாமல் ஒன்றில் நிலைத்து நிற்பது அவசியம்.",
            "en": "Chasing shortcuts or scattering energy across too many ideas at once delays real breakthroughs.",
            "tanglish": "Fast result aasai-la ore nerathula 4–5 vishayam try panni scatter aaguradha nirutha vendum.",
        },
        "money": {
            "ta": "டிஜிட்டல் தளங்கள், வெளிநாட்டுத் தொடர்பு, AI/புதிய தொழில்நுட்பம் மற்றும் அளவிடக்கூடிய (Scalable) முயற்சிகள் பெரிய பண வரவைத் தரும்.",
            "en": "Digital platforms, global/foreign markets, emerging tech, and scalable startups unlock big money.",
            "tanglish": "Digital, foreign/global clients, modern tech & scalable ventures-la periya panam varum.",
        },
    },
    "Jupiter": {
        "strength": {
            "ta": "நேர்மை, அறிவுத் தெளிவு, பிறருக்கு வழிகாட்டும் திறன் மற்றும் இக்கட்டான நேரத்திலும் பெரியோர்களின் உதவி கிடைக்கும் பாக்கியம்.",
            "en": "Wisdom, ethical credibility, and natural grace that brings the right mentors at the right time.",
            "tanglish": "Nalla arivu, nambikkai, right time-la mentors support kedaikkura baakkiyam ungalukku irukku.",
        },
        "blind_spot": {
            "ta": "எல்லோரையும் எளிதில் நம்பிவிடுவது மற்றும் 'சரியான நேரம் வரட்டும்' என்று அதிகமாகத் தாமதிப்பது சில வாய்ப்புகளை நழுவவிடலாம்.",
            "en": "Over-trusting people without verification, or waiting for ideal conditions, can miss timely windows.",
            "tanglish": "Ellarayum seekiram namburadhu & ideal-aa irukkunu action delay panradha maatthikonga.",
        },
        "money": {
            "ta": "நிதி ஆலோசனை, கல்வி, மேலாண்மை மற்றும் நீண்ட கால நிலையான முதலீடுகள் மூலம் மதிப்புமிக்க செல்வம் சேரும்.",
            "en": "Finance, advisory, education, management, and steady long-term compounding build lasting wealth.",
            "tanglish": "Finance, advisory, education, management & long-term compounding-la solid wealth build aagum.",
        },
    },
    "Saturn": {
        "strength": {
            "ta": "அசராத உழைப்பு, ஆழமான பொறுமை மற்றும் மற்றவர்கள் சோர்ந்து போகும் இடத்திலும் நிலைத்து நின்று வெற்றி பெறும் உறுதி.",
            "en": "Unmatched endurance, quiet discipline, and the stamina to build systems that outlast hype.",
            "tanglish": "Thalaraadha hard work, porumai & mathavanga give up panra idathulayum stand panra stamina unga strength.",
        },
        "blind_spot": {
            "ta": "தன்னைத்தானே குறைத்து மதிப்பிடுவது, தேவையற்ற பயம் மற்றும் எல்லாப் பொறுப்புகளையும் தனியாகச் சுமப்பதால் மன அழுத்தம் வரலாம்.",
            "en": "Self-doubt, over-caution, or carrying every burden alone creates unnecessary heaviness.",
            "tanglish": "Self-doubt, over-worry & ellaa bharathayum thaniyaa thookki kastappaduradha kuraikkanum.",
        },
        "money": {
            "ta": "கட்டமைப்பு, நிர்வாகம், நீண்ட காலப் பணி மற்றும் நிலையான சொத்து உருவாக்கம் மூலம் 35 வயதுக்குப் பிறகு அசைக்க முடியாத வளர்ச்சி வரும்.",
            "en": "Operations, structured systems, steady career growth, and long-horizon assets bring unshakeable wealth.",
            "tanglish": "Structured systems, steady career & slow-and-solid assets build panradhu unga life-la big stability tharum.",
        },
    },
    "Mercury": {
        "strength": {
            "ta": "வேகமான புத்தி, கணக்குத் திறன், சாதுர்யமான பேச்சு மற்றும் சூழலுக்கு ஏற்ப உடனடியாக மாறி வெற்றி பெறும் திறமை.",
            "en": "Fast analytical mind, sharp communication, and high adaptability in changing environments.",
            "tanglish": "Fast analytical brain, smart communication & situation-ku etha maadhiri adapt panra skill unga strength.",
        },
        "blind_spot": {
            "ta": "ஒரே நேரத்தில் பல யோசனைகள் ஓடுவதால் மன அலைச்சல் வரலாம்; சிறிய விவரங்களில் சிக்கிப் பெரிய இலக்கைத் தவறவிடாமல் பார்த்துக்கொள்ளுங்கள்.",
            "en": "Mental restlessness and getting caught in minor details can distract from the main goal.",
            "tanglish": "Mind restlessness & chinna details-laye time waste panni big goal miss panradha avoid pannunga.",
        },
        "money": {
            "ta": "மென்பொருள், வியாபாரம், கணக்கியல், மார்க்கெட்டிங் மற்றும் தகவல்/டிரேடிங் துறைகள் மூலம் விரைவான வளர்ச்சி காண்பீர்கள்.",
            "en": "Software, commerce, finance, digital marketing, and communication-led ventures bring strong growth.",
            "tanglish": "Software, business, accounting, digital marketing & smart trade-la nalla varumaanam varum.",
        },
    },
}


_LORD_SIMPLE_REMEDY: Dict[str, Dict[str, str]] = {
    "Ketu": {
        "ta": "காலை 5 நிமிடம் அமைதியாகத் தியானம் அல்லது மூச்சுப் பயிற்சி செய்யவும்; செவ்வாய் அல்லது வியாழன் அன்று விநாயகருக்கு அருகம்புல் அல்லது எளிய அன்னதானம் தடுமாற்றத்தை நீக்கும்.",
        "en": "Practice 5 minutes of quiet breathwork each morning; offering simple food or green grass (arugampul) at a Ganesha shrine on Tuesdays/Thursdays clears hesitation.",
        "tanglish": "Daily morning 5 mins calm breathing pannunga; Tuesday/Thursday Vinayagar kovil or simple annadanam hesitation-a clear pannum.",
    },
    "Venus": {
        "ta": "வெள்ளிக்கிழமை சுத்தமான வெள்ளை ஆடை அணிந்து மகாலட்சுமிக்கு நெய் தீபம் ஏற்றவும்; ஏழைப் பெண்கள் அல்லது முதியோருக்கு இனிப்பு/உணவு பகிர்வது பண விரயத்தைத் தடுக்கும்.",
        "en": "On Fridays, light a pure ghee lamp and share sweets or a meal with elders/women in need to curb impulse spending and strengthen savings.",
        "tanglish": "Friday nei deepam yethi, elders or needy-ku sweets/food share pannunga — impulse spending kurainju savings strong aagum.",
    },
    "Sun": {
        "ta": "தினமும் காலை எழுந்தவுடன் 5 நிமிடம் சூரிய ஒளியில் நின்று சூரிய நமஸ்காரம் செய்யவும்; ஞாயிற்றுக்கிழமை கோதுமை அல்லது வெல்லம் பகிர்வது ஈகோ உரசலைக் குறைத்து மதிப்பை உயர்த்தும்.",
        "en": "Spend 5 minutes in morning sunlight daily; sharing wheat or jaggery on Sundays softens friction with authority and boosts goodwill.",
        "tanglish": "Daily morning 5 mins sunlight-la nillunga; Sunday wheat or vellam share pannaa ego friction kurainju respect uyarum.",
    },
    "Moon": {
        "ta": "தினமும் செம்பு அல்லது வெள்ளிப் பாத்திரத்தில் குடிநீர் அருந்தவும்; திங்கட்கிழமை மாலை தாயார் ஆசி பெற்று, அமைதியாக 5 நிமிடம் ஆழ்ந்த மூச்சுப் பயிற்சி செய்வது மன அலைச்சலைத் தணிக்கும்.",
        "en": "Drink water from a copper or silver vessel; on Mondays, seek elders' blessings and do 5 minutes of slow breathing to steady mood swings.",
        "tanglish": "Copper or silver tumbler-la thanni kudinga; Monday amma/elders blessings & 5 mins deep breathing mood swings-a calm pannum.",
    },
    "Mars": {
        "ta": "கோபம் வரும்போது 10 நொடிகள் மெதுவாக மூச்சு விடவும்; செவ்வாய்க்கிழமை செம்பருத்திப் பூ அல்லது துவரம் பருப்பு தானம் செய்வது அவசர முடிவுகளைத் தவிர்த்து வெற்றியைத் தரும்.",
        "en": "Pause for 10 slow breaths before reacting; donating red lentils (toor dal) on Tuesdays channels Mars speed into steady wins.",
        "tanglish": "Kovam varumbodhu 10 seconds calm-aa breath pannunga; Tuesday thuvaram paruppu daanam pannaa avasaram kurainju vetri kedaikkum.",
    },
    "Rahu": {
        "ta": "மனச் சிதறலைக் குறைக்கத் தினமும் 5 நிமிடம் வடக்கு நோக்கி அமர்ந்து மூச்சுப் பயிற்சி செய்யவும்; சனிக்கிழமை பறவைகளுக்குத் தானியம் அல்லது எளியோருக்கு உளுந்து உணவு அளிப்பது ராகு தடையை நீக்கும்.",
        "en": "Sit facing North for 5 minutes of calm breathing daily to steady focus; feeding birds or sharing black urad dal food on Saturdays clears Rahu confusion.",
        "tanglish": "Daily 5 mins North direction paathu deep breathing pannunga; Saturday birds-ku grain or poor people-ku ulundhu food tharradhu Rahu confusion-a clear pannum.",
    },
    "Jupiter": {
        "ta": "வியாழக்கிழமை மஞ்சள் நிறப் பழம் (வாழைப்பழம்) அல்லது கல்விப் பொருட்களை மாணவர்களுக்கு வழங்கவும்; முக்கிய முடிவுகளுக்கு முன் அனுபவம் வாய்ந்த ஒருவரின் ஆலோசனை கேட்பது சிறப்பு.",
        "en": "Share yellow fruits or study supplies with students on Thursdays, and consult one trusted mentor before big commitments.",
        "tanglish": "Thursday yellow fruits or students-ku books/pens share pannunga; big decisions munnadi oru trusted mentor kitta ketkuradhu best.",
    },
    "Saturn": {
        "ta": "சனிக்கிழமை காலை காகத்திற்கு எள் கலந்த சாதம் அல்லது எளியோருக்கு உணவு அளிக்கவும்; வீட்டின் மேற்குப் பகுதியைச் சுத்தமாகவும் ஒழுங்காகவும் வைப்பது மன பாரத்தைக் குறைக்கும்.",
        "en": "Feed crows or offer a simple meal to workers on Saturdays, and keep the West side of your home/desk clutter-free to lift mental heaviness.",
        "tanglish": "Saturday kaagam-ku ellu saadham or workers-ku food kudunga; home/desk West side clean-aa vachaa mental pressure kuraiyum.",
    },
    "Mercury": {
        "ta": "தினமும் வீட்டில் உள்ள செடிகளுக்குத் தண்ணீர் ஊற்றவும்; புதன்கிழமை பச்சைப் பயிறு தானம் அல்லது குறிப்பேட்டில் அன்றைய 3 முக்கிய வேலைகளை எழுதிச் செய்வது குழப்பத்தை நீக்கும்.",
        "en": "Water green plants daily; on Wednesdays, donate green gram and write down just your top 3 priorities to quiet mental restlessness.",
        "tanglish": "Daily plants-ku thanni oothunga; Wednesday pachai payiru daanam & daily top-3 tasks ezhudhi work pannaa confusion clear aagum.",
    },
}

_YOGA_ACTIVATION_TIPS: Dict[str, Dict[str, str]] = {
    "gajakesari": {
        "ta": "வியாழக்கிழமைகளில் பெரியோர்கள் அல்லது ஆசிரியர்களைச் சந்தித்து ஆலோசனை பெறுவதும், கற்ற அறிவைப் பிறருக்குப் பகிர்வதும் இந்த கஜகேசரி யோகத்தை இரட்டிப்பாக்கும்.",
        "en": "Consult mentors on Thursdays and share your knowledge generously to multiply Gajakesari Yoga.",
        "tanglish": "Thursday mentors kitta discuss panradhum, unga knowledge-a mathavangalukku share panradhum Gajakesari Yoga-va double pannum.",
    },
    "budha_aditya": {
        "ta": "புதன் மற்றும் ஞாயிற்றுக்கிழமைகளில் முக்கிய பேச்சுவார்த்தைகள், நேர்காணல்கள் மற்றும் திட்டங்களைத் தொடங்குவது புத-ஆதித்ய யோக பலனை உயர்த்தும்.",
        "en": "Schedule key pitches, interviews, and strategic launches on Wednesdays or Sundays to activate Budha-Aditya Yoga.",
        "tanglish": "Wednesday & Sunday mukkiya calls, interviews or plans start pannaa Budha-Aditya Yoga full power kedaikkum.",
    },
    "guru_mangala": {
        "ta": "செவ்வாய் மற்றும் வியாழக்கிழமைகளில் முக்கிய தொழில் அல்லது சொத்து முடிவுகளை எடுங்கள்; கோபத்தைத் தவிர்த்து மூத்தவர்களின் ஆலோசனையோடு செயல்படுவது பலனை இரட்டிப்பாக்கும்.",
        "en": "Take decisive career or property steps on Tuesdays/Thursdays while pairing boldness with wise counsel.",
        "tanglish": "Tuesday & Thursday career/property steps edunga; kovam illaama elders advice-oda nadandhaa Guru-Mangala Yoga double aagum.",
    },
    "dhana_yoga": {
        "ta": "வருமானம் வரும்போதே ஒரு பகுதியைத் தனிச் சேமிப்பாக (SIP/தங்கம்/நிலையான சொத்து) உடனே ஒதுக்குவது உங்கள் தன யோகத்தைத் தொடர்ந்து பெருக்கும்.",
        "en": "Automate saving a fixed portion the day income arrives — disciplined compounding unlocks your Dhana Yoga.",
        "tanglish": "Income vandha udane oru fixed % automatic-aa save/invest pannunga — adhu dhaan unga Dhana Yoga-va multiply pannum.",
    },
    "mahapurusha": {
        "ta": "குறுக்குவழிகளைத் தவிர்த்து நேர்மையோடும் உயர் தரத்தோடும் உங்கள் துறையில் நீடித்து நின்றால் இந்த பஞ்ச மகாபுருஷ யோகம் உங்களைத் தலைமை இடத்திற்கு உயர்த்தும்.",
        "en": "Avoid shortcuts and stay consistent with high standards — your Pancha Mahapurusha Yoga rewards long-term mastery.",
        "tanglish": "Shortcuts avoid panni high-standard work continue pannaa, indha Mahapurusha Yoga ungalai top position-ku kondu pogum.",
    },
    "vipareeta": {
        "ta": "நெருக்கடியான சூழல்களில் பின்வாங்காமல் அமைதியாகத் தீர்வு தேடுங்கள்; பிறர் சோர்வடையும் சவால்களே உங்களுக்குத் திடீர் வளர்ச்சியைக் கொண்டுவரும்.",
        "en": "Stay calm during tough transitions instead of retreating — your Vipareeta Rajayoga turns crises into breakthroughs.",
        "tanglish": "Tough situations-la give up pannaama calm-aa solution thedunga — adhu dhaan ungalukku sudden breakthrough tharum.",
    },
}


def scan_rare_yogas(
    name: str,
    lagnam_idx: int,
    grahas: List[Dict[str, Any]],
    dasa_info: Dict[str, Any],
    rasis_data: List[Dict[str, Any]],
    lang: str = "ta",
) -> Dict[str, Any]:
    """Scan natal chart deterministically and produce a personalised narrative for unlocked Yogas."""
    rasi_of = {g["key"]: g["rasi_idx"] for g in grahas}
    house_of = {g["key"]: ((g["rasi_idx"] - lagnam_idx) % 12) + 1 for g in grahas}
    maha_key = dasa_info["maha_dasa"]["key"]
    bhukti_key = dasa_info["bhukti"]["key"]
    maha_name = dasa_info["maha_dasa"].get(lang, maha_key)
    bhukti_name = dasa_info["bhukti"].get(lang, bhukti_key)
    lagnam_name = rasis_data[lagnam_idx].get(lang, rasis_data[lagnam_idx]["en"])
    clean_name = (name or ("நண்பரே" if lang == "ta" else "Friend")).strip()

    def _is_active(planets: List[str]) -> bool:
        return maha_key in planets or bhukti_key in planets

    def _timing_note(planets: List[str], active: bool) -> str:
        p_labels = " / ".join(_PLANET_NAMES[p][lang] for p in planets if p in _PLANET_NAMES)
        if active:
            return {
                "ta": f"தற்போது {maha_name} தசை – {bhukti_name} புத்தி நடப்பதால் இந்த யோகம் இப்போது நேரடியாகச் செயல்படுகிறது; தைரியமாகப் பயன்படுத்திக் கொள்ளுங்கள்.",
                "en": f"With {maha_name} Dasa – {bhukti_name} Bhukti active right now, this yoga is live in your current life phase.",
                "tanglish": f"Ippo {maha_name} Dasa – {bhukti_name} Bhukti nadakkuradhala indha yoga ippo LIVE-aa work aagudhu!",
            }[lang]
        return {
            "ta": f"எதிர்காலத்தில் {p_labels} தசை அல்லது புத்தி காலங்களில் இதன் முழுப் பலனும் வெளிப்படும்.",
            "en": f"Its strongest results unlock during {p_labels} Dasa or Bhukti periods.",
            "tanglish": f"Future-la {p_labels} Dasa or Bhukti varumbodhu idhan full power unlock aagum.",
        }[lang]

    items: List[Dict[str, Any]] = []

    # 1. Gajakesari Yoga
    moon_r = rasi_of.get("Moon", 0)
    jup_r = rasi_of.get("Jupiter", 0)
    jup_from_moon = ((jup_r - moon_r) % 12) + 1
    gajakesari_ok = jup_from_moon in (1, 4, 7, 10)
    gajakesari_active = gajakesari_ok and _is_active(["Jupiter", "Moon"])
    jup_h = house_of.get("Jupiter", 1)
    items.append({
        "key": "gajakesari",
        "name": {"ta": "கஜகேசரி யோகம்", "en": "Gajakesari Yoga", "tanglish": "Gajakesari Yoga"}[lang],
        "unlocked": gajakesari_ok,
        "active_now": gajakesari_active,
        "summary": (
            {
                "ta": f"உங்கள் ஜாதகத்தில் சந்திரனுக்கு {jup_from_moon}-ம் இடத்திலும், லக்னத்திற்கு {jup_h}-ம் வீடான {_HOUSE_THEME[jup_h]['ta']} இடத்திலும் குரு இருப்பதால் இந்த யோகம் உருவாகிறது. இக்கட்டான நேரத்திலும் சமூக மதிப்பு, தெளிவான சிந்தனை மற்றும் நல்ல மனிதர்களின் ஆதரவு உங்களைக் காக்கும். {_timing_note(['Jupiter', 'Moon'], gajakesari_active)}",
                "en": f"Jupiter sits H{jup_from_moon} from your Moon and in natal H{jup_h} ({_HOUSE_THEME[jup_h]['en']}). This protects your reputation, brings wise allies, and helps you bounce back from setbacks. {_timing_note(['Jupiter', 'Moon'], gajakesari_active)}",
                "tanglish": f"Unga chart-la Guru Moon-la irundhu H{jup_from_moon}-layum, Lagnam H{jup_h} ({_HOUSE_THEME[jup_h]['tanglish']})-layum irukku. Kastamaana nerathulayum social respect & nalla manidhargal support ungalai kaappathum. {_timing_note(['Jupiter', 'Moon'], gajakesari_active)}",
            }[lang]
            if gajakesari_ok
            else ""
        ),
    })

    # 2. Budha-Aditya Yoga
    sun_r = rasi_of.get("Sun", 0)
    merc_r = rasi_of.get("Mercury", 0)
    budha_aditya_ok = sun_r == merc_r
    budha_active = budha_aditya_ok and _is_active(["Sun", "Mercury"])
    sun_h = house_of.get("Sun", 1)
    items.append({
        "key": "budha_aditya",
        "name": {"ta": "புத-ஆதித்ய யோகம்", "en": "Budha-Aditya Yoga", "tanglish": "Budha-Aditya Yoga"}[lang],
        "unlocked": budha_aditya_ok,
        "active_now": budha_active,
        "summary": (
            {
                "ta": f"சூரியனும் புதனும் உங்கள் {sun_h}-ம் வீடான {_HOUSE_THEME[sun_h]['ta']} இடத்தில் இணைந்திருக்கிறார்கள். இது கூர்மையான பகுப்பாய்வுத் திறன், சூழ்நிலையைப் புரிந்து பேசும் சாதுர்யம் மற்றும் நிர்வாக வெற்றியைத் தரும். {_timing_note(['Sun', 'Mercury'], budha_active)}",
                "en": f"Sun and Mercury join in your H{sun_h} ({_HOUSE_THEME[sun_h]['en']}), sharpening strategic thinking, crisp communication, and leadership credibility. {_timing_note(['Sun', 'Mercury'], budha_active)}",
                "tanglish": f"Sooriyanum Budhanum unga H{sun_h} ({_HOUSE_THEME[sun_h]['tanglish']})-la serndhirukkaanga. Sharp analytical brain & smart communication moolama career-la munnerram tharum. {_timing_note(['Sun', 'Mercury'], budha_active)}",
            }[lang]
            if budha_aditya_ok
            else ""
        ),
    })

    # 3. Guru-Mangala Yoga
    mars_r = rasi_of.get("Mars", 0)
    jm_diff = (mars_r - jup_r) % 12
    guru_mangala_ok = jm_diff in (0, 6)
    gm_active = guru_mangala_ok and _is_active(["Jupiter", "Mars"])
    mars_h = house_of.get("Mars", 1)
    items.append({
        "key": "guru_mangala",
        "name": {"ta": "குரு-மங்கள யோகம்", "en": "Guru-Mangala Yoga", "tanglish": "Guru-Mangala Yoga"}[lang],
        "unlocked": guru_mangala_ok,
        "active_now": gm_active,
        "summary": (
            {
                "ta": f"குரு ({jup_h}-ம் வீடு) மற்றும் செவ்வாய் ({mars_h}-ம் வீடு) நேரடித் தொடர்பில் இருப்பதால், துணிச்சலும் தர்ம சிந்தனையும் ஒன்றாக இணைகின்றன. சொத்து சேர்க்கை, துணிந்த தொழில் முடிவுகள் மற்றும் கடின இலக்குகளை எட்டும் சக்தி கிடைக்கும். {_timing_note(['Jupiter', 'Mars'], gm_active)}",
                "en": f"Jupiter (H{jup_h}) and Mars (H{mars_h}) are directly linked, uniting courage with ethics — strong for property gains and decisive career milestones. {_timing_note(['Jupiter', 'Mars'], gm_active)}",
                "tanglish": f"Guru (H{jup_h}) & Sevvai (H{mars_h}) direct connection-la irukkuradhala dhairiyam + nalla arivu serndhu property & career breakthroughs tharum. {_timing_note(['Jupiter', 'Mars'], gm_active)}",
            }[lang]
            if guru_mangala_ok
            else ""
        ),
    })

    # 4. Dhana Yoga
    lord_2 = rasis_data[(lagnam_idx + 1) % 12]["lord"]
    lord_11 = rasis_data[(lagnam_idx + 10) % 12]["lord"]
    cm_diff = (mars_r - moon_r) % 12
    dhana_ok = (rasi_of.get(lord_2) == rasi_of.get(lord_11)) or (house_of.get(lord_2, 1) in (1, 2, 5, 9, 11) and house_of.get(lord_11, 1) in (1, 2, 5, 9, 11)) or (cm_diff in (0, 6))
    dhana_active = dhana_ok and _is_active([lord_2, lord_11, "Moon", "Mars"])
    l2_h = house_of.get(lord_2, 2)
    l11_h = house_of.get(lord_11, 11)
    items.append({
        "key": "dhana_yoga",
        "name": {"ta": "தன யோகம் (பண வளர்ச்சி)", "en": "Dhana Yoga (Wealth)", "tanglish": "Dhana Yoga (Wealth)"}[lang],
        "unlocked": dhana_ok,
        "active_now": dhana_active,
        "summary": (
            {
                "ta": f"உங்கள் தன ஸ்தானாதிபதி {_PLANET_NAMES[lord_2]['ta']} ({l2_h}-ம் வீடு) மற்றும் லாபாதிபதி {_PLANET_NAMES[lord_11]['ta']} ({l11_h}-ம் வீடு) நல்ல அமைப்பில் உள்ளனர். வாழ்க்கையில் ஒரே வருமானத்தை நம்பி இல்லாமல், படிப்படியாகச் சொத்து மற்றும் சேமிப்பை உருவாக்கும் ஆற்றல் உண்டு. {_timing_note([lord_2, lord_11], dhana_active)}",
                "en": f"Your 2nd lord {_PLANET_NAMES[lord_2]['en']} (H{l2_h}) and 11th lord {_PLANET_NAMES[lord_11]['en']} (H{l11_h}) form a wealth link, supporting steady asset creation and multi-stage financial growth. {_timing_note([lord_2, lord_11], dhana_active)}",
                "tanglish": f"Unga 2nd lord {_PLANET_NAMES[lord_2]['tanglish']} (H{l2_h}) & 11th lord {_PLANET_NAMES[lord_11]['tanglish']} (H{l11_h}) nalla link-la irukku — step-by-step-aa assets & solid savings build pannuveenga. {_timing_note([lord_2, lord_11], dhana_active)}",
            }[lang]
            if dhana_ok
            else ""
        ),
    })

    # 5. Pancha Mahapurusha Yoga
    maha_found: List[str] = []
    maha_planets: List[str] = []
    for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn"):
        if house_of.get(p, 0) in (1, 4, 7, 10) and rasi_of.get(p, -1) in _OWN_OR_EXALTED[p]:
            maha_found.append(_MAHAPURUSHA_NAMES[p][lang])
            maha_planets.append(p)
    mahapurusha_ok = len(maha_found) > 0
    mp_active = mahapurusha_ok and _is_active(maha_planets)
    items.append({
        "key": "mahapurusha",
        "name": {"ta": "பஞ்ச மகாபுருஷ யோகம்", "en": "Pancha Mahapurusha Yoga", "tanglish": "Pancha Mahapurusha Yoga"}[lang],
        "unlocked": mahapurusha_ok,
        "active_now": mp_active,
        "summary": (
            {
                "ta": f"உங்கள் ஜாதகத்தில் அபூர்வமான {', '.join(maha_found)} கேந்திர பலத்துடன் அமைந்துள்ளது! இது சாதாரண நிலையிலிருந்து உயர்ந்து தனித்துவமான அடையாளத்தையும் அதிகாரத்தையும் உருவாக்கும் வலுவான ராஜயோகம். {_timing_note(maha_planets, mp_active)}",
                "en": f"Your chart carries the rare {', '.join(maha_found)} in a Kendra house — a hallmark of self-made stature, resilience, and lasting authority. {_timing_note(maha_planets, mp_active)}",
                "tanglish": f"Unga chart-la rare {', '.join(maha_found)} Kendra balathoda irukku! Idhu self-made stature & long-term authority tharra strong Rajayoga. {_timing_note(maha_planets, mp_active)}",
            }[lang]
            if mahapurusha_ok
            else ""
        ),
    })

    # 6. Vipareeta Rajayoga
    dusthana_lords = [
        rasis_data[(lagnam_idx + 5) % 12]["lord"],
        rasis_data[(lagnam_idx + 7) % 12]["lord"],
        rasis_data[(lagnam_idx + 11) % 12]["lord"],
    ]
    vip_planets = list(dict.fromkeys(p for p in dusthana_lords if house_of.get(p, 1) in (6, 8, 12)))
    vip_ok = len(vip_planets) > 0
    vip_active = vip_ok and _is_active(vip_planets)
    vip_desc = ", ".join(f"{_PLANET_NAMES[p][lang]} (H{house_of[p]})" for p in vip_planets)
    items.append({
        "key": "vipareeta",
        "name": {"ta": "விபரீத ராஜயோகம்", "en": "Vipareeta Rajayoga", "tanglish": "Vipareeta Rajayoga"}[lang],
        "unlocked": vip_ok,
        "active_now": vip_active,
        "summary": (
            {
                "ta": f"{vip_desc} அமைப்பால் உங்கள் ஜாதகத்தில் விபரீத ராஜயோகம் உள்ளது. பிறர் பின்வாங்கும் சவாலான அல்லது நெருக்கடியான சூழ்நிலைகளே உங்களுக்குத் திடீர் திருப்புமுனையாகவும் வெற்றியாகவும் மாறும். {_timing_note(vip_planets, vip_active)}",
                "en": f"With {vip_desc}, your chart holds Vipareeta Rajayoga — difficult transitions and unexpected hurdles tend to turn into your biggest breakthroughs. {_timing_note(vip_planets, vip_active)}",
                "tanglish": f"{vip_desc} moolama ungalukku Vipareeta Rajayoga irukku — tough situations & pressure moments dhaan ungalukku sudden turning point & vetri tharum. {_timing_note(vip_planets, vip_active)}",
            }[lang]
            if vip_ok
            else ""
        ),
    })

    unlocked_items = [it for it in items if it["unlocked"]]
    unlocked_count = len(unlocked_items)
    active_count = sum(1 for it in unlocked_items if it["active_now"])

    if unlocked_count > 0:
        if lang == "ta":
            yoga_word = "முக்கிய யோகம் கண்டறியப்பட்டுள்ளது" if unlocked_count == 1 else "முக்கிய யோகங்கள் கண்டறியப்பட்டுள்ளன"
            active_phrase = (
                " — அது தற்போது நடக்கும்" if active_count == 1 else f" — அவற்றில் {active_count} யோகங்கள் தற்போது நடக்கும்"
            )
            overall_narrative = (
                f"{clean_name}, உங்கள் {lagnam_name} லக்ன ஜாதகத்தில் {unlocked_count} {yoga_word}"
                + (
                    f"{active_phrase} {maha_name} தசையில் நேரடியாகச் செயல்படுகிறது."
                    if active_count
                    else f". தற்போது {maha_name} தசை – {bhukti_name} புத்தி நடப்பதால் கீழே உள்ள யோகங்களின் வழிகாட்டுதல் படி அடி எடுத்து வையுங்கள்."
                )
            )
        elif lang == "en":
            yoga_word = "key Yoga" if unlocked_count == 1 else "key Yogas"
            overall_narrative = (
                f"{clean_name}, your {lagnam_name} Lagnam chart holds {unlocked_count} {yoga_word}"
                + (f", with {active_count} directly active in your current {maha_name} Dasa." if active_count else f" — align your steps with your active {maha_name} Dasa ({bhukti_name} Bhukti) below.")
            )
        else:
            yoga_word = "mukkiya Yoga" if unlocked_count == 1 else "mukkiya Yogas"
            overall_narrative = (
                f"{clean_name}, unga {lagnam_name} Lagnam chart-la {unlocked_count} {yoga_word} irukku"
                + (f" — adhula {active_count} ippo nadakkura {maha_name} Dasa-la LIVE-aa work aagudhu!" if active_count else f" — ippo {maha_name} Dasa ({bhukti_name} Bhukti) nadakkuradhala keezha irukkura insights-a use pannikonga.")
            )
        primary_yoga = next((it for it in unlocked_items if it["active_now"]), unlocked_items[0])
        base_tip = _YOGA_ACTIVATION_TIPS.get(primary_yoga["key"], _YOGA_ACTIVATION_TIPS["dhana_yoga"])[lang]
        # Combine Yoga + House + Dasa + Pancha Patchi timing guardrail into one comprehensive Jothidar advice
        patchi_guardrail = {
            "ta": f" முக்கியமாக, அந்த நாட்களிலும் உங்கள் பஞ்ச பட்சி 'அரசு' அல்லது 'ஊண்' நேரத்தில் மட்டும் தொடங்குங்கள்; 'துயில் / சாவு' நேரங்களில் (குறிப்பாக இரவு நேரங்களில்) அவசர முடிவுகளையும் வாக்குவாதத்தையும் தவிர்ப்பது அவசியம்.",
            "en": f" Crucially, act only during your Pancha Patchi 'Arasu' or 'Oon' windows on those days, and avoid big risks or arguments during 'Thuyil / Saavu' hours.",
            "tanglish": f" Mukkiyamaa, andha days-layum unga Pancha Patchi 'Arasu' or 'Oon' nerathula mattum start pannunga; 'Thuyil / Saavu' hours-la (especially night time) big risks & arguments avoid pannunga.",
        }[lang]
        # Check if any yoga planet also rules 6, 8, or 12 for Lagnam (dusthana caution)
        mars_dusthana = rasis_data[(lagnam_idx + 7) % 12]["lord"] == "Mars" or rasis_data[(lagnam_idx + 5) % 12]["lord"] == "Mars"
        extra_nuance = ""
        if primary_yoga["key"] == "guru_mangala" and mars_dusthana:
            extra_nuance = {
                "ta": f" (உங்கள் {lagnam_name} லக்னத்திற்கு செவ்வாய்க்கு 6/8-ம் ஆதிபத்தியமும் உள்ளதால், வேகத்தைக் குறைத்து நிதானத்துடன் செயல்படுவது கூடுதல் பாதுகாப்பு தரும்.)",
                "en": f" (Since Mars also holds a 6th/8th lordship for {lagnam_name} Lagnam, pair boldness with patience.)",
                "tanglish": f" (Unga {lagnam_name} Lagnam-ku Sevvai 6/8-th lordship-um irukkuradhala, speed-a vida nidhaanam romba mukkiyam.)",
            }[lang]
        activation_tip = f"{base_tip}{extra_nuance}{patchi_guardrail}"
    else:
        overall_narrative = {
            "ta": f"{clean_name}, உங்கள் {lagnam_name} லக்ன ஜாதகத்தில் தனிப்பட்ட யோகக் கூட்டணி இல்லாவிட்டாலும், கிரகங்களின் தனிப்பட்ட வீட்டு பலமும் {maha_name} தசை உழைப்பும் நிலையான வெற்றியைத் தரும்.",
            "en": f"{clean_name}, while classic rare yoga combinations aren't triggered, your {lagnam_name} Lagnam relies on steady self-effort and {maha_name} Dasa discipline.",
            "tanglish": f"{clean_name}, unga {lagnam_name} Lagnam chart-la classic yoga combo illaatiyum, {maha_name} Dasa hard work & steady discipline moolama solid progress varum.",
        }[lang]
        activation_tip = {
            "ta": f"தினசரி ஒழுக்கமும், உங்கள் {maha_name} தசைக்குரிய வார நாளில் குலதெய்வம் அல்லது இஷ்ட தெய்வத்தை வழிபடுவதும் நிலையான யோக பலனை உருவாக்கும்.",
            "en": f"Consistent daily discipline paired with weekly prayers aligned to your {maha_name} Dasa builds steady self-made fortune.",
            "tanglish": f"Daily discipline + unga {maha_name} Dasa day-la regular prayer & focus vachaa steady self-made yoga build aagum.",
        }[lang]

    return {
        "unlocked_count": unlocked_count,
        "total_count": len(items),
        "overall_narrative": overall_narrative,
        "activation_tip": activation_tip,
        "items": items,
    }


def compute_nakshatra_pada_dna(
    name: str,
    lagnam_idx: int,
    moon_rasi_idx: int,
    nak_idx: int,
    pada: int,
    grahas: List[Dict[str, Any]],
    dasa_info: Dict[str, Any],
    nakshatrams_data: List[Dict[str, Any]],
    rasis_data: List[Dict[str, Any]],
    lang: str = "ta",
) -> Dict[str, str]:
    """Compute detailed, chart-personalised Nakshatra + Pada Blind-Spot & Money DNA profile."""
    lord = _NAK_LORDS[nak_idx % 9]
    nak_name = nakshatrams_data[nak_idx].get(lang, nakshatrams_data[nak_idx]["en"])
    lagnam_name = rasis_data[lagnam_idx].get(lang, rasis_data[lagnam_idx]["en"])
    rasi_name = rasis_data[moon_rasi_idx].get(lang, rasis_data[moon_rasi_idx]["en"])
    pada_safe = pada if pada in (1, 2, 3, 4) else 1
    pada_label = _PADA_PURUSHARTHA[pada_safe][lang]
    dna = _LORD_DNA[lord]

    house_of = {g["key"]: ((g["rasi_idx"] - lagnam_idx) % 12) + 1 for g in grahas}
    lord_h = house_of.get(lord, 1)
    lord_name = _PLANET_NAMES[lord][lang]
    house_ctx = _HOUSE_THEME[lord_h][lang]
    maha_name = dasa_info["maha_dasa"].get(lang, dasa_info["maha_dasa"]["key"])
    bhukti_name = dasa_info["bhukti"].get(lang, dasa_info["bhukti"]["key"])
    clean_name = (name or ("நண்பரே" if lang == "ta" else "Friend")).strip()

    personal_intro = {
        "ta": (
            f"{clean_name}, நீங்கள் {lagnam_name} லக்னம், {rasi_name} ராசி, {nak_name} நட்சத்திரம் {pada_safe}-ம் பாதத்தில் பிறந்துள்ளீர்கள். "
            f"உங்கள் நட்சத்திர அதிபதி {lord_name} ஜாதகத்தில் {lord_h}-ம் வீடான {house_ctx.replace('ஸ்தானம்', 'ஸ்தானத்தில்')} அமர்ந்திருப்பதால், "
            f"பிறரை எதிர்பாராமல் சுய முயற்சியோடும் தெளிவான திட்டமிடலோடும் செயல்படும்போதுதான் உங்கள் திறமை முழுமையாக வெளிப்படும்."
        ),
        "en": (
            f"{clean_name}, you are born in {lagnam_name} Lagnam, {rasi_name} Rasi, {nak_name} Pada {pada_safe}. "
            f"With your star lord {lord_name} placed in natal H{lord_h} ({house_ctx}), your true potential shines when you take direct ownership rather than waiting on others."
        ),
        "tanglish": (
            f"{clean_name}, neenga {lagnam_name} Lagnam, {rasi_name} Rasi, {nak_name} Pada {pada_safe}-la born. "
            f"Unga star lord {lord_name} H{lord_h} ({house_ctx})-la irukkuradhala, mathavangala wait pannaama direct action & clear planning edukkumbodhu dhaan unga full talent veliya varum."
        ),
    }[lang]

    dasa_connection = {
        "ta": f"தற்போது நடக்கும் {maha_name} தசை – {bhukti_name} புத்தி காலத்தில், உங்கள் நட்சத்திர அதிபதி {lord_name} ({lord_h}-ம் வீடு) தரும் அனுபவங்களைப் பொறுமையோடு கையாண்டால் தடையின்றி முன்னேறலாம்.",
        "en": f"During your active {maha_name} Dasa – {bhukti_name} Bhukti, balancing your star lord {lord_name}'s H{lord_h} energy is the key to unlocking smooth progress.",
        "tanglish": f"Ippo nadakkura {maha_name} Dasa – {bhukti_name} Bhukti-la, unga star lord {lord_name} (H{lord_h}) energy-a balance pannaale smooth progress kedaikkum.",
    }[lang]

    return {
        "title": f"{nak_name} · {pada_label}",
        "lord": lord_name,
        "personal_intro": personal_intro,
        "hidden_strength": dna["strength"][lang],
        "blind_spot": dna["blind_spot"][lang],
        "money_dna": dna["money"][lang],
        "simple_remedy": _LORD_SIMPLE_REMEDY[lord][lang],
        "dasa_connection": dasa_connection,
    }
