import 'package:flutter/widgets.dart';

import '../../theme/telemetry_theme.dart';

/// Approved D10–D12 full-width two-cell square-cornered Title Block button
/// (56 pt height, pinned bone registration ticks, bone action cell).
class TitleBlockButton extends StatelessWidget {
  const TitleBlockButton({
    super.key,
    required this.dataLabel,
    this.dataValue,
    this.dataTrailing,
    required this.actionLabel,
    this.actionSuffix = '→',
    required this.onTap,
    this.dataFlex = 58,
    this.actionFlex = 42,
  });

  final String dataLabel;
  final String? dataValue;
  final String? dataTrailing;
  final String actionLabel;
  final String actionSuffix;
  final VoidCallback? onTap;
  final int dataFlex;
  final int actionFlex;

  @override
  Widget build(BuildContext context) {
    final t = TelemetryTheme.of(context);
    return Semantics(
      button: true,
      label: actionLabel,
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTap: onTap,
        child: Stack(
          clipBehavior: Clip.none,
          children: [
            Container(
              height: 56,
              decoration: BoxDecoration(
                color: t.voidBlack,
                border: Border.all(color: t.bone, width: 0.75),
              ),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Expanded(
                    flex: dataFlex,
                    child: Center(
                      child: Padding(
                        padding: const EdgeInsets.symmetric(horizontal: 10),
                        child: FittedBox(
                          fit: BoxFit.scaleDown,
                          child: Text.rich(
                            TextSpan(
                              children: [
                                TextSpan(
                                  text: dataLabel.toUpperCase(),
                                  style: t.mono(
                                    size: 10,
                                    color: t.alloy,
                                    letterSpacing: 0.14,
                                  ),
                                ),
                                if (dataValue != null) ...[
                                  const TextSpan(text: ' '),
                                  TextSpan(
                                    text: dataValue!.toUpperCase(),
                                    style: t.mono(
                                      size: 10,
                                      color: t.bone,
                                      weight: FontWeight.w500,
                                      letterSpacing: 0.14,
                                    ),
                                  ),
                                ],
                                if (dataTrailing != null)
                                  TextSpan(
                                    text: ' ${dataTrailing!.toUpperCase()}',
                                    style: t.mono(
                                      size: 10,
                                      color: t.alloy,
                                      letterSpacing: 0.14,
                                    ),
                                  ),
                              ],
                            ),
                            maxLines: 1,
                          ),
                        ),
                      ),
                    ),
                  ),
                  Expanded(
                    flex: actionFlex,
                    child: Container(
                      color: t.bone,
                      padding: const EdgeInsets.symmetric(horizontal: 10),
                      child: Center(
                        child: FittedBox(
                          fit: BoxFit.scaleDown,
                          child: Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              Text(
                                actionLabel.toUpperCase(),
                                style: t.display(
                                  size: 22,
                                  color: t.voidBlack,
                                  height: 1.0,
                                  letterSpacing: 0.02,
                                ),
                              ),
                              if (actionSuffix.isNotEmpty) ...[
                                const SizedBox(width: 8),
                                Text(
                                  actionSuffix,
                                  style: t.sans(
                                    size: 18,
                                    color: t.voidBlack,
                                    height: 1.0,
                                  ),
                                ),
                              ],
                            ],
                          ),
                        ),
                      ),
                    ),
                  ),
                ],
              ),
            ),
            // Square corner ticks (top-left & bottom-right)
            Positioned(
              top: -2.5,
              left: -2.5,
              child: Container(width: 5, height: 5, color: t.bone),
            ),
            Positioned(
              bottom: -2.5,
              right: -2.5,
              child: Container(width: 5, height: 5, color: t.bone),
            ),
          ],
        ),
      ),
    );
  }
}
