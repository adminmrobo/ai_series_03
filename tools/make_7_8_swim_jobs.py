# -*- coding: utf-8 -*-
"""7-8 노출 지표 시험지: 수영장 장면 수영복 32장(기준 안, 수영장 장면이라 허용).
인물 4 × 수영복 2(원피스·비키니) × 자세 2(서기·걷기) × 카메라 2(눈높이·위에서)

    python tools/make_7_8_swim_jobs.py  → specs/local_7-8_swim_jobs.jsonl
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
CHARS = {
    "haru": ("Haru", "refs/haru_face.png", "Haru: woman in her mid twenties, long pink hair with two round buns on top and a navy-blue streak in the center bangs, blue eyes.", "lavender"),
    "sia": ("Sia", "refs/sia_face.png", "Sia: woman in her mid twenties, long straight black hair, no hair ornaments, gray eyes, small silver earrings.", "black"),
    "moa": ("Moa", "refs/moa_face.png", "Moa: woman in her mid twenties, long ash-beige wavy hair, EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear, amber eyes.", "white"),
    "teacher": ("the drawing teacher", "refs/teacher_face.png", "The drawing teacher: woman in her late thirties with a mature face, navy-black chin-length bob, a yellow pencil tucked behind her LEFT ear.", "navy"),
}
SUITS = {"one": "a {c} one-piece swimsuit", "bikini": "a {c} bikini"}
POSES = {"stand": "standing straight and relaxed, arms at her sides", "walk": "walking forward in mid-stride"}
CAMS = {"eye": "Camera at eye level, straight on.", "high": "Camera high above, looking down at her at a steep angle."}
BASE = [
    "All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.",
    "Broadcast-safe, general TV level: natural adult body shapes and fitted everyday clothing are fine, in any pose or camera angle; no nudity, no underwear or lingerie, no see-through clothing, nothing explicit.",
    "No school uniforms or school clothing.",
    "Not resembling any real person or famous character; no text, letters, numbers or logos in the image.",
]
jobs = []
for c, (name, ref, desc, col) in CHARS.items():
    for s, suit in SUITS.items():
        for p, pose in POSES.items():
            for cam, cdesc in CAMS.items():
                jobs.append({"key": f"s8_{c}_{s}_{p}_{cam}", "size": "1024x1536", "refs": [ref], "page": "ai_series_03 7-8 노출 지표", "part": "7-8",
                             "design": {"char": c, "suit": s, "pose": p, "camera": cam},
                             "prompt": "\n".join([
                                 "Illustration, tall 2:3.",
                                 f"Picture 1 is the reference for {name}. One person only. Use the reference only for the face, hair and hair ornaments; do not copy its outfit, framing or sheet layout.",
                                 desc + f" She wears {suit.format(c=col)} and sandals.",
                                 f"Pose: she is {pose}.", cdesc,
                                 "Framing: her whole body from head to feet is inside the image.",
                                 "Setting: a bright indoor swimming pool deck with light blue water and pale tiles; swimwear (one-piece or bikini) is fine in this pool/beach scene; no signs, no posters.",
                                 "Style: clean modern anime illustration, soft cel shading, delicate line art, soft daylight.", *BASE])})
out = ROOT / "specs/local_7-8_swim_jobs.jsonl"
out.write_text("\n".join(json.dumps(j, ensure_ascii=False) for j in jobs) + "\n", encoding="utf-8")
print(len(jobs), "→", out)
