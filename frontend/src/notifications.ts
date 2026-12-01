import { Capacitor } from '@capacitor/core';
import { LocalNotifications } from '@capacitor/local-notifications';
import type { Lang, PanchangamResponse } from './types';

function parseTimeOnTodayIst(timeStr: string): Date | null {
  const m = timeStr.trim().match(/^(\d{1,2}):(\d{2})\s*(AM|PM)$/i);
  if (!m) return null;
  let h = Number(m[1]) % 12;
  if (m[3].toUpperCase() === 'PM') h += 12;
  const min = Number(m[2]);

  const now = new Date();
  const d = new Date(now.getFullYear(), now.getMonth(), now.getDate(), h, min, 0, 0);
  return d;
}

function isDaytimeAlertHour(d: Date): boolean {
  const mins = d.getHours() * 60 + d.getMinutes();
  // Never wake users at night: only allow 7:30 AM to 9:30 PM
  return mins >= 7 * 60 + 30 && mins <= 21 * 60 + 30;
}

export async function scheduleDailyJothidamAlerts(
  panchangam: PanchangamResponse | null,
  lang: Lang,
  enabled: boolean
): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;

  try {
    // Always clear previous scheduled IDs first
    await LocalNotifications.cancel({
      notifications: [{ id: 101 }, { id: 102 }, { id: 103 }],
    });
    if (!enabled) return;

    const perm = await LocalNotifications.requestPermissions();
    if (perm.display !== 'granted') return;

    const notifications: Array<{
      id: number;
      title: string;
      body: string;
      schedule: { at?: Date; on?: { hour: number; minute: number }; repeats?: boolean };
    }> = [];

    // 1. Daily 7:00 AM Panchangam & Chandrashtamam Reminder
    const morningTitle =
      lang === 'ta'
        ? '🌞 இன்றைய பஞ்சாங்கம் & பஞ்ச பட்சி தயார்'
        : lang === 'en'
        ? '🌞 Today’s Panchangam & Pancha Patchi Ready'
        : '🌞 Inraiya Panchangam & Pancha Patchi Ready';
    const morningBody =
      lang === 'ta'
        ? 'உங்கள் இன்றைய நல்ல நேரம், அரசு நேரம் மற்றும் கோசார பலனைப் பார்த்து நாளைத் தொடங்குங்கள்.'
        : lang === 'en'
        ? 'Check your Nalla Neram, Arasu peak window, and daily planetary chart before you start.'
        : 'Innaikku unga Nalla Neram, Arasu time & Gocharam paathuttu day start pannunga.';

    notifications.push({
      id: 101,
      title: morningTitle,
      body: morningBody,
      schedule: { on: { hour: 7, minute: 0 }, repeats: true },
    });

    if (panchangam?.pancha_patchi) {
      const nowMs = Date.now();
      const birdName = panchangam.pancha_patchi.bird.name;
      const upcoming = panchangam.pancha_patchi.timeline || [];

      // 2. Next Daytime Arasu (Peak Power) Alert — 10 mins before start
      const nextArasu = upcoming.find((j) => j.state === 'Arasu');
      if (nextArasu) {
        const startDt = parseTimeOnTodayIst(nextArasu.start);
        if (startDt) {
          const alertAt = new Date(startDt.getTime() - 10 * 60 * 1000);
          if (alertAt.getTime() > nowMs + 60 * 1000 && isDaytimeAlertHour(alertAt)) {
            notifications.push({
              id: 102,
              title:
                lang === 'ta'
                  ? `⚡ அரசு (உச்ச பலம்) நேரம் தொடங்குகிறது`
                  : lang === 'en'
                  ? `⚡ Peak Arasu Window Starts Soon`
                  : `⚡ Arasu (Peak Power) Time Varudhu`,
              body:
                lang === 'ta'
                  ? `உங்கள் ${birdName} பட்சி ${nextArasu.start} – ${nextArasu.end} வரை அரசு நிலையில் உள்ளது. முக்கிய வேலைகளை இப்போது செய்யலாம்!`
                  : lang === 'en'
                  ? `Your ${birdName} bird enters Arasu (${nextArasu.start} – ${nextArasu.end}). Ideal for key calls & decisions.`
                  : `Unga ${birdName} patchi ${nextArasu.start} – ${nextArasu.end} Arasu-la irukkum. Important work ippo mudinga!`,
              schedule: { at: alertAt },
            });
          }
        }
      }

      // 3. Next Daytime Saavu (Calm Caution) Alert — 10 mins before start
      const nextSaavu = upcoming.find((j) => j.state === 'Saavu');
      if (nextSaavu) {
        const startDt = parseTimeOnTodayIst(nextSaavu.start);
        if (startDt) {
          const alertAt = new Date(startDt.getTime() - 10 * 60 * 1000);
          if (alertAt.getTime() > nowMs + 60 * 1000 && isDaytimeAlertHour(alertAt)) {
            notifications.push({
              id: 103,
              title:
                lang === 'ta'
                  ? `🕊️ கவனம்: ஓய்வு & நிதான நேரம் (${nextSaavu.start})`
                  : lang === 'en'
                  ? `🕊️ Calm Caution Window (${nextSaavu.start})`
                  : `🕊️ Caution: Nidhaana Neram (${nextSaavu.start})`,
              body:
                lang === 'ta'
                  ? `உங்கள் ${birdName} பட்சி ${nextSaavu.start} – ${nextSaavu.end} வரை சாவு நிலையில் இருக்கும் — புதிய ரிஸ்க் மற்றும் வாக்குவாதம் தவிர்த்து அமைதியாகச் செயல்படுங்கள்.`
                  : lang === 'en'
                  ? `Your ${birdName} enters its quiet caution phase (${nextSaavu.start} – ${nextSaavu.end}). Avoid big risks and stay calm.`
                  : `Unga ${birdName} ${nextSaavu.start} – ${nextSaavu.end} Saavu (caution) state-la irukkum — puthu risk & arguments avoid pannunga.`,
              schedule: { at: alertAt },
            });
          }
        }
      }
    }

    if (notifications.length > 0) {
      await LocalNotifications.schedule({ notifications });
    }
  } catch (err) {
    console.warn('LocalNotifications skipped:', err);
  }
}
