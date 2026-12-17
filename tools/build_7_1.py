"""7-1 페이지 만들기: python3 tools/build_7_1.py"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = "7-1_text_to_numbers"
TITLE = "7-1 글이 숫자가 되기 — 작화선생의 요청문은 GPU에 어떤 모양으로 들어갈까 | 생성형 AI 시리즈 03"


def n(i, t, ko, en, a, d, cov="explained"):
    return {"id": i, "type": t, "label": {"ko": ko, "en": en}, "page": PAGE, "anchor": a, "level": 1,
            "status": "known", "confidence": "high", "coverage": cov, "domain": ["ai"], "match": [], "definition": {"ko": d}}


NODES = [
    n("lab:concept/token", "Concept", "토큰(낱말 조각)", "Token", "#s1", "요청문을 정해진 규칙으로 자른 짧은 조각. 긴 낱말은 여러 조각, 문장 부호도 한 조각."),
    n("lab:method/tokenization", "Method", "조각 나누기", "Tokenization", "#s1", "자주 나온 글자 조합을 모은 조각 사전으로 글을 자른다."),
    n("lab:concept/embedding", "Concept", "숫자 묶음(임베딩)", "Embedding", "#s2", "조각마다 붙는 숫자 여러 개. 함께 자주 나오는 조각끼리 숫자가 가깝다."),
    n("lab:method/euclidean-distance", "Method", "두 점 사이 거리", "Euclidean distance", "#s2", "가로 차이와 세로 차이로 대각선 길이를 구한다(피타고라스 정리)."),
    n("lab:method/text-encoder", "Method", "텍스트 인코더", "Text encoder", "#s3", "조각들의 숫자 묶음을 한꺼번에 받아 앞뒤를 보고 고치는 신경망. 실측 모델 파일 8,916MB."),
    n("lab:method/weighted-average", "Method", "가중평균으로 섞기", "Weighted mixing", "#s3", "다른 조각의 숫자를 비율대로 섞는다. 조건문을 걸어도 그 낱말의 숫자는 남는다."),
    n("lab:concept/reference-image", "Concept", "참고 그림", "Reference image", "#s4", "함께 넣는 그림도 숫자 묶음이 된다. 로컬 모델은 참고 그림의 옷을 잘 따라 그린다."),
    n("lab:concept/prompt-leak", "Limitation", "낱말이 엉뚱한 것을 부름", "Unintended concept leakage", "#s4", "'lab assistant'가 흰 가운을, 모든 그림에 넣은 교실 규칙이 교실을 불렀다(drawing_lab_16 g34)."),
    n("lab:limitation/negation", "Limitation", "부정어의 한계", "Negation weakness", "#s4", "'no lab coat'도 조각으로는 lab·coat를 담아 오히려 부를 수 있다."),
    n("lab:metric/transfer-time", "Metric", "옮기는 시간", "Transfer time", "#s5", "크기 ÷ 통로 속도. 8,916MB ÷ 약 31,500MB/초 ≈ 0.28초(이론상 최소)."),
    n("lab:claim/prompt-minimal", "Claim", "필요한 것은 자세히, 필요 없는 것은 빼기", "Keep prompts relevant", "#duel", "해당 없는 규칙과 낱말을 빼고 지킬 말을 앞에 두자 g34가 3회에 합격했다."),
]
for tid, ko, en in [("lab:topic/image-generation", "이미지 생성", "Image generation"), ("lab:topic/gpu-hardware", "GPU 하드웨어", "GPU hardware")]:
    NODES.append(n(tid, "Topic", ko, en, "#map", ko + " 주제 묶음", "mentioned"))
E_ = []
for x in NODES:
    if x["type"] != "Topic":
        E_.append({"s": x["id"], "p": "lab:broader", "o": "lab:topic/gpu-hardware" if x["id"] == "lab:metric/transfer-time" else "lab:topic/image-generation", "anchor": x["anchor"], "confidence": "high"})
E_ += [
    {"s": "lab:concept/token", "p": "lab:derivedFrom", "o": "lab:method/tokenization", "anchor": "#s1", "confidence": "high"},
    {"s": "lab:concept/token", "p": "lab:relatedTo", "o": "lab:concept/embedding", "anchor": "#s2", "confidence": "high"},
    {"s": "lab:method/euclidean-distance", "p": "lab:relatedTo", "o": "lab:concept/embedding", "anchor": "#s2", "confidence": "high"},
    {"s": "lab:method/text-encoder", "p": "lab:relatedTo", "o": "lab:method/weighted-average", "anchor": "#s3", "confidence": "medium"},
    {"s": "lab:concept/reference-image", "p": "lab:hasLimitation", "o": "lab:concept/prompt-leak", "anchor": "#s4", "confidence": "high"},
    {"s": "lab:concept/prompt-leak", "p": "lab:addressedBy", "o": "lab:claim/prompt-minimal", "anchor": "#duel", "confidence": "high"},
]
REFS = [
    {"id": "ref-attention", "type": "paper-conference", "title": "Attention Is All You Need",
     "author": [{"family": "Vaswani", "given": "A."}, {"family": "Shazeer", "given": "N."}, {"family": "Parmar", "given": "N."}, {"family": "Uszkoreit", "given": "J."}, {"family": "Jones", "given": "L."}, {"family": "Gomez", "given": "A. N."}, {"family": "Kaiser", "given": "Ł."}, {"family": "Polosukhin", "given": "I."}],
     "issued": {"date-parts": [[2017]]}, "container-title": "NeurIPS 2017", "URL": "https://arxiv.org/abs/1706.03762", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-bpe", "type": "paper-conference", "title": "Neural Machine Translation of Rare Words with Subword Units",
     "author": [{"family": "Sennrich", "given": "R."}, {"family": "Haddow", "given": "B."}, {"family": "Birch", "given": "A."}],
     "issued": {"date-parts": [[2016]]}, "container-title": "ACL 2016", "URL": "https://arxiv.org/abs/1508.07909", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-word2vec", "type": "article", "title": "Efficient Estimation of Word Representations in Vector Space",
     "author": [{"family": "Mikolov", "given": "T."}, {"family": "Chen", "given": "K."}, {"family": "Corrado", "given": "G."}, {"family": "Dean", "given": "J."}],
     "issued": {"date-parts": [[2013]]}, "URL": "https://arxiv.org/abs/1301.3781", "lab": {"verified": {"author": True, "title": True, "year": True}}},
    {"id": "ref-dl16", "type": "webpage", "title": "구조 먼저 그리기 연구실 16 · 8부 불합격과 교정", "author": [{"literal": "안상선"}],
     "issued": {"date-parts": [[2026, 12, 15]]}, "URL": "https://adminmrobo.github.io/drawing_lab_16/08_fail_fix.html", "lab": {"verified": {"author": True, "title": True, "year": True}}},
]
META = {"title": TITLE, "number": "7-1", "series": "생성형 AI 시리즈 03 — 그림 한 장이 GPU를 지나가는 1분", "date": "2026-12-17", "version": "1.0",
        "creator": [{"name": "안상선", "role": "author"}], "contributor": [{"name": "AI 보조 제작", "role": "assistant"}],
        "about": ["lab:concept/token", "lab:concept/embedding", "lab:method/text-encoder", "lab:concept/reference-image"],
        "basedOn": ["ref-dl16"], "educationalLevel": "입문", "license": "CC BY-NC 4.0",
        "url": "https://adminmrobo.github.io/ai_series_03/7-1_text_to_numbers.html", "registry": "KG_00_registry 0.3",
        "seeAlso": "https://adminmrobo.github.io/ai_series_03/", "suggestedCitation": "안상선 (2026). " + TITLE + ", v1.0."}


def dump(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


src = (ROOT / "tools" / "7-1.src.html").read_text(encoding="utf-8")
out = src.replace("@@TITLE@@", TITLE).replace("@@KG@@", dump({"version": "1.0", "page": PAGE, "nodes": NODES, "edges": E_})).replace("@@REFS@@", dump(REFS)).replace("@@META@@", dump(META))
(ROOT / f"{PAGE}.html").write_text(out, encoding="utf-8")
print(PAGE, len(out), "bytes", len(NODES), "nodes", len(E_), "edges")
