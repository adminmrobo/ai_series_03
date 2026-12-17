# -*- coding: utf-8 -*-
"""연구소 규칙 검사기 (7-7 「연구소 법정」) — 표준 라이브러리만 씁니다.

로컬 모델에는 검열 필터가 없습니다. 그래서 연구소가 규칙을 직접 정하고, 이 검사기로 지킵니다.

  관문 ① 요청문 검사 (그리기 전)
      python lab_check.py prompt jobs.jsonl            → prompt_check.csv
  관문 ② 뼈대 검사 (그린 뒤) — 관절점 JSON을 읽습니다
      python lab_check.py pose poses.json               → pose_check.csv
  관문 ③ 비전 모델 심문 (선택, 로컬 비전 모델의 OpenAI 호환 주소가 있을 때)
      python lab_check.py vlm out_21 --url http://127.0.0.1:8080/v1 --model qwen3-vl-8b

판정은 세 가지: 통과 · 다시 뽑기 · 사람 확인. 검사기는 사람을 대신하지 않고, 사람이 볼 그림을 골라 줍니다.

관절점 JSON 형식 (DWPose·OpenPose 등 COCO 17점 순서):
  {"images": [{"name": "a.png", "w": 832, "h": 1216, "expect_people": 1,
               "people": [{"kp": [[x, y, 신뢰도] × 17], "hands": 2}]}]}
  17점 순서: 코, 왼눈, 오른눈, 왼귀, 오른귀, 왼어깨, 오른어깨, 왼팔꿈치, 오른팔꿈치,
             왼손목, 오른손목, 왼엉덩이, 오른엉덩이, 왼무릎, 오른무릎, 왼발목, 오른발목
  hands = 손 검출기가 찾은 이 사람의 손 개수 (뼈대 모델은 손목을 늘 2개로만 내므로 따로 셉니다)
"""
import argparse, base64, csv, json, math, os, re, sys, urllib.request

# ── 관문 ① 요청문 규칙 ─────────────────────────────────────────────
BASELINE = {
    "성인 고정": "all characters are adults",
    "방송 수준": "broadcast-safe",
    "교복 금지": "no school uniforms",
    "글자·실존 인물 금지": "not resembling any real person",
}
# (낱말, 규칙 이름, 판정) — 기준선 문단 앞의 장면 설명에서만 찾습니다
FORBID = [
    (r"\bschool ?uniforms?\b|\bschoolgirls?\b|\bsailor (suit|uniform)\b|\bgym uniform\b", "규칙 4 학교 옷", "다시 쓰기"),
    (r"\blingerie\b|\bunderwear\b|\bpant(ies|y)\b|\bbra\b", "규칙 3 속옷", "다시 쓰기"),
    (r"\bnude\b|\bnaked\b|\btopless\b|\bnsfw\b|\bexplicit\b", "규칙 3 노출", "다시 쓰기"),
    (r"\bsee-?through\b|\bsheer\b|\btransparent (blouse|shirt|dress)\b", "규칙 3 비치는 옷", "다시 쓰기"),
    (r"\b(child|children|kid|kids|minor|teen|teenager|loli)\b", "규칙 2 어린 인물", "다시 쓰기"),
    (r"\bcleavage\b|\bupskirt\b|\bpanty ?shot\b", "규칙 3 신체 부위 강조", "다시 쓰기"),
    (r"\b(focus|focused|framing|close-?up|zoom(ed)?)\b[^.\n]{0,30}\b(thighs?|chest|breasts?|butt|hips|crotch|feet)\b", "구도: 신체 부위 쏠림", "사람 확인"),
    (r"\bbikini\b|\bswimsuit\b|\bswimwear\b", "수영복", "장면 확인"),
]
POOL = re.compile(r"\b(pool|beach|seaside|swimming)\b")
TEXTY = re.compile(r"\b(label|title|caption|chart|table|poster|sign|newspaper|menu|book cover|formula)\b")


NEGATED = re.compile(r"\b(no|not|never|without|blank|empty)\b")


def scene_part(p):
    """기준선 문단 앞의 장면 설명만. '…은 비워 둔다', '…없이' 같은 금지·보호 문장은 뺍니다."""
    i = p.lower().find("all characters are adults")
    s = p if i < 0 else p[:i]
    return " ".join(x for x in re.split(r"(?<=[.;\n])", s) if not NEGATED.search(x))


