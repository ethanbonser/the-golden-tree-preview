import 'package:flutter/material.dart';

import '../data/gallery_data.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';

/// Collector's Club & Keepsake Gifting tab matching Stitch GiftsAndLoyalty.html.
class GiftsScreen extends StatelessWidget {
  const GiftsScreen({super.key, required this.appState});

  final AppState appState;

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: appState,
      builder: (_, _) {
        final stamps = appState.stampCount;
        final unlocked = appState.isUnlocked;

        return ListView(
          padding: const EdgeInsets.fromLTRB(16, 16, 16, 28),
          children: [
            // Collector's Club Banner Card
            Container(
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                gradient: AppColors.cardGradient,
                borderRadius: BorderRadius.circular(18),
                border: Border.all(color: const Color(0x73D4AF37)),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Container(
                              padding: const EdgeInsets.symmetric(
                                horizontal: 11,
                                vertical: 4,
                              ),
                              decoration: BoxDecoration(
                                gradient: AppColors.goldGradient,
                                borderRadius: BorderRadius.circular(20),
                              ),
                              child: const Text(
                                "COLLECTOR'S CLUB",
                                style: TextStyle(
                                  fontSize: 10.5,
                                  fontWeight: FontWeight.w800,
                                  letterSpacing: 0.7,
                                  color: AppColors.background,
                                ),
                              ),
                            ),
                            const SizedBox(height: 8),
                            const Text(
                              'Gallery Loyalty Pass',
                              style: TextStyle(
                                fontFamily: 'serif',
                                fontSize: 19,
                                fontWeight: FontWeight.w700,
                                color: AppColors.ivory,
                              ),
                            ),
                          ],
                        ),
                      ),
                      Column(
                        crossAxisAlignment: CrossAxisAlignment.end,
                        children: [
                          Text(
                            '$stamps / ${AppState.maxStamps} Stamps',
                            style: const TextStyle(
                              fontSize: 13.5,
                              fontWeight: FontWeight.w700,
                              color: AppColors.gold,
                            ),
                          ),
                          if (unlocked) ...[
                            const SizedBox(height: 4),
                            const Text(
                              'Benefit Unlocked ✓',
                              style: TextStyle(
                                fontSize: 12,
                                fontWeight: FontWeight.w700,
                                color: AppColors.success,
                              ),
                            ),
                          ],
                        ],
                      ),
                    ],
                  ),
                  const SizedBox(height: 16),

                  // 10-slot 5x2 Stamp Punch Grid (9 interactive + 15% reward)
                  GridView.builder(
                    shrinkWrap: true,
                    physics: const NeverScrollableScrollPhysics(),
                    gridDelegate:
                        const SliverGridDelegateWithFixedCrossAxisCount(
                      crossAxisCount: 5,
                      crossAxisSpacing: 10,
                      mainAxisSpacing: 10,
                    ),
                    itemCount: 10,
                    itemBuilder: (_, index) {
                      if (index == 9) {
                        return Container(
                          decoration: BoxDecoration(
                            shape: BoxShape.circle,
                            color: unlocked
                                ? AppColors.gold
                                : AppColors.primaryContainer,
                            border: Border.all(
                              color: AppColors.gold,
                              width: 1.5,
                            ),
                          ),
                          alignment: Alignment.center,
                          child: Text(
                            '15%',
                            style: TextStyle(
                              fontSize: 12.5,
                              fontWeight: FontWeight.w800,
                              color: unlocked
                                  ? AppColors.background
                                  : AppColors.onPrimaryContainer,
                            ),
                          ),
                        );
                      }

                      final filled = index < stamps;
                      return GestureDetector(
                        key: Key('stamp_$index'),
                        onTap: () => appState.toggleStamp(index),
                        child: Container(
                          decoration: BoxDecoration(
                            shape: BoxShape.circle,
                            color: filled
                                ? const Color(0x2ED4AF37)
                                : Colors.transparent,
                            border: Border.all(
                              color: filled
                                  ? AppColors.gold
                                  : const Color(0x73D4AF37),
                              width: filled ? 1.5 : 1.0,
                            ),
                          ),
                          alignment: Alignment.center,
                          child: filled
                              ? const Icon(
                                  Icons.park_outlined,
                                  color: AppColors.gold,
                                  size: 20,
                                )
                              : Text(
                                  '${index + 1}',
                                  style: const TextStyle(
                                    fontSize: 12.5,
                                    fontWeight: FontWeight.w600,
                                    color: AppColors.cream,
                                  ),
                                ),
                        ),
                      );
                    },
                  ),
                  const SizedBox(height: 14),
                  const Text(
                    'Collect 9 stamps on \$25+ in-store visits, enjoy 15% OFF your 10th treasure.',
                    style: TextStyle(
                      fontSize: 13,
                      height: 1.4,
                      color: AppColors.cream,
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 22),

            // Keepsake Gifting Section
            const Text(
              'KEEPSAKE GIFTING',
              style: TextStyle(
                fontFamily: 'serif',
                fontSize: 17,
                fontWeight: FontWeight.w700,
                letterSpacing: 0.9,
                color: AppColors.ivory,
              ),
            ),
            const SizedBox(height: 12),

            // Keepsake Metallic-Gold Gift Card
            Container(
              constraints: const BoxConstraints(minHeight: 155),
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                gradient: const LinearGradient(
                  colors: [
                    AppColors.goldHighlight,
                    AppColors.gold,
                    AppColors.goldShadow,
                  ],
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                ),
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: const Color(0x99FFF7CE)),
              ),
              child: const Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Row(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Text(
                              'KEEPSAKE METALLIC-GOLD GIFT CARD',
                              style: TextStyle(
                                fontSize: 10.5,
                                fontWeight: FontWeight.w700,
                                letterSpacing: 1.3,
                                color: AppColors.background,
                              ),
                            ),
                            SizedBox(height: 4),
                            Text(
                              'THE GOLDEN TREE',
                              style: TextStyle(
                                fontFamily: 'serif',
                                fontSize: 19,
                                fontWeight: FontWeight.w800,
                                color: AppColors.background,
                              ),
                            ),
                          ],
                        ),
                      ),
                      Icon(
                        Icons.park_outlined,
                        color: AppColors.background,
                        size: 28,
                      ),
                    ],
                  ),
                  SizedBox(height: 28),
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Expanded(
                        child: Text(
                          GalleryInfo.tagline,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(
                            fontFamily: 'serif',
                            fontStyle: FontStyle.italic,
                            fontSize: 13.5,
                            fontWeight: FontWeight.w600,
                            color: AppColors.background,
                          ),
                        ),
                      ),
                      SizedBox(width: 8),
                      Text(
                        GalleryInfo.cityState,
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w700,
                          color: AppColors.background,
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            const SizedBox(height: 12),

            // Embossed Gallery Gift Certificate Card
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                gradient: AppColors.cardGradient,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: const Color(0x73D4AF37)),
              ),
              child: Container(
                padding: const EdgeInsets.symmetric(
                  horizontal: 16,
                  vertical: 18,
                ),
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(10),
                  border: Border.all(color: AppColors.goldSoft),
                ),
                child: const Column(
                  children: [
                    Text(
                      'EMBOSSED GALLERY GIFT CERTIFICATE',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontSize: 10.5,
                        fontWeight: FontWeight.w700,
                        letterSpacing: 1.5,
                        color: AppColors.gold,
                      ),
                    ),
                    SizedBox(height: 6),
                    Text(
                      'ANTIQUES & RESALE GALLERY',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontFamily: 'serif',
                        fontSize: 15,
                        fontWeight: FontWeight.w700,
                        color: AppColors.ivory,
                      ),
                    ),
                    SizedBox(height: 6),
                    Text(
                      'Presented in a wax-sealed archival envelope • Available in any denomination in-gallery.',
                      textAlign: TextAlign.center,
                      style: TextStyle(
                        fontSize: 12,
                        height: 1.35,
                        color: AppColors.cream,
                      ),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 18),

            // Gallery Gift & App Pass QR Card
            Container(
              padding: const EdgeInsets.all(20),
              decoration: BoxDecoration(
                gradient: AppColors.cardGradient,
                borderRadius: BorderRadius.circular(18),
                border: Border.all(color: AppColors.goldSoft),
              ),
              child: Column(
                children: [
                  const Text(
                    'Gallery Gift & App Pass',
                    style: TextStyle(
                      fontFamily: 'serif',
                      fontSize: 18,
                      fontWeight: FontWeight.w700,
                      color: AppColors.ivory,
                    ),
                  ),
                  const SizedBox(height: 6),
                  const Text(
                    'Present at checkout in Gladwin to earn stamps or redeem your keepsake pass.',
                    textAlign: TextAlign.center,
                    style: TextStyle(fontSize: 12.5, color: AppColors.cream),
                  ),
                  const SizedBox(height: 16),
                  Container(
                    padding: const EdgeInsets.all(10),
                    decoration: BoxDecoration(
                      color: AppColors.ivory,
                      borderRadius: BorderRadius.circular(12),
                      border: Border.all(color: AppColors.gold, width: 2),
                    ),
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
