import 'package:flutter/widgets.dart';

import '../../theme/telemetry_theme.dart';

/// 24 pt hairline telemetry rail (`AS SHOT` / `CUTOUT` / `LIGHT` / `STUDIO`).
class TelemetryRail extends StatelessWidget {
  const TelemetryRail({
    super.key,
    required this.label,
    this.sceneValue,
    this.shadowValue,
    this.lightValue,
    this.reflectionValue,
    this.isEmpty = false,
  });

  final String label;
  final String? sceneValue;
  final String? shadowValue;
  final String? lightValue;
  final String? reflectionValue;
  final bool isEmpty;

  @override
  Widget build(BuildContext context) {
    final t = TelemetryTheme.of(context);
    return Container(
      height: 24,
      padding: const EdgeInsets.symmetric(horizontal: 16),
      decoration: BoxDecoration(
        color: t.voidBlack,
        border: Border.symmetric(
          horizontal: BorderSide(color: t.graphite, width: 0.5),
        ),
      ),
      child: Row(
        children: [
          Text(
            label.toUpperCase(),
            style: t.mono(size: 11, color: t.bone, weight: FontWeight.w500),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: CustomPaint(
              painter: _DashedLinePainter(color: t.graphite),
              size: const Size(double.infinity, 1),
            ),
          ),
          const SizedBox(width: 8),
          Flexible(
            flex: 3,
            child: FittedBox(
              fit: BoxFit.scaleDown,
              alignment: Alignment.centerRight,
              child: isEmpty
                  ? Text('NO ENTRIES', style: t.mono(size: 11, color: t.alloy))
                  : _MetricsRow(
                      theme: t,
                      scene: sceneValue,
                      shadow: shadowValue,
                      light: lightValue,
                      reflection: reflectionValue,
                    ),
            ),
          ),
        ],
      ),
    );
  }
}

class _MetricsRow extends StatelessWidget {
  const _MetricsRow({
    required this.theme,
    this.scene,
    this.shadow,
    this.light,
    this.reflection,
  });

  final TelemetryThemeData theme;
  final String? scene;
  final String? shadow;
  final String? light;
  final String? reflection;

  Widget _pair(String key, String? value) {
    return Text.rich(
      TextSpan(
        children: [
          TextSpan(text: '$key ', style: theme.mono(size: 10, color: theme.alloy)),
          TextSpan(
            text: value ?? '—',
            style: theme.mono(
              size: 10,
              color: value != null ? theme.bone : theme.graphite,
              weight: FontWeight.w500,
            ),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        _pair('SC', scene),
        Text(' · ', style: theme.mono(size: 10, color: theme.alloy)),
        _pair('SH', shadow),
        Text(' · ', style: theme.mono(size: 10, color: theme.alloy)),
        _pair('LT', light),
        if (reflection != null) ...[
          Text(' · ', style: theme.mono(size: 10, color: theme.alloy)),
          _pair('RF', reflection),
        ],
      ],
    );
  }
}

class _DashedLinePainter extends CustomPainter {
  const _DashedLinePainter({required this.color});
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()
      ..color = color
      ..strokeWidth = 0.7;
    double x = 0;
    while (x < size.width) {
      canvas.drawLine(Offset(x, 0), Offset(x + 3, 0), paint);
      x += 6;
    }
  }

  @override
  bool shouldRepaint(_DashedLinePainter oldDelegate) =>
      oldDelegate.color != color;
}
