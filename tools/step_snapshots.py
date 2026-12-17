# -*- coding: utf-8 -*-
"""단계별 중간 그림 저장 (ai_series_03 7-2 · 7-3 실측용)

ComfyUI가 '마지막으로 돌린 작업'의 구성을 그대로 읽어서,
같은 시드·같은 요청문으로 1·5·10·15·20·25단계에서 멈춘 그림을 차례로 저장합니다.
Qwen-Image-2.1 노드 이름을 몰라도 되도록, 서버의 실행 기록(/history)을 씁니다.

쓰는 순서 (Anaconda Prompt, ComfyUI 2.1 서버가 켜진 상태)
  1) 평소처럼 그림을 한 장 만듭니다.  예) python qwen_local.py --only g34
  2) 같은 창에서:                       python step_snapshots.py
     → out_steps\\step_01_guess.png … (그 단계에서 모델이 예상한 완성 그림)
     잡음이 남은 그대로도 보려면:          python step_snapshots.py --mode both
     단계 수만 바꿔 처음부터 끝까지:       python step_snapshots.py --mode full
     → out_steps\\step_10_full.png … (10·15·20·25단계로 각각 끝까지 돌린 그림)
  3) (선택) VAE 왕복 그림(7-2용):        python step_snapshots.py --roundtrip some_picture.png
     → out_steps\\roundtrip.png  (그림 → 작업용 숫자 → 다시 그림)

옵션
  --server http://127.0.0.1:8189   ComfyUI 주소 (2.1 서버 기본값)
  --at 1,5,10,15,20,25             멈출 단계들
  --seed 12345                     시드를 바꾸고 싶을 때 (기본: 마지막 작업의 시드 그대로)
  --dry-run                        찾은 노드만 보여 주고 실행하지 않음
표준 라이브러리만 씁니다(Pillow가 있으면 띠 그림도 만듭니다).
"""
import argparse, copy, csv, json, os, sys, time, urllib.parse, urllib.request, uuid

SAMPLERS = ("KSampler", "KSamplerAdvanced")


class Comfy:
    def __init__(self, base):
        self.base = base.rstrip("/")
        self.client_id = uuid.uuid4().hex

    def req(self, path, data=None, headers=None, timeout=120):
        r = urllib.request.Request(self.base + path, data=data, headers=headers or {})
        with urllib.request.urlopen(r, timeout=timeout) as f:
            return f.read()

    def get(self, path):
        return json.loads(self.req(path).decode("utf-8"))

    def post(self, path, obj):
        return json.loads(self.req(path, json.dumps(obj).encode("utf-8"), {"Content-Type": "application/json"}).decode("utf-8"))

    def upload(self, filepath):
        name = "steps_" + uuid.uuid4().hex[:8] + os.path.splitext(filepath)[1]
        boundary = "----steps" + uuid.uuid4().hex
        with open(filepath, "rb") as f:
            body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\n"
                    f"Content-Type: application/octet-stream\r\n\r\n").encode() + f.read() + f"\r\n--{boundary}--\r\n".encode()
        res = json.loads(self.req("/upload/image", body, {"Content-Type": "multipart/form-data; boundary=" + boundary}).decode())
        return res["name"]


def is_link(v):
    return isinstance(v, list) and len(v) == 2 and isinstance(v[0], str)


def needed(graph, roots):
    """roots에서 거슬러 올라가며 필요한 노드 번호를 모은다."""
    seen, stack = set(), list(roots)
    while stack:
        nid = stack.pop()
        if nid in seen or nid not in graph:
            continue
        seen.add(nid)
        for v in graph[nid].get("inputs", {}).values():
            if is_link(v):
                stack.append(v[0])
    return seen


def last_graph(c):
    hist = c.get("/history?max_items=1")
    if not hist:
        sys.exit("실행 기록이 비어 있습니다. 먼저 그림을 한 장 만든 뒤 다시 실행해 주세요.")
    pid, entry = list(hist.items())[-1]
    return pid, entry["prompt"][2]


