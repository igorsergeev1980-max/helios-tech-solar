#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_media.py — кінематографічні медіа для сайту ГЕЛІОС ТЕХ через Gemini API (Veo + Imagen).

База — перевірений підхід Ігоря (veo_img2video.py): тільки stdlib, без SDK,
ендпойнт generativelanguage.googleapis.com/v1beta, заголовок x-goog-api-key,
:predictLongRunning + опитування операції + завантаження MP4.

ЩО РОБИТЬ
---------
1) VIDEO (за замовчуванням): бере РЕАЛЬНІ фото об'єктів Максима і робить з них
   короткі кінематографічні ролики (image-to-video) — як hero-відео на топ-сайтах,
   але на справжніх установках. Зберігає у assets/video/ai-XX.mp4.
2) IMAGE (прапорець --images): генерує преміальні банерні зображення через Imagen
   (text-to-image). Зберігає у assets/img/ai-XX.jpg.

Разом <= 10 одиниць (5 відео + 5 фото), як домовлено.

ЗАПУСК
------
  set GEMINI_API_KEY=ВАШ_КЛЮЧ            (Windows; *nix: export GEMINI_API_KEY=...)
  python tools/generate_media.py                 # лише 5 відео з реальних фото
  python tools/generate_media.py --images        # + 5 зображень Imagen
  python tools/generate_media.py --model veo-3.1-lite-generate-preview   # дешевше

