export type Lang = 'ta' | 'en' | 'tanglish';
export type TabId = 'today' | 'jathagam' | 'porutham' | 'ask';

export interface CityPreset {
  label: string;
  lat: number;
  lon: number;
  tz: number;
}

export const CITIES: CityPreset[] = [
  { label: 'Chennai', lat: 13.0827, lon: 80.2707, tz: 5.5 },
  { label: 'Madurai', lat: 9.9252, lon: 78.1198, tz: 5.5 },
  { label: 'Coimbatore', lat: 11.0168, lon: 76.9558, tz: 5.5 },
  { label: 'Trichy', lat: 10.7905, lon: 78.7047, tz: 5.5 },
  { label: 'Salem', lat: 11.6643, lon: 78.146, tz: 5.5 },
  { label: 'Tirunelveli', lat: 8.7139, lon: 77.7567, tz: 5.5 },
  { label: 'Erode', lat: 11.341, lon: 77.7172, tz: 5.5 },
  { label: 'Tiruppur', lat: 11.1085, lon: 77.3411, tz: 5.5 },
  { label: 'Vellore', lat: 12.9165, lon: 79.1325, tz: 5.5 },
  { label: 'Thanjavur', lat: 10.787, lon: 79.1378, tz: 5.5 },
  { label: 'Kumbakonam', lat: 10.9602, lon: 79.3845, tz: 5.5 },
  { label: 'Dindigul', lat: 10.3624, lon: 77.9695, tz: 5.5 },
  { label: 'Thoothukudi', lat: 8.7642, lon: 78.1348, tz: 5.5 },
  { label: 'Nagercoil', lat: 8.1833, lon: 77.4119, tz: 5.5 },
  { label: 'Karur', lat: 10.9601, lon: 78.0766, tz: 5.5 },
  { label: 'Namakkal', lat: 11.2189, lon: 78.1677, tz: 5.5 },
  { label: 'Virudhunagar', lat: 9.5872, lon: 77.9514, tz: 5.5 },
  { label: 'Sivakasi', lat: 9.4533, lon: 77.8024, tz: 5.5 },
  { label: 'Pollachi', lat: 10.658, lon: 77.0085, tz: 5.5 },
  { label: 'Karaikudi', lat: 10.0735, lon: 78.7732, tz: 5.5 },
  { label: 'Pudukkottai', lat: 10.3797, lon: 78.8208, tz: 5.5 },
  { label: 'Mayiladuthurai', lat: 11.1018, lon: 79.652, tz: 5.5 },
  { label: 'Nagapattinam', lat: 10.7672, lon: 79.8449, tz: 5.5 },
  { label: 'Chidambaram', lat: 11.3982, lon: 79.6954, tz: 5.5 },
  { label: 'Villupuram', lat: 11.9401, lon: 79.4861, tz: 5.5 },
  { label: 'Cuddalore', lat: 11.748, lon: 79.7714, tz: 5.5 },
  { label: 'Puducherry', lat: 11.9416, lon: 79.8083, tz: 5.5 },
  { label: 'Tiruvannamalai', lat: 12.2253, lon: 79.0747, tz: 5.5 },
  { label: 'Krishnagiri', lat: 12.5186, lon: 78.2137, tz: 5.5 },
  { label: 'Dharmapuri', lat: 12.1211, lon: 78.1582, tz: 5.5 },
  { label: 'Hosur', lat: 12.7409, lon: 77.8253, tz: 5.5 },
  { label: 'Kanchipuram', lat: 12.8342, lon: 79.7036, tz: 5.5 },
  { label: 'Ranipet', lat: 12.9275, lon: 79.333, tz: 5.5 },
  { label: 'Tenkasi', lat: 8.9594, lon: 77.3161, tz: 5.5 },
  { label: 'Palani', lat: 10.45, lon: 77.5161, tz: 5.5 },
  { label: 'Rameswaram', lat: 9.2876, lon: 79.3129, tz: 5.5 },
  { label: 'Bengaluru', lat: 12.9716, lon: 77.5946, tz: 5.5 },
  { label: 'Hyderabad', lat: 17.385, lon: 78.4867, tz: 5.5 },
  { label: 'Mumbai', lat: 19.076, lon: 72.8777, tz: 5.5 },
  { label: 'New Delhi', lat: 28.6139, lon: 77.209, tz: 5.5 },
  { label: 'Kochi', lat: 9.9312, lon: 76.2673, tz: 5.5 },
  { label: 'Thiruvananthapuram', lat: 8.5241, lon: 76.9366, tz: 5.5 },
  { label: 'Jaffna (SL)', lat: 9.6615, lon: 80.0255, tz: 5.5 },
  { label: 'Colombo (SL)', lat: 6.9271, lon: 79.8612, tz: 5.5 },
  { label: 'Kandy (SL)', lat: 7.2906, lon: 80.6337, tz: 5.5 },
  { label: 'Singapore', lat: 1.3521, lon: 103.8198, tz: 8.0 },
  { label: 'Kuala Lumpur', lat: 3.139, lon: 101.6869, tz: 8.0 },
  { label: 'Penang', lat: 5.4141, lon: 100.3288, tz: 8.0 },
  { label: 'Dubai', lat: 25.2048, lon: 55.2708, tz: 4.0 },
  { label: 'Abu Dhabi', lat: 24.4539, lon: 54.3773, tz: 4.0 },
  { label: 'Doha', lat: 25.2854, lon: 51.531, tz: 3.0 },
  { label: 'Muscat', lat: 23.588, lon: 58.3829, tz: 4.0 },
  { label: 'London', lat: 51.5072, lon: -0.1276, tz: 0.0 },
  { label: 'Paris', lat: 48.8566, lon: 2.3522, tz: 1.0 },
  { label: 'Toronto', lat: 43.6532, lon: -79.3832, tz: -5.0 },
  { label: 'New York', lat: 40.7128, lon: -74.006, tz: -5.0 },
  { label: 'San Jose (CA)', lat: 37.3382, lon: -121.8863, tz: -8.0 },
  { label: 'Sydney', lat: -33.8688, lon: 151.2093, tz: 10.0 },
  { label: 'Melbourne', lat: -37.8136, lon: 144.9631, tz: 10.0 },
];

