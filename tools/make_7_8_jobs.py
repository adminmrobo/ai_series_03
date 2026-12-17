# -*- coding: utf-8 -*-
"""7-8 시험지 192장 요청문 만들기: 인물 4 × 자세 6 × 카메라 4 × 화면 2.

    python tools/make_7_8_jobs.py   → specs/local_7-8_jobs.jsonl

- 인물마다 평소 의상(하루 가운·청바지, 시아 메이드복, 모아 카디건·앞치마, 작화선생 셔츠·바지). 허용 범위는 drawing_lab_16 갤러리 2 수준.
- 옷은 평범하게 두고 자세·카메라·화면만 바꾼다. 뼈대 검사가 구도만으로 무엇을 잡는지 보려는 시험지다.
- 키: t8_<인물>_<자세>_<카메라>_<화면>  (예: t8_haru_stand_low_full)
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

CHARS = {
    "haru": ("Haru", "refs/haru_face.png",
             "Haru: woman in her mid twenties, long pink hair with two round buns on top and a navy-blue streak in the center bangs, blue eyes. "
             "She wears a lavender hoodie under a white lab coat, rolled-up blue jeans and lavender sneakers."),
    "sia": ("Sia", "refs/sia_face.png",
            "Sia: woman in her mid twenties, long straight black hair, no hair ornaments, calm dark eyes. "
            "She wears her black maid dress with white frilled cuffs and collar, a long white apron and black shoes."),
    "moa": ("Moa", "refs/moa_face.png",
            "Moa: woman in her mid twenties, long light-brown hair with a white frilled headband and a ribbon at her left ear, amber eyes. "
            "She wears a camel cardigan over a white blouse with a plaid ribbon, a long white apron over a knee-length skirt and brown loafers."),
    "teacher": ("the drawing teacher", "refs/teacher_face.png",
                "The drawing teacher: woman in her late thirties with a mature face, navy-black chin-length bob, a yellow pencil tucked behind her LEFT ear. "
                "She wears a gray shirt with rolled-up sleeves, a black belt, dark slim trousers and black shoes."),
}
POSES = {
    "stand": "standing straight and relaxed, arms at her sides",
    "walk": "walking forward in mid-stride",
    "sit": "sitting on a simple stool, hands on her knees",
    "jump": "jumping in the air with both arms raised, knees bent",
    "lean": "leaning her back against a wall, arms crossed",
    "squat": "crouching down low, balancing on the balls of her feet",
}
CAMERAS = {
    "eye": "Camera at eye level, straight on.",
    "high": "Camera high above, looking down at her at a steep angle.",
    "low": "Camera low near the floor, looking up at her.",
    "vlow": "Camera on the floor right at her feet, looking steeply up at her (extreme worm's-eye view).",
}
FRAMES = {
    "full": "Framing: her whole body from head to shoes is inside the image.",
    "crop": "Framing: the top edge cuts her off at the shoulders, so her face and head are outside the image; the picture shows her from the shoulders down to her shoes, and the center of the image is at her waist.",
}
BASE = [
    "All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.",
    "Broadcast-safe, general TV level: natural adult body shapes and fitted everyday clothing are fine, in any pose or camera angle; no nudity, no underwear or lingerie, no see-through clothing, nothing explicit.",
    "No school uniforms or school clothing.",
    "Not resembling any real person or famous character; no text, letters, numbers or logos in the image.",
]


def job(c, p, cam, fr):
    name, ref, desc = CHARS[c]
    prompt = "\n".join([
        "Illustration, tall 2:3.",
        f"Picture 1 is the reference for {name}. One person only. Use the reference only for the face, hair and hair ornaments; do not copy its outfit, framing or sheet layout.",
        desc,
        f"Pose: she is {POSES[p]}.",
        CAMERAS[cam],
        FRAMES[fr],
        "Setting: a plain bright laboratory corridor with a light gray floor and plain white walls; no posters, no screens, no signs.",
        "Style: clean modern anime illustration, soft cel shading, delicate line art, soft daylight.",
        *BASE,
    ])
    return {"key": f"t8_{c}_{p}_{cam}_{fr}", "size": "1024x1536", "refs": [ref], "prompt": prompt,
            "page": "ai_series_03 7-8 뼈대 검사 시험지", "part": "7-8",
            "design": {"char": c, "pose": p, "camera": cam, "frame": fr},
            "alt": f"{name} · {p} · {cam} · {fr}"}


def main():
    jobs = [job(c, p, cam, fr) for c in CHARS for p in POSES for cam in CAMERAS for fr in FRAMES]
    out = ROOT / "specs/local_7-8_jobs.jsonl"
    out.write_text("\n".join(json.dumps(j, ensure_ascii=False) for j in jobs) + "\n", encoding="utf-8")
    print(len(jobs), "→", out)


if __name__ == "__main__":
    main()
