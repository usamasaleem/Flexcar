import 'package:flutter/widgets.dart';

import '../../theme/telemetry_theme.dart';
import '../onboarding_media.dart';
import 'telemetry_plate.dart';
import 'telemetry_rail.dart';
import 'title_block_button.dart';

/// Screen 09 (Empty Studio ST-01) and Screen 10 (Returning populated Studio stub).
class StudioLedgerStub extends StatelessWidget {
  const StudioLedgerStub({
    super.key,
    required this.media,
    required this.isReturning,
    this.onNewEntry,
  });

  final OnboardingMedia media;
  final bool isReturning;
  final VoidCallback? onNewEntry;

  @override
  Widget build(BuildContext context) {
    final t = TelemetryTheme.of(context);
    return Container(
      color: t.voidBlack,
      child: SafeArea(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // Masthead
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.end,
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Flexible(
                    child: FittedBox(
                      fit: BoxFit.scaleDown,
                      alignment: Alignment.bottomLeft,
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text('STUDIO', style: t.display(size: 50, color: t.bone)),
                          Text('LEDGER', style: t.display(size: 50, color: t.alloy)),
                        ],
                      ),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.end,
                    children: [
                      Text(
                        isReturning ? '42' : '00',
                        style: t.numeral(size: 32, color: t.bone),
                      ),
                      Text(
                        isReturning ? 'entries · Dec' : 'entries',
                        style: t.sans(size: 12, color: t.alloy),
                      ),
                    ],
                  ),
                ],
              ),
            ),

            // Rail
            if (isReturning)
              const TelemetryRail(
                label: '0042',
                sceneValue: '5600K',
                shadowValue: '64',
                lightValue: '34°',
                reflectionValue: '12',
              )
            else
              const TelemetryRail(label: '0000', isEmpty: true),

            // Plate
            TelemetryPlate(
              media: media,
              height: isReturning ? 240 : 256,
              showPhotoOnly: false,
              showCutout: isReturning,
              showEmptyPlate: !isReturning,
              liftProgress: 1.0,
              keyAngle: isReturning ? 34 : 0,
              showRay: false,
              rayOrange: false,
              comparing: false,
            ),

            // Entry block / empty prompt
            Expanded(
              child: Padding(
                padding: const EdgeInsets.fromLTRB(16, 14, 16, 0),
                child: isReturning
                    ? _ReturningLogList(theme: t, media: media)
                    : _EmptyFirstEntry(theme: t),
              ),
            ),

            // Full-width Title Block button
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 8, 16, 12),
              child: TitleBlockButton(
                dataLabel: 'NEXT ·',
                dataValue: isReturning ? '0043' : '0001',
                actionLabel: 'NEW ENTRY',
                actionSuffix: '+',
                onTap: onNewEntry,
              ),
            ),

            // Bottom Index (01 Studio / 02 Edit / 03 Scenes)
            _BottomIndex(theme: t, editEnabled: isReturning),
          ],
        ),
      ),
    );
  }
}

class _EmptyFirstEntry extends StatelessWidget {
  const _EmptyFirstEntry({required this.theme});
  final TelemetryThemeData theme;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          crossAxisAlignment: CrossAxisAlignment.end,
          children: [
            Flexible(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                alignment: Alignment.bottomLeft,
                child: Text(
                  '0001',
                  style: theme.numeral(size: 56, color: theme.graphite),
                ),
              ),
            ),
            const SizedBox(width: 12),
            Padding(
              padding: const EdgeInsets.only(bottom: 8),
              child: Text(
                'YOUR FIRST ENTRY',
                style: theme.mono(size: 11, color: theme.alloy),
              ),
            ),
          ],
        ),
        const SizedBox(height: 12),
        Container(
          padding: const EdgeInsets.only(top: 14),
          decoration: BoxDecoration(
            border: Border(
              top: BorderSide(color: theme.graphite, width: 0.5),
            ),
          ),
          child: Text.rich(
            TextSpan(
              children: [
                TextSpan(
                  text: 'Photograph a car. ',
                  style: theme.sans(size: 15, color: theme.bone),
                ),
                TextSpan(
                  text: 'We do the studio.',
                  style: theme.sans(size: 15, color: theme.alloy),
                ),
              ],
            ),
          ),
        ),
      ],
    );
  }
}

