import '../models/treasure.dart';

/// Gallery contact details and offline bundled catalog/photography data.
abstract final class GalleryInfo {
  static const String name = 'The Golden Tree';
  static const String subtitle = 'Antiques & Resale Gallery';
  static const String tagline = 'Discover something worth keeping.';
  static const String address = '127 E. Maple St., Gladwin, MI 48624';
  static const String shortAddress = '127 E Maple St.';
  static const String cityState = 'Gladwin, MI';
  static const String hours = 'Mon – Sat: 11:00 AM – 5:00 PM (Closed Sundays)';
  static const String shortHours = 'Mon–Sat 11 AM – 5 PM';
  static const String privateShowings = 'Available by Appointment';
  static const String phoneDisplay = '989-256-3040';
  static const String phoneDial = '9892563040';
  static const String mapsUrl =
      'https://maps.google.com/?q=127+E+Maple+St+Gladwin+MI+48624';

  static const String heroAsset = 'assets/images/hero_oak_tree.jpg';
  static const String pillarStyleAsset = 'assets/images/pillar_style_sparkle.jpg';
  static const String pillarHomeAsset = 'assets/images/pillar_home_heritage.jpg';
  static const String pillarRareAsset = 'assets/images/pillar_rare_finds.jpg';
  static const String sealAsset = 'assets/images/logo-circular-seal.webp';
  static const String crestAsset = 'assets/images/logo-crest-badge.webp';
  static const String giftCardAsset = 'assets/images/gift-card-front.webp';
  static const String loyaltyCardAsset =
      'assets/images/loyalty-card-front.webp';
  static const String qrPassAsset = 'assets/images/qr-mobile-app.webp';
}

const List<TreasureItem> kCatalogTreasures = [
  TreasureItem(
    id: 1,
    category: TreasureCategory.style,
    title: 'Elgin 14k Gold Pocket Watch',
    price: '\$1,250',
    assetPath: 'assets/images/treasure_pocket_watch.jpg',
    description:
        'Circa 1894 • 15-jewel movement in a hand-engraved floral 14k yellow gold hunter case. Tested and keeping accurate time with minimal patina consistent with age.',
  ),
  TreasureItem(
    id: 2,
    category: TreasureCategory.home,
    title: 'Tiffany-Style Stained Glass Lamp',
    price: '\$390',
    assetPath: 'assets/images/treasure_stained_glass.jpg',
    description:
        'Warm leaded-glass accent lamp paired with rich bronze and mahogany tones, curated for classic living spaces.',
  ),
  TreasureItem(
    id: 3,
    category: TreasureCategory.rare,
    title: 'Gilded Bone China Trio',
    price: '\$165',
    assetPath: 'assets/images/treasure_porcelain_china.jpg',
    description:
        'Delicate gold-trimmed porcelain teacup, saucer, and plate set from our Rare Finds showcase.',
  ),
  TreasureItem(
    id: 4,
    category: TreasureCategory.style,
    title: 'Victorian Gold Cameo Brooch',
    price: '\$245',
    assetPath: 'assets/images/treasure_cameo_brooch.jpg',
    description:
        'Fine vintage cameo brooch photographed in warm studio lighting. Call the gallery to check in-store availability.',
  ),
  TreasureItem(
    id: 5,
    category: TreasureCategory.home,
    title: 'Heirloom Mahogany Armchair',
    price: '\$580',
    assetPath: 'assets/images/treasure_heirloom_furniture.jpg',
    description:
        'Carved heirloom mahogany armchair with classic upholstery—ready for your study or parlor.',
  ),
  TreasureItem(
    id: 6,
    category: TreasureCategory.rare,
    title: 'Sterling Silver Tea Service',
    price: '\$640',
    assetPath: 'assets/images/treasure_silver_crystal.jpg',
    description:
        'Matched sterling silver and cut-crystal service set curated for collectors and formal entertaining.',
  ),
  TreasureItem(
    id: 7,
    category: TreasureCategory.home,
    title: 'Natural Light Heirloom',
    price: '\$145',
    assetPath: 'assets/images/sample-6-jpg.webp',
    description:
        'Gallery floor accent piece captured in natural daylight to show authentic texture and finish.',
  ),
  TreasureItem(
    id: 8,
    category: TreasureCategory.rare,
    title: 'Gallery Collector Piece',
    price: '\$195',
    assetPath: 'assets/images/sample-2-JPG.webp',
    description:
        'One-of-a-kind vintage collectible from our Gladwin showroom floor.',
  ),
  TreasureItem(
    id: 9,
    category: TreasureCategory.style,
    title: 'Vintage Showcase Find',
    price: '\$120',
    assetPath: 'assets/images/sample-4-JPG.webp',
    description:
        'Curated accessory piece with warm depth-of-field styling from our Style & Sparkle collection.',
  ),
  TreasureItem(
    id: 10,
    category: TreasureCategory.rare,
    title: 'Curated Estate Treasure',
    price: '\$275',
    assetPath: 'assets/images/sample-3-JPG.webp',
    description:
        'Distinctive estate find selected for character, craftsmanship, and display presence.',
  ),
];

class GallerySample {
  const GallerySample({required this.assetPath, required this.caption});
  final String assetPath;
  final String caption;
}

const List<GallerySample> kGallerySamples = [
  GallerySample(
    assetPath: 'assets/images/treasure_pocket_watch.jpg',
    caption: 'Jewelry & Watches Macro',
  ),
  GallerySample(
    assetPath: 'assets/images/treasure_stained_glass.jpg',
    caption: 'Stained-Glass & Mahogany',
  ),
  GallerySample(
    assetPath: 'assets/images/treasure_porcelain_china.jpg',
    caption: 'Porcelain & Fine China',
  ),
  GallerySample(
    assetPath: 'assets/images/treasure_cameo_brooch.jpg',
    caption: 'Horology & Curiosities',
  ),
  GallerySample(
    assetPath: 'assets/images/treasure_heirloom_furniture.jpg',
    caption: 'Heirloom Furniture',
  ),
  GallerySample(
    assetPath: 'assets/images/treasure_silver_crystal.jpg',
    caption: 'Sterling Silver & Crystal',
  ),
  GallerySample(
    assetPath: 'assets/images/sample-1-png.webp',
    caption: 'Fine Jewelry & Pearls',
  ),
  GallerySample(
    assetPath: 'assets/images/sample-5-png.webp',
    caption: 'Carved Parlor Seating',
  ),
];

class PillarSpec {
  const PillarSpec({
    required this.title,
    required this.description,
    required this.assetPath,
    required this.category,
  });
  final String title;
  final String description;
  final String assetPath;
  final TreasureCategory category;
}

const List<PillarSpec> kGalleryPillars = [
  PillarSpec(
    title: 'Style & Sparkle',
    description: 'Fine & Vintage Jewelry, Watches, Handbags, Silver & Brooches',
    assetPath: GalleryInfo.pillarStyleAsset,
    category: TreasureCategory.style,
  ),
  PillarSpec(
    title: 'Home & Heritage',
    description: 'Furniture, Lamps, Decor, Collectibles & Vintage Kitchenware',
    assetPath: GalleryInfo.pillarHomeAsset,
    category: TreasureCategory.home,
  ),
  PillarSpec(
    title: 'Rare Finds',
    description: 'Antiques, Curiosities, Porcelain, Fine China & One-of-a-Kind Pieces',
    assetPath: GalleryInfo.pillarRareAsset,
    category: TreasureCategory.rare,
  ),
];
