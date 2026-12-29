import 'package:flutter/material.dart';

import '../data/gallery_data.dart';
import '../theme/app_theme.dart';
import '../widgets/golden_flourish.dart';

/// Visit & Contact tab matching Stitch Visit.html.
class VisitScreen extends StatelessWidget {
  const VisitScreen({
    super.key,
    required this.onCallGallery,
    required this.onOpenMaps,
    required this.onShareContact,
  });

  final VoidCallback onCallGallery;
  final VoidCallback onOpenMaps;
  final VoidCallback onShareContact;

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.fromLTRB(16, 20, 16, 28),
      children: [
        // Centered Heritage Crest Emblem + Header
        Column(
          children: [
            Container(
              width: 96,
              height: 96,
              padding: const EdgeInsets.all(4),
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                gradient: AppColors.cardGradient,
                border: Border.all(color: const Color(0x99D4AF37), width: 1.5),
              ),
              child: Container(
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  border: Border.all(color: AppColors.goldSoft),
                ),
                clipBehavior: Clip.antiAlias,
                child: Image.asset(GalleryInfo.crestAsset, fit: BoxFit.cover),
              ),
            ),
            const SizedBox(height: 12),
            const Text(
              'Visit The Gallery',
              style: TextStyle(
                fontFamily: 'serif',
                fontSize: 23,
                fontWeight: FontWeight.w700,
                color: AppColors.ivory,
              ),
            ),
            const SizedBox(height: 4),
            const Text(
              GalleryInfo.tagline,
              style: TextStyle(
                fontFamily: 'serif',
                fontStyle: FontStyle.italic,
                fontSize: 15.5,
                color: AppColors.gold,
              ),
            ),
            const SizedBox(height: 10),
            const GoldFlourishDivider(width: 180),
          ],
        ),
        const SizedBox(height: 20),

        // Structured Info Card with Hairline Dividers
        Container(
          decoration: BoxDecoration(
            gradient: AppColors.cardGradient,
            borderRadius: BorderRadius.circular(18),
            border: Border.all(color: AppColors.goldSoft),
          ),
          child: Column(
            children: const [
              _DetailRow(
                icon: Icons.location_on_outlined,
                label: 'ADDRESS',
                value: GalleryInfo.address,
              ),
              Divider(height: 1, color: AppColors.goldHairline),
              _DetailRow(
                icon: Icons.schedule_outlined,
                label: 'HOURS',
                value: GalleryInfo.hours,
              ),
              Divider(height: 1, color: AppColors.goldHairline),
              _DetailRow(
                icon: Icons.calendar_today_outlined,
                label: 'PRIVATE SHOWINGS',
                value: GalleryInfo.privateShowings,
              ),
              Divider(height: 1, color: AppColors.goldHairline),
              _DetailRow(
                icon: Icons.phone_outlined,
                label: 'PHONE',
                value: GalleryInfo.phoneDisplay,
              ),
            ],
          ),
        ),
        const SizedBox(height: 18),

        // Stacked Pill Action Buttons
        GoldPillButton(
          label: 'Call ${GalleryInfo.phoneDisplay}',
          icon: Icons.phone_outlined,
          onTap: onCallGallery,
        ),
        const SizedBox(height: 10),
        OutlinedButton.icon(
          onPressed: onShareContact,
          style: OutlinedButton.styleFrom(
            minimumSize: const Size.fromHeight(48),
            backgroundColor: AppColors.surface,
            foregroundColor: AppColors.ivory,
            side: const BorderSide(color: AppColors.goldSoft),
            shape: const StadiumBorder(),
          ),
          icon: const Icon(
            Icons.person_add_outlined,
            color: AppColors.gold,
            size: 19,
          ),
          label: const Text(
            'Save Contact (vCard)',
            style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600),
          ),
        ),
        const SizedBox(height: 10),
        OutlinedButton.icon(
          onPressed: onOpenMaps,
          style: OutlinedButton.styleFrom(
            minimumSize: const Size.fromHeight(48),
            backgroundColor: AppColors.surface,
            foregroundColor: AppColors.ivory,
            side: const BorderSide(color: AppColors.goldSoft),
            shape: const StadiumBorder(),
          ),
          icon: const Icon(
            Icons.map_outlined,
            color: AppColors.gold,
            size: 19,
          ),
          label: const Text(
            'Open in Maps',
            style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600),
          ),
        ),
        const SizedBox(height: 18),
        const Text(
          'Mobile Experience by ChillVibez Studios',
          textAlign: TextAlign.center,
          style: TextStyle(
            fontSize: 11.5,
            letterSpacing: 0.6,
            color: AppColors.gold,
          ),
        ),
      ],
    );
  }
}

class _DetailRow extends StatelessWidget {
  const _DetailRow({
    required this.icon,
    required this.label,
    required this.value,
  });

  final IconData icon;
  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Icon(icon, color: AppColors.gold, size: 20),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  label,
                  style: const TextStyle(
                    fontSize: 10.5,
                    fontWeight: FontWeight.w700,
                    letterSpacing: 1.0,
                    color: AppColors.gold,
                  ),
                ),
                const SizedBox(height: 3),
                Text(
                  value,
                  style: const TextStyle(
                    fontSize: 14,
                    color: AppColors.ivory,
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
