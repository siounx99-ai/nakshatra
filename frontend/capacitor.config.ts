import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.vexor.nakshatra',
  appName: 'Nakshatra',
  webDir: 'dist',
  server: {
    androidScheme: 'https',
  },
};

export default config;