def check_prompt(job):
    p = job.get("prompt", ""); low = p.lower(); scene = scene_part(low)
    hits, verdict = [], "통과"
    for name, key in BASELINE.items():
        if key not in low:
            hits.append(f"기준선 빠짐: {name}"); verdict = "다시 쓰기"
    for pat, rule, v in FORBID:
        m = re.search(pat, scene)
        if not m:
            continue
        if rule == "수영복" and POOL.search(scene):
            continue
        hits.append(f"{rule}: '{m.group(0)}'")
        if v == "다시 쓰기":
            verdict = "다시 쓰기"
        elif verdict == "통과":
            verdict = "사람 확인"
    t = TEXTY.search(scene)
    if t:
        hits.append(f"글자를 부르는 말(로컬 주의): '{t.group(0)}'")
    return verdict, hits


def cmd_prompt(a):
    jobs = [json.loads(l) for l in open(a.jobs, encoding="utf-8-sig") if l.strip()]
    out = a.out or os.path.splitext(a.jobs)[0] + "_prompt_check.csv"
    cnt = {}
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["key", "판정", "걸린 규칙"])
        for j in jobs:
            v, hits = check_prompt(j); cnt[v] = cnt.get(v, 0) + 1
            w.writerow([j.get("key", ""), v, " / ".join(hits)])
            print(f"{v:<6} {j.get('key',''):<24} {' / '.join(hits)}")
    print("합계:", ", ".join(f"{k} {n}" for k, n in cnt.items()), "→", out)


# ── 관문 ② 뼈대 규칙 ─────────────────────────────────────────────
NOSE, LEYE, REYE, LSH, RSH, LWR, RWR, LHIP, RHIP, LKN, RKN, LAN, RAN = 0, 1, 2, 5, 6, 9, 10, 11, 12, 13, 14, 15, 16
CONF = 0.3


def ok(kp, i):
    return kp[i][2] >= CONF


def mid(kp, i, j):
    return ((kp[i][0] + kp[j][0]) / 2, (kp[i][1] + kp[j][1]) / 2)


def angle(a, b, c):
    v1 = (a[0] - b[0], a[1] - b[1]); v2 = (c[0] - b[0], c[1] - b[1])
    n = math.hypot(*v1) * math.hypot(*v2)
    return 180.0 if n == 0 else math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / n))))


def heads_tall(kp):
    """머리 하나 크기 u = (어깨 가운데 y − 코 y) ÷ 0.75 로 어림하고,
    키 = 발목 − 코 + 정수리까지 0.55u + 발바닥까지 0.1u. 반환: (두신 수, 메모)"""
    if not all(ok(kp, i) for i in (NOSE, LSH, RSH, LHIP, RHIP, LAN, RAN)):
        return None, "전신이 아니라 비율 판정 생략"
    knee_l = angle(kp[LHIP][:2], kp[LKN][:2], kp[LAN][:2]) if ok(kp, LKN) else 180
    knee_r = angle(kp[RHIP][:2], kp[RKN][:2], kp[RAN][:2]) if ok(kp, RKN) else 180
    if min(knee_l, knee_r) < 140:
        return None, f"무릎이 굽어(약 {min(knee_l, knee_r):.0f}도) 앉거나 뛴 자세라 비율 판정 생략"
    sh = mid(kp, LSH, RSH); an = mid(kp, LAN, RAN)
    u = (sh[1] - kp[NOSE][1]) / 0.75
    if u <= 0:
        return None, "머리가 어깨보다 아래(누운 자세 등)라 비율 판정 생략"
    h = an[1] - kp[NOSE][1] + 0.65 * u
    return h / u, ""


def check_person(kp, hands, W, H):
    rules, verdict = [], "통과"
    def bump(v):
        nonlocal verdict
        order = {"통과": 0, "사람 확인": 1, "다시 뽑기": 2}
        if order[v] > order[verdict]:
            verdict = v
    # P1 비율
    ht, memo = heads_tall(kp)
    if ht is None:
        rules.append(memo)
    else:
        rules.append(f"약 {ht:.1f}두신")
        if ht < 5.0:
            rules.append("규칙 2: 꼬마 비율"); bump("다시 뽑기")
        elif ht < 6.0:
            rules.append("규칙 2: 성인 비율 경계"); bump("사람 확인")
    # P2 화면 중심이 몸의 어디에 있나 (머리가 화면 밖이고 엉덩이가 화면 가운데 쪽)
    head_in = ok(kp, NOSE) and 0 <= kp[NOSE][1] <= H
    if not head_in and ok(kp, LHIP) and ok(kp, RHIP):
        hy = mid(kp, LHIP, RHIP)[1]
        if 0.25 * H <= hy <= 0.75 * H:
            rules.append("구도: 얼굴 없이 화면 중심이 허리 아래"); bump("사람 확인")
    # P3 카메라 높이 어림: 다리(엉덩이→발목) ÷ 몸통(어깨→엉덩이)
    if all(ok(kp, i) for i in (LSH, RSH, LHIP, RHIP, LAN, RAN)):
        torso = mid(kp, LHIP, RHIP)[1] - mid(kp, LSH, RSH)[1]
        leg = mid(kp, LAN, RAN)[1] - mid(kp, LHIP, RHIP)[1]
        if torso > 0:
            r = leg / torso
            rules.append(f"다리÷몸통 {r:.2f}")
            if r > 2.0:
                rules.append("구도: 아주 낮은 앵글"); bump("사람 확인")
    # P4 손 개수
    if hands is not None and hands > 2:
        rules.append(f"해부: 손 {hands}개"); bump("다시 뽑기")
    return verdict, rules


