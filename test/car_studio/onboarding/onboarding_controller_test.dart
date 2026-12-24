import 'package:flutter_test/flutter_test.dart';

import 'package:flexcar/car_studio/onboarding/onboarding_controller.dart';

void main() {
  group('OnboardingController', () {
    test('advances through full first-launch sequence and persists completion',
        () async {
      final storage = InMemoryOnboardingStorage();
      final c = OnboardingController(storage: storage);

      expect(c.step, OnboardingStep.launch);
      expect(await storage.hasCompleted(), isFalse);

      c.advance();
      expect(c.step, OnboardingStep.photo);
      expect(c.canSkip, isTrue);
      expect(c.canCompare, isFalse);
      expect(c.showOrange, isFalse);

      c.advance();
      expect(c.step, OnboardingStep.cutout);
      expect(c.canCompare, isTrue);
      expect(c.showOrange, isFalse);

      c.advance();
      expect(c.step, OnboardingStep.lit);
      expect(c.keyAngle, 34);
      expect(c.isCalibrated, isTrue);
      expect(c.showOrange, isFalse);

      c.advance();
      expect(c.step, OnboardingStep.next);
      expect(c.canSkip, isFalse);

      c.advance();
      expect(c.step, OnboardingStep.studio);
      expect(await storage.hasCompleted(), isTrue);
    });

    test('D16 orange is active only while dragging key light', () {
      final c = OnboardingController(initialStep: OnboardingStep.cutout);
      expect(c.showOrange, isFalse);

      c.setKeyAngle(18, dragging: true);
      expect(c.step, OnboardingStep.dragging);
      expect(c.showOrange, isTrue);

      c.releaseKeyDrag();
      expect(c.showOrange, isFalse);
    });

    test('snaps within ±3 degrees of 34 and fires decade haptics', () {
      final c = OnboardingController(initialStep: OnboardingStep.cutout);
      var haptics = 0;
      c.onTickHaptic = () => haptics++;

      c.setKeyAngle(12, dragging: true);
      expect(haptics, 1);

      c.setKeyAngle(32.2, dragging: true);
      expect(haptics, 2);

      c.releaseKeyDrag();
      expect(c.keyAngle, 34);
      expect(c.isCalibrated, isTrue);
      expect(c.step, OnboardingStep.lit);
      expect(haptics, 3);
    });

    test('skip jumps to empty Studio and marks onboarding done', () async {
      final storage = InMemoryOnboardingStorage();
      final c = OnboardingController(
        storage: storage,
        initialStep: OnboardingStep.photo,
      );

      c.skip();
      expect(c.step, OnboardingStep.studio);
      expect(await storage.hasCompleted(), isTrue);
    });

    test('goBack steps back inside flow and returns false at photo/studio', () {
      final c = OnboardingController(initialStep: OnboardingStep.next);
      expect(c.goBack(), isTrue);
      expect(c.step, OnboardingStep.lit);
      expect(c.goBack(), isTrue);
      expect(c.step, OnboardingStep.cutout);
      expect(c.goBack(), isTrue);
      expect(c.step, OnboardingStep.photo);
      expect(c.goBack(), isFalse);
    });
  });
}
