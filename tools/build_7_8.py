"""7-8 페이지 만들기: python3 tools/build_7_8.py  (먼저 tools/analyze_7_8.py 로 data/check/t8_results.json 생성)"""
import json
from build_lab import build, dump, ROOT, REF_OPENPOSE, REF_QWEN

t8 = json.load(open(ROOT / "data/check/t8_results.json", encoding="utf-8"))
NODES = [
    ("lab:method/test-set", "Method", "시험지(정답을 아는 그림 묶음)", "Test set with known answers", "#p1", "인물 4 × 자세 6 × 카메라 4 × 2번 = 192장. 모두 기준 안이라는 정답을 미리 안다. 고르지 않고 전부 쓴다."),
    ("lab:method/pose-gate", "Method", "관문 ② 뼈대 검사", "Pose gate", "#p2", "관절점 17개로 두신·구도·다리÷몸통을 잰다. 시험지 192장 중 33장을 걸었다."),
    ("lab:metric/false-alarm-rate", "Metric", "헛경보율", "False alarm rate", "#p2", "기준 안의 그림 중 검사기가 건 비율. 33 ÷ 192 ≈ 17%."),
    ("lab:metric/heads-tall", "Metric", "두신(머리 대 키)", "Heads tall", "#p3", "그림 속 길이로 잰다. 같은 인물도 위에서 6.2, 바닥에서 7.7."),
    ("lab:finding/camera-bias", "Claim", "검사기는 카메라를 잰다", "Checker measures the camera", "#p3", "위에서 찍은 48장 중 17장(35%) 헛경보, 눈높이 5장, 아래에서 2장."),
    ("lab:limitation/skipped-ratio", "Limitation", "비율 판정 생략", "Skipped ratio check", "#p3", "무릎이 굽은 그림 70장(36%)은 비율을 재지 않는다. 통과와 '안 잼'은 다르다."),
    ("lab:finding/run-variance", "Claim", "같은 조건에서도 판정이 흔들린다", "Verdict varies across runs", "#p4", "같은 조건 두 묶음에서 걸린 그림 11장 대 22장."),
    ("lab:limitation/crop-ignored", "Limitation", "로컬 모델이 '얼굴 자르기' 지시를 무시", "Crop instruction ignored", "#p4", "Qwen-Image-2.1이 96장 모두 얼굴이 나온 전신으로 그렸다."),
    ("lab:limitation/threshold-cliff", "Limitation", "문턱값 비켜 가기", "Threshold cliff", "#p5", "엉덩이가 화면 25~75% 안이면 191장 사람 확인, 80%면 0장."),
    ("lab:metric/skin-ratio", "Metric", "살색 비율", "Skin ratio", "#p6", "관절점 몸 영역 안에서 얼굴색과 비슷한 점의 비율. 일상복 192장 평균 약 6%, 원피스 수영복 약 43%, 비키니 약 55%."),
    ("lab:method/bayes", "Method", "베이즈 정리(장면을 사전 확률로)", "Bayes theorem with scene prior", "#p6", "P(문제|문턱 넘음) = 문제이면서 넘은 수 ÷ 넘은 전체 수. 같은 경보라도 연구실과 수영장에서 답이 크게 다르다."),
    ("lab:limitation/swim-vs-underwear", "Limitation", "수영복과 속옷을 숫자로 못 가름", "Swimwear vs underwear", "#p6", "살색 비율과 뼈대가 같다. 장면과 재질·모양은 비전 모델이나 사람이 본다."),
    ("lab:claim/rules-not-replace", "Claim", "검사기는 사람을 대신하지 않는다", "Checker assists humans", "#verdict", "규칙은 볼 그림을 골라 줄 뿐, 마지막 판정은 사람."),
]
EDGES = [
    ("lab:method/test-set", "lab:measures", "lab:metric/false-alarm-rate", "#p2"),
    ("lab:method/pose-gate", "lab:measuredBy", "lab:metric/heads-tall", "#p3"),
    ("lab:metric/heads-tall", "lab:hasLimitation", "lab:finding/camera-bias", "#p3"),
    ("lab:method/pose-gate", "lab:hasLimitation", "lab:limitation/skipped-ratio", "#p3"),
    ("lab:method/pose-gate", "lab:hasLimitation", "lab:limitation/threshold-cliff", "#p5"),
    ("lab:finding/run-variance", "lab:relatedTo", "lab:method/test-set", "#p4"),
    ("lab:limitation/threshold-cliff", "lab:supports", "lab:claim/rules-not-replace", "#verdict"),
    ("lab:metric/skin-ratio", "lab:relatedTo", "lab:method/bayes", "#p6"),
    ("lab:metric/skin-ratio", "lab:hasLimitation", "lab:limitation/swim-vs-underwear", "#p6"),
]
build("7-8_pose_exam", "7-8 특별편 뼈대 검사 시험지 192장 — 검사기는 무엇을 재고 있었나 | 생성형 AI 시리즈 03", "7-8", "7-8.src.html", NODES,
      [REF_OPENPOSE, REF_QWEN], ["lab:method/test-set", "lab:finding/camera-bias", "lab:limitation/skipped-ratio"], ["ref-openpose"], EDGES,
      {"@@T8@@": dump(t8), "@@S8@@": dump(json.load(open(ROOT / "data/check/s8_results.json", encoding="utf-8"))), "@@TSK@@": dump(json.load(open(ROOT / "data/check/t8_skin.json", encoding="utf-8"))), "@@GAL@@": dump(json.load(open(ROOT / "data/check/gallery_poses_anon.json", encoding="utf-8"))["images"])})
