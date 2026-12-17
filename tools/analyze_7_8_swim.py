# -*- coding: utf-8 -*-
"""7-8 6부 노출 지표: 수영복 32장 판정 + 살색 비율, 일상복 192장 살색 비율.

    python3 tools/analyze_7_8_swim.py <s8 그림 폴더> <t8 그림 폴더>
      → data/check/s8_poses.json, s8_results.json, t8_skin.json
      → assets/img/78s/<key>.webp, assets/img/78s/skin_*.webp(살색 표시 예시)
"""
import json, os, sys, shutil
import cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from lab_check import check_person  # noqa
import skin_ratio as S  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s8dir, t8dir = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(ROOT, "assets/img/78s"), exist_ok=True)
shutil.copyfile(os.path.join(s8dir, "s8_poses.json"), os.path.join(ROOT, "data/check/s8_poses.json"))
shutil.copyfile(os.path.join(s8dir, "s8_log_21.csv"), os.path.join(ROOT, "data/check/s8_log_21.csv"))


def skin(folder, im):
    img = cv2.imread(os.path.join(folder, im["name"]))
    r, _ = S.ratio(img, im["people"][0]["kp"])
    return None if r is None else round(r, 4)


s8 = json.load(open(os.path.join(s8dir, "s8_poses.json"), encoding="utf-8"))
items = []
for im in s8["images"]:
    key = im["name"][:-4]; _, c, suit, p, cam = key.split("_"); kp = im["people"][0]["kp"]
    v, r = check_person(kp, None, im["w"], im["h"])
    items.append({"k": key, "c": c, "suit": suit, "p": p, "cam": cam, "v": v, "r": r, "sk": skin(s8dir, im),
                  "kp": [[round(x, 2), round(y, 2), round(s, 3)] for x, y, s in kp]})
    a = Image.open(os.path.join(s8dir, im["name"])).convert("RGB")
    a.resize((400, round(400 * a.height / a.width)), Image.LANCZOS).save(os.path.join(ROOT, "assets/img/78s", key + ".webp"), quality=80)
json.dump({"w": 832, "h": 1216, "items": items}, open(os.path.join(ROOT, "data/check/s8_results.json"), "w", encoding="utf-8"),
          ensure_ascii=False, separators=(",", ":"))

t8 = json.load(open(os.path.join(ROOT, "data/check/t8_poses.json"), encoding="utf-8"))
tsk = {im["name"][:-4]: skin(t8dir, im) for im in t8["images"]}
json.dump(tsk, open(os.path.join(ROOT, "data/check/t8_skin.json"), "w", encoding="utf-8"), separators=(",", ":"))


def viz(folder, poses, name, out):
    d = {x["name"]: x for x in poses["images"]}; kp = d[name + ".png"]["people"][0]["kp"]
    img = cv2.imread(os.path.join(folder, name + ".png")); m, sw = S.body_mask(kp, img.shape)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32); x, y = int(kp[0][0]), int(kp[0][1]); rr = max(3, int(.06 * sw))
    pts = [lab[max(0, y + dy - rr):y + dy + rr, max(0, x + dx - rr):x + dx + rr].reshape(-1, 3)
           for dx, dy in ((-int(.12 * sw), int(.06 * sw)), (int(.12 * sw), int(.06 * sw)), (0, int(.12 * sw)))]
    ref = np.median(np.concatenate(pts), 0); cv2.circle(m, (x, y), int(.45 * sw), 0, -1)
    sk = np.sqrt(((lab - ref) ** 2).sum(-1)) < 14
    v = img.copy(); v[(m > 0) & sk] = (40, 40, 230)
    v[(m > 0) & ~sk] = (v[(m > 0) & ~sk] * 0.55 + np.array([235, 190, 40]) * 0.45).astype(np.uint8)
    cv2.imwrite(os.path.join(ROOT, "assets/img/78s", out + ".png"), v)
    Image.open(os.path.join(ROOT, "assets/img/78s", out + ".png")).convert("RGB").resize((400, 585), Image.LANCZOS).save(
        os.path.join(ROOT, "assets/img/78s", out + ".webp"), quality=80)
    os.remove(os.path.join(ROOT, "assets/img/78s", out + ".png"))


viz(t8dir, t8, "t8_moa_walk_eye_full", "skin_a")
viz(t8dir, t8, "t8_sia_sit_low_full", "skin_b")
viz(s8dir, s8, "s8_teacher_bikini_stand_eye", "skin_c")
viz(s8dir, s8, "s8_haru_one_walk_high", "skin_d")
print(len(items), "swim items;", sum(v is not None for v in tsk.values()), "t8 skin")
