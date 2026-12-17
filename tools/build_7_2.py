"""7-2 페이지 만들기: python3 tools/build_7_2.py"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = "7-2_small_then_large"
TITLE = "7-2 작게 그리고 나중에 키우기 — 1024×1024 그림을 왜 처음부터 그리지 않을까 | 생성형 AI 시리즈 03"


def n(i, t, ko, en, a, d, cov="explained"):
    return {"id": i, "type": t, "label": {"ko": ko, "en": en}, "page": PAGE, "anchor": a, "level": 1, "status": "known",
            "confidence": "high", "coverage": cov, "domain": ["ai"], "match": [], "definition": {"ko": d}}


NODES = [
    n("lab:concept/pixel-rgb", "Concept", "픽셀과 RGB", "Pixel and RGB", "#s1", "점 하나는 빨강·초록·파랑 숫자 3개. 1024×1024 그림은 3,145,728개."),
    n("lab:concept/latent-space", "Concept", "잠재 공간(작업용 숫자)", "Latent space", "#s2", "8×8 점 덩어리를 숫자 16개로 줄인 작업용 숫자. 1024×1024면 128×128×16 = 262,144개."),
    n("lab:metric/compression-ratio", "Metric", "줄인 비율", "Compression ratio", "#s2", "192 ÷ 16 = 12배. 해상도를 2배로 하면 작업용 숫자는 4배."),
    n("lab:method/vae", "Method", "VAE(인코더·디코더)", "Variational autoencoder", "#s3", "그림을 작업용 숫자로 줄이고 다시 그림으로 되돌리는 신경망. 이 서버의 WanVAE 644MB."),
    n("lab:method/average-pooling", "Method", "평균으로 줄이기", "Average pooling", "#s3", "덩어리마다 평균색 하나만 남기는 단순한 줄이기. VAE와 비교용."),
    n("lab:limitation/small-detail", "Limitation", "작은 부분의 손실", "Small-detail loss", "#s4", "얼굴 120px ≈ 15자리, 눈 25px ≈ 3자리. 작은 부분과 그림 속 글자가 약하다."),
    n("lab:method/redraw-closeup", "Method", "확대해 다시 그리기", "Close-up redraw", "#s4", "전신 한 장을 참고로 붙여 구도만 바꿔 얼굴을 크게 다시 그린다."),
    n("lab:method/upscale", "Method", "키우기(업스케일)", "Upscaling", "#s5", "4x-AnimeSharp로 4배 키운 뒤 절반으로 줄여 2배. 832×1216 → 1664×2432."),
    n("lab:claim/small-then-large", "Claim", "작게 그리고 필요한 곳만 크게", "Draw small, enlarge where needed", "#duel", "처음부터 크게 그리면 작업용 숫자 4배. 얼굴만 크게 다시 그리는 편이 16GB 서버에 맞았다."),
]
for tid, ko, en in [("lab:topic/image-generation", "이미지 생성", "Image generation"), ("lab:topic/gpu-hardware", "GPU 하드웨어", "GPU hardware")]:
    NODES.append(n(tid, "Topic", ko, en, "#why", ko + " 주제 묶음", "mentioned"))
E_ = [{"s": x["id"], "p": "lab:broader", "o": "lab:topic/image-generation", "anchor": x["anchor"], "confidence": "high"} for x in NODES if x["type"] != "Topic"]
E_ += [
    {"s": "lab:metric/compression-ratio", "p": "lab:broader", "o": "lab:topic/gpu-hardware", "anchor": "#s2", "confidence": "high"},
    {"s": "lab:concept/latent-space", "p": "lab:derivedFrom", "o": "lab:method/vae", "anchor": "#s3", "confidence": "high"},
    {"s": "lab:concept/latent-space", "p": "lab:hasLimitation", "o": "lab:limitation/small-detail", "anchor": "#s4", "confidence": "high"},
    {"s": "lab:limitation/small-detail", "p": "lab:addressedBy", "o": "lab:method/redraw-closeup", "anchor": "#s4", "confidence": "high"},
    {"s": "lab:method/average-pooling", "p": "lab:contrastsWith", "o": "lab:method/vae", "anchor": "#s3", "confidence": "high"},
]
REFS = [
    {"id": "ref-vae", "type": "paper-conference", "title": "Auto-Encoding Variational Bayes", "author": [{"family": "Kingma", "given": "D. P."}, {"family": "Welling", "given": "M."}],
     "issued": {"date-parts": [[2014]]}, "container-title": "ICLR 2014", "URL": "https://arxiv.org/abs/1312.6114", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-ldm", "type": "paper-conference", "title": "High-Resolution Image Synthesis with Latent Diffusion Models",
     "author": [{"family": "Rombach", "given": "R."}, {"family": "Blattmann", "given": "A."}, {"family": "Lorenz", "given": "D."}, {"family": "Esser", "given": "P."}, {"family": "Ommer", "given": "B."}],
     "issued": {"date-parts": [[2022]]}, "container-title": "CVPR 2022", "URL": "https://arxiv.org/abs/2112.10752", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-wan", "type": "article", "title": "Wan: Open and Advanced Large-Scale Video Generative Models", "author": [{"literal": "Team Wan"}],
     "issued": {"date-parts": [[2025]]}, "URL": "https://arxiv.org/abs/2503.20314", "lab": {"verified": {"author": True, "title": True, "year": True}}},
]
META = {"title": TITLE, "number": "7-2", "series": "생성형 AI 시리즈 03 — 그림 한 장이 GPU를 지나가는 1분", "date": "2026-12-17", "version": "1.0",
        "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
        "about": ["lab:concept/latent-space", "lab:method/vae", "lab:limitation/small-detail", "lab:method/upscale"],
        "basedOn": ["ref-ldm"], "educationalLevel": "입문", "license": "CC BY-NC 4.0",
        "url": "https://adminmrobo.github.io/ai_series_03/7-2_small_then_large.html", "registry": "KG_00_registry 0.3",
        "seeAlso": "https://adminmrobo.github.io/ai_series_03/", "suggestedCitation": "안상선 (2026). " + TITLE + ", v1.0."}
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
src = (ROOT / "tools" / "7-2.src.html").read_text(encoding="utf-8")
out = src.replace("@@TITLE@@", TITLE).replace("@@KG@@", dump({"version": "1.0", "page": PAGE, "nodes": NODES, "edges": E_})).replace("@@REFS@@", dump(REFS)).replace("@@META@@", dump(META))
(ROOT / f"{PAGE}.html").write_text(out, encoding="utf-8")
print(PAGE, len(out), "bytes", len(NODES), "nodes", len(E_), "edges")
