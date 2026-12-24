import 'dart:async';

import 'package:flutter/services.dart';
import 'package:flutter/widgets.dart';

import '../theme/telemetry_theme.dart';
import 'onboarding_controller.dart';
import 'onboarding_media.dart';
import 'widgets/key_light_ruler.dart';
import 'widgets/plate_mark_painter.dart';
import 'widgets/studio_ledger_stub.dart';
import 'widgets/telemetry_plate.dart';
import 'widgets/telemetry_rail.dart';
import 'widgets/title_block_button.dart';

/// Single-stage D18 one-take onboarding screen (01 → 10).
///
/// Built with 100% custom Telemetry widgets on top of `WidgetsApp` (no Material
/// widgets or routes inside the take). Respects `MediaQuery.disableAnimations`.
class OnboardingFlowScreen extends StatefulWidget {
  const OnboardingFlowScreen({
    super.key,
    required this.controller,
    this.media = const BundledOnboardingMedia(),
    this.onNewEntry,
    this.autoStartIdent = true,
    this.isReturningLaunch = false,
  });

  final OnboardingController controller;
  final OnboardingMedia media;
  final VoidCallback? onNewEntry;
  final bool autoStartIdent;
  final bool isReturningLaunch;

  @override
  State<OnboardingFlowScreen> createState() => _OnboardingFlowScreenState();
}

