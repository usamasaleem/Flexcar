import 'dart:math' as math;

import 'package:flutter/widgets.dart';

import '../../theme/telemetry_theme.dart';
import '../onboarding_media.dart';

/// Pinned Carbon car stage used across screens 03→09.
///
/// Keeps the vehicle width constant (`342 pt` at 390 reference width) so the
/// photo→cutout lift has zero scale jump, and supports press-and-hold compare.
class TelemetryPlate extends StatelessWidget {
  const TelemetryPlate({
    super.key,
    required this.media,
    required this.height,
    required this.showPhotoOnly,
    required this.showCutout,
    required this.showEmptyPlate,
    required this.liftProgress,
    required this.keyAngle,
    required this.showRay,
    required this.rayOrange,
    required this.comparing,
    this.captionLeft,
    this.onTapPlate,
    this.onCompareChanged,
  });

  final OnboardingMedia media;
  final double height;
  final bool showPhotoOnly;
  final bool showCutout;
  final bool showEmptyPlate;

  /// 0.0 = as-shot photo covers plate; 1.0 = background clipped off.
  final double liftProgress;
  final double keyAngle;
  final bool showRay;
  final bool rayOrange;
  final bool comparing;
  final String? captionLeft;
  final VoidCallback? onTapPlate;
  final ValueChanged<bool>? onCompareChanged;

  @override
  Widget build(BuildContext context) {
    final t = TelemetryTheme.of(context);
    final lightFactor = (keyAngle / 90.0).clamp(0.0, 1.0);

    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: onTapPlate,
      onLongPressStart: onCompareChanged != null
          ? (_) => onCompareChanged!(true)
          : null,
      onLongPressEnd: onCompareChanged != null
          ? (_) => onCompareChanged!(false)
          : null,
      onLongPressCancel: onCompareChanged != null
          ? () => onCompareChanged!(false)
          : null,
      child: Container(
        height: height,
        width: double.infinity,
        decoration: BoxDecoration(color: t.carbon),
        clipBehavior: Clip.hardEdge,
        child: Stack(
          children: [
            // Floor surface
            if (!showPhotoOnly)
              Positioned(
                left: 0,
                right: 0,
                bottom: 0,
                height: (height * 0.16).clamp(40.0, 62.0),
                child: Container(
                  decoration: BoxDecoration(
                    color: showEmptyPlate ? t.carbon : t.floor,
                    border: Border(
                      top: BorderSide(color: t.graphite, width: 0.5),
                    ),
                  ),
                ),
              ),

            // Simulated key-light illumination gradient (replaced by real frames at E-07)
            if (showCutout && !comparing && lightFactor > 0.01)
              Positioned.fill(
                child: DecoratedBox(
                  decoration: BoxDecoration(
                    gradient: RadialGradient(
                      center: Alignment(-0.75 + lightFactor * 0.4, -0.7),
                      radius: 1.1,
                      colors: [
                        t.bone.withValues(alpha: 0.06 + lightFactor * 0.12),
                        const Color(0x00000000),
                      ],
                    ),
                  ),
                ),
              ),

            // Contact shadow under tyres
            if (showCutout && !comparing)
              Positioned(
                left: 34,
                right: 34,
                bottom: (height * 0.16).clamp(40.0, 62.0) - 3,
                height: 8,
                child: DecoratedBox(
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(999),
                    color: const Color(0xFF000000).withValues(alpha: 0.85),
                  ),
                ),
              ),

            // Cutout car (same horizontal padding 24 pt as photo stage)
            if (showCutout && !comparing)
              Positioned(
                left: 24,
                right: 24,
                bottom: (height * 0.16).clamp(40.0, 62.0) - 2,
                child: Image(
                  image: media.cutoutForAngle(keyAngle),
                  fit: BoxFit.contain,
                  filterQuality: FilterQuality.medium,
                ),
              ),

            // As-shot photo (used on 03, during lift clip transition, or hold-to-compare)
            if (showPhotoOnly || comparing || (showCutout && liftProgress < 1.0))
              Positioned.fill(
                child: ClipRect(
                  clipper: _BottomClipper(
                    visibleFraction: (showPhotoOnly || comparing)
                        ? 1.0
                        : (1.0 - liftProgress).clamp(0.0, 1.0),
                  ),
                  child: Padding(
                    padding: const EdgeInsets.fromLTRB(16, 18, 16, 18),
                    child: Image(
                      image: media.asShotPhoto,
                      fit: BoxFit.cover,
                    ),
                  ),
                ),
              ),

            // Angle ray indicator (left edge, D16 orange while dragging)
            if (showRay && !comparing && !showEmptyPlate)
              Positioned(
                left: 0,
                bottom: (height * 0.16).clamp(40.0, 62.0) + 18,
                child: CustomPaint(
                  size: const Size(56, 48),
                  painter: _KeyRayPainter(
                    angle: keyAngle,
                    color: rayOrange ? t.signalOrange : t.bone,
                  ),
                ),
              ),

            // Empty-plate label (screen 07 & 09)
            if (showEmptyPlate)
              Positioned(
                left: 16,
                top: 12,
                child: Text(
                  'NO ENTRIES · PLATE 00',
                  style: t.mono(size: 11, color: t.alloy),
                ),
              ),

            // Hold-to-compare caption / active tag
            if (comparing)
              Positioned(
                left: 16,
                bottom: 14,
                child: Container(
                  color: t.voidBlack,
                  padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                  child: Text(
                    'ORIGINAL · AS SHOT',
                    style: t.mono(size: 10, color: t.bone, weight: FontWeight.w500),
                  ),
                ),
              )
            else if (captionLeft != null)
              Positioned(
                left: 24,
                bottom: 14,
                child: Text(
                  captionLeft!.toUpperCase(),
                  style: t.mono(size: 10, color: t.alloy),
                ),
              ),

            // Four corner 4×4 pt registration ticks
            Positioned(top: 10, left: 10, child: _Tick(color: t.bone, outlined: showPhotoOnly || comparing)),
            Positioned(top: 10, right: 10, child: _Tick(color: t.bone, outlined: showPhotoOnly || comparing)),
            Positioned(bottom: 10, left: 10, child: _Tick(color: t.bone, outlined: showPhotoOnly || comparing)),
            Positioned(bottom: 10, right: 10, child: _Tick(color: t.bone, outlined: showPhotoOnly || comparing)),
          ],
        ),
      ),
    );
  }
}

