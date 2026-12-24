import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:flexcar/main.dart';

void main() {
  testWidgets('FlexcarApp boots directly into Car Studio launch mark',
      (WidgetTester tester) async {
    await tester.pumpWidget(const FlexcarApp(autoStartIdent: false));

    expect(find.text('CAR STUDIO'), findsOneWidget);
    expect(find.byType(WidgetsApp), findsOneWidget);
  });
}