УВАГА ПРО ОПЛАТУ: Veo в Gemini API — лише ПЛАТНИЙ тариф (без безкоштовного).
Орієнтовно fast ~ $0.10/с (8 с ~ $0.80/ролик). 5 роликів ~ $4. Перевіряйте актуальні ціни.
"""

import argparse, base64, json, mimetypes, os, sys, time, urllib.error, urllib.request

BASE_URL = "https://generativelanguage.googleapis.com/v1beta"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(ROOT, "assets", "img")
VID_DIR = os.path.join(ROOT, "assets", "video")

# Моделі Veo (Gemini API, чер. 2026): veo-3.1-generate-preview / -fast- / -lite- / veo-3.0-generate-001
DEFAULT_VIDEO_MODEL = "veo-3.1-fast-generate-preview"
IMAGEN_MODEL = "imagen-4.0-generate-001"   # за потреби: imagen-3.0-generate-002

# --- 5 РОЛИКІВ із реальних фото: (вихідне_фото_у_assets/img, кінопромпт) ---
VIDEO_JOBS = [
    ("hero-roof-black-bluesky-1280.jpg",
     "Slow cinematic dolly-in over modern black solar panels on a tiled roof, soft clouds drifting in a deep blue sky, gentle golden sunlight, premium real-estate commercial look, subtle parallax, no text."),
    ("roof-golden-hour-1200.jpg",
     "Cinematic push-in on solar panels glowing in warm golden-hour light, soft lens flare, calm and premium mood, slight camera rise, no text."),
    ("ground-mount-yard-1200.jpg",
     "Slow smooth pan across a ground-mounted solar array on green grass, gentle breeze, blue sky with soft clouds, clean-energy commercial feel, no text."),
    ("roof-beige-bluesky-1200.jpg",
     "Drone-style slow rise revealing solar panels on a house roof against a vivid blue sky, crisp and bright, premium cinematic motion, no text."),
    ("eq-deye-screen-1200.jpg",
     "Subtle macro push-in on a glowing solar inverter display showing energy flow, soft focus shift, high-tech premium ambience, no text."),
]

# --- 5 ЗОБРАЖЕНЬ Imagen (опційно, --images) ---
IMAGE_JOBS = [
    "Cinematic wide banner: modern home with rooftop solar panels at sunrise, warm light, ultra clean premium look, photorealistic, no text.",
    "Close-up of sleek black monocrystalline solar panels with blue sky reflection, crisp detail, premium product photography, no text.",
    "A happy Ukrainian family in a bright modern home with lights on during sunset, concept of energy independence, photorealistic, warm, no text.",
    "Aerial view of a private house with a full rooftop solar installation, lush green yard, blue sky, premium real-estate look, no text.",
    "Abstract premium hero background: golden sun rays over a field of solar panels, soft gradient, cinematic, minimal, no text.",
]


def _req(url, api_key, payload=None, timeout=120, to_file=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data else "GET")
    req.add_header("x-goog-api-key", api_key)
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if to_file:
                with open(to_file, "wb") as f:
                    while True:
                        chunk = resp.read(1 << 16)
                        if not chunk:
                            break
                        f.write(chunk)
                return None
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError("HTTP %s: %s" % (e.code, e.read().decode("utf-8", "replace"))) from None


def gen_video(src_name, prompt, model, api_key, aspect="16:9", resolution="720p", duration=8):
    src = os.path.join(IMG_DIR, src_name)
    if not os.path.exists(src):
        print("  ПРОПУСК (немає файлу): %s" % src_name); return None
    with open(src, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    mime = mimetypes.guess_type(src)[0] or "image/jpeg"
    payload = {
        "instances": [{"prompt": prompt, "image": {"inlineData": {"mimeType": mime, "data": b64}}}],
        "parameters": {"aspectRatio": aspect, "resolution": resolution,
                       "durationSeconds": duration, "personGeneration": "allow_adult",
                       "numberOfVideos": 1},
    }
    op = _req("%s/models/%s:predictLongRunning" % (BASE_URL, model), api_key, payload)
    name = op.get("name")
    print("  завдання -> %s" % name)
    deadline = time.time() + 900
    while True:
        st = _req("%s/%s" % (BASE_URL, name), api_key)
        if st.get("done"):
            if "error" in st:
                raise RuntimeError(json.dumps(st["error"]))
            break
        if time.time() > deadline:
            raise TimeoutError("таймаут операції")
        time.sleep(10)
    resp = st.get("response", {}) or {}
    uri = None
    for s in (resp.get("generateVideoResponse", {}) or {}).get("generatedSamples", []) or []:
        uri = (s.get("video", {}) or {}).get("uri") or uri
    for s in resp.get("generatedVideos", []) or []:
        uri = (s.get("video", {}) or {}).get("uri") or uri
    if not uri:
        raise RuntimeError("немає URI відео: %s" % json.dumps(resp)[:800])
    return uri


def gen_image(prompt, model, api_key):
    payload = {"instances": [{"prompt": prompt}],
               "parameters": {"sampleCount": 1, "aspectRatio": "16:9"}}
    resp = _req("%s/models/%s:predict" % (BASE_URL, model), api_key, payload)
    for p in resp.get("predictions", []) or []:
        b = p.get("bytesBase64Encoded") or (p.get("image", {}) or {}).get("bytesBase64Encoded")
        if b:
            return base64.b64decode(b)
    raise RuntimeError("немає зображення у відповіді: %s" % json.dumps(resp)[:800])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=DEFAULT_VIDEO_MODEL)
    ap.add_argument("--images", action="store_true", help="ще й 5 зображень Imagen")
    ap.add_argument("--videos", dest="videos", action="store_true", default=True)
    ap.add_argument("--no-videos", dest="videos", action="store_false")
    ap.add_argument("--resolution", default="720p", choices=["720p", "1080p"])
    ap.add_argument("--duration", type=int, default=8, choices=[4, 6, 8])
    args = ap.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("ПОМИЛКА: задайте GEMINI_API_KEY (платний тариф Gemini). "
                 "Windows: set GEMINI_API_KEY=...   *nix: export GEMINI_API_KEY=...")

    os.makedirs(VID_DIR, exist_ok=True)
    os.makedirs(IMG_DIR, exist_ok=True)

    if args.videos:
        print("== ВІДЕО (image-to-video з реальних фото), модель=%s ==" % args.model)
        for i, (src, prompt) in enumerate(VIDEO_JOBS, 1):
            dest = os.path.join(VID_DIR, "ai-%02d.mp4" % i)
            print("\n[%d/%d] %s" % (i, len(VIDEO_JOBS), src))
            try:
                uri = gen_video(src, prompt, args.model, api_key, "16:9", args.resolution, args.duration)
                if uri:
                    print("  завантаження -> %s" % dest)
                    _req(uri, api_key, to_file=dest, timeout=300)
                    print("  збережено %s (%d байт)" % (dest, os.path.getsize(dest)))
            except Exception as e:
                print("  ПОМИЛКА: %s" % e, file=sys.stderr)

    if args.images:
        print("\n== ЗОБРАЖЕННЯ Imagen, модель=%s ==" % IMAGEN_MODEL)
        for i, prompt in enumerate(IMAGE_JOBS, 1):
            dest = os.path.join(IMG_DIR, "ai-%02d.jpg" % i)
            print("\n[%d/%d] image" % (i, len(IMAGE_JOBS)))
            try:
                data = gen_image(prompt, IMAGEN_MODEL, api_key)
                with open(dest, "wb") as f:
                    f.write(data)
                print("  збережено %s (%d байт)" % (dest, os.path.getsize(dest)))
            except Exception as e:
                print("  ПОМИЛКА: %s" % e, file=sys.stderr)

    print("\nГотово. Відео -> assets/video/ai-*.mp4 | зображення -> assets/img/ai-*.jpg")
    print("Далі скажіть мені — я вставлю ці медіа у hero та секції сайту.")


if __name__ == "__main__":
    main()
