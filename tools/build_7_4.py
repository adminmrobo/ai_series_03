"""7-4 페이지 만들기"""
import csv
from build_lab import build, dump, ROOT, REF_ROOFLINE, REF_QWEN
rows = []
for r in list(csv.reader(open(ROOT / "data/gpu_log_2026-12-17_0134.csv", encoding="utf-8")))[1:]:
    if len(r) >= 6:
        rows.append([float(r[1]), float(r[2].split()[0]), float(r[3].split()[0]), float(r[4].split()[0]), float(r[5].split()[0])])
NODES = [
    ("lab:metric/read-time", "Metric", "모델 읽기 시간", "Weight read time", "#s1", "6.92GB ÷ 448GB/s ≈ 0.015초, 한 단계 1.03초의 1.5%."),
    ("lab:concept/compute-bound", "Concept", "계산이 범인(계산 한계)", "Compute-bound", "#s2", "한 번 읽은 숫자를 그림 조각 약 3,952개에 모두 쓰므로 계산이 압도적."),
    ("lab:concept/image-tokens", "Concept", "그림 조각", "Image patches", "#s2", "작업용 자리를 2×2로 묶은 단위(어림). 832×1216 → 3,952개, 가로세로 2배면 4배."),
    ("lab:concept/power-limit", "Concept", "전력 상한", "Power limit", "#s3", "180W. 바쁠 때 178W, 클럭 2,737MHz로 상한에 붙어 달림."),
    ("lab:finding/slowdown", "Claim", "아침의 느려짐", "Morning slowdown", "#s4", "1.07→1.28초(20%) 중 클럭 감소로 6%만 설명, 남은 13%는 메모리 옮겨 싣기가 후보."),
    ("lab:concept/pcie", "Concept", "PCIe 통로", "PCIe link", "#s4", "메모리가 넘치면 PCIe 5.0 x8(약 32GB/s)이 새 병목. 6.92GB면 단계당 약 0.22초 추가(어림)."),
]
EDGES = [("lab:metric/read-time", "lab:supports", "lab:concept/compute-bound", "#s1"),
         ("lab:concept/compute-bound", "lab:hasLimitation", "lab:concept/power-limit", "#s3"),
         ("lab:finding/slowdown", "lab:relatedTo", "lab:concept/pcie", "#s4")]
build("7-4_one_step_gpu", "7-4 한 단계 동안 GPU 안에서 — 한 단계에 왜 1초나 걸릴까 | 생성형 AI 시리즈 03", "7-4", "7-4.src.html", NODES,
      [REF_ROOFLINE, REF_QWEN], ["lab:concept/compute-bound", "lab:concept/power-limit"], ["ref-roofline"], EDGES, {"@@LOG0134@@": dump(rows)})
