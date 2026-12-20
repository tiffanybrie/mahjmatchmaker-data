# Find Your Mat-ch: App Store / Google Play build (My collection slice 3)

Owner: rebuild session. Order: docs/FOR-REBUILD.md, Dec 19 5:26pm BUILD ORDER item 3 ("only after 1 and 2 are live"). Slice 1 went live as 1.25.32 and slice 2 as 1.25.33 (Dec 19 2026).
Design: docs/fym/MY-COLLECTION-SPEC.md section 7, plus Main's Dec 19 9:20pm hard requirement.

## The rule: products never wait on store review
- The app binary holds no catalog: no brands, products, images or match data.
- Every open reads the same pointer the website reads: `site-app/live.json` on fym-site-preview, a pinned jsDelivr build.
- So a Brand Watch, restock or FYM release reaches the phone the moment it reaches the website, with no store submission.
- Store submissions are for app code and features only.
- An older app version keeps working with newer catalogs:
  - the shell only loads the web build, and that build is the same one the website runs;
  - the shell itself reads only `index`, `base` and `version` from live.json and ignores anything else.
- Offline: every pinned jsDelivr file the app fetches (the index, catalog chunks, photos) is kept in the Cache API.
  - With no signal, the app opens the last catalog it saw.
  - Builds that are no longer live are pruned 30 s after a newer one opens.
  - The first open needs a connection, and the app says so.

## What is built (app/store, in this repo)
- `www/index.html`: the shell. It does the pointer check, loads the pinned build and sets `window.FYM_APP={store:1,version}`, keeps the offline cache, and shows a retry screen.
  - Tested in Chromium on Dec 20: online it opens 1.25.33; with the catalog hosts blocked it reopens 1.25.33 from the cache.
- `capacitor.config.json`, `package.json`: Capacitor 7. appId `com.mahjmatchmaker.findyourmatch`, appName "Find Your Mat-ch".
- `supabase/delete_my_account.sql`: in-app account deletion (Apple 5.1.1(v)). The function can only delete the caller's own sign-in.
- In the web build (coll2.js, ships in the release after 1.25.34):
  - In the app, the account sheet says "Delete my account and photos". It clears the collection, photos, hearts and cards, then calls `delete_my_account`, then signs out.
  - The success message mentions the account only when the deletion really happened.
  - The app opens on My collection when you own something.
- Already in the web app and so in the store app: My collection, add your own (camera / photo library), saved tables with names, Only mine, Complete the table, offline (the shell).
  - These answer the Apple 4.2 "minimum functionality" risk Main named. The app is not a website wrapper: it keeps your collection and photos on the device and works offline.

## Store listing
- Name: **Find Your Mat-ch by Mahj Matchmaker**. Never "MahjMatch" as a product or feature name.
- Subtitle (30): "See your mahjong table first".
- Category: Lifestyle (secondary: Shopping).
- Store pictures: Main's plan in docs/fym/AUDIT-AND-LAUNCH-PITCH-2026-12-19.md Part 2.
- Privacy:
  - Photos stay on the device and are never uploaded.
  - An optional account (email magic link) saves hearts, collection ids and saved cards.
  - Aggregate events only (names and brands of uploads; no photos, no contact data).
  - Affiliate links are disclosed.
  - Privacy policy: the site's privacy page.

## Permission strings
- iOS `NSCameraUsageDescription`: "Take a photo of your tiles, mat or racks to add them to My collection. The photo stays on your phone."
- iOS `NSPhotoLibraryUsageDescription`: "Choose a photo of your tiles, mat or racks to add to My collection. The photo stays on your phone."
- Android: the photo picker and camera capture through the system file chooser. No storage permission is needed on Android 13+; add `CAMERA` only if direct capture is used.

## What only Tiffany can provide (asked once, now that slices 1 and 2 are live)
1. An Apple Developer Program membership ($99/yr) in the business name, with an App Store Connect app record. Organization enrollment needs a D-U-N-S number; an individual account is faster.
2. A Google Play Console developer account ($25 one time).
3. An iOS build machine: a Mac with Xcode, or a cloud build service (Codemagic / Ionic Appflow / EAS) tied to her Apple account. This session runs on Linux and cannot sign iOS builds.
4. The Supabase SQL editor run of `app/store/supabase/delete_my_account.sql` (one paste). Alternatively, a Supabase access token saved as a credential so the rebuild session can run it.

## What this session can do next without her
- With dl.google.com allowed in this environment's network: install the Android SDK, `npx cap add android`, and build a signed-debug APK to test on an emulator.
- Write the iOS project files (`npx cap add ios`) for the Mac/cloud build.
- Write the Play and App Store listing text and the screenshots.

## Status Dec 20 2026 5:10am ET (rebuild)
- Slices 1 and 2 are live (1.25.32, 1.25.33; current web app 1.25.35), so slice 3 started.
- Android: built here. `app/store/android` (Capacitor 7, compileSdk 35, JDK 21) -> app-debug.apk, 4.0 MB, package com.mahjmatchmaker.findyourmatch, label "Find Your Mat-ch", permission INTERNET only. Inside: assets/public/index.html (4.4 KB shell) and nothing product-related; the catalog comes from live.json at every open and is cached for offline (Main 9:20pm requirement). Rebuild: `cd app/store && npm ci && echo sdk.dir=$ANDROID_HOME > android/local.properties && npx cap sync android && (cd android && ./gradlew assembleDebug)`.
- Not run on a device or emulator: this cloud machine has no hardware acceleration for the emulator. The same shell was tested in Chromium online, and offline with the catalog hosts blocked: it opens the cached app, 0 errors.
- iOS: `app/store/ios` generated, with the camera and photo-library strings in Info.plist. Building needs a Mac with Xcode (or a cloud Mac build) and an Apple Developer membership.
- Still needed before a store listing (the only things left; none is code): Apple Developer membership ($99/yr), Google Play developer account ($25 once), a Mac or a cloud iOS build service, a release signing key for Play (generated at listing time), and running app/store/supabase/delete_my_account.sql once in Supabase (or a Supabase token for this session) so "Delete my account and photos" also deletes the account (Apple 5.1.1(v)). Until then the app's delete removes the collection, photos and saved data and signs out.
