"""7-5 페이지 만들기"""
from build_lab import build, REF_QWEN, REF_LDM
NODES = [
    ("lab:concept/four-bundles", "Concept", "모델 네 묶음", "Four model bundles", "#s1", "6,920 + 8,916 + 8,411 + 644 = 24,891MB, 16GB의 1.56배."),
    ("lab:method/dynamic-loading", "Method", "번갈아 올리기", "Dynamic VRAM loading", "#s1", "필요한 묶음만 올리고 다 쓴 묶음은 내림. 잡음 걷는 동안 약 15.3GB."),
    ("lab:concept/sysmem-fallback", "Concept", "본체 메모리 빌려 쓰기", "System memory fallback", "#s2", "넘치면 오류 대신 PCIe(약 32GB/s)로 오가며 느려짐. 그래픽 메모리 안(448GB/s)보다 14배 좁음."),
    ("lab:metric/time-per-ref", "Metric", "참고 그림 한 장당 시간", "Seconds per reference", "#s3", "0장 21.2 · 1장 30.4 · 2장 42.7초, 약 10.8초/장. 9장은 157.6초로 어림보다 약 40초 더."),
    ("lab:limitation/timeout", "Limitation", "600초 시간 초과", "Timeout", "#why", "원본 크기 참고 그림 6~7장에서 발생. 5장·1024px로 줄여 해결."),
    ("lab:claim/three-minute-rule", "Claim", "장당 3분 경보", "Three-minute rule", "#s4", "오류 없이 느려지므로, 장당 3분을 넘으면 메모리 넘침을 의심."),
]
EDGES = [("lab:concept/four-bundles", "lab:addressedBy", "lab:method/dynamic-loading", "#s1"),
         ("lab:method/dynamic-loading", "lab:hasLimitation", "lab:concept/sysmem-fallback", "#s2"),
         ("lab:limitation/timeout", "lab:addressedBy", "lab:claim/three-minute-rule", "#s4"),
         ("lab:metric/time-per-ref", "lab:supports", "lab:claim/three-minute-rule", "#s3")]
build("7-5_fit_16gb", "7-5 16GB에 다 안 들어갈 때 — 24.9GB가 16GB 카드에서 돌아가는 법 | 생성형 AI 시리즈 03", "7-5", "7-5.src.html", NODES,
      [REF_QWEN, REF_LDM], ["lab:method/dynamic-loading", "lab:claim/three-minute-rule"], ["ref-qwen-image"], EDGES)
