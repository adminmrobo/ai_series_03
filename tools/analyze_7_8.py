# -*- coding: utf-8 -*-
"""7-8 시험지 192장 분석: 서버의 뼈대 검사 결과(t8_poses.json)를 같은 규칙으로 다시 판정하고 페이지용 자료를 만든다.

    python3 tools/analyze_7_8.py <out_21 폴더> <t8_poses.json>
      → data/check/t8_poses.json (관절점 원본 보관)
      → data/check/t8_results.json (페이지 자료)
      → assets/img/78/<key>.webp (세로 400px 축소), assets/img/card_7-8.webp (표지)
"""
import json, os, sys, shutil, collections
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from lab_check import check_person  # noqa: E402  같은 규칙(관문 ②)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_dir, poses = sys.argv[1], sys.argv[2]
data = json.load(open(poses, encoding="utf-8-sig"))
os.makedirs(os.path.join(ROOT, "assets/img/78"), exist_ok=True)
shutil.copyfile(poses, os.path.join(ROOT, "data/check/t8_poses.json"))

items = []
for im in data["images"]:
    key = im["name"][:-4]
    _, c, p, cam, fr = key.split("_")
    kp = im["people"][0]["kp"]
    v, rules = check_person(kp, None, im["w"], im["h"])
    items.append({"k": key, "c": c, "p": p, "cam": cam, "s": "A" if fr == "full" else "B", "v": v,
                  "r": [x for x in rules],
                  "kp": [[round(x, 2), round(y, 2), round(s, 3)] for x, y, s in kp]})
    a = Image.open(os.path.join(src_dir, im["name"])).convert("RGB")
    a.resize((400, round(400 * a.height / a.width)), Image.LANCZOS).save(os.path.join(ROOT, "assets/img/78", key + ".webp"), quality=80)

# 표지: 인물 넷 × 카메라 넷 중 여덟 장
pick = ["haru_jump_eye_full", "sia_lean_low_full", "moa_walk_eye_full", "teacher_walk_vlow_full",
        "haru_stand_vlow_full", "sia_sit_high_full", "moa_jump_low_full", "teacher_lean_high_full"]
cov = Image.new("RGB", (1600, 800), "white")
for i, k in enumerate(pick):
    a = Image.open(os.path.join(src_dir, f"t8_{k}.png")).convert("RGB").resize((400, 585), Image.LANCZOS).crop((0, 10, 400, 410))
    cov.paste(a, ((i % 4) * 400, (i // 4) * 400))
cov.save(os.path.join(ROOT, "assets/img/card_7-8.webp"), quality=82)
cov.convert("RGB").save(os.path.join(ROOT, "assets/img/og_7-8.jpg"), quality=82)

cnt = collections.Counter(x["v"] for x in items)
json.dump({"w": data["images"][0]["w"], "h": data["images"][0]["h"], "items": items},
          open(os.path.join(ROOT, "data/check/t8_results.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(items), dict(cnt))
