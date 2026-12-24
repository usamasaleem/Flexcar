import 'package:flutter/services.dart';
import 'package:flutter/widgets.dart';

import '../../theme/telemetry_theme.dart';
import '../onboarding_controller.dart';

/// 48 pt horizontal drag ruler for key-light elevation (`0° · FLOOR` → `90°`).
///
/// D16: Signal orange marks appear ONLY while actively dragging (`showOrange`).
class KeyLightRuler extends StatelessWidget {
  const KeyLightRuler({
    super.key,
    required this.angle,
    required this.showOrange,
    required this.onChanged,
    required this.onDragEnd,
  });

  final double angle;
  final bool showOrange;
  final ValueChanged<double> onChanged;
  final VoidCallback onDragEnd;

  static const double _hPad = 16.0;

  void _updateFromLocalX(double localX, double width) {
    final usable = (width - _hPad * 2).clamp(1.0, double.infinity);
    final t = ((localX - _hPad) / usable).clamp(0.0, 1.0);
    onChanged(t * OnboardingController.maxAngle);
  }

  @override
  Widget build(BuildContext context) {
    final t = TelemetryTheme.of(context);
    return Semantics(
      label: 'Key elevation, target 34 degrees',
      value: '${angle.round()} degrees',
      slider: true,
      increasedValue: '${(angle + 5).clamp(0, 90).round()} degrees',
      decreasedValue: '${(angle - 5).clamp(0, 90).round()} degrees',
      onIncrease: () {
        onChanged((angle + 5).clamp(0, 90));
        onDragEnd();
      },
      onDecrease: () {
        onChanged((angle - 5).clamp(0, 90));
        onDragEnd();
      },
      child: LayoutBuilder(
        builder: (context, constraints) {
          final width = constraints.maxWidth;
          return GestureDetector(
            behavior: HitTestBehavior.opaque,
            onHorizontalDragStart: (d) {
              HapticFeedback.selectionClick();
              _updateFromLocalX(d.localPosition.dx, width);
            },
            onHorizontalDragUpdate: (d) =>
                _updateFromLocalX(d.localPosition.dx, width),
            onHorizontalDragEnd: (_) => onDragEnd(),
            onHorizontalDragCancel: onDragEnd,
            onTapDown: (d) => _updateFromLocalX(d.localPosition.dx, width),
            onTapUp: (_) => onDragEnd(),
            child: SizedBox(
              height: 48,
              width: double.infinity,
              child: Stack(
                children: [
                  CustomPaint(
                    size: Size(width, 48),
                    painter: _RulerPainter(
                      angle: angle,
                      targetAngle: OnboardingController.targetAngle,
                      showOrange: showOrange,
                      theme: t,
                    ),
                  ),
                  Positioned(
                    left: _hPad,
                    right: _hPad,
                    bottom: 2,
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Flexible(
                          child: FittedBox(
                            fit: BoxFit.scaleDown,
                            alignment: Alignment.centerLeft,
                            child: Text('0° · FLOOR', style: t.mono(size: 8.5, color: t.alloy)),
                          ),
                        ),
                        const SizedBox(width: 6),
                        Flexible(
                          child: FittedBox(
                            fit: BoxFit.scaleDown,
                            child: Text('KEY ELEVATION', style: t.mono(size: 8.5, color: t.bone)),
                          ),
                        ),
                        const SizedBox(width: 6),
                        Flexible(
                          child: FittedBox(
                            fit: BoxFit.scaleDown,
                            alignment: Alignment.centerRight,
                            child: Text('OVERHEAD · 90°', style: t.mono(size: 8.5, color: t.alloy)),
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          );
        },
      ),
    );
  }
}

class _RulerPainter extends CustomPainter {
  const _RulerPainter({
    required this.angle,
    required this.targetAngle,
    required this.showOrange,
    required this.theme,
  });

  final double angle;
  final double targetAngle;
  final bool showOrange;
  final TelemetryThemeData theme;

  @override
  void paint(Canvas canvas, Size size) {
    const left = 16.0;
    final right = size.width - 16.0;
    final span = (right - left).clamp(1.0, double.infinity);
    const baseY = 24.0;

    // 45 ticks (major every 5)
    for (int i = 0; i <= 45; i++) {
      final x = left + span * (i / 45.0);
      final major = i % 5 == 0;
      canvas.drawLine(
        Offset(x, major ? baseY - 12 : baseY - 6),
        Offset(x, baseY),
        Paint()
          ..color = major ? theme.alloy : theme.graphite
          ..strokeWidth = major ? 0.9 : 0.6,
      );
    }

    // Baseline
    canvas.drawLine(
      Offset(left, baseY),
      Offset(right, baseY),
      Paint()
        ..color = theme.alloy
        ..strokeWidth = 0.6,
    );

    // Target marker at 34°
    final tx = left + span * (targetAngle / 90.0);
    canvas.drawRect(
      Rect.fromLTWH(tx - 3.5, baseY - 23, 7, 7),
      Paint()
        ..color = theme.bone
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1.0,
    );
    double dy = baseY - 15;
    while (dy < baseY) {
      canvas.drawLine(
        Offset(tx, dy),
        Offset(tx, (dy + 2).clamp(0, baseY)),
        Paint()
          ..color = theme.bone
          ..strokeWidth = 0.75,
      );
      dy += 4;
    }

    // Active indicator (orange only while dragging per D16)
    final ax = left + span * (angle.clamp(0, 90) / 90.0);
    final activeColor = showOrange ? theme.signalOrange : theme.bone;
    if (angle > 0.5) {
      canvas.drawLine(
        Offset(left, baseY),
        Offset(ax, baseY),
        Paint()
          ..color = activeColor
          ..strokeWidth = 2.0,
      );
    }
    canvas.drawLine(
      Offset(ax, baseY - 17),
      Offset(ax, baseY + 1),
      Paint()
        ..color = activeColor
        ..strokeWidth = 1.8,
    );
    canvas.drawRect(
      Rect.fromLTWH(ax - 4, baseY - 24, 8, 8),
      Paint()..color = activeColor,
    );
  }

  @override
  bool shouldRepaint(_RulerPainter oldDelegate) =>
      oldDelegate.angle != angle || oldDelegate.showOrange != showOrange;
}
