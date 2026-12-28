import 'package:flutter/material.dart';
import '../data/gallery_data.dart';
import '../theme/app_theme.dart';

/// Home tab mirroring the Golden Tree mobile experience:
/// Hero banner, 4 quick actions, and Three Gallery Pillars.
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
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 24),
      children: [
        _HeroCard(),
        const SizedBox(height: 14),
        _QuickActionsGrid(
          onBrowse: () => onNavigateTab(1),
          onGallery: () => onNavigateTab(2),
          onGifts: () => onNavigateTab(3),
          onCall: onCallGallery,
        ),
        const SizedBox(height: 20),
        const Text(
          'THREE GALLERY PILLARS',
          style: TextStyle(
            fontFamily: 'serif',
            fontSize: 13,
            fontWeight: FontWeight.w700,
            letterSpacing: 1.4,
            color: AppColors.gold,
          ),
        ),
        const SizedBox(height: 10),
        _PillarRow(
          assetPath: 'assets/images/sample-1-png.webp',
          title: 'Style & Sparkle',
          subtitle: 'Fine & Vintage Jewelry, Watches, Handbags, Silver & Brooches',
          onTap: () => onNavigateTab(1),
        ),
        const SizedBox(height: 10),
        _PillarRow(
          assetPath: 'assets/images/sample-2-png.webp',
          title: 'Home & Heritage',
          subtitle: 'Furniture, Lamps, Decor, Collectibles & Vintage Kitchenware',
          onTap: () => onNavigateTab(1),
        ),
        const SizedBox(height: 10),
        _PillarRow(
          assetPath: 'assets/images/sample-3-png.webp',
          title: 'Rare Finds',
          subtitle: 'Antiques, Curiosities, Porcelain, Fine China & One-of-a-Kind Pieces',
          onTap: () => onNavigateTab(1),
        ),
      ],
    );
  }
}

class _HeroCard extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return ClipRRect(
      borderRadius: BorderRadius.circular(16),
      child: Stack(
        children: [
          AspectRatio(
            aspectRatio: 16 / 10,
            child: Image.asset(
              GalleryInfo.heroAsset,
              fit: BoxFit.cover,
              width: double.infinity,
            ),
          ),
          Positioned.fill(
            child: DecoratedBox(
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: AppColors.goldSoft),
                gradient: const LinearGradient(
                  begin: Alignment.topCenter,
                  end: Alignment.bottomCenter,
                  colors: [
                    Color(0x1414100C),
                    Color(0x9914100C),
                    Color(0xEB14100C),
                  ],
                  stops: [0.0, 0.55, 1.0],
                ),
              ),
            ),
          ),
          const Positioned(
            left: 16,
            right: 16,
            bottom: 14,
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  GalleryInfo.tagline,
                  style: TextStyle(
                    fontFamily: 'serif',
                    fontStyle: FontStyle.italic,
                    fontSize: 15,
                    color: AppColors.gold,
                  ),
                ),
                SizedBox(height: 2),
                Text(
                  'Timeless Treasures',
                  style: TextStyle(
                    fontFamily: 'serif',
                    fontSize: 22,
                    fontWeight: FontWeight.w700,
                    color: AppColors.cream,
                  ),
                ),
                SizedBox(height: 4),
                Text(
                  '${GalleryInfo.shortAddress} • ${GalleryInfo.shortHours}',
                  style: TextStyle(
                    fontSize: 12.5,
                    color: AppColors.mutedCream,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class _QuickActionsGrid extends StatelessWidget {
  const _QuickActionsGrid({
    required this.onBrowse,
    required this.onGallery,
    required this.onGifts,
    required this.onCall,
  });

  final VoidCallback onBrowse;
  final VoidCallback onGallery;
  final VoidCallback onGifts;
  final VoidCallback onCall;

  @override
  Widget build(BuildContext context) {
    final actions = [
      (Icons.diamond_outlined, 'Browse Finds', onBrowse),
      (Icons.photo_library_outlined, 'Gallery', onGallery),
      (Icons.card_giftcard_outlined, 'Gift Pass', onGifts),
      (Icons.phone_outlined, 'Call Gallery', onCall),
    ];

    return Row(
      children: [
        for (var i = 0; i < actions.length; i++) ...[
          if (i > 0) const SizedBox(width: 8),
          Expanded(
            child: Material(
              color: AppColors.surface,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(12),
                side: const BorderSide(color: AppColors.goldSoft),
              ),
              child: InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: actions[i].$3,
                child: Padding(
                  padding: const EdgeInsets.symmetric(
                    vertical: 12,
                    horizontal: 4,
                  ),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Icon(actions[i].$1, color: AppColors.gold, size: 20),
                      const SizedBox(height: 6),
                      Text(
                        actions[i].$2,
                        textAlign: TextAlign.center,
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                        style: const TextStyle(
                          fontSize: 11.5,
                          fontWeight: FontWeight.w600,
                          color: AppColors.cream,
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ),
        ],
      ],
    );
  }
}

class _PillarRow extends StatelessWidget {
  const _PillarRow({
    required this.assetPath,
    required this.title,
    required this.subtitle,
    required this.onTap,
  });

  final String assetPath;
  final String title;
  final String subtitle;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: AppColors.surface,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(14),
        side: const BorderSide(color: AppColors.goldSoft),
      ),
      child: InkWell(
        borderRadius: BorderRadius.circular(14),
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(10),
          child: Row(
            children: [
              ClipRRect(
                borderRadius: BorderRadius.circular(10),
                child: Image.asset(
                  assetPath,
                  width: 68,
                  height: 68,
                  fit: BoxFit.cover,
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      title,
                      style: const TextStyle(
                        fontFamily: 'serif',
                        fontSize: 15,
                        fontWeight: FontWeight.w700,
                        color: AppColors.gold,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      subtitle,
                      style: const TextStyle(
                        fontSize: 12.5,
                        height: 1.35,
                        color: AppColors.mutedCream,
                      ),
                    ),
                  ],
                ),
              ),
              const Icon(Icons.chevron_right, color: AppColors.goldSoft),
            ],
          ),
        ),
      ),
    );
  }
}