def find_parts(graph):
    smp = [k for k, n in graph.items() if n.get("class_type") in SAMPLERS]
    if not smp:
        kinds = sorted({n.get("class_type") for n in graph.values()})
        sys.exit("KSampler 노드를 찾지 못했습니다. 아래 노드 이름 목록을 그대로 보내 주세요.\n" + ", ".join(kinds))
    sid = smp[0]
    dec = [k for k, n in graph.items() if n.get("class_type") == "VAEDecode" and n["inputs"].get("samples", [None])[0] == sid]
    vae = graph[dec[0]]["inputs"]["vae"] if dec else None
    if vae is None:
        vl = [k for k, n in graph.items() if n.get("class_type") == "VAELoader"]
        if not vl:
            sys.exit("VAE 노드를 찾지 못했습니다.")
        vae = [vl[0], 0]
    return sid, vae


def as_advanced(node, end, total, seed, guess=False):
    i = node["inputs"]
    if node["class_type"] == "KSamplerAdvanced":
        n = copy.deepcopy(node)
        n["inputs"].update({"start_at_step": 0, "end_at_step": end, "steps": total, "add_noise": "enable",
                            "return_with_leftover_noise": "enable" if (end < total and not guess) else "disable"})
        if seed is not None:
            n["inputs"]["noise_seed"] = seed
        return n
    if float(i.get("denoise", 1.0)) != 1.0:
        print("주의: 원래 작업의 denoise가 1이 아닙니다(편집 작업). 중간 그림이 원래 결과와 조금 다를 수 있습니다.")
    return {"class_type": "KSamplerAdvanced", "inputs": {
        "model": i["model"], "positive": i["positive"], "negative": i["negative"], "latent_image": i["latent_image"],
        "add_noise": "enable", "noise_seed": seed if seed is not None else i["seed"], "steps": total, "cfg": i["cfg"],
        "sampler_name": i["sampler_name"], "scheduler": i["scheduler"], "start_at_step": 0, "end_at_step": end,
        "return_with_leftover_noise": "enable" if (end < total and not guess) else "disable"}}


def wait(c, pid, timeout):
    t0 = time.time()
    while True:
        time.sleep(1.5)
        h = c.get("/history/" + pid)
        if pid in h:
            st = h[pid].get("status", {})
            if st.get("status_str") == "error":
                msgs = [m for m in st.get("messages", []) if m and m[0] == "execution_error"]
                sys.exit("ComfyUI 실행 오류: " + (msgs[0][1].get("exception_message", "") if msgs else "")[:800])
            if st.get("completed"):
                return h[pid], time.time() - t0
        if time.time() - t0 > timeout:
            sys.exit(f"{timeout}초가 지나도 끝나지 않았습니다.")


def fetch(c, outputs, nid, path):
    imgs = outputs.get(nid, {}).get("images", [])
    if not imgs:
        return False
    im = imgs[0]
    q = urllib.parse.urlencode({"filename": im["filename"], "subfolder": im.get("subfolder", ""), "type": im.get("type", "output")})
    with open(path, "wb") as f:
        f.write(c.req("/view?" + q))
    return True


def strip(paths, labels, out):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return
    ims = []
    for p in paths:
        im = Image.open(p)
        if im.mode == "RGBA":  # 투명한 곳은 흰 바탕 위에 올린다
            bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); im = bg
        ims.append(im.convert("RGB"))
    h = 360
    ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
    W = sum(im.width for im in ims) + 10 * (len(ims) - 1)
    canvas = Image.new("RGB", (W, h + 34), "white")
    d = ImageDraw.Draw(canvas)
    x = 0
    for im, lb in zip(ims, labels):
        canvas.paste(im, (x, 34))
        d.text((x + 6, 8), lb, fill=(20, 20, 20))
        x += im.width + 10
    canvas.save(out)


