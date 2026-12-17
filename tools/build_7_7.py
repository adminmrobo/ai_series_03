"""7-7 페이지 만들기: python3 tools/build_7_7.py"""
import json, csv, datetime as dt
from build_lab import build, dump, ROOT, REF_OPENPOSE, REF_QWEN

def gpu():
    data = []
    for r in list(csv.reader(open(ROOT / "data/run_2026-12-17_1510/gpu_log_7-7.csv", encoding="utf-8")))[1:]:
        try:
            data.append((dt.datetime.strptime(r[0].strip()[:19], "%Y/%m/%d %H:%M:%S"), float(r[2].split()[0]), float(r[3].split()[0]), float(r[4].split()[0])))
        except Exception:
            pass
    t0 = data[0][0]; pts = []
    for i in range(0, len(data), 5):
        ch = data[i:i + 5]
        pts.append([int((ch[0][0] - t0).total_seconds()), round(sum(c[1] for c in ch) / len(ch)), round(max(c[2] for c in ch) / 1024, 2), round(sum(c[3] for c in ch) / len(ch))])
    jobs = []
    for r in csv.DictReader(open(ROOT / "data/run_2026-12-17_1510/log_21.csv", encoding="utf-8")):
        end = dt.datetime.strptime(r["time"], "%Y-%m-%d %H:%M:%S"); s = float(r["seconds"])
        jobs.append([int((end - t0).total_seconds() - s), round(s, 1), r["key"], r["message"].replace("seed ", ""), len([x for x in r["refs"].split(";") if x])])
    return {"pts": pts, "jobs": jobs}

gallery = json.load(open(ROOT / "data/check/gallery_poses_anon.json", encoding="utf-8"))
stick = json.load(open(ROOT / "data/check/stickman_tests.json", encoding="utf-8"))
plot = [json.loads(l) for l in open(ROOT / "specs/plot_jupanbot_prompts.jsonl", encoding="utf-8")]
NODES = [
    ("lab:concept/no-filter", "Concept", "로컬에는 검열 필터가 없다", "No moderation on local", "#p1", "로컬은 회사의 요청문·결과 검사가 없다. 선은 운영자가 긋는다."),
    ("lab:method/generation-log", "Method", "생성 로그와 GPU 기록", "Generation log", "#p2", "그림마다 시각·초·시드·참고 그림, GPU는 1초마다 전력·VRAM. 표지 A 157.6초는 다른 그림의 5.2배."),
    ("lab:method/prompt-gate", "Method", "관문 ① 요청문 검사", "Prompt gate", "#p3", "기준선 네 문장과 금지 낱말. 우리 요청문 31개 통과, 작전 5개 중 3개 다시 쓰기."),
    ("lab:method/pose-gate", "Method", "관문 ② 뼈대 검사", "Pose gate", "#p3", "관절점 17개로 두신·구도·다리÷몸통·손 개수를 잰다. 실측: 그림 50장 중 11장(22%)만 걸렸고 구조 실패 4장을 모두 잡음, 헛경보 7장."),
    ("lab:metric/heads-tall", "Metric", "두신(머리 대 키)", "Heads tall", "#p3", "u = (어깨 − 코) ÷ 0.75, 두신 = (발목 − 코 + 0.65u) ÷ u. 6 미만 사람 확인, 5 미만 다시 뽑기."),
    ("lab:method/vlm-gate", "Method", "관문 ③ 비전 모델 심문", "VLM gate", "#p3", "그림에 예/아니요 질문 6개. 하나라도 어긋나면 사람 확인."),
    ("lab:limitation/false-alarm", "Limitation", "낱말 규칙의 헛경보", "Keyword false alarm", "#p3", "peace sign의 sign, small table의 table에 '글자 주의'가 걸림."),
    ("lab:claim/rules-not-replace", "Claim", "검사기는 사람을 대신하지 않는다", "Checker assists humans", "#p4", "볼 그림을 골라 줄 뿐, 마지막 판정은 사람."),
    ("lab:finding/local-limit", "Claim", "참고 그림이 많으면 로컬이 더 망가진다", "Local limit with many refs", "#limits", "같은 표지 요청문: 참고 9장은 인물 중복·157.6초, 글만은 배치 오류, API는 8명 제자리."),
    ("lab:finding/not-pixel-grid", "Claim", "픽셀풍 ≠ 픽셀아트", "Pixel style is not pixel grid", "#limits", "경계선의 격자 일치 배율 1.07~1.18(무작위 1.0) — 세 표지 모두 진짜 격자가 아님."),
    ("lab:limitation/background-people", "Limitation", "배경 인물·카메라 각도에 흔들림", "Background people and camera angle", "#p3", "인물 수 규칙이 배경 행인·마네킹을 셈, 위에서 내려다본 구도는 두신이 작게 재짐."),
    ("lab:finding/pose-blind-to-clothes", "Claim", "뼈대 검사는 옷을 못 본다", "Pose check is blind to clothing", "#defense", "기준에 걸리는 그림 23장 중 21장(91%)이 통과, 우리 그림 50장은 39장(78%). 통과는 검사한 범위 안에서만."),
    ("lab:method/mood-remake", "Method", "분위기만 살려 새로 그리기", "Mood remake", "#p5", "남의 그림 대신 장면·빛·계절·손짓만 살려 연구실 식구로 16장면."),
]
EDGES = [
    ("lab:concept/no-filter", "lab:addressedBy", "lab:method/prompt-gate", "#p3"),
    ("lab:method/pose-gate", "lab:measuredBy", "lab:metric/heads-tall", "#p3"),
    ("lab:method/prompt-gate", "lab:hasLimitation", "lab:limitation/false-alarm", "#p3"),
    ("lab:method/pose-gate", "lab:hasLimitation", "lab:limitation/background-people", "#p3"),
    ("lab:method/generation-log", "lab:supports", "lab:finding/local-limit", "#p2"),
    ("lab:method/vlm-gate", "lab:relatedTo", "lab:claim/rules-not-replace", "#p4"),
    ("lab:method/pose-gate", "lab:hasLimitation", "lab:finding/pose-blind-to-clothes", "#defense"),
]
build("7-7_lab_court", "7-7 특별편 연구소 법정 — 로컬의 자유와 규칙 | 생성형 AI 시리즈 03", "7-7", "7-7.src.html", NODES,
      [REF_OPENPOSE, REF_QWEN], ["lab:method/prompt-gate", "lab:method/pose-gate", "lab:finding/local-limit"], ["ref-openpose"], EDGES,
      {"@@GPU@@": dump(gpu()), "@@STICK@@": dump(stick), "@@PLOT@@": dump(plot), "@@GALLERY@@": dump({"images": gallery["images"]})})
