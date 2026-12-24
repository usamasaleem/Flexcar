import 'package:flutter/services.dart';
import 'package:flutter/widgets.dart';

import 'car_studio/onboarding/onboarding_controller.dart';
import 'car_studio/onboarding/onboarding_flow_screen.dart';
import 'car_studio/theme/telemetry_theme.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setSystemUIOverlayStyle(const SystemUiOverlayStyle(
    statusBarBrightness: Brightness.dark,
    statusBarIconBrightness: Brightness.light,
    systemNavigationBarColor: Color(0xFF050506),
    systemNavigationBarIconBrightness: Brightness.light,
  ));
  runApp(const FlexcarApp());
}

/// Root app built on pure [WidgetsApp] — no `material_ui` dependency needed for
/// Car Studio's custom Telemetry interface.
class FlexcarApp extends StatefulWidget {
  const FlexcarApp({
    super.key,
    this.storage,
    this.initialStep = OnboardingStep.launch,
    this.autoStartIdent = true,
  });

  final OnboardingStorage? storage;
  final OnboardingStep initialStep;
  final bool autoStartIdent;

  @override
  State<FlexcarApp> createState() => _FlexcarAppState();
}

class _FlexcarAppState extends State<FlexcarApp> {
  late final OnboardingController _controller;

  @override
  void initState() {
    super.initState();
    _controller = OnboardingController(
      storage: widget.storage,
      initialStep: widget.initialStep,
    );
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    const theme = TelemetryThemeData.standard;
    return TelemetryTheme(
      data: theme,
      child: WidgetsApp(
        title: 'Flexcar · Car Studio',
        color: theme.voidBlack,
        debugShowCheckedModeBanner: false,
        pageRouteBuilder: <T>(RouteSettings settings, WidgetBuilder builder) {
          return PageRouteBuilder<T>(
            settings: settings,
            pageBuilder: (context, _, _) => builder(context),
          );
        },
        home: OnboardingFlowScreen(
          controller: _controller,
          autoStartIdent: widget.autoStartIdent,
        ),
      ),
    );
  }
}
