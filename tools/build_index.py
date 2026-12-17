"""ai_series_03 첫 화면(index.html) 만들기.

python3 tools/build_index.py
지식 색인(kg-raw)·서지(refs-csl)·페이지 정보(page-meta)를 여기서 만들어 index.html에 넣는다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://adminmrobo.github.io/ai_series_03/"
PAGE = "index"


def node(i, t, ko, en, anchor, d, level=1):
    return {"id": i, "type": t, "label": {"ko": ko, "en": en}, "page": PAGE, "anchor": anchor,
            "level": level, "status": "known", "confidence": "high", "coverage": "previewed",
            "domain": ["ai", "hardware"] if t in ("Metric",) else ["ai"], "match": [], "definition": {"ko": d}}


NODES = [
    node("lab:concept/token", "Concept", "토큰", "Token", "#m7-1", "요청문을 잘게 나눈 낱말 조각. 조각마다 숫자 묶음이 붙는다."),
    node("lab:method/text-encoder", "Method", "텍스트 인코더", "Text encoder", "#m7-1", "글 조각을 그림 모델이 읽는 숫자 묶음으로 바꾸는 신경망. 실측 8,916MB."),
    node("lab:concept/latent-space", "Concept", "잠재 공간", "Latent space", "#m7-2", "그림을 작게 줄인 작업용 숫자. 1024×1024×3 대신 128×128×16으로 계산한다."),
    node("lab:method/vae", "Method", "VAE", "Variational autoencoder", "#m7-2", "작업용 숫자와 그림 사이를 오가는 신경망. 마지막에 디코더가 그림으로 되돌린다. 실측 644MB."),
    node("lab:method/denoising", "Method", "디노이징(잡음 걷어내기)", "Denoising", "#m7-3", "잡음에서 시작해 걷어낼 부분을 계산해 빼는 일을 여러 번 반복한다. 실측 25단계."),
    node("lab:concept/seed", "Concept", "시드", "Seed", "#m7-3", "처음 잡음을 정하는 번호. 시드가 같으면 같은 잡음에서 시작한다."),
    node("lab:metric/sec-per-step", "Metric", "단계당 시간(s/it)", "Seconds per iteration", "#m7-4", "반복 한 단계에 걸린 시간. 실측 1.03~1.28초."),
    node("lab:concept/compute-bound", "Concept", "계산이 막는 일", "Compute-bound", "#m7-4", "읽기보다 계산에 시간이 드는 일. 모델 읽기 약 0.015초 대 한 단계 계산 1.03초."),
    node("lab:concept/vram", "Concept", "VRAM", "Video memory", "#m7-5", "GPU의 메모리. RTX 5060 Ti는 16GB이고 네 묶음 합계 약 24.9GB를 번갈아 올린다."),
    node("lab:method/offloading", "Method", "번갈아 올리기(오프로딩)", "Offloading", "#m7-5", "VRAM에 다 안 들어가는 묶음을 시스템 메모리에 두었다가 필요할 때 올린다."),
    node("lab:concept/oom", "Concept", "메모리 넘침(OOM)", "Out of memory", "#m7-5", "VRAM이 모자라 느려지거나 멈추는 일. 참고 그림 6~7장에서 600초 시간 초과가 났다."),
    node("lab:method/image-edit", "Method", "이미지 편집(인물 바꾸기)", "Image editing", "#m7-6", "받은 그림을 바탕으로 두고 인물만 바꾼다. 구도는 바탕을 따른다."),
    node("lab:concept/reference-image", "Concept", "참고 그림", "Reference image", "#m7-6", "모델에 함께 넣는 그림. 옷까지 따라 그리기도 해서 머리 그림만 붙이기도 한다."),
    node("lab:limitation/composition-kept", "Limitation", "구도가 안 바뀜", "Composition persists", "#m7-6", "로컬 편집 모델은 바탕 그림의 카메라 각도를 바꾸지 못했다(2회차 3장 제외)."),
    node("lab:concept/api-vs-local", "Concept", "API와 로컬", "API vs local", "#side", "계산을 회사 GPU가 하면 API, 내 GPU가 하면 로컬. 요금·시간·메모리 조건이 다르다."),
]
TOPICS = {
    "lab:topic/image-generation": ("이미지 생성", "Image generation"),
    "lab:topic/gpu-hardware": ("GPU 하드웨어", "GPU hardware"),
}
for tid, (ko, en) in TOPICS.items():
    NODES.append({"id": tid, "type": "Topic", "label": {"ko": ko, "en": en}, "page": PAGE, "anchor": "#order",
                  "level": 1, "status": "known", "confidence": "high", "coverage": "mentioned", "domain": ["ai"],
                  "match": [], "definition": {"ko": ko + " 주제 묶음"}})

HW = {"lab:metric/sec-per-step", "lab:concept/compute-bound", "lab:concept/vram", "lab:method/offloading", "lab:concept/oom", "lab:concept/api-vs-local"}
EDGES = []
for n in NODES:
    if n["type"] == "Topic":
        continue
    EDGES.append({"s": n["id"], "p": "lab:broader", "o": "lab:topic/gpu-hardware" if n["id"] in HW else "lab:topic/image-generation",
                  "anchor": n["anchor"], "confidence": "high"})
EDGES += [
    {"s": "lab:concept/token", "p": "lab:relatedTo", "o": "lab:method/text-encoder", "anchor": "#m7-1", "confidence": "high"},
    {"s": "lab:method/denoising", "p": "lab:relatedTo", "o": "lab:concept/latent-space", "anchor": "#m7-3", "confidence": "high"},
    {"s": "lab:method/vae", "p": "lab:relatedTo", "o": "lab:concept/latent-space", "anchor": "#m7-2", "confidence": "high"},
    {"s": "lab:concept/seed", "p": "lab:relatedTo", "o": "lab:method/denoising", "anchor": "#m7-3", "confidence": "high"},
    {"s": "lab:metric/sec-per-step", "p": "lab:relatedTo", "o": "lab:method/denoising", "anchor": "#m7-4", "confidence": "high"},
    {"s": "lab:concept/oom", "p": "lab:addressedBy", "o": "lab:method/offloading", "anchor": "#m7-5", "confidence": "high"},
    {"s": "lab:concept/reference-image", "p": "lab:relatedTo", "o": "lab:method/image-edit", "anchor": "#m7-6", "confidence": "high"},
]

REFS = [
    {"id": "ref-kiely", "type": "book", "title": "Inference Engineering", "author": [{"family": "Kiely", "given": "P."}],
     "issued": {"date-parts": [[2026]]}, "publisher": "Baseten Books", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-vae", "type": "paper-conference", "title": "Auto-Encoding Variational Bayes", "author": [{"family": "Kingma", "given": "D. P."}, {"family": "Welling", "given": "M."}],
     "issued": {"date-parts": [[2014]]}, "container-title": "ICLR 2014", "URL": "https://arxiv.org/abs/1312.6114", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-ddpm", "type": "paper-conference", "title": "Denoising Diffusion Probabilistic Models", "author": [{"family": "Ho", "given": "J."}, {"family": "Jain", "given": "A."}, {"family": "Abbeel", "given": "P."}],
     "issued": {"date-parts": [[2020]]}, "container-title": "NeurIPS 2020", "URL": "https://arxiv.org/abs/2006.11239", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-ldm", "type": "paper-conference", "title": "High-Resolution Image Synthesis with Latent Diffusion Models",
     "author": [{"family": "Rombach", "given": "R."}, {"family": "Blattmann", "given": "A."}, {"family": "Lorenz", "given": "D."}, {"family": "Esser", "given": "P."}, {"family": "Ommer", "given": "B."}],
     "issued": {"date-parts": [[2022]]}, "container-title": "CVPR 2022", "URL": "https://arxiv.org/abs/2112.10752", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-dit", "type": "paper-conference", "title": "Scalable Diffusion Models with Transformers", "author": [{"family": "Peebles", "given": "W."}, {"family": "Xie", "given": "S."}],
     "issued": {"date-parts": [[2023]]}, "container-title": "ICCV 2023", "URL": "https://arxiv.org/abs/2212.09748", "lab": {"verified": {"author": True, "title": True, "year": True}}},
]

TITLE = "그림 한 장은 GPU 안에서 어떻게 만들어질까? — 긴급 미션 여섯 개"
META = {"title": TITLE, "number": "00", "series": "생성형 AI 시리즈 03 — 그림 한 장이 GPU를 지나가는 1분",
        "date": "2026-12-17", "version": "1.0", "creator": [{"name": "안상선", "role": "author"}],
        "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
        "about": ["lab:method/denoising", "lab:concept/vram", "lab:method/vae", "lab:concept/api-vs-local"],
        "basedOn": ["ref-kiely"], "educationalLevel": "입문", "license": "CC BY-NC 4.0", "url": BASE,
        "registry": "KG_00_registry 0.3", "seeAlso": "https://adminmrobo.github.io/motion_ai_series_lab/",
        "suggestedCitation": "안상선 (2026). " + TITLE + ". 생성형 AI 시리즈 03, v1.0."}


def dump(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def main():
    src = (ROOT / "tools" / "index.src.html").read_text(encoding="utf-8")
    kg = {"version": "1.0", "page": PAGE, "nodes": NODES, "edges": EDGES}
    out = (src.replace("@@KG@@", dump(kg)).replace("@@REFS@@", dump(REFS)).replace("@@META@@", dump(META))
           .replace("@@TITLE@@", TITLE))
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print("index.html", len(out), "bytes,", len(NODES), "nodes,", len(EDGES), "edges")


if __name__ == "__main__":
    main()
