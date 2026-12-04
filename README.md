# Flexcar

Flexcar is a Flutter starter app for iOS and Android. The shared Dart entry point is [lib/main.dart](lib/main.dart).

## Run locally

Use Flutter 3.50.1 stable or a compatible newer release. Android requires a JDK and the Android SDK. iOS requires Xcode and an installed iOS Simulator runtime. See the [Android setup guide](https://docs.flutter.dev/platform-integration/android/setup) and [iOS setup guide](https://docs.flutter.dev/platform-integration/ios/setup).

```sh
flutter doctor -v
flutter pub get
flutter devices
flutter run -d <device-id>
```

Start an Android emulator with `flutter emulators --launch <emulator-id>` or boot an iOS simulator with `xcrun simctl boot "iPhone 18 Pro"`. On Xcode 27, view it with `open /Applications/Xcode.app/Contents/Applications/DeviceHub.app` (older Xcode versions use `open -a Simulator`). Then run `flutter devices` again to find the device ID.

## Verify

```sh
flutter analyze
flutter test
flutter build apk --debug
flutter build ios --simulator
```

The Android application ID and iOS bundle ID both use `com.usamasaleem.flexcar` for local development.
