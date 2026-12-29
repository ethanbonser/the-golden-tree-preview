import 'package:flutter/material.dart';

import '../data/gallery_data.dart';
import '../models/treasure.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../widgets/treasure_detail_sheet.dart';

enum TreasureFilter {
  all('All'),
  style('Style & Sparkle'),
  home('Home & Heritage'),
  rare('Rare Finds'),
  saved('Saved');

  const TreasureFilter(this.label);
  final String label;
}

/// Treasures catalog tab matching Stitch Treasures.html.
class TreasuresScreen extends StatefulWidget {
  const TreasuresScreen({
    super.key,
    required this.appState,
    required this.onCallGallery,
  });

  final AppState appState;
  final VoidCallback onCallGallery;

  @override
  State<TreasuresScreen> createState() => _TreasuresScreenState();
}

class _TreasuresScreenState extends State<TreasuresScreen> {
  final TextEditingController _searchController = TextEditingController();
  TreasureFilter _filter = TreasureFilter.all;
  String _query = '';

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  List<TreasureItem> _filteredItems() {
    final q = _query.trim().toLowerCase();
    return kCatalogTreasures.where((item) {
      final matchesFilter = switch (_filter) {
        TreasureFilter.all => true,
        TreasureFilter.style => item.category == TreasureCategory.style,
        TreasureFilter.home => item.category == TreasureCategory.home,
        TreasureFilter.rare => item.category == TreasureCategory.rare,
        TreasureFilter.saved => widget.appState.isSaved(item.id),
      };
      if (!matchesFilter) return false;
      if (q.isEmpty) return true;
      return item.title.toLowerCase().contains(q) ||
          item.category.label.toLowerCase().contains(q) ||
          item.description.toLowerCase().contains(q);
    }).toList();
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: widget.appState,
      builder: (_, _) {
        final items = _filteredItems();
        return Column(
          children: [
            // Search Bar
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 14, 16, 10),
              child: TextField(
                controller: _searchController,
                onChanged: (val) => setState(() => _query = val),
                style: const TextStyle(color: AppColors.ivory, fontSize: 14),
                decoration: InputDecoration(
                  hintText: 'Search antiques, jewelry, furniture...',
                  prefixIcon: const Icon(
                    Icons.search,
                    color: AppColors.gold,
                    size: 20,
                  ),
                  suffixIcon: _query.isNotEmpty
                      ? IconButton(
                          onPressed: () {
                            _searchController.clear();
                            setState(() => _query = '');
                          },
                          icon: const Icon(
                            Icons.close,
                            color: AppColors.mutedCream,
                            size: 18,
                          ),
                        )
                      : const Icon(
                          Icons.tune,
                          color: AppColors.gold,
                          size: 20,
                        ),
                ),
              ),
            ),

            // Horizontal Scrollable Pill Filter Chips
            SizedBox(
              height: 44,
              child: ListView.separated(
                padding: const EdgeInsets.symmetric(horizontal: 16),
                scrollDirection: Axis.horizontal,
                itemCount: TreasureFilter.values.length,
                separatorBuilder: (_, _) => const SizedBox(width: 8),
                itemBuilder: (_, index) {
                  final f = TreasureFilter.values[index];
                  final selected = _filter == f;
                  final label = f == TreasureFilter.saved
                      ? '${f.label} (${widget.appState.savedCount})'
                      : f.label;
                  return ChoiceChip(
                    label: Text(label),
                    selected: selected,
                    showCheckmark: false,
                    onSelected: (_) => setState(() => _filter = f),
                    backgroundColor: AppColors.surface,
                    selectedColor: AppColors.gold,
                    side: BorderSide(
                      color: selected ? AppColors.gold : AppColors.goldSoft,
                    ),
                    shape: const StadiumBorder(),
                    labelStyle: TextStyle(
                      fontSize: 12.5,
                      fontWeight: FontWeight.w600,
                      color: selected ? AppColors.background : AppColors.cream,
                    ),
                  );
                },
              ),
            ),
            const SizedBox(height: 10),

            // 2-Column Product Grid
            Expanded(
              child: items.isEmpty
                  ? Center(
                      child: Padding(
                        padding: const EdgeInsets.all(24),
                        child: Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            const Icon(
                              Icons.search_off_rounded,
                              size: 40,
                              color: AppColors.gold,
                            ),
                            const SizedBox(height: 10),
                            const Text(
                              'No matching treasures found',
                              style: TextStyle(
                                fontFamily: 'serif',
                                fontSize: 16,
                                fontWeight: FontWeight.w700,
                                color: AppColors.ivory,
                              ),
                            ),
                            const SizedBox(height: 6),
                            Text(
                              _filter == TreasureFilter.saved
                                  ? 'Tap the heart on any treasure to save it here.'
                                  : 'Try clearing your search or choosing another category.',
                              textAlign: TextAlign.center,
                              style: const TextStyle(
                                fontSize: 13,
                                color: AppColors.mutedCream,
                              ),
                            ),
                          ],
                        ),
                      ),
                    )
                  : GridView.builder(
                      padding: const EdgeInsets.fromLTRB(16, 4, 16, 24),
                      gridDelegate:
                          const SliverGridDelegateWithFixedCrossAxisCount(
                        crossAxisCount: 2,
                        crossAxisSpacing: 12,
                        mainAxisSpacing: 12,
                        childAspectRatio: 0.72,
                      ),
                      itemCount: items.length,
                      itemBuilder: (_, index) {
                        final item = items[index];
                        final isSaved = widget.appState.isSaved(item.id);
                        return _TreasureCard(
                          item: item,
                          isSaved: isSaved,
                          onToggleSaved: () =>
                              widget.appState.toggleSaved(item.id),
                          onTap: () => showTreasureDetailSheet(
                            context: context,
                            item: item,
                            appState: widget.appState,
                            onCallGallery: widget.onCallGallery,
                          ),
                        );
                      },
                    ),
            ),
          ],
        );
      },
    );
  }
}

