import 'package:flutter/foundation.dart';

/// Discrete beats in the approved D18 one-take onboarding sequence (01–10).
enum OnboardingStep {
  /// 01 · Native launch mark on Void.
  launch,

  /// 03 · Daylight photo lands in plate.
  photo,

  /// 04 · Cutout settled, AUTO hero, key off.
  cutout,

  /// 05 · Actively dragging key-light ruler (0°–90°).
  dragging,

  /// 06 · Calibrated at rest on 34° target.
  lit,

  /// 07 · Plate empties ("YOUR CAR / IS NEXT.").
  next,

  /// 09 · Empty Studio ST-01 after settle transition.
  studio,

  /// 10 · Returning user fast path into populated Studio.
  returning,
}

/// Simple storage seam for first-launch gating.
///
/// Swap [InMemoryOnboardingStorage] for a `shared_preferences` implementation
/// when persistence is wired into app startup.
abstract class OnboardingStorage {
  Future<bool> hasCompleted();
  Future<void> markCompleted();
}

/// Default in-memory implementation so the flow compiles and runs offline
/// without extra packages.
class InMemoryOnboardingStorage implements OnboardingStorage {
  InMemoryOnboardingStorage({bool initialCompleted = false})
      : _completed = initialCompleted;

  bool _completed;

  @override
  Future<bool> hasCompleted() async => _completed;

  @override
  Future<void> markCompleted() async {
    _completed = true;
  }
}

/// Manages D18 onboarding progression, key-light calibration, hold-to-compare,
/// orange indicator state (D16), and haptic tick detection.
class OnboardingController extends ChangeNotifier {
  OnboardingController({
    OnboardingStorage? storage,
    OnboardingStep initialStep = OnboardingStep.launch,
  })  : _storage = storage ?? InMemoryOnboardingStorage(),
        _step = initialStep;

  static const double minAngle = 0;
  static const double maxAngle = 90;
  static const double targetAngle = 34;
  static const double snapTolerance = 3;

  final OnboardingStorage _storage;

  OnboardingStep _step;
  double _keyAngle = 0;
  bool _isDragging = false;
  bool _isComparing = false;
  bool _isCalibrated = false;
  int _lastHapticDecade = 0;
  VoidCallback? onTickHaptic;

  OnboardingStep get step => _step;
  double get keyAngle => _keyAngle;
  bool get isDragging => _isDragging;
  bool get isComparing => _isComparing;
  bool get isCalibrated => _isCalibrated;

  /// D16: Orange appears ONLY while actively changing/arriving on the key light.
  bool get showOrange => _step == OnboardingStep.dragging && _isDragging;

  /// True on screens where SKIP is offered (03–06).
  bool get canSkip =>
      _step == OnboardingStep.photo ||
      _step == OnboardingStep.cutout ||
      _step == OnboardingStep.dragging ||
      _step == OnboardingStep.lit;

  /// True on screens where hold-to-compare reveals the original photo.
  bool get canCompare =>
      _step == OnboardingStep.cutout ||
      _step == OnboardingStep.dragging ||
      _step == OnboardingStep.lit;

  Future<bool> shouldShowReturningLaunch() => _storage.hasCompleted();

  void enterStep(OnboardingStep next) {
    if (_step == next) return;
    _step = next;
    if (next != OnboardingStep.dragging) _isDragging = false;
    if (!canCompare) _isComparing = false;
    if (next == OnboardingStep.lit) {
      _keyAngle = targetAngle;
      _isCalibrated = true;
    }
    notifyListeners();
  }

  /// Updates the key-light elevation (0°–90°) during a ruler drag.
  void setKeyAngle(double rawAngle, {bool dragging = true}) {
    final clamped = rawAngle.clamp(minAngle, maxAngle);
    final decade = clamped ~/ 10;
    if (decade != _lastHapticDecade) {
      _lastHapticDecade = decade;
      onTickHaptic?.call();
    }
    _keyAngle = clamped;
    _isDragging = dragging;
    _step = dragging ? OnboardingStep.dragging : OnboardingStep.lit;
    notifyListeners();
  }

  /// Releases the ruler drag and snaps within ±3° of 34°.
  void releaseKeyDrag() {
    _isDragging = false;
    if ((_keyAngle - targetAngle).abs() <= snapTolerance) {
      _keyAngle = targetAngle;
      _isCalibrated = true;
      onTickHaptic?.call();
      _step = OnboardingStep.lit;
    } else if (_keyAngle <= 0.5) {
      _keyAngle = 0;
      _step = OnboardingStep.cutout;
    } else {
      _step = OnboardingStep.lit;
    }
    notifyListeners();
  }

  void setComparing(bool active) {
    if (!canCompare && active) return;
    if (_isComparing == active) return;
    _isComparing = active;
    notifyListeners();
  }

  /// Steps forward one beat along the one-take sequence.
  void advance() {
    switch (_step) {
      case OnboardingStep.launch:
        enterStep(OnboardingStep.photo);
      case OnboardingStep.photo:
        enterStep(OnboardingStep.cutout);
      case OnboardingStep.cutout:
      case OnboardingStep.dragging:
        _keyAngle = targetAngle;
        _isCalibrated = true;
        enterStep(OnboardingStep.lit);
      case OnboardingStep.lit:
        enterStep(OnboardingStep.next);
      case OnboardingStep.next:
        enterStep(OnboardingStep.studio);
        _storage.markCompleted();
      case OnboardingStep.studio:
      case OnboardingStep.returning:
        break;
    }
  }

  /// Steps backward for Android back navigation. Returns `true` if handled,
  /// `false` if the app should exit (e.g. on 03 photo or 09/10 home).
  bool goBack() {
    switch (_step) {
      case OnboardingStep.cutout:
        enterStep(OnboardingStep.photo);
        return true;
      case OnboardingStep.dragging:
      case OnboardingStep.lit:
        _keyAngle = 0;
        _isCalibrated = false;
        enterStep(OnboardingStep.cutout);
        return true;
      case OnboardingStep.next:
        enterStep(OnboardingStep.lit);
        return true;
      case OnboardingStep.launch:
      case OnboardingStep.photo:
      case OnboardingStep.studio:
      case OnboardingStep.returning:
        return false;
    }
  }

  /// Jumps directly to Studio ST-01 and marks onboarding completed.
  void skip() {
    _isComparing = false;
    _isDragging = false;
    _step = OnboardingStep.studio;
    _storage.markCompleted();
    notifyListeners();
  }

  void completeOnboarding() {
    _storage.markCompleted();
  }
}
