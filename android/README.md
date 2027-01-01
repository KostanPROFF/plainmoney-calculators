# PlainMoney Android app

A Trusted Web Activity (TWA): the Google Play app opens https://plainmoneycalc.com full screen in Chrome, so every
calculator, guide, fix and AdSense ad on the site shows up in the app with no app update. Generated with
[Bubblewrap](https://github.com/GoogleChromeLabs/bubblewrap) from `twa-manifest.json`.

- Package: `com.plainmoneycalc.app`, start URL `/?source=app` (filter app traffic in GA4 by that parameter).
- The site side lives in `build.py`: `site.webmanifest`, `sw.js` (offline), `offline.html` and
  `/.well-known/assetlinks.json`. Without a matching fingerprint in `ANDROID_FINGERPRINTS` the app still works but
  shows a browser address bar.
- After creating the app in Play Console, copy the **App signing key certificate** SHA-256 from
  *Test and release > App integrity* into `ANDROID_FINGERPRINTS` in `build.py`, rebuild and deploy.

## Build a release

Needs JDK 17+ and the Android SDK (platform 36). The upload keystore is not in git.

```sh
cd android
echo "sdk.dir=$ANDROID_HOME" > local.properties
./gradlew bundleRelease
jarsigner -keystore android.keystore -sigalg SHA256withRSA -digestalg SHA-256 \
  app/build/outputs/bundle/release/app-release.aab upload
```

For each update raise `versionCode` and `versionName` in `app/build.gradle` (and `appVersionCode` /
`appVersionName` in `twa-manifest.json`). Or use `bubblewrap update && bubblewrap build` with the same keystore.