class _TreasureCard extends StatelessWidget {
  const _TreasureCard({
    required this.item,
    required this.isSaved,
    required this.onToggleSaved,
    required this.onTap,
  });

  final TreasureItem item;
  final bool isSaved;
  final VoidCallback onToggleSaved;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.transparent,
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(14),
        child: Ink(
          decoration: BoxDecoration(
            gradient: AppColors.cardGradient,
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: AppColors.goldSoft),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              Expanded(
                child: ClipRRect(
                  borderRadius: const BorderRadius.vertical(
                    top: Radius.circular(13),
                  ),
                  child: Stack(
                    fit: StackFit.expand,
                    children: [
                      Image.asset(item.assetPath, fit: BoxFit.cover),
                      Positioned(
                        top: 6,
                        right: 6,
                        child: Material(
                          color: const Color(0xCC14100C),
                          shape: const CircleBorder(
                            side: BorderSide(color: AppColors.goldSoft),
                          ),
                          child: InkWell(
                            onTap: onToggleSaved,
                            customBorder: const CircleBorder(),
                            child: Padding(
                              padding: const EdgeInsets.all(6),
                              child: Icon(
                                isSaved ? Icons.favorite : Icons.favorite_border,
                                size: 16,
                                color: AppColors.gold,
                              ),
                            ),
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(10, 9, 10, 10),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      item.category.label.toUpperCase(),
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(
                        fontSize: 9.5,
                        fontWeight: FontWeight.w700,
                        letterSpacing: 0.8,
                        color: AppColors.gold,
                      ),
                    ),
                    const SizedBox(height: 3),
                    Text(
                      item.title,
                      maxLines: 2,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(
                        fontFamily: 'serif',
                        fontSize: 13.5,
                        fontWeight: FontWeight.w700,
                        color: AppColors.ivory,
                        height: 1.2,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      item.price,
                      style: const TextStyle(
                        fontSize: 13,
                        fontWeight: FontWeight.w700,
                        color: AppColors.goldHighlight,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
