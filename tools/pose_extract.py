# -*- coding: utf-8 -*-
"""그림 폴더에서 사람 뼈대(COCO 17점)를 뽑아 lab_check.py pose 가 읽는 JSON으로 저장 (회원님 서버에서 실행).

    pip install rtmlib onnxruntime opencv-python
    python pose_extract.py out_21 --jobs jobs.jsonl          → out_21_poses.json
    python lab_check.py pose out_21_poses.json               → 판정표

- 첫 실행 때 rtmlib가 뼈대 모델(onnx)을 내려받습니다. GPU가 없어도 CPU로 장당 1~2초.
- 애니풍 그림에서는 사람을 놓치거나 관절을 잘못 찍기도 합니다. 그런 그림은 '인물 수' 규칙에서 '다시 뽑기'로
  나오므로, 검사기 판정과 실제 그림을 사람이 함께 봅니다.
- 뼈대 모델은 손목을 늘 2개만 냅니다. 손이 셋인 그림은 lab_check.py vlm(비전 모델 질문)으로 잡습니다.
"""
import argparse, json, os, re, sys


def expect_from_jobs(path):
    exp = {}
    if not path:
        return exp
    for l in open(path, encoding="utf-8-sig"):
        if not l.strip():
            continue
        j = json.loads(l); p = j.get("prompt", "")
        m = re.search(r"Exactly (two|three|four) people", p)
        exp[j["key"]] = {"two": 2, "three": 3, "four": 4}[m.group(1)] if m else (1 if "One person only" in p else None)
    return exp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder"); ap.add_argument("--jobs"); ap.add_argument("--out")
    ap.add_argument("--min-score", type=float, default=0.3, help="사람으로 볼 평균 관절 신뢰도")
    a = ap.parse_args()
    import cv2
    from rtmlib import Body
    body = Body(mode="balanced", backend="onnxruntime", device="cpu")
    exp = expect_from_jobs(a.jobs)
    images = []
    for name in sorted(os.listdir(a.folder)):
        if not name.lower().endswith((".png", ".jpg", ".webp")):
            continue
        img = cv2.imread(os.path.join(a.folder, name))
        if img is None:
            continue
        h, w = img.shape[:2]
        kps, scores = body(img)
        people = []
        for k, s in zip(kps, scores):
            if float(s.mean()) < a.min_score:
                continue
            people.append({"kp": [[float(x), float(y), float(c)] for (x, y), c in zip(k, s)]})
        key = re.sub(r"__v\d+$", "", os.path.splitext(name)[0])
        images.append({"name": name, "w": w, "h": h, "expect_people": exp.get(key), "people": people})
        print(f"{name}: 사람 {len(people)}명")
    out = a.out or a.folder.rstrip("/\\") + "_poses.json"
    json.dump({"images": images}, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    print("→", out)


if __name__ == "__main__":
    main()
