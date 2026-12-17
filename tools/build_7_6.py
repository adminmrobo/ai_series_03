"""7-6 페이지 만들기"""
from build_lab import build, REF_QWEN
NODES = [
    ("lab:method/image-edit", "Method", "이미지 편집", "Image editing", "#s1", "바탕 그림을 첫 참고 그림으로, 바꿀 인물 얼굴을 둘째로. 출력 크기는 바탕에 맞춤."),
    ("lab:concept/carry-over", "Concept", "바탕에서 따라오는 것", "Carry-over from base", "#s2", "자세·구도는 확실히 따라오고 글자·학교 배경·올려다보는 구도도 따라온다."),
    ("lab:limitation/conflicting-instructions", "Limitation", "한 문단의 서로 다른 지시", "Conflicting instructions", "#s2", "'같은 배경'과 '배경을 깨끗하게'를 함께 넣자 배경이 사라짐. 모델은 앞 문장을 더 따르기도 함."),
    ("lab:metric/pass-rate", "Metric", "1회 합격률", "First-pass rate", "#s3", "222장 중 214장(96.4%), 두 번째 후보로 해결 4장."),
    ("lab:method/prompt-fix", "Method", "틀리면 프롬프트를 본다", "Fix the prompt", "#s4", "참고 그림에 보이는 것, 문단 안 지시 충돌, 규칙을 뿌린 범위를 고쳐 3회 만에 합격."),
    ("lab:claim/mood-not-base", "Claim", "남의 그림 대신 분위기만", "Mood instead of base", "#duel", "이후 받은 그림을 바탕으로 쓰지 않고 장면·빛·계절·손짓만 살려 새로 그림(7-7)."),
]
EDGES = [("lab:method/image-edit", "lab:hasLimitation", "lab:concept/carry-over", "#s2"),
         ("lab:method/image-edit", "lab:measuredBy", "lab:metric/pass-rate", "#s3"),
         ("lab:limitation/conflicting-instructions", "lab:addressedBy", "lab:method/prompt-fix", "#s4"),
         ("lab:concept/carry-over", "lab:addressedBy", "lab:claim/mood-not-base", "#duel")]
build("7-6_swap_person", "7-6 받은 그림에서 인물만 바꾸기 — 옷·자세·배경은 그대로 | 생성형 AI 시리즈 03", "7-6", "7-6.src.html", NODES,
      [REF_QWEN], ["lab:method/image-edit", "lab:metric/pass-rate"], ["ref-qwen-image"], EDGES)