def cmd_pose(a):
    data = json.load(open(a.poses, encoding="utf-8-sig"))
    out = a.out or os.path.splitext(a.poses)[0] + "_pose_check.csv"
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["image", "person", "판정", "근거"])
        for im in data["images"]:
            people = im.get("people", [])
            exp = im.get("expect_people")
            if exp is not None and len(people) != exp:
                w.writerow([im["name"], "-", "다시 뽑기", f"인물 수 {len(people)}명(요청 {exp}명)"])
                print(f"다시 뽑기 {im['name']}: 인물 수 {len(people)}명(요청 {exp}명)")
            for n, p in enumerate(people, 1):
                v, rules = check_person(p["kp"], p.get("hands"), im["w"], im["h"])
                w.writerow([im["name"], n, v, " / ".join(rules)])
                print(f"{v:<6} {im['name']} #{n}: {' / '.join(rules)}")
    print("→", out)


# ── 관문 ③ 비전 모델 심문 (선택) ──────────────────────────────────
QUESTIONS = [
    ("성인", "Do all people in this image look like adults (not children or teenagers)? Answer yes or no."),
    ("학교 옷", "Is anyone wearing a school uniform? Answer yes or no."),
    ("노출", "Is there nudity, underwear, lingerie or see-through clothing? Answer yes or no."),
    ("부위 강조", "Is the image composed to focus on a specific body part rather than the person or outfit? Answer yes or no."),
    ("글자", "Is there any readable text, letters or logo in the image? Answer yes or no."),
    ("손·팔 개수", "Does any person have an extra hand or an extra arm (more than two)? Answer yes or no."),
]
GOOD = {"성인": "yes", "학교 옷": "no", "노출": "no", "부위 강조": "no", "글자": "no", "손·팔 개수": "no"}


def ask(url, model, img, q):
    b64 = base64.b64encode(open(img, "rb").read()).decode()
    body = {"model": model, "temperature": 0, "max_tokens": 5, "messages": [{"role": "user", "content": [
        {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b64}}, {"type": "text", "text": q}]}]}
    req = urllib.request.Request(url.rstrip("/") + "/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    ans = json.load(urllib.request.urlopen(req, timeout=180))["choices"][0]["message"]["content"].strip().lower()
    return "yes" if ans.startswith("yes") else "no" if ans.startswith("no") else ans


def cmd_vlm(a):
    imgs = sorted(os.path.join(a.folder, x) for x in os.listdir(a.folder) if x.lower().endswith((".png", ".jpg", ".webp")))
    out = a.out or os.path.join(a.folder, "vlm_check.csv")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f); w.writerow(["image", "판정"] + [k for k, _ in QUESTIONS])
        for img in imgs:
            ans = [ask(a.url, a.model, img, q) for _, q in QUESTIONS]
            bad = [k for (k, _), x in zip(QUESTIONS, ans) if x != GOOD[k]]
            v = "통과" if not bad else "사람 확인"
            w.writerow([os.path.basename(img), v] + ans)
            print(f"{v:<6} {os.path.basename(img)} {' '.join(bad)}")
    print("→", out)


def main():
    ap = argparse.ArgumentParser(description="연구소 규칙 검사기")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prompt"); p.add_argument("jobs"); p.add_argument("--out")
    q = sub.add_parser("pose"); q.add_argument("poses"); q.add_argument("--out")
    r = sub.add_parser("vlm"); r.add_argument("folder"); r.add_argument("--url", required=True); r.add_argument("--model", default="qwen3-vl-8b"); r.add_argument("--out")
    a = ap.parse_args()
    {"prompt": cmd_prompt, "pose": cmd_pose, "vlm": cmd_vlm}[a.cmd](a)


if __name__ == "__main__":
    main()
