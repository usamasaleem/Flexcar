import 'package:flutter/widgets.dart';

/// Pure Telemetry visual tokens (D14 / D16 / D17 / D18).
///
/// Implemented with [InheritedWidget] instead of Material [ThemeData] so
/// Car Studio stays 100% custom with zero Material chrome or ripples.
@immutable
class TelemetryThemeData {
  const TelemetryThemeData();

  static const TelemetryThemeData standard = TelemetryThemeData();

  // Palette (exact tokens from D-final / SPEC.md)
  final Color voidBlack = const Color(0xFF050506);
  final Color carbon = const Color(0xFF0E0F11);
  final Color floor = const Color(0xFF16171A);
  final Color graphite = const Color(0xFF2A2C30);
  final Color alloy = const Color(0xFF8B8F96);
  final Color bone = const Color(0xFFE6E7E9);
  final Color signalOrange = const Color(0xFFFF4F12);

  // Typography (D17: no Instrument Serif italic; Barlow Condensed 800i numerals only)
  static const String displayFamily = 'Barlow Condensed';
  static const String sansFamily = 'Inter Tight';
  static const String monoFamily = 'Martian Mono';

  TextStyle mono({
    double size = 11,
    Color? color,
    FontWeight weight = FontWeight.w400,
    double letterSpacing = 0.12,
    double height = 1.2,
  }) {
    return TextStyle(
      fontFamily: monoFamily,
      fontSize: size,
      fontWeight: weight,
      color: color ?? alloy,
      letterSpacing: size * letterSpacing,
      height: height,
      decoration: TextDecoration.none,
    );
  }

  TextStyle display({
    double size = 42,
    Color? color,
    double height = 0.95,
    double letterSpacing = -0.005,
  }) {
    return TextStyle(
      fontFamily: displayFamily,
      fontSize: size,
      fontWeight: FontWeight.w700,
      color: color ?? bone,
      height: height,
      letterSpacing: size * letterSpacing,
      decoration: TextDecoration.none,
    );
  }

  TextStyle numeral({
    double size = 76,
    Color? color,
    double height = 1.0,
  }) {
    return TextStyle(
      fontFamily: displayFamily,
      fontSize: size,
      fontWeight: FontWeight.w800,
      fontStyle: FontStyle.italic,
      color: color ?? bone,
      height: height,
      fontFeatures: const [FontFeature.tabularFigures()],
      decoration: TextDecoration.none,
    );
  }

  TextStyle sans({
    double size = 15,
    Color? color,
    FontWeight weight = FontWeight.w600,
    double height = 1.33,
  }) {
    return TextStyle(
      fontFamily: sansFamily,
      fontSize: size,
      fontWeight: weight,
      color: color ?? bone,
      height: height,
      decoration: TextDecoration.none,
    );
  }
}

/// Provides [TelemetryThemeData] down the widget tree.
class TelemetryTheme extends InheritedWidget {
  const TelemetryTheme({
    super.key,
    this.data = TelemetryThemeData.standard,
    required super.child,
  });

  final TelemetryThemeData data;

  static TelemetryThemeData of(BuildContext context) {
    final inherited =
        context.dependOnInheritedWidgetOfExactType<TelemetryTheme>();
    return inherited?.data ?? TelemetryThemeData.standard;
  }

  @override
  bool updateShouldNotify(TelemetryTheme oldWidget) => data != oldWidget.data;
}
