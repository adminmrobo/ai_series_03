"""7-4 ~ 7-7·실전 연습장 공통 빌더. 각 페이지 스크립트가 build(...)를 부릅니다."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SERIES = "생성형 AI 시리즈 03 — 그림 한 장이 GPU를 지나가는 1분"


def dump(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def build(page, title, number, src, nodes, refs, about, based_on, extra_edges=(), repl=None, out_path=None):
    def n(i, t, ko, en, a, d, cov="explained"):
        return {"id": i, "type": t, "label": {"ko": ko, "en": en}, "page": page, "anchor": a, "level": 1, "status": "known",
                "confidence": "high", "coverage": cov, "domain": ["ai"], "match": [], "definition": {"ko": d}}
    N = [n(*x) for x in nodes]
    for tid, ko, en in [("lab:topic/image-generation", "이미지 생성", "Image generation"), ("lab:topic/gpu-hardware", "GPU 하드웨어", "GPU hardware")]:
        N.append(n(tid, "Topic", ko, en, "#three", ko + " 주제 묶음", "mentioned"))
    E = [{"s": x["id"], "p": "lab:broader", "o": "lab:topic/image-generation", "anchor": x["anchor"], "confidence": "high"} for x in N if x["type"] != "Topic"]
    E += [{"s": s, "p": p, "o": o, "anchor": a, "confidence": "high"} for s, p, o, a in extra_edges]
    url = f"https://adminmrobo.github.io/ai_series_03/{out_path or page + '.html'}"
    meta = {"title": title, "number": number, "series": SERIES, "date": "2026-12-17", "version": "1.0",
            "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
            "about": about, "basedOn": based_on, "educationalLevel": "입문", "license": "CC BY-NC 4.0", "url": url,
            "registry": "KG_00_registry 0.3", "seeAlso": "https://adminmrobo.github.io/ai_series_03/",
            "suggestedCitation": "안상선 (2026). " + title + ", v1.0."}
    s = (ROOT / "tools" / src).read_text(encoding="utf-8")
    s = s.replace("@@TITLE@@", title).replace("@@KG@@", dump({"version": "1.0", "page": page, "nodes": N, "edges": E}))
    s = s.replace("@@REFS@@", dump(refs)).replace("@@META@@", dump(meta))
    for k, v in (repl or {}).items():
        s = s.replace(k, v)
    assert "@@" not in s, "채우지 않은 자리: " + s[s.index("@@"):s.index("@@") + 20]
    out = ROOT / (out_path or page + ".html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding="utf-8")
    print(out.name, len(s), "bytes", len(N), "nodes", len(E), "edges")


def ref(i, title, authors, year, venue, url):
    return {"id": i, "type": "paper-conference", "title": title, "author": [{"family": f, "given": g} for f, g in authors],
            "issued": {"date-parts": [[year]]}, "container-title": venue, "URL": url,
            "lab": {"verified": {"author": True, "title": True, "year": True}}}


REF_QWEN = {"id": "ref-qwen-image", "type": "report", "title": "Qwen-Image Technical Report", "author": [{"literal": "Qwen Team"}],
            "issued": {"date-parts": [[2025]]}, "URL": "https://arxiv.org/abs/2508.02324", "lab": {"verified": {"author": True, "title": True, "year": True}}}
REF_LDM = ref("ref-ldm", "High-Resolution Image Synthesis with Latent Diffusion Models",
              [("Rombach", "R."), ("Blattmann", "A."), ("Lorenz", "D."), ("Esser", "P."), ("Ommer", "B.")], 2022, "CVPR 2022", "https://arxiv.org/abs/2112.10752")
REF_ROOFLINE = {"id": "ref-roofline", "type": "article-journal", "title": "Roofline: An Insightful Visual Performance Model for Multicore Architectures",
                "author": [{"family": "Williams", "given": "S."}, {"family": "Waterman", "given": "A."}, {"family": "Patterson", "given": "D."}],
                "issued": {"date-parts": [[2009]]}, "container-title": "Communications of the ACM 52(4)", "URL": "https://doi.org/10.1145/1498765.1498785",
                "lab": {"verified": {"author": True, "title": True, "year": True}}}
REF_OPENPOSE = ref("ref-openpose", "OpenPose: Realtime Multi-Person 2D Pose Estimation Using Part Affinity Fields",
                   [("Cao", "Z."), ("Hidalgo", "G."), ("Simon", "T."), ("Wei", "S.-E."), ("Sheikh", "Y.")], 2021, "IEEE TPAMI 43(1)", "https://arxiv.org/abs/1812.08008")
