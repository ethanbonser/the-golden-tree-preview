import 'package:flutter/material.dart';

import '../models/treasure.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import 'golden_flourish.dart';

/// Modal bottom sheet showing treasure details matching Stitch TreasureDetailSheet.
Future<void> showTreasureDetailSheet({
  required BuildContext context,
  required TreasureItem item,
  required AppState appState,
  required VoidCallback onCallGallery,
}) {
  return showModalBottomSheet<void>(
    context: context,
    isScrollControlled: true,
    backgroundColor: AppColors.surfaceLow,
    shape: const RoundedRectangleBorder(
      borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
      side: BorderSide(color: AppColors.goldSoft),
    ),
    builder: (ctx) {
      return ListenableBuilder(
        listenable: appState,
        builder: (_, _) {
          final isSaved = appState.isSaved(item.id);
          return SafeArea(
            child: SingleChildScrollView(
              padding: const EdgeInsets.fromLTRB(20, 10, 20, 24),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                mainAxisSize: MainAxisSize.min,
                children: [
                  Center(
                    child: Container(
                      width: 40,
                      height: 4,
                      margin: const EdgeInsets.only(bottom: 14),
                      decoration: BoxDecoration(
                        color: const Color(0x66D4AF37),
                        borderRadius: BorderRadius.circular(2),
                      ),
                    ),
                  ),
                  // 4:3 Photo + circular close button
                  Stack(
                    children: [
                      AspectRatio(
                        aspectRatio: 4 / 3,
                        child: Container(
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(16),
                            border: Border.all(color: AppColors.goldSoft),
                          ),
                          clipBehavior: Clip.antiAlias,
                          child: Image.asset(
                            item.assetPath,
                            fit: BoxFit.cover,
                          ),
                        ),
                      ),
                      Positioned(
                        top: 8,
                        right: 8,
                        child: Material(
                          color: const Color(0xD914100C),
                          shape: const CircleBorder(
                            side: BorderSide(color: AppColors.goldSoft),
                          ),
                          child: IconButton(
                            onPressed: () => Navigator.of(ctx).pop(),
                            icon: const Icon(
                              Icons.close,
                              color: AppColors.gold,
                              size: 20,
                            ),
                            tooltip: 'Close detail sheet',
                          ),
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 16),
                  // Category pill
                  Align(
                    alignment: Alignment.centerLeft,
                    child: Container(
                      padding: const EdgeInsets.symmetric(
                        horizontal: 12,
                        vertical: 5,
                      ),
                      decoration: BoxDecoration(
                        color: AppColors.surface,
                        borderRadius: BorderRadius.circular(20),
                        border: Border.all(color: AppColors.goldSoft),
                      ),
                      child: Text(
                        item.category.label,
                        style: const TextStyle(
                          fontSize: 11.5,
                          fontWeight: FontWeight.w600,
                          color: AppColors.gold,
                        ),
                      ),
                    ),
                  ),
                  const SizedBox(height: 10),
                  // Title & Price row
                  Row(
                    crossAxisAlignment: CrossAxisAlignment.baseline,
                    textBaseline: TextBaseline.alphabetic,
                    children: [
                      Expanded(
                        child: Text(
                          item.title,
                          style: const TextStyle(
                            fontFamily: 'serif',
                            fontSize: 19,
                            fontWeight: FontWeight.w700,
                            color: AppColors.ivory,
                          ),
                        ),
                      ),
                      const SizedBox(width: 12),
                      Text(
                        item.price,
                        style: const TextStyle(
                          fontFamily: 'serif',
                          fontSize: 19,
                          fontWeight: FontWeight.w700,
                          color: AppColors.gold,
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 8),
                  Text(
                    item.description,
                    style: const TextStyle(
                      fontSize: 14,
                      height: 1.45,
                      color: AppColors.cream,
                    ),
                  ),
                  const SizedBox(height: 18),
                  // Save to Favorites secondary pill button
                  OutlinedButton.icon(
                    onPressed: () => appState.toggleSaved(item.id),
                    style: OutlinedButton.styleFrom(
                      minimumSize: const Size.fromHeight(48),
                      backgroundColor: AppColors.surface,
                      foregroundColor: AppColors.ivory,
                      side: const BorderSide(color: AppColors.goldSoft),
                      shape: const StadiumBorder(),
                    ),
                    icon: Icon(
                      isSaved ? Icons.favorite : Icons.favorite_border,
                      color: AppColors.gold,
                      size: 20,
                    ),
                    label: Text(
                      isSaved ? 'Saved to Favorites' : 'Save to Favorites',
                      style: const TextStyle(
                        fontSize: 14,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                  const SizedBox(height: 10),
                  GoldPillButton(
                    label: 'Call About This Piece',
                    icon: Icons.phone_outlined,
                    onTap: () {
                      Navigator.of(ctx).pop();
                      onCallGallery();
                    },
                  ),
                ],
              ),
            ),
          );
        },
      );
    },
  );
}
