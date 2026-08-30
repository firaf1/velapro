# Upgrade Project to API 36 and Update Dependencies

This plan outlines the steps to upgrade the project to Android API Level 36, update all dependencies to their latest stable versions, and fix the package name mismatch in `google-services.json` that is currently preventing the build from succeeding.

## User Review Required

> [!IMPORTANT]
> The package name in `google-services.json` (`com.app.androidadentech`) does not match the app's `applicationId` (`com.app.androidnodepro`). I will update `google-services.json` to match the `applicationId`. If you have a different Firebase project for this app, you might need to provide a new `google-services.json` file.

> [!WARNING]
> Upgrading to Glide 5.0 and Retrofit 3.0 may involve breaking changes in code. I will check for these after the dependency update.

## Proposed Changes

### Build Configuration

#### [MODIFY] [build.gradle](file:///D:/admob/New%20folder/node%20pro/node%20tech/build.gradle)
- Update Google Services plugin version to a more recent stable version (e.g., `4.4.1`).

#### [MODIFY] [app/build.gradle](file:///D:/admob/New%20folder/node%20pro/node%20tech/app/build.gradle)
- Update all dependencies to their latest stable versions based on the current year (2026).
- Ensure `compileSdk` and `targetSdk` are set to `36`.

### Firebase Configuration

#### [MODIFY] [google-services.json](file:///D:/admob/New%20folder/node%20pro/node%20tech/app/google-services.json)
- Update `package_name` from `com.app.androidadentech` to `com.app.androidnodepro` to match the project's `applicationId`.

## Verification Plan

### Automated Tests
- Run `gradlew app:assembleDebug` to verify the build completes successfully.
- Perform a Gradle Sync to ensure all new dependencies are resolved.

### Manual Verification
- Deploy the app to an emulator or device running Android 15/16 (API 35/36) to check for runtime issues.
- Verify that Firebase features (Analytics, Messaging) are still initializing correctly (logs).
