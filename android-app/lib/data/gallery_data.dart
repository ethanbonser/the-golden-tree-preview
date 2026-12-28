import '../models/treasure.dart';

/// Gallery contact details and offline bundled catalog/photography data.
abstract final class GalleryInfo {
  static const String name = 'The Golden Tree';
  static const String subtitle = 'Antiques & Resale Gallery';
  static const String tagline = 'Discover something worth keeping.';
  static const String address = '127 E. Maple St., Gladwin, MI 48624';
  static const String shortAddress = '127 E Maple St.';
  static const String cityState = 'Gladwin, MI';
  static const String hours = 'Mon – Sat: 11:00 AM – 5:00 PM\nClosed Sundays';
  static const String shortHours = 'Mon–Sat 11 AM – 5 PM';
  static const String privateShowings = 'Available by Appointment';
  static const String phoneDisplay = '989-256-3040';
  static const String phoneDial = '9892563040';
  static const String mapsUrl =
      'https://maps.google.com/?q=127+E+Maple+St+Gladwin+MI+48624';

  static const String heroAsset = 'assets/images/golden-tree-hero.webp';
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
    title: 'Victorian Gold Brooch',
    price: '\$245',
    assetPath: 'assets/images/sample-1-png.webp',
    description:
        'Fine vintage brooch photographed in chiaroscuro velvet studio lighting. Call the gallery to check in-store availability.',
  ),
  TreasureItem(
    id: 2,
    category: TreasureCategory.home,
    title: 'Tiffany-Style Lamp',
    price: '\$390',
    assetPath: 'assets/images/sample-2-png.webp',
    description:
        'Warm leaded-glass accent lamp paired with rich mahogany tones, curated for classic living spaces.',
  ),
  TreasureItem(
    id: 3,
    category: TreasureCategory.rare,
    title: 'Gilded Bone China Trio',
    price: '\$165',
    assetPath: 'assets/images/sample-3-png.webp',
    description:
        'Delicate gold-trimmed porcelain teacup, saucer, and plate set from our Rare Finds showcase.',
  ),
  TreasureItem(
    id: 4,
    category: TreasureCategory.style,
    title: 'Brass Pocket Watch',
    price: '\$210',
    assetPath: 'assets/images/sample-4-png.webp',
    description:
        'Heirloom brass pocket timepiece featuring crisp dial detail and vintage patina.',
  ),
  TreasureItem(
    id: 5,
    category: TreasureCategory.home,
    title: 'Mahogany Armchair',
    price: '\$580',
    assetPath: 'assets/images/sample-5-png.webp',
    description:
        'Carved heirloom mahogany armchair with classic upholstery—ready for your study or parlor.',
  ),
  TreasureItem(
    id: 6,
    category: TreasureCategory.rare,
    title: 'Sterling Tea Service',
    price: '\$640',
    assetPath: 'assets/images/sample-6-png.webp',
    description:
        'Matched sterling silver and crystal service set curated for collectors and formal entertaining.',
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

const List<GalleryPhoto> kGalleryPhotos = [
  GalleryPhoto(
    title: '01. Macro Jewelry & Watches',
    subtitle: 'Chiaroscuro velvet studio lighting',
    assetPath: 'assets/images/sample-1-png.webp',
    isStudio: true,
  ),
  GalleryPhoto(
    title: '02. Lighting & Interiors',
    subtitle: 'Warm Tiffany-style lamp & mahogany',
    assetPath: 'assets/images/sample-2-png.webp',
    isStudio: true,
  ),
  GalleryPhoto(
    title: '03. Porcelain & Fine China',
    subtitle: 'Soft diffused museum spotlighting',
    assetPath: 'assets/images/sample-3-png.webp',
    isStudio: true,
  ),
  GalleryPhoto(
    title: '04. Heirloom Timepieces',
    subtitle: 'Crisp brass & dial detail',
    assetPath: 'assets/images/sample-4-png.webp',
    isStudio: true,
  ),
  GalleryPhoto(
    title: '05. Heirloom Furniture',
    subtitle: 'Architectural gallery framing',
    assetPath: 'assets/images/sample-5-png.webp',
    isStudio: true,
  ),
  GalleryPhoto(
    title: '06. Silver & Crystal',
    subtitle: 'Editorial tabletop composition',
    assetPath: 'assets/images/sample-6-png.webp',
    isStudio: true,
  ),
  GalleryPhoto(
    title: '07. Natural Light Capture',
    subtitle: 'Field & gallery product detail',
    assetPath: 'assets/images/sample-6-jpg.webp',
    isStudio: false,
  ),
  GalleryPhoto(
    title: '08. Gallery Detail Study',
    subtitle: 'High-res appraisal & catalog framing',
    assetPath: 'assets/images/sample-2-JPG.webp',
    isStudio: false,
  ),
  GalleryPhoto(
    title: '09. Ambient Composition',
    subtitle: 'Warm depth-of-field styling',
    assetPath: 'assets/images/sample-4-JPG.webp',
    isStudio: false,
  ),
  GalleryPhoto(
    title: '10. Showcase Perspective',
    subtitle: 'Marketplace & web ready',
    assetPath: 'assets/images/sample-3-JPG.webp',
    isStudio: false,
  ),
  GalleryPhoto(
    title: '11. Classic Framing',
    subtitle: 'Balanced color & contrast',
    assetPath: 'assets/images/sample-5-JPG.webp',
    isStudio: false,
  ),
  GalleryPhoto(
    title: '12. Editorial Styling',
    subtitle: 'Rich mood & vintage lighting',
    assetPath: 'assets/images/sample-1-jpeg.webp',
    isStudio: false,
  ),
  GalleryPhoto(
    title: '13. Curated Feature Shot',
    subtitle: 'Flyer & social ready capture',
    assetPath: 'assets/images/sample-1-webp.webp',
    isStudio: false,
  ),
  GalleryPhoto(
    title: '14. Studio Archive Shot',
    subtitle: 'Fast-loading archival preview',
    assetPath: 'assets/images/sample-1-jpg.webp',
    isStudio: false,
  ),
];
