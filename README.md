# App Quary — Android APKs

Signed Android builds of the App Quary apps, version **1.0.0** (versionCode 1).

- **Website:** https://patched-apps.vercel.app
- **Download page:** https://patched-apps.vercel.app/get-the-app

## Available apps

| App | Package | Role | armeabi-v7a | arm64-v8a |
|---|---|---|---|---|
| App Quary | `com.appquary.mobile` | Browse, install, review apps | 32.8 MB | 56.4 MB |
| App Quary Developer | `com.appquary.developer` | Upload and manage apps | 29.4 MB | 51.8 MB |

Every APK is signed (APK Signature Scheme v2) and targets Android 7.0+ (minSdk 24).

## Which file do I need?

- **arm64-v8a** — almost all phones from 2016 onwards. Use this first.
- **armeabi-v7a** — older 32-bit devices, or if the arm64 build refuses to install.

Install **App Quary** to browse and download apps. Install **App Quary Developer** to upload and manage your own apps.

## Download

Direct links (latest release):

- https://github.com/murungiusa-commits/appquary-apk/releases/latest
- https://github.com/murungiusa-commits/appquary-apk/releases/download/v1.0.0-all/customer-arm64-v8a-release.apk
- https://github.com/murungiusa-commits/appquary-apk/releases/download/v1.0.0-all/customer-armv7-release.apk
- https://github.com/murungiusa-commits/appquary-apk/releases/download/v1.0.0-all/developer-arm64-v8a-release.apk
- https://github.com/murungiusa-commits/appquary-apk/releases/download/v1.0.0-all/developer-armv7-release.apk

The `apks/` folder in this repo mirrors the release assets.

## Install

1. Download the APK for your device.
2. When prompted, allow **Install unknown apps** for your browser or file manager.
3. Open the downloaded file and tap **Install**.
4. If Android warns the app was built for an older Android version, tap **Install anyway**.

## Verify a download

Checksums are in `apks/SHA256SUMS` (32-bit) and `apks/SHA256SUMS-arm64-v8a` (64-bit), and in `version.json`.

```bash
sha256sum -c apks/SHA256SUMS-arm64-v8a
```

`version.json` lists each app with both ABI variants, their package names, sizes and SHA-256 hashes.

## Notes

- These are Expo (React Native) builds that load the live site at https://patched-apps.vercel.app.
- This repository contains only the signed release APKs. No application source code is published here.
