"""Copy the English site from public/ into the iOS app bundle (ios/PlainMoney/web).

The App Store app runs these pages from the bundle, offline. Ads and analytics are stripped: AdSense is not allowed
inside apps, and the app has no tracking to declare. Run after `python3 build.py`, before building in Xcode.
"""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "public"
OUT = Path(__file__).resolve().parent / "PlainMoney" / "web"

shutil.rmtree(OUT, ignore_errors=True)
(OUT / "assets").mkdir(parents=True)
for f in (SRC / "assets").rglob("*"):
    if f.is_file() and not f.name.startswith("i18n-"):
        dest = OUT / "assets" / f.relative_to(SRC / "assets")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest)
for name in ("favicon.svg", "icon-192.png", "apple-touch-icon.png"):
    shutil.copy2(SRC / name, OUT / name)
for page in SRC.glob("*.html"):
    html = page.read_text()
    # Analytics loader (inline script that defines gtag / dataLayer) and the AdSense tag.
    html = re.sub(r"<script>window\.dataLayer.*?</script>", "", html, flags=re.S)
    html = re.sub(r'<script async src="https://pagead2\.googlesyndication\.com[^"]*"[^>]*></script>', "", html)
    html = re.sub(r'<meta name="google-adsense-account"[^>]*>', "", html)
    html = html.replace('<link rel="manifest" href="/site.webmanifest">', "")
    # The badge and language menu point at other sites or pages the app opens in Safari; they stay as links.
    (OUT / page.name).write_text(html)
print(f"Copied {len(list(OUT.glob('*.html')))} pages to {OUT.relative_to(ROOT)}")
