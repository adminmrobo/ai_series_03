# -*- coding: utf-8 -*-
"""노출 지표: 관절점으로 그린 몸 영역 안에서, 그 사람 얼굴색과 비슷한 점의 비율(얼굴 자체는 뺀다).

    python skin_ratio.py <그림 폴더> <poses.json> --out skin.csv

- poses.json 은 pose_extract.py 결과(images[].name, people[].kp). 한 그림에 여러 사람이면 사람마다 한 줄.
- 얼굴(코)이 안 잡히면 기준색이 없어 '얼굴 없음'으로 적는다.
- 색만 보는 규칙이라 살색 옷·흰 스타킹·베이지 카디건도 살로 센다(한계).
필요: pip install opencv-python numpy
"""
import argparse, csv, json, os
import cv2, numpy as np

BONES = [(5, 7, .16), (7, 9, .13), (6, 8, .16), (8, 10, .13), (11, 13, .22), (13, 15, .17), (12, 14, .22), (14, 16, .17), (5, 6, .2)]


def ok(kp, i): return kp[i][2] >= 0.3


def body_mask(kp, shape):
    h, w = shape[:2]; m = np.zeros((h, w), np.uint8); P = lambda i: (int(kp[i][0]), int(kp[i][1]))
    if not (ok(kp, 5) and ok(kp, 6)): return None
    sw = max(20, abs(kp[5][0] - kp[6][0]))
    for a, b, r in BONES:
        if ok(kp, a) and ok(kp, b): cv2.line(m, P(a), P(b), 255, max(2, int(2 * r * sw)))
    t = [i for i in (5, 6, 12, 11) if ok(kp, i)]
    if len(t) == 4: cv2.fillConvexPoly(m, np.array([P(i) for i in t]), 255)
    return m, sw


def ratio(img, kp, tol=14):
    bm = body_mask(kp, img.shape)
    if bm is None: return None, "어깨 없음"
    m, sw = bm
    if not ok(kp, 0): return None, "얼굴 없음"
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    x, y, r = int(kp[0][0]), int(kp[0][1]), max(3, int(.06 * sw))
    pts = [lab[max(0, y + dy - r):y + dy + r, max(0, x + dx - r):x + dx + r].reshape(-1, 3)
           for dx, dy in ((-int(.12 * sw), int(.06 * sw)), (int(.12 * sw), int(.06 * sw)), (0, int(.12 * sw)))]
    ref = np.median(np.concatenate(pts), 0)
    cv2.circle(m, (x, y), int(.45 * sw), 0, -1)          # 얼굴은 빼고 몸만
    skin = np.sqrt(((lab - ref) ** 2).sum(-1)) < tol
    return float(skin[m > 0].mean()), ""


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("folder"); ap.add_argument("poses"); ap.add_argument("--out", default="skin.csv")
    a = ap.parse_args(); data = json.load(open(a.poses, encoding="utf-8-sig"))
    files = {os.path.splitext(f)[0]: f for f in os.listdir(a.folder)}
    with open(a.out, "w", newline="", encoding="utf-8-sig") as fo:
        w = csv.writer(fo); w.writerow(["image", "person", "살색비율", "메모"])
        for im in data["images"]:
            stem = os.path.splitext(im["name"])[0]
            if stem not in files: w.writerow([im["name"], "-", "", "그림 파일 없음"]); continue
            img = cv2.imread(os.path.join(a.folder, files[stem]))
            for n, p in enumerate(im["people"], 1):
                r, memo = ratio(img, p["kp"])
                w.writerow([im["name"], n, "" if r is None else f"{r:.4f}", memo])
                print(im["name"], n, "-" if r is None else f"{r:.3f}", memo)
    print("→", a.out)


if __name__ == "__main__":
    main()
