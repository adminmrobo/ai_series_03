"""7-3 페이지 만들기: python3 tools/build_7_3.py"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = "7-3_noise_to_image"
TITLE = "7-3 잡음에서 그림으로 — 잡음이 어떻게 하루가 될까 | 생성형 AI 시리즈 03"


def n(i, t, ko, en, a, d, cov="explained"):
    return {"id": i, "type": t, "label": {"ko": ko, "en": en}, "page": PAGE, "anchor": a, "level": 1, "status": "known",
            "confidence": "high", "coverage": cov, "domain": ["ai"], "match": [], "definition": {"ko": d}}


NODES = [
    n("lab:concept/noise-start", "Concept", "잡음에서 시작", "Starting from noise", "#s1", "작업용 숫자 104×152×16 = 252,928개를 처음엔 전부 잡음으로 채운다."),
    n("lab:concept/seed", "Concept", "시드", "Random seed", "#s1", "잡음을 만드는 출발 번호. 같은 서버·같은 설정에서 같은 시드면 같은 그림(실측 931928598)."),
    n("lab:method/denoising-step", "Method", "한 단계 걷어내기(디노이징)", "Denoising step", "#s2", "완성 그림을 예상하고 지금 숫자를 그쪽으로 조금 옮긴다. 25번 되풀이."),
    n("lab:concept/predicted-clean", "Concept", "예상 완성 그림", "Predicted clean image", "#s3", "그 단계에서 남은 잡음을 걷어 낸 모델의 예상. 5단계에 배치가 이미 정해짐."),
    n("lab:method/step-snapshot", "Method", "단계마다 멈춰 찍기", "Step snapshots", "#s3", "KSamplerAdvanced의 end_at_step으로 1·5·10·15·20·25단계에서 멈춰 VAE로 되돌림."),
    n("lab:finding/coarse-to-fine", "Claim", "큰 모양 먼저, 세부 나중", "Coarse to fine", "#s4", "5단계에서 큰 모양 차이 82%, 세부 차이 29% 줄어듦(서버 실측, 그림 한 장)."),
    n("lab:metric/diff-to-final", "Metric", "완성 그림과의 차이", "Difference to final", "#s4", "25단계 그림과 점마다 색 숫자(0~255) 차이의 평균. 1단계 29.57 → 5단계 10.86."),
    n("lab:observation/view-flip", "Concept", "중간에 바뀐 방향", "Mid-run view flip", "#s4", "세 번째 전신이 10단계까지 뒷모습, 15단계에 옆모습으로 바뀜."),
    n("lab:metric/seconds-per-step", "Metric", "단계당 시간", "Seconds per step", "#s5", "3.7초 + 1.00초 × 단계 수(RTX 5060 Ti 16GB, 832×1216)."),
    n("lab:limitation/stop-vs-short-run", "Limitation", "멈춘 그림 ≠ 짧게 돌린 그림", "Stopped run vs short run", "#duel", "25단계 일정의 10단계 그림과 처음부터 10단계로 돌린 그림은 다르다(실측: 큰 모양 차이 4.3 대 21.8, 10단계 실행 10.6초)."),
]
for tid, ko, en in [("lab:topic/image-generation", "이미지 생성", "Image generation"), ("lab:topic/gpu-hardware", "GPU 하드웨어", "GPU hardware")]:
    NODES.append(n(tid, "Topic", ko, en, "#why", ko + " 주제 묶음", "mentioned"))
E_ = [{"s": x["id"], "p": "lab:broader", "o": "lab:topic/image-generation", "anchor": x["anchor"], "confidence": "high"} for x in NODES if x["type"] != "Topic"]
E_ += [
    {"s": "lab:metric/seconds-per-step", "p": "lab:broader", "o": "lab:topic/gpu-hardware", "anchor": "#s5", "confidence": "high"},
    {"s": "lab:concept/noise-start", "p": "lab:derivedFrom", "o": "lab:concept/seed", "anchor": "#s1", "confidence": "high"},
    {"s": "lab:concept/predicted-clean", "p": "lab:derivedFrom", "o": "lab:method/denoising-step", "anchor": "#s2", "confidence": "high"},
    {"s": "lab:method/denoising-step", "p": "lab:measuredBy", "o": "lab:metric/diff-to-final", "anchor": "#s4", "confidence": "high"},
    {"s": "lab:method/step-snapshot", "p": "lab:demonstratedBy", "o": "lab:concept/predicted-clean", "anchor": "#s3", "confidence": "high"},
    {"s": "lab:metric/diff-to-final", "p": "lab:supports", "o": "lab:finding/coarse-to-fine", "anchor": "#s4", "confidence": "high"},
    {"s": "lab:observation/view-flip", "p": "lab:contrastsWith", "o": "lab:finding/coarse-to-fine", "anchor": "#s4", "confidence": "medium"},
    {"s": "lab:finding/coarse-to-fine", "p": "lab:hasLimitation", "o": "lab:limitation/stop-vs-short-run", "anchor": "#duel", "confidence": "high"},
]
REFS = [
    {"id": "ref-ddpm", "type": "paper-conference", "title": "Denoising Diffusion Probabilistic Models", "author": [{"family": "Ho", "given": "J."}, {"family": "Jain", "given": "A."}, {"family": "Abbeel", "given": "P."}],
     "issued": {"date-parts": [[2020]]}, "container-title": "NeurIPS 2020", "URL": "https://arxiv.org/abs/2006.11239", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-ddim", "type": "paper-conference", "title": "Denoising Diffusion Implicit Models", "author": [{"family": "Song", "given": "J."}, {"family": "Meng", "given": "C."}, {"family": "Ermon", "given": "S."}],
     "issued": {"date-parts": [[2021]]}, "container-title": "ICLR 2021", "URL": "https://arxiv.org/abs/2010.02502", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-fm", "type": "paper-conference", "title": "Flow Matching for Generative Modeling", "author": [{"family": "Lipman", "given": "Y."}, {"family": "Chen", "given": "R. T. Q."}, {"family": "Ben-Hamu", "given": "H."}, {"family": "Nickel", "given": "M."}, {"family": "Le", "given": "M."}],
     "issued": {"date-parts": [[2023]]}, "container-title": "ICLR 2023", "URL": "https://arxiv.org/abs/2210.02747", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-ldm", "type": "paper-conference", "title": "High-Resolution Image Synthesis with Latent Diffusion Models",
     "author": [{"family": "Rombach", "given": "R."}, {"family": "Blattmann", "given": "A."}, {"family": "Lorenz", "given": "D."}, {"family": "Esser", "given": "P."}, {"family": "Ommer", "given": "B."}],
     "issued": {"date-parts": [[2022]]}, "container-title": "CVPR 2022", "URL": "https://arxiv.org/abs/2112.10752", "lab": {"verified": {"author": True, "title": True, "year": True}}},
]
META = {"title": TITLE, "number": "7-3", "series": "생성형 AI 시리즈 03 — 그림 한 장이 GPU를 지나가는 1분", "date": "2026-12-17", "version": "1.0",
        "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
        "about": ["lab:concept/seed", "lab:method/denoising-step", "lab:finding/coarse-to-fine", "lab:metric/seconds-per-step"],
        "basedOn": ["ref-ddpm", "ref-fm"], "educationalLevel": "입문", "license": "CC BY-NC 4.0",
        "url": "https://adminmrobo.github.io/ai_series_03/7-3_noise_to_image.html", "registry": "KG_00_registry 0.3",
        "seeAlso": "https://adminmrobo.github.io/ai_series_03/", "suggestedCitation": "안상선 (2026). " + TITLE + ", v1.0."}
dump = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
src = (ROOT / "tools" / "7-3.src.html").read_text(encoding="utf-8")
out = src.replace("@@TITLE@@", TITLE).replace("@@KG@@", dump({"version": "1.0", "page": PAGE, "nodes": NODES, "edges": E_})).replace("@@REFS@@", dump(REFS)).replace("@@META@@", dump(META))
(ROOT / f"{PAGE}.html").write_text(out, encoding="utf-8")
print(PAGE, len(out), "bytes", len(NODES), "nodes", len(E_), "edges")
