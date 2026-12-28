import 'package:flutter/material.dart';
import '../data/gallery_data.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';

/// Gifts tab with interactive 9-stamp Collector's Club tracker,
/// Digital Gift Card & Loyalty Card previews, and the Mobile App QR pass.
class GiftsScreen extends StatelessWidget {
  const GiftsScreen({super.key, required this.appState});

  final AppState appState;

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: appState,
      builder: (context, _) {
        return ListView(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 24),
          children: [
            _CollectorsClubCard(appState: appState),
            const SizedBox(height: 14),
            _ArtworkCard(
              title: 'Digital Gift Card',
              assetPath: GalleryInfo.giftCardAsset,
            ),
            const SizedBox(height: 14),
            _ArtworkCard(
              title: "Collector's Loyalty Punch Card",
              assetPath: GalleryInfo.loyaltyCardAsset,
            ),
            const SizedBox(height: 14),
            Container(
              padding: const EdgeInsets.all(18),
              decoration: BoxDecoration(
                color: AppColors.surface,
                borderRadius: BorderRadius.circular(14),
                border: Border.all(color: AppColors.goldSoft),
              ),
              child: Column(
                children: [
                  const Text(
                    'Gallery Gift & App Pass',
                    style: TextStyle(
                      fontFamily: 'serif',
                      fontSize: 17,
                      fontWeight: FontWeight.w700,
                      color: AppColors.gold,
                    ),
                  ),
                  const SizedBox(height: 8),
                  const Text(
                    'Show this QR code at checkout in Gladwin to share the app or redeem in-store gift & loyalty perks.',
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontSize: 13,
                      height: 1.4,
                      color: AppColors.mutedCream,
                    ),
                  ),
                  const SizedBox(height: 14),
                  ClipRRect(
                    borderRadius: BorderRadius.circular(12),
                    child: Image.asset(
                      GalleryInfo.qrPassAsset,
                      width: 170,
                      height: 170,
                      fit: BoxFit.contain,
                    ),
                  ),
                ],
              ),
            ),
          ],
        );
      },
    );
  }
}

class _CollectorsClubCard extends StatelessWidget {
  const _CollectorsClubCard({required this.appState});

  final AppState appState;

  @override
  Widget build(BuildContext context) {
    final unlocked = appState.isUnlocked;
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: AppColors.surface,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(
          color: unlocked ? AppColors.gold : AppColors.goldSoft,
          width: unlocked ? 1.5 : 1,
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                decoration: BoxDecoration(
                  color: const Color(0x24D4AF37),
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: AppColors.goldSoft),
                ),
                child: const Text(
                  "COLLECTOR'S CLUB",
                  style: TextStyle(
                    fontSize: 10.5,
                    fontWeight: FontWeight.w700,
                    letterSpacing: 1.1,
                    color: AppColors.gold,
                  ),
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: Text(
                  unlocked
                      ? 'Benefit Unlocked ✓'
                      : '${appState.stampCount} / ${AppState.maxStamps} Stamps',
                  textAlign: TextAlign.right,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: TextStyle(
                    fontSize: 12.5,
                    fontWeight: FontWeight.w700,
                    color: unlocked ? AppColors.success : AppColors.gold,
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          const Text(
            'Collect 9 stamps on \$25+ in-store visits, enjoy 15% OFF your 10th treasure.',
            style: TextStyle(
              fontSize: 13.5,
              height: 1.4,
              color: AppColors.cream,
            ),
          ),
          const SizedBox(height: 14),
          Wrap(
            spacing: 8,
            runSpacing: 8,
            children: List.generate(AppState.maxStamps, (index) {
              final filled = index < appState.stampCount;
              return InkWell(
                key: Key('stamp_$index'),
                onTap: () => appState.toggleStamp(index),
                borderRadius: BorderRadius.circular(22),
                child: AnimatedContainer(
                  duration: const Duration(milliseconds: 180),
                  width: 36,
                  height: 36,
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    shape: BoxShape.circle,
                    color: filled ? AppColors.gold : AppColors.surfaceElevated,
                    border: Border.all(
                      color: filled ? AppColors.gold : AppColors.goldSoft,
                    ),
                  ),
                  child: filled
                      ? const Icon(
                          Icons.check,
                          size: 18,
                          color: AppColors.background,
                        )
                      : Text(
                          '${index + 1}',
                          style: const TextStyle(
                            fontSize: 12,
                            fontWeight: FontWeight.w600,
                            color: AppColors.mutedCream,
                          ),
                        ),
                ),
              );
            }),
          ),
          if (appState.stampCount > 0) ...[
            const SizedBox(height: 10),
            Align(
              alignment: Alignment.centerRight,
              child: TextButton(
                onPressed: appState.resetStamps,
                style: TextButton.styleFrom(
                  foregroundColor: AppColors.mutedCream,
                  padding: const EdgeInsets.symmetric(horizontal: 10),
                ),
                child: const Text(
                  'Reset Card',
                  style: TextStyle(fontSize: 12),
                ),
              ),
            ),
          ],
        ],
      ),
    );
  }
}

class _ArtworkCard extends StatelessWidget {
  const _ArtworkCard({required this.title, required this.assetPath});

  final String title;
  final String assetPath;

  @override
  Widget build(BuildContext context) {
    return Container(
      decoration: BoxDecoration(
        color: AppColors.surface,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: AppColors.goldSoft),
      ),
      clipBehavior: Clip.antiAlias,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Image.asset(
            assetPath,
            width: double.infinity,
            fit: BoxFit.cover,
          ),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
            child: Text(
              title,
              style: const TextStyle(
                fontFamily: 'serif',
                fontSize: 13.5,
                fontWeight: FontWeight.w600,
                color: AppColors.cream,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
