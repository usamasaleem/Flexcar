import 'package:flutter/widgets.dart';

/// Paints the 01→02 Car Studio launch mark whose four L-corners expand to the
/// plate's registration ticks while the angled ray retires (D18 ident).
class PlateMarkPainter extends CustomPainter {
  const PlateMarkPainter({
    required this.progress,
    required this.color,
    this.targetTop = 112,
    this.targetBottom = 496,
  });

  /// 0.0 = resting 96×96 mark centered; 1.0 = expanded to full plate edges.
  final double progress;
  final Color color;
  final double targetTop;
  final double targetBottom;

  @override
  void paint(Canvas canvas, Size size) {
    final p = Curves.easeOutCubic.transform(progress.clamp(0.0, 1.0));
    final cx = size.width / 2;
    final cy = size.height / 2;

    final startLeft = cx - 48;
    final startRight = cx + 48;
    final startTop = cy - 48;
    final startBottom = cy + 48;

    final left = startLeft * (1 - p);
    final right = startRight + (size.width - startRight) * p;
    final top = startTop + (targetTop - startTop) * p;
    final bottom = startBottom + (targetBottom - startBottom) * p;

    final linePaint = Paint()
      ..color = color
      ..strokeWidth = 1.4
      ..style = PaintingStyle.stroke;

    const arm = 16.0;
    final cornerOpacity = (1 - ((progress - 0.52) / 0.35)).clamp(0.0, 1.0);
    if (cornerOpacity > 0) {
      linePaint.color = color.withValues(alpha: cornerOpacity);
      final paths = [
        Path()
          ..moveTo(left, top + arm)
          ..lineTo(left, top)
          ..lineTo(left + arm, top),
        Path()
          ..moveTo(right - arm, top)
          ..lineTo(right, top)
          ..lineTo(right, top + arm),
        Path()
          ..moveTo(left, bottom - arm)
          ..lineTo(left, bottom)
          ..lineTo(left + arm, bottom),
        Path()
          ..moveTo(right - arm, bottom)
          ..lineTo(right, bottom)
          ..lineTo(right, bottom - arm),
      ];
      for (final path in paths) {
        canvas.drawPath(path, linePaint);
      }
    }

    // 4×4 pt registration ticks moving into place
    final tickPaint = Paint()..color = color;
    final tickPositions = [
      Offset(left + 10, top + 10),
      Offset(right - 14, top + 10),
      Offset(left + 10, bottom - 14),
      Offset(right - 14, bottom - 14),
    ];
    for (final offset in tickPositions) {
      canvas.drawRect(offset & const Size(4, 4), tickPaint);
    }

    // Ground line and subtle 34° ray inside mark (fade out before photo enters)
    final rayFade = (1 - (progress / 0.35)).clamp(0.0, 1.0);
    final floorFade = (1 - ((progress - 0.32) / 0.18)).clamp(0.0, 1.0);
    final gy = cy + 12 + p * 8;
    if (floorFade > 0) {
      canvas.drawLine(
        Offset(left + 20, gy),
        Offset(right - 20, gy),
        Paint()
          ..color = color.withValues(alpha: floorFade)
          ..strokeWidth = 1.2,
      );
    }
    if (rayFade > 0) {
      canvas.drawLine(
        Offset(left + 20, gy),
        Offset(left + 62, gy - 28.3),
        Paint()
          ..color = color.withValues(alpha: rayFade)
          ..strokeWidth = 1.2,
      );
    }
  }

  @override
  bool shouldRepaint(PlateMarkPainter oldDelegate) =>
      oldDelegate.progress != progress || oldDelegate.color != color;
}
