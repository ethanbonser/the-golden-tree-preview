/// The three curated gallery pillars at The Golden Tree.
enum TreasureCategory {
  style('Style & Sparkle'),
  home('Home & Heritage'),
  rare('Rare Finds');

  const TreasureCategory(this.label);
  final String label;
}

/// A featured treasure item displayed in the Treasures catalog.
class TreasureItem {
  const TreasureItem({
    required this.id,
    required this.category,
    required this.title,
    required this.price,
    required this.assetPath,
    required this.description,
  });

  final int id;
  final TreasureCategory category;
  final String title;
  final String price;
  final String assetPath;
  final String description;
}

/// A studio or field photography sample displayed in the Gallery tab.
class GalleryPhoto {
  const GalleryPhoto({
    required this.title,
    required this.subtitle,
    required this.assetPath,
    required this.isStudio,
  });

  final String title;
  final String subtitle;
  final String assetPath;
  final bool isStudio;
}
