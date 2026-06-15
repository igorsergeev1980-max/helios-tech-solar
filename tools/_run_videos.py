# -*- coding: utf-8 -*-
# Разовый раннер: 5 кино-роликов Veo (image-to-video) из реальных фото.
# Переиспользует уже отправленную операцию для clip #2 (golden-hour), чтобы не платить дважды.
import os, sys, json, base64, time, urllib.request, urllib.error

KEY = os.environ["GEMINI_API_KEY"]
MODEL = "veo-3.1-fast-generate-preview"
BASE = "https://generativelanguage.googleapis.com/v1beta"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "img")
VID = os.path.join(ROOT, "assets", "video")

JOBS = [
    ("hero-roof-black-bluesky-1280.jpg", "Slow cinematic dolly-in over modern black solar panels on a tiled roof, soft clouds drifting in a deep blue sky, gentle golden sunlight, premium real-estate commercial look, no text."),
    ("roof-golden-hour-1200.jpg", "Cinematic push-in on solar panels glowing in warm golden-hour light, soft lens flare, calm premium mood, no text."),
    ("ground-mount-yard-1200.jpg", "Slow smooth pan across a ground-mounted solar array on green grass, gentle breeze, blue sky with soft clouds, clean-energy commercial feel, no text."),
    ("roof-beige-bluesky-1200.jpg", "Drone-style slow rise revealing solar panels on a house roof against a vivid blue sky, crisp and bright, premium cinematic motion, no text."),
    ("eq-deye-screen-1200.jpg", "Subtle macro push-in on a glowing solar inverter display showing energy flow, soft focus shift, high-tech premium ambience, no text."),
]
PRE = {"roof-golden-hour-1200.jpg": "models/veo-3.1-fast-generate-preview/operations/8qrd2o5t2tbp"}


def req(url, payload=None, to=None, timeout=120):
    r = urllib.request.Request(url, data=json.dumps(payload).encode() if payload else None,
                               method="POST" if payload else "GET")
    r.add_header("x-goog-api-key", KEY)
    if payload:
        r.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(r, timeout=timeout) as resp:
        if to:
            with open(to, "wb") as f:
                while True:
                    c = resp.read(65536)
                    if not c:
                        break
                    f.write(c)
            return None
        return json.loads(resp.read().decode())


def submit(src, prompt):
    b64 = base64.b64encode(open(os.path.join(IMG, src), "rb").read()).decode()
    p = {"instances": [{"prompt": prompt, "image": {"bytesBase64Encoded": b64, "mimeType": "image/jpeg"}}],
         "parameters": {"aspectRatio": "16:9", "sampleCount": 1}}
    return req("%s/models/%s:predictLongRunning" % (BASE, MODEL), p).get("name")


ok = 0
for i, (src, prompt) in enumerate(JOBS, 1):
    dest = os.path.join(VID, "ai-%02d.mp4" % i)
    print("[%d/5] %s" % (i, src), flush=True)
    try:
        op = PRE.get(src) or submit(src, prompt)
        print("  op = %s" % op, flush=True)
        deadline = time.time() + 1200
        while True:
            st = req("%s/%s" % (BASE, op))
            if st.get("done"):
                if "error" in st:
                    raise RuntimeError(json.dumps(st["error"]))
                break
            if time.time() > deadline:
                raise TimeoutError("timeout")
            time.sleep(12)
        resp = st.get("response", {}) or {}
        uri = None
        for s in (resp.get("generateVideoResponse", {}) or {}).get("generatedSamples", []) or []:
            uri = (s.get("video", {}) or {}).get("uri") or uri
        for s in resp.get("generatedVideos", []) or []:
            uri = (s.get("video", {}) or {}).get("uri") or uri
        if not uri:
            raise RuntimeError("no uri: %s" % json.dumps(resp)[:600])
        req(uri, to=dest, timeout=300)
        print("  saved %s (%d bytes)" % (dest, os.path.getsize(dest)), flush=True)
        ok += 1
    except Exception as e:
        print("  ERROR: %s" % e, flush=True)

print("DONE: %d/5 видео готово" % ok, flush=True)
