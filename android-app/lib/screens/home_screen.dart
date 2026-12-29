import 'package:flutter/material.dart';

import '../data/gallery_data.dart';
import '../theme/app_theme.dart';
import '../widgets/golden_flourish.dart';

/// Home tab matching the Stitch Home.html screen.
class HomeScreen extends StatelessWidget {
  const HomeScreen({
    super.key,
    required this.onNavigateTab,
    required this.onCallGallery,
  });

  final ValueChanged<int> onNavigateTab;
  final VoidCallback onCallGallery;

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 14, 16, 28),
      children: [
        // Atmospheric Hero Card with exact Stitch wordmark lockup
        Container(
          constraints: const BoxConstraints(minHeight: 330),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(18),
            border: Border.all(color: const Color(0x73D4AF37)),
          ),
          clipBehavior: Clip.antiAlias,
          child: Stack(
            alignment: Alignment.center,
            children: [
              Positioned.fill(
                child: Image.asset(
                  GalleryInfo.heroAsset,
                  fit: BoxFit.cover,
                ),
              ),
              Positioned.fill(
                child: DecoratedBox(
                  decoration: BoxDecoration(
                    gradient: LinearGradient(
                      begin: Alignment.topCenter,
                      end: Alignment.bottomCenter,
                      colors: [
                        const Color(0x8C14100C),
                        const Color(0x6614100C),
                        const Color(0xEB14100C),
                      ],
                    ),
                  ),
                ),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 26, 20, 24),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    const GoldenTreeWordmark(titleSize: 27, capSize: 34),
                    const SizedBox(height: 16),
                    const Text(
                      GalleryInfo.tagline,
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontFamily: 'serif',
                        fontStyle: FontStyle.italic,
                        fontSize: 17,
                        color: AppColors.goldHighlight,
                      ),
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'TIMELESS TREASURES',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontFamily: 'serif',
                        fontSize: 22,
                        fontWeight: FontWeight.w700,
                        letterSpacing: 1.0,
                        color: AppColors.ivory,
                      ),
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      '${GalleryInfo.shortAddress} • ${GalleryInfo.shortHours}',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontSize: 12.5,
                        color: AppColors.cream,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
        const SizedBox(height: 16),

        // Quick Action 2x2 Grid
        Row(
          children: [
            Expanded(
              child: _QuickActionTile(
                icon: Icons.diamond_outlined,
                label: 'Browse Finds',
                onTap: () => onNavigateTab(1),
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: _QuickActionTile(
                icon: Icons.photo_library_outlined,
                label: 'Gallery',
                onTap: () => onNavigateTab(2),
              ),
            ),
          ],
        ),
        const SizedBox(height: 12),
        Row(
          children: [
            Expanded(
              child: _QuickActionTile(
                icon: Icons.card_giftcard_outlined,
                label: 'Gift Pass',
                onTap: () => onNavigateTab(3),
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: _QuickActionTile(
                icon: Icons.phone_outlined,
                label: 'Call Gallery',
                onTap: onCallGallery,
              ),
            ),
          ],
        ),
        const SizedBox(height: 24),

        // Three Gallery Pillars
        const Text(
          'THREE GALLERY PILLARS',
          style: TextStyle(
            fontFamily: 'serif',
            fontSize: 15,
            fontWeight: FontWeight.w700,
            letterSpacing: 1.2,
            color: AppColors.gold,
          ),
        ),
        const SizedBox(height: 12),
        for (var i = 0; i < kGalleryPillars.length; i++) ...[
          _PillarCard(
            pillar: kGalleryPillars[i],
            onTap: () => onNavigateTab(1),
          ),
          if (i < kGalleryPillars.length - 1) const SizedBox(height: 12),
        ],
      ],
    );
  }
}

class _QuickActionTile extends StatelessWidget {
  const _QuickActionTile({
    required this.icon,
    required this.label,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.transparent,
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(12),
        child: Ink(
          padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 12),
          decoration: BoxDecoration(
            gradient: AppColors.cardGradient,
            borderRadius: BorderRadius.circular(12),
            border: Border.all(color: AppColors.goldSoft),
          ),
          child: Row(
            children: [
              Container(
                width: 36,
                height: 36,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: const Color(0x1AD4AF37),
                  border: Border.all(color: AppColors.goldSoft),
                ),
                child: Icon(icon, size: 17, color: AppColors.gold),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Text(
                  label,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: const TextStyle(
                    fontSize: 13.5,
                    fontWeight: FontWeight.w600,
                    color: AppColors.ivory,
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _PillarCard extends StatelessWidget {
  const _PillarCard({required this.pillar, required this.onTap});

  final PillarSpec pillar;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.transparent,
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(14),
        child: Ink(
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            gradient: AppColors.cardGradient,
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: AppColors.goldSoft),
          ),
          child: Row(
            children: [
              Container(
                width: 68,
                height: 68,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: AppColors.goldSoft),
                ),
                clipBehavior: Clip.antiAlias,
                child: Image.asset(pillar.assetPath, fit: BoxFit.cover),
              ),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      pillar.title,
                      style: const TextStyle(
                        fontFamily: 'serif',
                        fontSize: 15.5,
                        fontWeight: FontWeight.w700,
                        color: AppColors.gold,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      pillar.description,
                      style: const TextStyle(
                        fontSize: 12.5,
                        height: 1.35,
                        color: AppColors.cream,
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(width: 6),
              const Icon(
                Icons.chevron_right,
                color: AppColors.gold,
                size: 20,
              ),
            ],
          ),
        ),
      ),
    );
  }
}
