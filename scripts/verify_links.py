"""Read-only link and local asset integrity check for all HTML deliverables."""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "backups", "backups_pre_mobbin_upgrade", "node_modules", "__pycache__", "build", ".dart_tool", "ephemeral"}


def main() -> int:
    broken: list[tuple[str, str]] = []
    html_count = 0

    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fname in sorted(filenames):
            if not fname.endswith(".html"):
                continue
            html_count += 1
            fpath = os.path.join(dirpath, fname)
            text = open(fpath, encoding="utf-8", errors="ignore").read()
            for ref in re.findall(r"""(?:src|href)=["']([^"']+)["']""", text, re.I):
                if ref.startswith(("http://", "https://", "data:", "mailto:", "tel:", "javascript:", "#")):
                    continue
                clean = ref.split("?")[0].split("#")[0]
                if not clean:
                    continue
                target = os.path.normpath(os.path.join(dirpath, clean))
                if not os.path.exists(target):
                    broken.append((os.path.relpath(fpath, ROOT), ref))

    print(f"HTML files scanned: {html_count}")
    print(f"Broken local links/assets: {len(broken)}")
    for src_file, ref in broken:
        print(f"  BROKEN: {src_file} -> {ref}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
