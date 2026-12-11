"""One-command custom domain updater for The Golden Tree brand suite.
Usage: python scripts/update_domain.py https://yourdomain.com
"""

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python scripts/update_domain.py https://yourdomain.com")
        sys.exit(1)

    base = sys.argv[1].rstrip("/")
    web_url = f"{base}/"
    app_url = f"{base}/03-mobile-app/"
    host_label = base.replace("https://", "").replace("http://", "")

    # 1. Update scripts/generate_qr_codes.py
    qr_script = os.path.join(ROOT, "scripts", "generate_qr_codes.py")
    with open(qr_script, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = re.sub(r'("slug": "qr-website",\s*"url": ")[^"]+(")', rf"\g<1>{web_url}\g<2>", txt)
    txt = re.sub(r'("slug": "qr-website",[\s\S]*?"subtitle": ")[^"]+(")', rf"\g<1>{host_label}\g<2>", txt)
    txt = re.sub(r'("slug": "qr-mobile-app",\s*"url": ")[^"]+(")', rf"\g<1>{app_url}\g<2>", txt)
    with open(qr_script, "w", encoding="utf-8") as f:
        f.write(txt)
    print("Updated:", qr_script)

    # 2. Update 03_Local_Marketing/google-business-profile-copy.md
    gbp = os.path.join(ROOT, "03_Local_Marketing", "google-business-profile-copy.md")
    with open(gbp, "r", encoding="utf-8") as f:
        gtxt = f.read()
    gtxt = re.sub(r"(\*\*Website:\*\*\s*)https?://\S+", rf"\g<1>{web_url}", gtxt)
    gtxt = re.sub(r"(\*\*Mobile App:\*\*\s*)https?://\S+", rf"\g<1>{app_url}", gtxt)
    with open(gbp, "w", encoding="utf-8") as f:
        f.write(gtxt)
    print("Updated:", gbp)

    # 3. Rebuild QR codes, print assets, and Brand Book PDF
    for script in ["generate_qr_codes.py", "generate_print_assets.py", "build_brand_book.py"]:
        subprocess.run([sys.executable, os.path.join(ROOT, "scripts", script)], check=True)

    print(f"All QR codes, flyers, gift cards, and Brand Book PDF updated to {base}")


if __name__ == "__main__":
    main()
