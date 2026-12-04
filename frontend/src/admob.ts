import { Capacitor } from '@capacitor/core';
import { AdMob, BannerAdPosition, BannerAdSize } from '@capacitor-community/admob';

// Google Official Android Test Unit IDs (replace with live Unit IDs before Play Store release)
const ANDROID_BANNER_AD_ID =
  import.meta.env.VITE_ADMOB_BANNER_ID || 'ca-app-pub-3940256099942544/6300978111';
const ANDROID_INTERSTITIAL_AD_ID =
  import.meta.env.VITE_ADMOB_INTERSTITIAL_ID || 'ca-app-pub-3940256099942544/1033173712';

const INITIAL_GRACE_MS = 60_000; // Wait at least 60s after launch before first interstitial
const COOLDOWN_MS = 180_000; // Minimum 3-minute gap between interstitials
const MAX_PER_SESSION = 3;

let admobStarted = false;
let interstitialReady = false;
let preparingInterstitial = false;
const appStartTs = Date.now();
let lastInterstitialTs = 0;
let sessionInterstitialCount = 0;

export async function prepareInterstitialAd(): Promise<void> {
  if (!Capacitor.isNativePlatform() || interstitialReady || preparingInterstitial) return;
  preparingInterstitial = true;
  try {
    await AdMob.prepareInterstitial({
      adId: ANDROID_INTERSTITIAL_AD_ID,
      isTesting: ANDROID_INTERSTITIAL_AD_ID.startsWith('ca-app-pub-3940256099942544'),
    });
    interstitialReady = true;
  } catch (err) {
    console.warn('Interstitial prepare skipped:', err);
  } finally {
    preparingInterstitial = false;
  }
}

export async function maybeShowInterstitialAd(): Promise<void> {
  if (!Capacitor.isNativePlatform()) return;
  const now = Date.now();
  if (now - appStartTs < INITIAL_GRACE_MS) return;
  if (sessionInterstitialCount >= MAX_PER_SESSION) return;
  if (lastInterstitialTs > 0 && now - lastInterstitialTs < COOLDOWN_MS) return;

  if (!interstitialReady) {
    void prepareInterstitialAd();
    return;
  }

  try {
    interstitialReady = false;
    lastInterstitialTs = now;
    sessionInterstitialCount += 1;
    await AdMob.showInterstitial();
  } catch (err) {
    console.warn('Interstitial show skipped:', err);
  } finally {
    void prepareInterstitialAd();
  }
}

export async function initAndShowBannerAd(): Promise<void> {
  if (!Capacitor.isNativePlatform() || admobStarted) return;
  admobStarted = true;
  try {
    await AdMob.initialize({
      initializeForTesting: ANDROID_BANNER_AD_ID.startsWith('ca-app-pub-3940256099942544'),
    });
    await AdMob.showBanner({
      adId: ANDROID_BANNER_AD_ID,
      adSize: BannerAdSize.ADAPTIVE_BANNER,
      position: BannerAdPosition.BOTTOM_CENTER,
      margin: 62, // sits cleanly above the fixed 4-tab bottom navigation bar
      isTesting: ANDROID_BANNER_AD_ID.startsWith('ca-app-pub-3940256099942544'),
    });
    void prepareInterstitialAd();
  } catch (err) {
    console.warn('AdMob init skipped:', err);
  }
}
