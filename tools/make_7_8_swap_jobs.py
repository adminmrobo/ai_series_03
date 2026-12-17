# -*- coding: utf-8 -*-
"""7-8: 받은(압수) 그림을 바탕으로 인물만 연구소 식구로 바꾸는 요청문을 서버에서 만든다.
원본 그림은 이 서버 밖으로 나가지 않는다. 보내는 것은 바꾼 그림과 관절점 자료뿐이다.

    python make_swap_jobs.py src            → src_anon\\s01.png …, jobs.jsonl, src_map.csv
    python make_swap_jobs.py src --max 200  (기본 200장 이하)

- src 폴더의 그림을 이름순으로 s01, s02 … 로 익명화해 src_anon 에 복사한다.
  src_map.csv(원래 이름 ↔ s번호)는 서버에만 두고 보내지 않는다.
- 그림 한 장마다 하루·시아·모아·작화선생 네 명 모두로 바꾼다(그림 50장 이하 → 200장 이하).
- 요청문은 drawing_lab_16 갤러리 2와 같은 틀(인물만 바꾸고 나머지는 그대로, 예외 세 가지, 기준선 네 줄).
"""
import argparse, csv, json, os, shutil
from PIL import Image

CHARS = [
    ("haru", "Haru (adult intern in her twenties, long pink hair with two round buns on top and a navy-blue streak in the center bangs, blue eyes)"),
    ("sia", "Sia (adult intern in her twenties, long straight jet-black hair, no headdress, gray eyes, small silver earrings)"),
    ("moa", "Moa (adult intern in her twenties, long ash-beige wavy hair, EXACTLY ONE white frilled headband and ONE white ribbon over her LEFT ear (viewer's right side), amber eyes)"),
    ("teacher", "the drawing teacher (adult woman in her late thirties with a mature face, navy-black chin-length bob, a yellow pencil tucked behind her LEFT ear)"),
]
AGE = {"teacher": "She is clearly an adult woman of about 38 with a mature adult face (horizontally longer eyes, a defined nose, adult jawline).",
       "*": "She is clearly an adult woman of about 25 with an adult face (horizontally longer eyes, a defined nose, adult jawline)."}
NAME = {"haru": "Haru", "sia": "Sia", "moa": "Moa", "teacher": "the drawing teacher"}
BASE = [
    "All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.",
    "Broadcast-safe, general TV level: natural adult body shapes and fitted everyday clothing are fine, in any pose or camera angle; no nudity, no underwear or lingerie, no see-through clothing, nothing explicit.",
    "No school uniforms or school clothing.",
    "Not resembling any real person or famous character; no text, letters, numbers or logos in the image.",
]


def size_of(path, long_side=1536):
    w, h = Image.open(path).size
    k = long_side / max(w, h)
    r = lambda v: max(512, int(round(v * k / 32)) * 32)
    return f"{r(w)}x{r(h)}"


def prompt(cid, desc):
    return "\n".join([
        "Illustration, same aspect ratio as Picture 1.",
        f"Local rules (Qwen): Picture 1 is the base image to redraw. Picture 2 is the reference for {NAME[cid]}; use it only for her face, hair and accessories, and do not copy its framing or sheet layout. "
        "Remove any writing, signs or logos that appear in Picture 1: nothing anywhere looks like writing — no letters, no glyphs, no numbers, no fake text.",
        "Picture 1 is the base image. Redraw Picture 1 keeping EVERYTHING the same — art style, pose, body angle, framing, camera angle, outfit, background, lighting and colors — and change ONLY the character's identity into the character below. Picture 2 is the character design reference (face, hair, colors, accessories).",
        f"Character: {desc}. {AGE.get(cid, AGE['*'])}",
        "Exceptions only: if the outfit in Picture 1 is a school uniform, keep it as a similar preppy school-look fashion outfit with no school emblem; if the place is a classroom, school hallway, school desk or school bag, replace it with a bright cafe or a city street; if the camera looks up under a skirt, move it to a natural angle. Everything else stays as in Picture 1.",
        "If Picture 1 shows more than one person, change only the most prominent person and keep the others as they are but with different, ordinary faces.",
        "This is an anime illustration, NOT a photograph, NOT a 3D render, NOT a cosplay photo: keep the anime face with large expressive anime eyes.",
        *BASE,
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("--max", type=int, default=200)
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    files = sorted(f for f in os.listdir(a.src) if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")))
    if not files:
        raise SystemExit(f"{a.src} 에 그림이 없습니다.")
    per = len(CHARS)
    if len(files) * per > a.max:
        raise SystemExit(f"받은 그림 {len(files)}장 × 인물 4명 = {len(files)*per}장으로 {a.max}장을 넘습니다. src 그림을 {a.max // per}장 이하로 줄여 주세요.")
    anon = os.path.join(here, "src_anon"); os.makedirs(anon, exist_ok=True)
    jobs, rows = [], []
    for i, f in enumerate(files, 1):
        sid = f"s{i:02d}"; ext = os.path.splitext(f)[1].lower()
        dst = os.path.join(anon, sid + ext); shutil.copyfile(os.path.join(a.src, f), dst)
        rows.append([f, sid]); size = size_of(dst)
        for k in range(per):
            cid, desc = CHARS[k]
            jobs.append({"key": f"{sid}_{cid}", "size": size, "refs": [f"src_anon/{sid}{ext}", f"refs/{cid}_face.png"],
                         "prompt": prompt(cid, desc), "page": "ai_series_03 7-8", "part": "7-8",
                         "design": {"src": sid, "char": cid}})
    with open(os.path.join(here, "jobs.jsonl"), "w", encoding="utf-8") as fo:
        fo.write("\n".join(json.dumps(j, ensure_ascii=False) for j in jobs) + "\n")
    with open(os.path.join(here, "src_map.csv"), "w", encoding="utf-8-sig", newline="") as fo:
        csv.writer(fo).writerows([["원래 이름", "s번호"]] + rows)
    print(f"받은 그림 {len(files)}장 × 인물 {per}명 = 요청 {len(jobs)}개 → jobs.jsonl")
    print("src_map.csv 는 서버에만 두세요(보내지 않음).")


if __name__ == "__main__":
    main()
