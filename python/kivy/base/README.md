# Build the Android APK

GitHub Actions builds a debug APK for Android 5.0+ ARM64 devices and saves it as
the `base-debug-arm64` artifact. This is an installable test build, not a
production-signed release or a Play Store submission.

## Run the build

1. Commit and push the application and the root workflow
   `.github/workflows/base-android-apk.yml` to GitHub.
2. Open **Actions → Build Base Android APK**.
3. For a manual build, select **Run workflow**. GitHub only shows this button
   once the workflow is on the default branch. Pushes that change the app or
   its root workflow also trigger a build.
4. After the build succeeds, download **base-debug-arm64** from **Artifacts**
   and unzip it to obtain the APK.

The first build downloads the Android SDK, NDK, and Python dependencies and
may take a long time. Logs are available in the **Build debug APK** step.
The workflow accepts Android SDK licenses automatically; review those licenses
before using the build environment.

## Workflow locations

| Location | Purpose |
| --- | --- |
| Repository root: `.github/workflows/base-android-apk.yml` | Active workflow for this monorepo; builds from `python/kivy/base`. |
| App folder: `.github/workflows/android-apk.yml` | Standalone workflow if this app folder becomes its own repository; builds from `.`. |

GitHub ignores workflows nested inside this app in the current monorepo.
The two files use different paths intentionally. Keep their build steps aligned
when updating the toolchain.

## Packaging configuration

- `buildozer.spec`: app name, package identifier, version, bundled assets,
  Kivy version, and Android toolchain. Change `org.mauro.kivybase` before using a
  different application identity.
- `main.py`: Android entry point that starts the existing app in `app.py`.
- `design.kv` and `assets/`: bundled UI and images.
- `bin/`: generated APKs; ignored by Git.

The build uses Ubuntu 22.04, Python 3.10, Java 17, Buildozer 1.5.0,
python-for-android v2024.01.21, NDK 25b, and target API 33.
This deliberately fixed toolchain targets debug testing, not current Play Store
release requirements. Updating the Android target may also require updating
python-for-android and the NDK.

## Verification limits

Local configuration checks do not replace an Android compilation. A successful
GitHub Actions run and an installation test on an ARM64 Android device are still
needed to validate the APK end to end. No GitHub secrets or release signing keys
are required for this debug build.
