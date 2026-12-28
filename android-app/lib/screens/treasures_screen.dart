import 'package:flutter/material.dart';
import '../data/gallery_data.dart';
import '../models/treasure.dart';
import '../state/app_state.dart';
import '../theme/app_theme.dart';
import '../widgets/treasure_detail_sheet.dart';

enum _CatalogFilter { all, style, home, rare, saved }

/// Treasures tab with search, pillar/saved filter chips, and detail sheets.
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
  _CatalogFilter _activeFilter = _CatalogFilter.all;
  String _query = '';

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  List<TreasureItem> _filteredItems() {
    final q = _query.trim().toLowerCase();
    return kCatalogTreasures.where((item) {
      final matchesFilter = switch (_activeFilter) {
        _CatalogFilter.all => true,
        _CatalogFilter.style => item.category == TreasureCategory.style,
        _CatalogFilter.home => item.category == TreasureCategory.home,
        _CatalogFilter.rare => item.category == TreasureCategory.rare,
        _CatalogFilter.saved => widget.appState.isSaved(item.id),
      };
      final matchesQuery =
          q.isEmpty ||
          item.title.toLowerCase().contains(q) ||
          item.category.label.toLowerCase().contains(q);
      return matchesFilter && matchesQuery;
    }).toList();
  }

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: widget.appState,
      builder: (context, _) {
        final items = _filteredItems();
        return Column(
          children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 8),
              child: TextField(
                controller: _searchController,
                onChanged: (value) => setState(() => _query = value),
                style: const TextStyle(color: AppColors.cream, fontSize: 14),
                decoration: InputDecoration(
                  hintText: 'Search jewelry, lamps, porcelain...',
                  prefixIcon: const Icon(
                    Icons.search,
                    color: AppColors.gold,
                    size: 20,
                  ),
                  suffixIcon: _query.isNotEmpty
                      ? IconButton(
                          icon: const Icon(
                            Icons.close,
                            color: AppColors.mutedCream,
                            size: 18,
                          ),
                          onPressed: () {
                            _searchController.clear();
                            setState(() => _query = '');
                          },
                        )
                      : null,
                ),
              ),
            ),
            SizedBox(
              height: 44,
              child: ListView(
                scrollDirection: Axis.horizontal,
                padding: const EdgeInsets.symmetric(horizontal: 16),
                children: [
                  _FilterChipButton(
                    label: 'All',
                    selected: _activeFilter == _CatalogFilter.all,
                    onTap: () =>
                        setState(() => _activeFilter = _CatalogFilter.all),
                  ),
                  _FilterChipButton(
                    label: 'Style & Sparkle',
                    selected: _activeFilter == _CatalogFilter.style,
                    onTap: () =>
                        setState(() => _activeFilter = _CatalogFilter.style),
                  ),
                  _FilterChipButton(
                    label: 'Home & Heritage',
                    selected: _activeFilter == _CatalogFilter.home,
                    onTap: () =>
                        setState(() => _activeFilter = _CatalogFilter.home),
                  ),
                  _FilterChipButton(
                    label: 'Rare Finds',
                    selected: _activeFilter == _CatalogFilter.rare,
                    onTap: () =>
                        setState(() => _activeFilter = _CatalogFilter.rare),
                  ),
                  _FilterChipButton(
                    label: 'Saved (${widget.appState.savedCount})',
                    selected: _activeFilter == _CatalogFilter.saved,
                    onTap: () =>
                        setState(() => _activeFilter = _CatalogFilter.saved),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 8),
            Expanded(
              child: items.isEmpty
                  ? _EmptyCatalogState(
                      isSavedFilter: _activeFilter == _CatalogFilter.saved,
                    )
                  : GridView.builder(
                      padding: const EdgeInsets.fromLTRB(16, 4, 16, 24),
                      gridDelegate:
                          const SliverGridDelegateWithFixedCrossAxisCount(
                            crossAxisCount: 2,
                            mainAxisSpacing: 12,
                            crossAxisSpacing: 12,
                            childAspectRatio: 0.72,
                          ),
                      itemCount: items.length,
                      itemBuilder: (context, index) {
                        final item = items[index];
                        final isSaved = widget.appState.isSaved(item.id);
                        return _TreasureCard(
                          item: item,
                          isSaved: isSaved,
                          onTap: () => showTreasureDetailSheet(
                            context: context,
                            item: item,
                            appState: widget.appState,
                            onCallGallery: widget.onCallGallery,
                          ),
                          onToggleSave: () =>
                              widget.appState.toggleSaved(item.id),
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

class _FilterChipButton extends StatelessWidget {
  const _FilterChipButton({
    required this.label,
    required this.selected,
    required this.onTap,
  });

  final String label;
  final bool selected;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(right: 8),
      child: ChoiceChip(
        label: Text(label),
        selected: selected,
        onSelected: (_) => onTap(),
        showCheckmark: false,
        backgroundColor: AppColors.surface,
        selectedColor: AppColors.gold,
        side: BorderSide(
          color: selected ? AppColors.gold : AppColors.goldSoft,
        ),
        labelStyle: TextStyle(
          fontSize: 12.5,
          fontWeight: FontWeight.w600,
          color: selected ? AppColors.background : AppColors.cream,
        ),
      ),
    );
  }
}

class _TreasureCard extends StatelessWidget {
  const _TreasureCard({
    required this.item,
    required this.isSaved,
    required this.onTap,
    required this.onToggleSave,
  });

  final TreasureItem item;
  final bool isSaved;
  final VoidCallback onTap;
  final VoidCallback onToggleSave;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: AppColors.surface,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(14),
        side: const BorderSide(color: AppColors.goldSoft),
      ),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Expanded(
              child: Image.asset(
                item.assetPath,
                width: double.infinity,
                fit: BoxFit.cover,
              ),
            ),
            Padding(
              padding: const EdgeInsets.all(10),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    item.title,
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                    style: const TextStyle(
                      fontFamily: 'serif',
                      fontSize: 13.5,
                      fontWeight: FontWeight.w700,
                      color: AppColors.cream,
                    ),
                  ),
                  const SizedBox(height: 8),
                  Row(
                    children: [
                      Text(
                        item.price,
                        style: const TextStyle(
                          fontSize: 14,
                          fontWeight: FontWeight.w700,
                          color: AppColors.gold,
                        ),
                      ),
                      const Spacer(),
                      InkWell(
                        onTap: onToggleSave,
                        borderRadius: BorderRadius.circular(8),
                        child: Container(
                          padding: const EdgeInsets.symmetric(
                            horizontal: 10,
                            vertical: 5,
                          ),
                          decoration: BoxDecoration(
                            color: isSaved
                                ? AppColors.gold
                                : Colors.transparent,
                            borderRadius: BorderRadius.circular(8),
                            border: Border.all(
                              color: isSaved
                                  ? AppColors.gold
                                  : AppColors.goldSoft,
                            ),
                          ),
                          child: Text(
                            isSaved ? 'Saved' : 'Save',
                            style: TextStyle(
                              fontSize: 11.5,
                              fontWeight: FontWeight.w600,
                              color: isSaved
                                  ? AppColors.background
                                  : AppColors.cream,
                            ),
                          ),
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _EmptyCatalogState extends StatelessWidget {
  const _EmptyCatalogState({required this.isSavedFilter});

  final bool isSavedFilter;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              isSavedFilter ? Icons.bookmark_border : Icons.search_off,
              size: 42,
              color: AppColors.gold,
            ),
            const SizedBox(height: 10),
            Text(
              isSavedFilter
                  ? 'No saved treasures yet'
                  : 'No matching treasures found',
              style: const TextStyle(
                fontFamily: 'serif',
                fontSize: 16,
                fontWeight: FontWeight.w700,
                color: AppColors.cream,
              ),
            ),
            const SizedBox(height: 6),
            Text(
              isSavedFilter
                  ? 'Tap Save on any item in the catalog to keep it here.'
                  : 'Try clearing your search or switching gallery pillars.',
              textAlign: TextAlign.center,
              style: const TextStyle(
                fontSize: 13,
                color: AppColors.mutedCream,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