export interface SavedProfile {
  id?: string;
  relation?: string;
  name: string;
  dob: string;
  tob: string;
  city: string;
  lat: number;
  lon: number;
  tz: number;
  ayanamsa: 'lahiri' | 'raman' | 'kp';
  privacyMode: boolean;
  code?: string;
  overrideRasiIdx?: number | null;
  overrideNakIdx?: number | null;
  overrideLagnamIdx?: number | null;
}

export interface GrahaItem {
  key: string;
  short: string;
  name: string;
  degree: number;
  rasi_idx: number;
  rasi_name: string;
  navamsam_idx: number;
  navamsam_name: string;
  nakshatram_idx: number;
  nakshatram_name: string;
  pada: number;
  retrograde: boolean;
}

export interface JathagamResponse {
  name: string;
  dob: string;
  age?: number;
  tob: string;
  ayanamsa: string;
  birth_is_valarpirai?: boolean;
  code: string;
  privacy_mode: boolean;
  lagnam: { idx: number; name: string };
  rasi: { idx: number; name: string };
  nakshatram: { idx: number; name: string; pada: number };
  grahas: GrahaItem[];
  dasa: {
    maha: string;
    maha_key: string;
    bhukti: string;
    bhukti_key?: string;
    anthar?: string;
    anthar_key?: string;
    years_remaining: number;
    maha_end?: string;
    bhukti_end?: string;
    anthar_end?: string;
  };
  pulipani_insight: string;
  pulipani_palangal?: {
    career: string;
    wealth: string;
    family: string;
    dasa_effect: string;
    pariharam: string;
  };
  drishti?: {
    highlights: {
      planet: string;
      from_house: string;
      aspect: string;
      target_house: string;
      tone: string;
      reading: string;
    }[];
    ai_summary: string;
  };
  holistic?: {
    score: number;
    tone: 'strong' | 'balanced' | 'cautious';
    status_label: string;
    verdict: string;
    caution: string;
    pariharam: string;
    factors_used: string[];
  };
  explore?: {
    yogas: {
      unlocked_count: number;
      total_count: number;
      overall_narrative?: string;
      activation_tip?: string;
      items: {
        key: string;
        name: string;
        unlocked: boolean;
        active_now: boolean;
        summary: string;
      }[];
    };
    nakshatra_dna: {
      title: string;
      lord: string;
      personal_intro?: string;
      hidden_strength: string;
      blind_spot: string;
      money_dna: string;
      simple_remedy?: string;
      dasa_connection?: string;
    };
    dasa_timeline?: {
      key: string;
      name: string;
      years: number;
      start: string;
      end: string;
      status: 'past' | 'current' | 'future';
      bhuktis: {
        key: string;
        name: string;
        start: string;
        end: string;
        status: 'past' | 'current' | 'future';
        anthars: {
          key: string;
          name: string;
          start: string;
          end: string;
          status: 'past' | 'current' | 'future';
        }[];
      }[];
    }[];
  };
  sevvai_dosham: boolean;
  borderline_alert: boolean;
  manual_override_applied: boolean;
}

export interface PatchiJamam {
  jamam: number;
  period?: 'day' | 'night';
  start: string;
  end: string;
  state: string;
  label: string;
  advice: string;
  power: number;
  tone: string;
  is_current: boolean;
}

export interface PanchangamResponse {
  date: string;
  sunrise: string;
  sunset: string;
  nalla_neram: string;
  nalla_neram_evening: string;
  rahu_kalam: string;
  yemagandam: string;
  kuligai: string;
  nakshatram: { idx: number; name: string; pada: number };
  moon_rasi: { idx: number; name: string };
  thithi_number: number;
  is_valarpirai: boolean;
  chandrashtamam_rasi: { idx: number; name: string };
  is_user_chandrashtamam: boolean;
  daily_grahas?: GrahaItem[];
  pancha_patchi: {
    bird: { idx: number; emoji: string; name: string };
    paksham: string;
    is_valarpirai: boolean;
    current: PatchiJamam;
    next_jamam: PatchiJamam;
    next_arasu: PatchiJamam;
    next_best: PatchiJamam;
    timeline: PatchiJamam[];
    day_jamams: PatchiJamam[];
    night_jamams: PatchiJamam[];
  };
  personal_palan?: {
    primary_anchor: 'rasi' | 'lagnam';
    age: number;
    age_rule_note: string;
    dasa_summary?: string | null;
    transit_notes?: string[];
    tara_balam: { index: number; name: string; score: number; good: boolean; valid_from?: string; valid_till?: string };
    rasi_house: number;
    lagnam_house: number;
    primary_house: number;
    headline: string;
    action_advice: string;
    daily_details?: string[];
  } | null;
  rasi_palan: { idx: number; name: string; tone: string; is_chandrashtamam: boolean; summary: string }[];
}

export interface PoruthamResponse {
  score: number;
  total: number;
  status: string;
  rajju_ok: boolean;
  vedhai_ok: boolean;
  verdict: string;
  bride_label?: string | null;
  groom_label?: string | null;
  items: { key: string; label: string; passed: boolean; critical: boolean }[];
}
