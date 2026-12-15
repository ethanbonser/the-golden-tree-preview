"""Generate lightweight web-thumbs/ and fast-start compressed MP4 TV commercials
without altering any full-resolution print PNGs or camera originals."""

import os
import subprocess
import imageio_ffmpeg
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THUMBS_DIR = os.path.join(ROOT, "web-thumbs")
os.makedirs(THUMBS_DIR, exist_ok=True)

SOURCES = [
    ("01-brand-assets/logo-circular-seal.png", "logo-circular-seal.webp", 480),
    ("01-brand-assets/logo-crest-badge.png", "logo-crest-badge.webp", 480),
    ("01-brand-assets/logo-crest-midnight-edition.png", "logo-crest-midnight-edition.webp", 480),
    ("01-brand-assets/golden-tree-hero.png", "golden-tree-hero.webp", 960),
    ("02_InStore_Checkout/window-cling-door-decal.png", "window-cling-door-decal.webp", 480),
    ("03_Local_Marketing/social-template-style-sparkle.png", "social-template-style-sparkle.webp", 480),
    ("05-print-and-digital-flyers/flyer-digital.png", "flyer-digital.webp", 480),
    ("05-print-and-digital-flyers/service-hours-flyer.png", "service-hours-flyer.webp", 480),
    ("05_Store_Addons_and_Pitch/business-card-front.png", "business-card-front.webp", 480),
    ("05_Store_Addons_and_Pitch/loyalty-card-front.png", "loyalty-card-front.webp", 640),
    ("05_Store_Addons_and_Pitch/loyalty-card-back.png", "loyalty-card-back.webp", 480),
    ("05_Store_Addons_and_Pitch/thank-you-review-card.png", "thank-you-review-card.webp", 480),
    ("05_Store_Addons_and_Pitch/sign-style-sparkle.png", "sign-style-sparkle.webp", 480),
    ("06-signage-and-banners/lawn-sign-arrow.png", "lawn-sign-arrow.webp", 480),
    ("06-signage-and-banners/store-desk-banner.png", "store-desk-banner.webp", 480),
    ("06-signage-and-banners/flag-design.png", "flag-design.webp", 480),
    ("07-gift-certificates-and-cards/gift-certificate.png", "gift-certificate.webp", 800),
    ("07-gift-certificates-and-cards/gift-card-front.png", "gift-card-front.webp", 640),
    ("08-social-media/facebook-banner-gallery-edition.png", "facebook-banner-gallery-edition.webp", 480),
    ("08-social-media/holidays/holiday-09-thanksgiving.png", "holiday-09-thanksgiving.webp", 480),
    ("10-qr-codes/qr-website.png", "qr-website.webp", 480),
    ("10-qr-codes/qr-mobile-app.png", "qr-mobile-app.webp", 480),
    ("10-qr-codes/qr-vcard.png", "qr-vcard.webp", 480),
    ("09-photography-samples/Sample (1).png", "sample-1-png.webp", 800),
    ("09-photography-samples/Sample (2).png", "sample-2-png.webp", 800),
    ("09-photography-samples/Sample (3).png", "sample-3-png.webp", 800),
    ("09-photography-samples/Sample (4).png", "sample-4-png.webp", 800),
    ("09-photography-samples/Sample (5).png", "sample-5-png.webp", 800),
    ("09-photography-samples/Sample (6).png", "sample-6-png.webp", 800),
    ("09-photography-samples/Sample (6).jpg", "sample-6-jpg.webp", 640),
    ("09-photography-samples/Sample (2).JPG", "sample-2-JPG.webp", 640),
    ("09-photography-samples/Sample (4).JPG", "sample-4-JPG.webp", 640),
    ("09-photography-samples/Sample (3).JPG", "sample-3-JPG.webp", 640),
    ("09-photography-samples/Sample (5).JPG", "sample-5-JPG.webp", 640),
    ("09-photography-samples/Sample (1).jpeg", "sample-1-jpeg.webp", 640),
    ("09-photography-samples/Sample (1).webp", "sample-1-webp.webp", 640),
    ("09-photography-samples/Sample (1).jpg", "sample-1-jpg.webp", 640),
]


def build_thumbs() -> None:
    total_kb = 0
    for src_rel, out_name, max_dim in SOURCES:
        src = os.path.join(ROOT, src_rel)
        dst = os.path.join(THUMBS_DIR, out_name)
        im = Image.open(src).convert("RGB")
        im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
        im.save(dst, "WEBP", quality=82, method=6)
        total_kb += os.path.getsize(dst) / 1024.0
    print(f"Generated {len(SOURCES)} WebP thumbnails ({total_kb:.1f} KB total)")


def compress_mp4s() -> None:
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    mp4s = [
        "04-tv-ads/ad-1-grand-discovery.mp4",
        "04-tv-ads/ad-2-three-pillars.mp4",
        "04-tv-ads/ad-3-consignment-and-visit.mp4",
    ]
    for rel in mp4s:
        src = os.path.join(ROOT, rel)
        tmp = src + ".tmp.mp4"
        before_mb = os.path.getsize(src) / (1024 * 1024)
        subprocess.run(
            [
                ffmpeg, "-y", "-i", src,
                "-c:v", "libx264", "-crf", "24", "-preset", "medium",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                tmp,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        os.replace(tmp, src)
        after_mb = os.path.getsize(src) / (1024 * 1024)
        print(f"Compressed {rel}: {before_mb:.1f} MB -> {after_mb:.1f} MB")


if __name__ == "__main__":
    build_thumbs()
    compress_mp4s()
