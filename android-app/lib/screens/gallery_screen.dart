import 'package:flutter/material.dart';

import '../data/gallery_data.dart';
import '../theme/app_theme.dart';
import '../widgets/golden_flourish.dart';

/// Curated Gallery photography showcase tab matching Stitch Gallery.html.
class GalleryScreen extends StatelessWidget {
  const GalleryScreen({super.key, required this.onCallGallery});

  final VoidCallback onCallGallery;

  void _openLightbox(BuildContext context, GallerySample sample) {
    showDialog<void>(
      context: context,
      builder: (ctx) => Dialog(
        backgroundColor: AppColors.surface,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(16),
          side: const BorderSide(color: AppColors.gold),
        ),
        clipBehavior: Clip.antiAlias,
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            AspectRatio(
              aspectRatio: 4 / 3,
              child: Image.asset(sample.assetPath, fit: BoxFit.cover),
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 8, 12),
              child: Row(
                children: [
                  Expanded(
                    child: Text(
                      sample.caption,
                      style: const TextStyle(
                        fontFamily: 'serif',
                        fontSize: 15,
                        fontWeight: FontWeight.w700,
                        color: AppColors.ivory,
                      ),
                    ),
                  ),
                  IconButton(
                    onPressed: () => Navigator.of(ctx).pop(),
                    icon: const Icon(Icons.close, color: AppColors.gold),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 16, 16, 28),
      children: [
        // Header
        Container(
          padding: const EdgeInsets.only(bottom: 12),
          decoration: const BoxDecoration(
            border: Border(bottom: BorderSide(color: AppColors.goldHairline)),
          ),
          child: const Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                'CURATED GALLERY',
                style: TextStyle(
                  fontFamily: 'serif',
                  fontSize: 22,
                  fontWeight: FontWeight.w700,
                  letterSpacing: 1.0,
                  color: AppColors.ivory,
                ),
              ),
              SizedBox(height: 4),
              Text(
                'Editorial photography & featured vignettes from our Gladwin floor.',
                style: TextStyle(
                  fontFamily: 'serif',
                  fontStyle: FontStyle.italic,
                  fontSize: 15,
                  color: AppColors.cream,
                ),
              ),
            ],
          ),
        ),
        const SizedBox(height: 16),

        // 2-Column Photo Showcase Grid
        GridView.builder(
          shrinkWrap: true,
          physics: const NeverScrollableScrollPhysics(),
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
            crossAxisCount: 2,
            crossAxisSpacing: 12,
            mainAxisSpacing: 12,
            childAspectRatio: 0.92,
          ),
          itemCount: kGallerySamples.length,
          itemBuilder: (_, index) {
            final sample = kGallerySamples[index];
            return Material(
              color: Colors.transparent,
              child: InkWell(
                onTap: () => _openLightbox(context, sample),
                borderRadius: BorderRadius.circular(14),
                child: Ink(
                  padding: const EdgeInsets.all(6),
                  decoration: BoxDecoration(
                    gradient: AppColors.cardGradient,
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(color: AppColors.goldSoft),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.stretch,
                    children: [
                      Expanded(
                        child: Container(
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(10),
                            border: Border.all(color: AppColors.goldHairline),
                          ),
                          clipBehavior: Clip.antiAlias,
                          child: Image.asset(
                            sample.assetPath,
                            fit: BoxFit.cover,
                          ),
                        ),
                      ),
                      Padding(
                        padding: const EdgeInsets.fromLTRB(6, 9, 6, 4),
                        child: Text(
                          sample.caption,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(
                            fontSize: 12.5,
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
          },
        ),
        const SizedBox(height: 20),

        // Bottom Full-Width Gold CTA
        GoldPillButton(
          label: 'Call Gallery: ${GalleryInfo.phoneDisplay}',
          icon: Icons.phone_outlined,
          onTap: onCallGallery,
        ),
      ],
    );
  }
}
