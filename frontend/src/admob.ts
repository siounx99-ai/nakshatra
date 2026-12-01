import { Capacitor } from '@capacitor/core';
import { AdMob, BannerAdPosition, BannerAdSize } from '@capacitor-community/admob';

// Google Official Android Test Banner Unit ID (replace with live Unit ID before Play Store release)
const ANDROID_BANNER_AD_ID =
  import.meta.env.VITE_ADMOB_BANNER_ID || 'ca-app-pub-3940256099942544/6300978111';

let admobStarted = false;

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
  } catch (err) {
    console.warn('AdMob init skipped:', err);
  }
}