class _Tick extends StatelessWidget {
  const _Tick({required this.color, required this.outlined});
  final Color color;
  final bool outlined;

  @override
  Widget build(BuildContext context) {
    return Container(
      width: 4,
      height: 4,
      decoration: BoxDecoration(
        color: color,
        border: outlined
            ? Border.all(color: const Color(0xFF050506), width: 0.8)
            : null,
      ),
    );
  }
}

class _BottomClipper extends CustomClipper<Rect> {
  const _BottomClipper({required this.visibleFraction});
  final double visibleFraction;

  @override
  Rect getClip(Size size) =>
      Rect.fromLTWH(0, 0, size.width, size.height * visibleFraction);

  @override
  bool shouldReclip(_BottomClipper oldClipper) =>
      oldClipper.visibleFraction != visibleFraction;
}

class _KeyRayPainter extends CustomPainter {
  const _KeyRayPainter({required this.angle, required this.color});
  final double angle;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final rad = angle.clamp(0, 90) * math.pi / 180.0;
    final origin = Offset(0, size.height);
    final end = Offset(math.cos(rad) * 44, size.height - math.sin(rad) * 44);
    final paint = Paint()
      ..color = color
      ..strokeWidth = 1.4;
    canvas.drawLine(origin, Offset(38, size.height), paint..color = color.withValues(alpha: 0.35));
    canvas.drawLine(origin, end, paint..color = color);
  }

  @override
  bool shouldRepaint(_KeyRayPainter oldDelegate) =>
      oldDelegate.angle != angle || oldDelegate.color != color;
}