class _OnboardingFlowScreenState extends State<OnboardingFlowScreen>
    with TickerProviderStateMixin {
  late final AnimationController _identAnim;
  late final AnimationController _liftAnim;
  late final AnimationController _lightAnim;
  Timer? _autoSettleTimer;
  double _lightTweenStart = 0;

  @override
  void initState() {
    super.initState();
    widget.controller.onTickHaptic = HapticFeedback.selectionClick;
    widget.controller.addListener(_onControllerChanged);

    _identAnim = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 640),
    )..addStatusListener((status) {
        if (status == AnimationStatus.completed &&
            widget.controller.step == OnboardingStep.launch) {
          widget.controller.enterStep(OnboardingStep.photo);
        }
      });

    _liftAnim = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 640),
      value: widget.controller.step.index >= OnboardingStep.cutout.index
          ? 1.0
          : 0.0,
    );

    _lightAnim = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 900),
    )..addListener(() {
        final t = Curves.easeOutCubic.transform(_lightAnim.value);
        final angle =
            _lightTweenStart + (OnboardingController.targetAngle - _lightTweenStart) * t;
        widget.controller.setKeyAngle(angle, dragging: _lightAnim.value < 1.0);
      });

    if (widget.isReturningLaunch) {
      widget.controller.enterStep(OnboardingStep.returning);
    } else if (widget.autoStartIdent &&
        widget.controller.step == OnboardingStep.launch) {
      WidgetsBinding.instance.addPostFrameCallback((_) {
        if (!mounted) return;
        final reduced = MediaQuery.maybeDisableAnimationsOf(context) ?? false;
        if (reduced) {
          widget.controller.enterStep(OnboardingStep.photo);
        } else {
          _identAnim.forward();
        }
      });
    }
  }

  void _onControllerChanged() {
    if (widget.controller.step == OnboardingStep.next) {
      _autoSettleTimer?.cancel();
      _autoSettleTimer = Timer(const Duration(milliseconds: 600), () {
        if (mounted && widget.controller.step == OnboardingStep.next) {
          widget.controller.enterStep(OnboardingStep.studio);
          widget.controller.completeOnboarding();
        }
      });
    } else {
      _autoSettleTimer?.cancel();
    }
    if (mounted) setState(() {});
  }

  @override
  void dispose() {
    _autoSettleTimer?.cancel();
    widget.controller.removeListener(_onControllerChanged);
    widget.controller.onTickHaptic = null;
    _identAnim.dispose();
    _liftAnim.dispose();
    _lightAnim.dispose();
    super.dispose();
  }

  void _handleAdvance() {
    _autoSettleTimer?.cancel();
    final reduced = MediaQuery.maybeDisableAnimationsOf(context) ?? false;
    final step = widget.controller.step;
    if (step == OnboardingStep.launch) {
      _identAnim.stop();
      widget.controller.enterStep(OnboardingStep.photo);
      return;
    }
    if (step == OnboardingStep.photo) {
      widget.controller.enterStep(OnboardingStep.cutout);
      if (reduced) {
        _liftAnim.value = 1.0;
      } else {
        _liftAnim.forward(from: 0.0);
      }
      return;
    }
    if (step == OnboardingStep.cutout || step == OnboardingStep.dragging) {
      if (reduced) {
        widget.controller.setKeyAngle(
          OnboardingController.targetAngle,
          dragging: false,
        );
      } else {
        _lightTweenStart = widget.controller.keyAngle;
        _lightAnim.forward(from: 0.0);
      }
      return;
    }
    widget.controller.advance();
  }

  void _handleSkip() {
    _autoSettleTimer?.cancel();
    _identAnim.stop();
    _liftAnim.stop();
    _lightAnim.stop();
    widget.controller.skip();
  }

  @override
  Widget build(BuildContext context) {
    final t = TelemetryTheme.of(context);
    final step = widget.controller.step;

    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (didPop) return;
        _autoSettleTimer?.cancel();
        widget.controller.goBack();
      },
      child: ColoredBox(
        color: t.voidBlack,
        child: switch (step) {
          OnboardingStep.studio => StudioLedgerStub(
              media: widget.media,
              isReturning: false,
              onNewEntry: widget.onNewEntry,
            ),
          OnboardingStep.returning => StudioLedgerStub(
              media: widget.media,
              isReturning: true,
              onNewEntry: widget.onNewEntry,
            ),
          OnboardingStep.launch => _buildLaunchIdent(t),
          _ => _buildTakeStage(t, step),
        },
      ),
    );
  }

  Widget _buildLaunchIdent(TelemetryThemeData t) {
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTap: _handleAdvance,
      child: AnimatedBuilder(
        animation: _identAnim,
        builder: (context, _) {
          final p = _identAnim.value;
          final reveal = ((p - 0.5) / 0.5).clamp(0.0, 1.0);
          return Stack(
            fit: StackFit.expand,
            children: [
              // Emerging 03 photo frame during last half of ident
              if (reveal > 0)
                Opacity(
                  opacity: reveal,
                  child: _buildTakeStage(t, OnboardingStep.photo),
                ),
              // Expanding corner mark painter
              IgnorePointer(
                child: CustomPaint(
                  painter: PlateMarkPainter(
                    progress: p,
                    color: t.bone,
                  ),
                ),
              ),
              // Bottom brand caption
              Positioned(
                left: 0,
                right: 0,
                bottom: 48,
                child: Opacity(
                  opacity: (1 - p * 1.4).clamp(0.0, 1.0),
                  child: Center(
                    child: Text(
                      'CAR STUDIO',
                      style: t.mono(size: 11, color: t.bone, letterSpacing: 0.24),
                    ),
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }

  Widget _buildTakeStage(TelemetryThemeData t, OnboardingStep step) {
    final c = widget.controller;
    final showRuler = step == OnboardingStep.cutout ||
        step == OnboardingStep.dragging ||
        step == OnboardingStep.lit;

    final railLabel = switch (step) {
      OnboardingStep.photo => 'AS SHOT',
      OnboardingStep.cutout => 'CUTOUT',
      OnboardingStep.dragging => 'LIGHT',
      OnboardingStep.lit => 'STUDIO',
      OnboardingStep.next => '0000',
      _ => 'STUDIO',
    };

    final (dataLabel, dataVal, dataTrail, actionLabel, actionSuffix) =
        switch (step) {
      OnboardingStep.photo => (
          'ENTRY',
          '0001',
          '· AS SHOT',
          'CUT IT OUT',
          '→',
        ),
      OnboardingStep.cutout => (
          'KEY',
          'OFF',
          '· TARGET 34°',
          'LIGHT IT',
          '→',
        ),
      OnboardingStep.dragging => (
          'KEY',
          '${c.keyAngle.round()}°',
          '· TARGET 34°',
          'LIGHT IT',
          '→',
        ),
      OnboardingStep.lit => (
          'KEY',
          '${c.keyAngle.round()}°',
          '· SET',
          'YOUR CAR',
          '→',
        ),
      OnboardingStep.next => (
          'NEXT ·',
          '0001',
          null,
          'NEW ENTRY',
          '+',
        ),
      _ => ('ENTRY', '0001', null, 'NEXT', '→'),
    };

    return SafeArea(
      child: LayoutBuilder(
        builder: (context, constraints) {
          final plateHeight =
              (constraints.maxHeight * 0.45).clamp(240.0, 384.0);
          return Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              // Top bar (44 pt touch target for SKIP)
              SizedBox(
                height: 44,
                child: Padding(
                  padding: const EdgeInsets.only(left: 16, right: 6),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text('CAR STUDIO', style: t.mono(size: 11, color: t.alloy)),
                      if (c.canSkip)
                        Semantics(
                          button: true,
                          label: 'Skip onboarding',
                          child: GestureDetector(
                            behavior: HitTestBehavior.opaque,
                            onTap: _handleSkip,
                            child: SizedBox(
                              height: 44,
                              child: Padding(
                                padding:
                                    const EdgeInsets.symmetric(horizontal: 10),
                                child: Center(
                                  child: Text(
                                    'SKIP',
                                    style: t.mono(
                                      size: 11,
                                      color: t.bone,
                                      weight: FontWeight.w500,
                                    ),
                                  ),
                                ),
                              ),
                            ),
                          ),
                        ),
                    ],
                  ),
                ),
              ),

              // Hairline telemetry rail
              TelemetryRail(
                label: railLabel,
                sceneValue: step == OnboardingStep.photo ? null : '5600K',
                shadowValue: step == OnboardingStep.photo ? null : '64',
                lightValue: step == OnboardingStep.dragging ||
                        step == OnboardingStep.lit
                    ? '${c.keyAngle.round()}°'
                    : null,
                isEmpty: step == OnboardingStep.next,
              ),

              // Pinned car plate
              AnimatedBuilder(
                animation: _liftAnim,
                builder: (context, _) => TelemetryPlate(
                  media: widget.media,
                  height: plateHeight,
                  showPhotoOnly: step == OnboardingStep.photo,
                  showCutout: showRuler,
                  showEmptyPlate: step == OnboardingStep.next,
                  liftProgress: step == OnboardingStep.cutout
                      ? _liftAnim.value
                      : 1.0,
                  keyAngle: c.keyAngle,
                  showRay: step == OnboardingStep.dragging ||
                      step == OnboardingStep.lit,
                  rayOrange: c.showOrange,
                  comparing: c.isComparing,
                  captionLeft:
                      step == OnboardingStep.cutout ? 'HOLD · AS SHOT' : null,
                  onTapPlate: _handleAdvance,
                  onCompareChanged:
                      c.canCompare ? c.setComparing : null,
                ),
              ),

              // Headline + hero word / degree readout
              Expanded(
                child: GestureDetector(
                  behavior: HitTestBehavior.opaque,
                  onTap: () => _autoSettleTimer?.cancel(),
                  child: Padding(
                    padding: const EdgeInsets.fromLTRB(16, 14, 16, 0),
                    child: _buildCopyAndReadout(t, step),
                  ),
                ),
              ),

              // Key-light ruler (y 636–684 equivalent)
              if (showRuler) ...[
                KeyLightRuler(
                  angle: c.keyAngle,
                  showOrange: c.showOrange,
                  onChanged: (a) {
                    _lightAnim.stop();
                    c.setKeyAngle(a, dragging: true);
                  },
                  onDragEnd: c.releaseKeyDrag,
                ),
                const SizedBox(height: 8),
              ],

              // Pinned full-width Title Block button
              Padding(
                padding: const EdgeInsets.fromLTRB(16, 0, 16, 18),
                child: TitleBlockButton(
                  dataLabel: dataLabel,
                  dataValue: dataVal,
                  dataTrailing: dataTrail,
                  actionLabel: actionLabel,
                  actionSuffix: actionSuffix,
                  onTap: _handleAdvance,
                ),
              ),
            ],
          );
        },
      ),
    );
  }

  Widget _buildCopyAndReadout(TelemetryThemeData t, OnboardingStep step) {
    final c = widget.controller;
    return switch (step) {
      OnboardingStep.photo => Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('ONE PHOTO.', style: t.display(size: 42, color: t.bone)),
            Text('AS YOU SHOT IT.', style: t.display(size: 42, color: t.alloy)),
          ],
        ),
      OnboardingStep.cutout => Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text.rich(
              TextSpan(
                children: [
                  TextSpan(
                    text: 'BACKGROUND. ',
                    style: t.display(size: 28, color: t.bone),
                  ),
                  TextSpan(
                    text: 'REMOVED.',
                    style: t.display(size: 28, color: t.alloy),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 4),
            Flexible(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                alignment: Alignment.topLeft,
                child: Text(
                  'AUTO',
                  style: t.display(size: 96, color: t.bone, height: 0.92),
                ),
              ),
            ),
          ],
        ),
      OnboardingStep.dragging => Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text.rich(
              TextSpan(
                children: [
                  TextSpan(
                    text: 'KEY LIGHT. ',
                    style: t.display(size: 28, color: t.bone),
                  ),
                  TextSpan(
                    text: 'ELEVATION.',
                    style: t.display(size: 28, color: t.alloy),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 4),
            Flexible(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                alignment: Alignment.topLeft,
                child: Text(
                  '${c.keyAngle.round()}°',
                  style: t.numeral(size: 92, color: t.bone, height: 0.92),
                ),
              ),
            ),
          ],
        ),
      OnboardingStep.lit => Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text.rich(
              TextSpan(
                children: [
                  TextSpan(
                    text: 'EDITING IS ',
                    style: t.display(size: 28, color: t.alloy),
                  ),
                  TextSpan(
                    text: 'CALIBRATION.',
                    style: t.display(size: 28, color: t.bone),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 4),
            Flexible(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                alignment: Alignment.topLeft,
                child: Text(
                  '${c.keyAngle.round()}°',
                  style: t.numeral(size: 92, color: t.bone, height: 0.92),
                ),
              ),
            ),
          ],
        ),
      OnboardingStep.next => Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('YOUR CAR', style: t.display(size: 42, color: t.bone)),
            Text('IS NEXT.', style: t.display(size: 42, color: t.alloy)),
          ],
        ),
      _ => const SizedBox.shrink(),
    };
  }
}