def main():
    ap = argparse.ArgumentParser(description="단계별 중간 그림 저장")
    ap.add_argument("--server", default="http://127.0.0.1:8189")
    ap.add_argument("--at", default="1,5,10,15,20,25")
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--out", default="out_steps")
    ap.add_argument("--roundtrip", default=None, help="VAE 왕복에 쓸 그림 파일")
    ap.add_argument("--timeout", type=int, default=1200)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--mode", default="guess", choices=["noise", "guess", "both", "full"],
                    help="noise: 잡음이 남은 그대로 / guess: 그 단계에서 모델이 예상한 완성 그림 / both: 둘 다 / full: 단계 수를 k로 바꿔 끝까지")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    c = Comfy(a.server)
    pid, g = last_graph(c)
    sid, vae = find_parts(g)
    total = int(g[sid]["inputs"]["steps"])
    seed = a.seed if a.seed is not None else g[sid]["inputs"].get("seed", g[sid]["inputs"].get("noise_seed"))
    print(f"마지막 작업 {pid[:8]} · 샘플러 노드 {sid}({g[sid]['class_type']}) · 단계 {total} · 시드 {seed} · VAE {vae}")

    if a.roundtrip:
        keep = needed(g, [vae[0]])
        wf = {k: copy.deepcopy(g[k]) for k in keep}
        name = c.upload(a.roundtrip) if not a.dry_run else "test.png"
        wf["rt1"] = {"class_type": "LoadImage", "inputs": {"image": name}}
        wf["rt2"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["rt1", 0], "vae": vae}}
        wf["rt3"] = {"class_type": "VAEDecode", "inputs": {"samples": ["rt2", 0], "vae": vae}}
        wf["rt4"] = {"class_type": "SaveImage", "inputs": {"images": ["rt3", 0], "filename_prefix": "steps/roundtrip"}}
        if a.dry_run:
            print("VAE 왕복 구성:", ", ".join(sorted(wf)))
            return
        r = c.post("/prompt", {"prompt": wf, "client_id": c.client_id})
        entry, sec = wait(c, r["prompt_id"], a.timeout)
        fetch(c, entry.get("outputs", {}), "rt4", os.path.join(a.out, "roundtrip.png"))
        print(f"완료: {os.path.join(a.out, 'roundtrip.png')} ({sec:.1f}초)")
        return

    if a.mode == "full" and a.at == "1,5,10,15,20,25":
        a.at = "10,15,20,25"
    at = sorted({min(total, max(1, int(x))) for x in a.at.split(",") if x.strip()})
    smp = g[sid]
    base = needed(g, [v[0] for v in smp["inputs"].values() if is_link(v)] + [vae[0]])
    rows = []
    strips = {}
    modes = ["noise", "guess"] if a.mode == "both" else [a.mode]
    for mode in modes:
        paths = []
        for k in at:
            wf = {n: copy.deepcopy(g[n]) for n in base}
            tot = k if mode == "full" else total
            wf["s1"] = as_advanced(smp, k, tot, seed, guess=(mode in ("guess", "full")))
            wf["s2"] = {"class_type": "VAEDecode", "inputs": {"samples": ["s1", 0], "vae": vae}}
            wf["s3"] = {"class_type": "SaveImage", "inputs": {"images": ["s2", 0], "filename_prefix": f"steps/{mode}_{k:02d}"}}
            if a.dry_run:
                print(f"[{mode}] 단계 {k}: 노드 {len(wf)}개")
                continue
            r = c.post("/prompt", {"prompt": wf, "client_id": c.client_id})
            if r.get("node_errors"):
                sys.exit("요청서 오류: " + json.dumps(r["node_errors"], ensure_ascii=False)[:1500])
            entry, sec = wait(c, r["prompt_id"], a.timeout)
            p = os.path.join(a.out, f"step_{k:02d}_{mode}.png")
            fetch(c, entry.get("outputs", {}), "s3", p)
            paths.append(p)
            rows.append([mode, k, tot, seed, f"{sec:.1f}"])
            print(f"[{mode}] 단계 {k:>2}/{tot} 저장: {p} ({sec:.1f}초)")
        strips[mode] = paths
    if a.dry_run:
        return
    with open(os.path.join(a.out, "steps_log.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["방식", "멈춘 단계", "전체 단계", "시드", "걸린 시간(초)"])
        w.writerows(rows)
    for mode, paths in strips.items():
        labels = [f"{k} steps (full run)" for k in at] if mode == "full" else [f"{k}/{total}" for k in at]
        strip(paths, labels, os.path.join(a.out, f"steps_strip_{mode}.png"))
    print(f"끝. {a.out} 폴더를 zip으로 묶어 보내 주세요(steps_log.csv 포함).")


if __name__ == "__main__":
    main()
