import 'package:flutter/material.dart';
import '../data/gallery_data.dart';
import '../theme/app_theme.dart';

/// Visit tab with Gladwin address, hours, phone, Maps, and contact sharing.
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
      padding: const EdgeInsets.fromLTRB(16, 12, 16, 24),
      children: [
        Container(
          padding: const EdgeInsets.all(18),
          decoration: BoxDecoration(
            color: AppColors.surface,
            borderRadius: BorderRadius.circular(16),
            border: Border.all(color: AppColors.goldSoft),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Center(
                child: Container(
                  width: 96,
                  height: 96,
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(color: AppColors.gold, width: 1.5),
                  ),
                  clipBehavior: Clip.antiAlias,
                  child: Image.asset(
                    GalleryInfo.crestAsset,
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              const SizedBox(height: 14),
              const Text(
                'Visit The Gallery',
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontFamily: 'serif',
                  fontSize: 20,
                  fontWeight: FontWeight.w700,
                  color: AppColors.gold,
                ),
              ),
              const SizedBox(height: 16),
              const _InfoRow(label: 'Address', value: GalleryInfo.address),
              const _InfoRow(label: 'Hours', value: GalleryInfo.hours),
              const _InfoRow(
                label: 'Private Showings',
                value: GalleryInfo.privateShowings,
              ),
              const _InfoRow(label: 'Phone', value: GalleryInfo.phoneDisplay),
              const SizedBox(height: 16),
              FilledButton.icon(
                onPressed: onCallGallery,
                style: FilledButton.styleFrom(
                  backgroundColor: AppColors.gold,
                  foregroundColor: AppColors.background,
                  padding: const EdgeInsets.symmetric(vertical: 14),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
                icon: const Icon(Icons.phone_outlined, size: 18),
                label: const Text(
                  'Call ${GalleryInfo.phoneDisplay}',
                  style: TextStyle(fontWeight: FontWeight.w700),
                ),
              ),
              const SizedBox(height: 10),
              OutlinedButton.icon(
                onPressed: onOpenMaps,
                style: OutlinedButton.styleFrom(
                  foregroundColor: AppColors.cream,
                  side: const BorderSide(color: AppColors.goldSoft),
                  padding: const EdgeInsets.symmetric(vertical: 13),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
                icon: const Icon(Icons.map_outlined, size: 18, color: AppColors.gold),
                label: const Text('Open in Maps'),
              ),
              const SizedBox(height: 10),
              OutlinedButton.icon(
                onPressed: onShareContact,
                style: OutlinedButton.styleFrom(
                  foregroundColor: AppColors.cream,
                  side: const BorderSide(color: AppColors.goldSoft),
                  padding: const EdgeInsets.symmetric(vertical: 13),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                ),
                icon: const Icon(Icons.share_outlined, size: 18, color: AppColors.gold),
                label: const Text('Share / Save Contact'),
              ),
              const SizedBox(height: 16),
              const Text(
                'Mobile Experience by ChillVibez Studios',
                textAlign: TextAlign.center,
                style: TextStyle(
                  fontSize: 11.5,
                  color: AppColors.goldSoft,
                ),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

class _InfoRow extends StatelessWidget {
  const _InfoRow({required this.label, required this.value});

  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(vertical: 10),
      decoration: const BoxDecoration(
        border: Border(
          bottom: BorderSide(color: Color(0x26D4AF37)),
        ),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          SizedBox(
            width: 118,
            child: Text(
              label,
              style: const TextStyle(
                fontSize: 13,
                fontWeight: FontWeight.w600,
                color: AppColors.gold,
              ),
            ),
          ),
          Expanded(
            child: Text(
              value,
              style: const TextStyle(
                fontSize: 13.5,
                height: 1.35,
                color: AppColors.cream,
              ),
            ),
          ),
        ],
      ),
    );
  }
}