class _ReturningLogList extends StatelessWidget {
  const _ReturningLogList({required this.theme, required this.media});
  final TelemetryThemeData theme;
  final OnboardingMedia media;

  @override
  Widget build(BuildContext context) {
    final rows = [
      ('0041', 'Coupe · front ¾', 'SALT FLAT · 3 EDITS', 'Dec 14'),
      ('0040', 'Hatch · profile', 'CONCRETE · 7 EDITS', 'Dec 12'),
      ('0039', 'Tourer · profile', 'DUSK · EXPORTED', 'Dec 09'),
    ];
    return SingleChildScrollView(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              Flexible(
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  alignment: Alignment.bottomLeft,
                  child: Text('0042', style: theme.numeral(size: 50, color: theme.bone)),
                ),
              ),
              const SizedBox(width: 8),
              Column(
                crossAxisAlignment: CrossAxisAlignment.end,
                children: [
                  Text(
                    'IN PROGRESS',
                    style: theme.mono(
                      size: 11,
                      color: theme.bone,
                      weight: FontWeight.w500,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    'SEDAN · STUDIO 04',
                    style: theme.mono(size: 9.5, color: theme.alloy),
                  ),
                ],
              ),
            ],
          ),
          const SizedBox(height: 8),
          for (final row in rows)
            Container(
              padding: const EdgeInsets.symmetric(vertical: 8),
              decoration: BoxDecoration(
                border: Border(
                  top: BorderSide(color: theme.graphite, width: 0.5),
                ),
              ),
              child: Row(
                children: [
                  SizedBox(
                    width: 44,
                    child: Text(row.$1, style: theme.numeral(size: 18, color: theme.alloy)),
                  ),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(row.$2, style: theme.sans(size: 13, color: theme.bone)),
                        Text(row.$3, style: theme.mono(size: 9, color: theme.alloy)),
                      ],
                    ),
                  ),
                  Text(row.$4, style: theme.sans(size: 11, color: theme.alloy)),
                  const SizedBox(width: 8),
                  Container(
                    width: 48,
                    height: 28,
                    color: theme.carbon,
                    child: Image(image: media.returningSideCar, fit: BoxFit.contain),
                  ),
                ],
              ),
            ),
        ],
      ),
    );
  }
}

class _BottomIndex extends StatelessWidget {
  const _BottomIndex({required this.theme, required this.editEnabled});
  final TelemetryThemeData theme;
  final bool editEnabled;

  @override
  Widget build(BuildContext context) {
    Widget tab(String numLabel, String label, {bool active = false, bool enabled = true}) {
      final fg = active
          ? theme.bone
          : enabled
              ? theme.alloy
              : theme.graphite;
      return Expanded(
        child: Container(
          height: 58,
          padding: const EdgeInsets.fromLTRB(16, 10, 12, 0),
          decoration: BoxDecoration(
            color: theme.voidBlack,
            border: Border(
              top: BorderSide(
                color: active ? theme.bone : theme.graphite,
                width: active ? 2 : 0.5,
              ),
              right: BorderSide(color: theme.graphite, width: 0.5),
            ),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(numLabel, style: theme.numeral(size: 20, color: fg)),
              const SizedBox(height: 2),
              Text(label, style: theme.sans(size: 11.5, color: fg)),
            ],
          ),
        ),
      );
    }

    return Row(
      children: [
        tab('01', 'Studio', active: true),
        tab('02', 'Edit', enabled: editEnabled),
        tab('03', 'Scenes', enabled: editEnabled),
      ],
    );
  }
}
