import 'package:flutter/widgets.dart';

/// Abstraction for onboarding photography so TEMP stand-ins can be swapped for
/// pixel-matched as-shot/cutout pairs and real matched-exposure lighting frames
/// (ambient / 18° / 34°) without touching widget code.
abstract class OnboardingMedia {
  const OnboardingMedia();

  /// Screen 03 · Ordinary daylight photo as shot.
  ImageProvider get asShotPhoto;

  /// Screens 04–06 · Cutout frame on pure black / Carbon.
  /// When [angle] is provided, returns the closest matched exposure frame if
  /// available; otherwise falls back to the base cutout.
  ImageProvider cutoutForAngle(double angle);

  /// Screen 10 · Returning Studio thumbnail / recent entry image.
  ImageProvider get returningSideCar;
}

/// Default TEMP asset set bundled under `assets/car_studio/images/`.
class BundledOnboardingMedia extends OnboardingMedia {
  const BundledOnboardingMedia();

  static const String asShotAsset = 'assets/car_studio/images/hero-front34.png';
  static const String cutoutAsset =
      'assets/car_studio/images/cutout-front34.png';
  static const String sideRedAsset =
      'assets/car_studio/images/cutout-side-red.png';

  @override
  ImageProvider get asShotPhoto => const AssetImage(asShotAsset);

  @override
  ImageProvider cutoutForAngle(double angle) => const AssetImage(cutoutAsset);

  @override
  ImageProvider get returningSideCar => const AssetImage(sideRedAsset);
}
