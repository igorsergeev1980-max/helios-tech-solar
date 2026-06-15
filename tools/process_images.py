# -*- coding: utf-8 -*-
"""
Обробка реальних фото Геліос Тех під сайт:
- виправлення EXIF-орієнтації
- м'яке покращення (контраст/колір/різкість)
- генерація адаптивних WebP (480/768/1280/1920) + JPEG-фолбек 1280
- збереження в assets/img/<slug>-<width>.webp
Оригінали не змінюються.
"""
import os, glob
from PIL import Image, ImageOps, ImageEnhance

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(SRC, "assets", "img")
os.makedirs(OUT, exist_ok=True)

# мапа: оригінал -> семантичний slug + категорія
MAP = {
    "WhatsApp Image 2026-06-15 at 20.24.30 (1).jpeg": ("hero-roof-black-bluesky", "hero"),
    "WhatsApp Image 2026-06-15 at 20.24.53.jpeg":     ("roof-golden-hour", "portfolio"),
    "WhatsApp Image 2026-06-15 at 20.24.53 (1).jpeg": ("roof-beige-bluesky", "portfolio"),
    "WhatsApp Image 2026-06-15 at 20.24.35.jpeg":     ("roof-pink-house", "portfolio"),
    "WhatsApp Image 2026-06-15 at 20.24.35 (1).jpeg": ("roof-pink-house-2", "portfolio"),
    "WhatsApp Image 2026-06-15 at 20.24.23 (6).jpeg": ("ground-mount-garden", "portfolio"),
    "WhatsApp Image 2026-06-15 at 20.24.52.jpeg":     ("ground-mount-yard", "portfolio"),
    "WhatsApp Image 2026-06-15 at 20.24.30.jpeg":     ("team-ground-mount", "team"),
    "WhatsApp Image 2026-06-15 at 20.24.52 (1).jpeg": ("team-installer-roof", "team"),
    "WhatsApp Image 2026-06-15 at 20.25.04.jpeg":     ("team-installer-drill", "team"),
    "WhatsApp Image 2026-06-15 at 20.24.23 (1).jpeg": ("team-master-inverter", "team"),
    "WhatsApp Image 2026-06-15 at 20.24.23.jpeg":     ("eq-inverter-deye", "equipment"),
    "WhatsApp Image 2026-06-15 at 20.24.23 (3).jpeg": ("eq-inverter-install", "equipment"),
    "WhatsApp Image 2026-06-15 at 20.24.23 (2).jpeg": ("eq-deye-batteries", "equipment"),
    "WhatsApp Image 2026-06-15 at 20.24.23 (4).jpeg": ("eq-deye-screen", "equipment"),
    "WhatsApp Image 2026-06-15 at 20.24.23 (5).jpeg": ("eq-distribution-box", "equipment"),
    "WhatsApp Image 2026-06-15 at 20.25.20.jpeg":     ("eq-install-veranda", "equipment"),
    "WhatsApp Image 2026-06-15 at 20.25.20 (1).jpeg": ("eq-install-wall", "equipment"),
    "WhatsApp Image 2026-06-15 at 20.22.53.jpeg":     ("business-card", "data"),
}

# зони пошуку оригіналів
def find(name):
    for base in (SRC, os.path.join(SRC, "_extracted")):
        p = os.path.join(base, name)
        if os.path.exists(p):
            return p
    return None

WIDTHS = [480, 768, 1280, 1920]

def enhance(im):
    im = ImageOps.exif_transpose(im)          # коректна орієнтація
    im = im.convert("RGB")
    im = ImageOps.autocontrast(im, cutoff=0.4)  # м'яка нормалізація
    im = ImageEnhance.Color(im).enhance(1.06)   # трохи насиченості
    im = ImageEnhance.Contrast(im).enhance(1.03)
    im = ImageEnhance.Sharpness(im).enhance(1.08)
    return im

manifest = []
for name, (slug, cat) in MAP.items():
    src = find(name)
    if not src:
        print("МІСИНГ:", name); continue
    im = enhance(Image.open(src))
    w0, h0 = im.size
    sizes = []
    for w in WIDTHS:
        if w > w0 and sizes:   # не апскейлимо понад оригінал (лишаємо хоч один)
            continue
        ww = min(w, w0)
        hh = round(h0 * ww / w0)
        r = im.resize((ww, hh), Image.LANCZOS)
        fn = f"{slug}-{ww}.webp"
        r.save(os.path.join(OUT, fn), "WEBP", quality=82, method=6)
        sizes.append((ww, hh, fn))
    # jpeg-фолбек ~1280
    jw = min(1280, w0); jh = round(h0 * jw / w0)
    jfn = f"{slug}-{jw}.jpg"
    im.resize((jw, jh), Image.LANCZOS).save(os.path.join(OUT, jfn), "JPEG", quality=84, optimize=True, progressive=True)
    manifest.append((slug, cat, w0, h0, sizes, jfn))
    print(f"OK  {cat:9} {slug:24} {w0}x{h0}  -> {len(sizes)} webp")

print(f"\nГотово: {len(manifest)} зображень оброблено у assets/img/")
