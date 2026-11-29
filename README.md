# PhotoStatus

PhotoStatus is an Android prototype that creates an ongoing notification and attaches a photo selected by the user.

## Android status bar limitation

Android does not allow an ordinary app to display an arbitrary full-color photo beside the clock. The status bar displays a small notification icon. The selected photo is shown in the notification itself when the notification is expanded.

## Build the APK with GitHub Actions

1. Upload the contents of this project folder to the root of your `PhotoStatus` repository.
2. Open the repository's **Actions** tab.
3. Select **Build PhotoStatus APK**.
4. Press **Run workflow** and confirm.
5. When the workflow finishes successfully, open the run and download **PhotoStatus-debug-apk** under Artifacts.

This creates a debug APK for testing. It is not a Play Store release.

## Use

1. Install the APK on your Android phone.
2. Open PhotoStatus and tap **Choose a photo**.
3. Select an image.
4. Tap **Show notification** and grant notification permission.
5. Expand the notification to see the selected image.
6. Use **Remove notification** to dismiss it.

The operating system and phone manufacturer can still control notification visibility and persistence.
