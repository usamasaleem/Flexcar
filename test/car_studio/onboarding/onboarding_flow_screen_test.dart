import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:flexcar/car_studio/onboarding/onboarding_controller.dart';
import 'package:flexcar/car_studio/onboarding/onboarding_flow_screen.dart';
import 'package:flexcar/car_studio/theme/telemetry_theme.dart';

Widget _wrap(Widget child, {bool disableAnimations = false}) {
  return TelemetryTheme(
    child: MediaQuery(
      data: MediaQueryData(
        size: const Size(390, 844),
        disableAnimations: disableAnimations,
      ),
      child: Directionality(
        textDirection: TextDirection.ltr,
        child: child,
      ),
    ),
  );
}

void main() {
  testWidgets('renders key D18 beats without overflow at 390×844',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(390, 844);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    final c = OnboardingController(initialStep: OnboardingStep.photo);
    await tester.pumpWidget(_wrap(OnboardingFlowScreen(controller: c)));

    expect(find.text('ONE PHOTO.'), findsOneWidget);
    expect(find.text('CUT IT OUT'), findsOneWidget);
    expect(find.text('SKIP'), findsOneWidget);

    await tester.tap(find.text('CUT IT OUT'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 700));
    expect(find.text('AUTO'), findsOneWidget);
    expect(find.text('LIGHT IT'), findsOneWidget);

    c.setKeyAngle(18, dragging: true);
    await tester.pump();
    expect(find.text('18°'), findsWidgets);

    c.setKeyAngle(34, dragging: false);
    await tester.pump();
    expect(find.text('YOUR CAR'), findsOneWidget);

    await tester.tap(find.text('SKIP'));
    await tester.pump();
    expect(find.text('STUDIO'), findsOneWidget);
    expect(find.text('LEDGER'), findsOneWidget);
    expect(find.text('NEW ENTRY'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('renders cleanly at narrow 320×667 viewport',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(320, 667);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    final c = OnboardingController(initialStep: OnboardingStep.cutout);
    await tester.pumpWidget(
      TelemetryTheme(
        child: MediaQuery(
          data: const MediaQueryData(size: Size(320, 667)),
          child: Directionality(
            textDirection: TextDirection.ltr,
            child: OnboardingFlowScreen(controller: c),
          ),
        ),
      ),
    );
    await tester.pump();
    expect(find.text('AUTO'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('returning launch opens populated Studio stub directly',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(390, 844);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    final c = OnboardingController();
    await tester.pumpWidget(_wrap(OnboardingFlowScreen(
      controller: c,
      isReturningLaunch: true,
    )));
    await tester.pump();

    expect(find.text('42'), findsOneWidget);
    expect(find.text('IN PROGRESS'), findsOneWidget);
    expect(find.textContaining('0043', findRichText: true), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('reduced motion skips launch ident directly to photo',
      (WidgetTester tester) async {
    tester.view.physicalSize = const Size(390, 844);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    final c = OnboardingController(initialStep: OnboardingStep.launch);
    await tester.pumpWidget(_wrap(
      OnboardingFlowScreen(controller: c, autoStartIdent: true),
      disableAnimations: true,
    ));
    await tester.pump();

    expect(c.step, OnboardingStep.photo);
    expect(find.text('ONE PHOTO.'), findsOneWidget);
  });
}
