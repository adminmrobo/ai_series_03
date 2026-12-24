**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 그림 한 장이 GPU를 지나가는 1분 — 생성형 AI 시리즈 03

> 작화선생의 의뢰: "돈 들이지 말고, 오늘 밤 안에, 실사풍 애니 특강 그림 71장."
> 연구실 식구들이 RTX 5060 Ti 16GB 서버에서 실제로 그림을 만들며 GPU 안에서 무슨 일이 일어나는지 따라가는 초보자용 해설 시리즈입니다.

- 바로 보기: https://adminmrobo.github.io/ai_series_03/ (GitHub Pages: main / 루트)
- 앞 시리즈: [동작 AI 01](https://adminmrobo.github.io/motion_ai_series_01/) · [생성형 AI 시리즈 연구실(01·02)](https://adminmrobo.github.io/motion_ai_series_lab/)
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/ai_series_03/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/ai_series_03/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/ai_series_03/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/ai_series_03/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/ai_series_03/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/ai_series_03/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/ai_series_03/index.vi.html) |
<!-- /i18n:langtable -->

## 편 구성 (7-1 ~ 7-6 + 특별편 7-7 + 실전 연습장)

동작 AI 5-1~5-5, 애니메이션 생성 6-1~6-6에 이어 편 번호를 7-x로 씁니다.

| 편 | 제목 | 미션 질문 | 상태 |
|---|---|---|---|
| 7-1 | [글이 숫자가 되기](7-1_text_to_numbers.html) (★) | 작화선생의 요청문은 GPU에 어떤 모양으로 들어가나? | 공개 |
| 7-2 | [작게 그리고 나중에 키우기](7-2_small_then_large.html) (★★) | 1024×1024 그림을 왜 처음부터 그리지 않나? | 공개 |
| 7-3 | [잡음에서 그림으로](7-3_noise_to_image.html) (★★★) | 아무것도 없는 잡음이 어떻게 하루가 되나? | 공개 |
| 7-4 | [한 단계 동안 GPU 안에서](7-4_one_step_gpu.html) (★★★★) | 한 단계에 왜 1초가 걸리나? 범인은 계산인가, 메모리인가? | 공개 |
| 7-5 | [16GB에 다 안 들어갈 때](7-5_fit_16gb.html) (★★★★) | 합계 24.9GB 모델이 16GB 카드에서 어떻게 돌아가나? | 공개 |
| 7-6 | [받은 그림에서 인물만 바꾸기](7-6_swap_person.html) (★★★★★) | 받은 그림 222장의 인물만 하루·시아·모아로 바꾸려면? | 공개 |
| 7-7 | [특별편 · 연구소 법정 — 로컬의 자유와 규칙](7-7_lab_court.html) (★★★★) | 검열 필터가 없는 로컬, 선은 누가 긋나? 로컬이 못하는 일은? | 공개 |
| 연습장 | [조절판 앞에서](practice/index.html) | 작화선생의 다음 의뢰를 시간 안에 끝내라 | 공개 |

자세한 내용은 [PLAN.md](PLAN.md)에 있습니다.

## 등장인물

작화선생(의뢰인·검수자) · 박사(해설·7-7 판사) · 하루(조수, 실습 진행) · 초파리 연구원(의심) · 주판봇(성급한 확신) · 시아·모아(모델) · X1~X3(방청석)

## 그림 한 장 계기판

[dashboard.html](dashboard.html) — 바로 보기: https://adminmrobo.github.io/ai_series_03/dashboard.html

- **API와 로컬의 구조:** 숫자 계산을 회사 GPU가 하는지, 우리 RTX 5060 Ti가 하는지를 움직이는 점으로 보여 줍니다.
- **실측으로 다시 재생하는 43초:** 단계 표시(범인 표시), VRAM 16GB 막대(올라와 있는 묶음), SM 36개, 전력·온도 기록, 읽기 대 계산, 잡음에서 떠오르는 그림
- **연구실 식구들의 해설:** 주판봇(하드웨어), 초파리 연구원(알고리즘·신경망: 텍스트 인코더·그림 모델·VAE), 박사(종합), 작화선생(그림의 특성). 하루·시아·모아는 자기 그림이 만들어지는 걸 설레며 지켜보고, X1~X3는 무대 뒤에서 강의 준비를 돕습니다.
- 캐릭터 그림은 [초파리 연구실 표정 라이브러리](https://adminmrobo.github.io/fruitfly-lab-expressions/)의 정본을 240px WebP로 줄여 `assets/cast/`에 넣었습니다.

## 서버에서 돌릴 도구

- `tools/step_snapshots.py` — ComfyUI의 마지막 작업을 읽어 같은 시드로 1·5·10·15·20·25단계에서 멈춘 그림을 저장(7-3), `--mode noise·guess·full`(잡음 그대로·예상 완성·단계 수 바꿔 끝까지), `--roundtrip`으로 VAE 왕복 그림 저장(7-2). 표준 라이브러리만 사용.

## 실측 자료

모든 설명 숫자는 회원님 서버의 실제 기록을 기준으로 합니다. 지금까지 모은 값은 [data/measurements_2026-12-17.md](data/measurements_2026-12-17.md)에 있습니다.

- RTX 5060 Ti 16GB · Qwen-Image-2.1 · ComfyUI(포트 8189)
- 25단계, 한 단계 1.03~1.28초, 한 장 약 43~51초 (실측 다섯 장)
- 그림 모델 6,920MB · 텍스트 인코더 8,916MB · KVCacheModel 8,411MB · VAE 644MB (합계 약 24.9GB)

## 표현 원칙

- 본문은 흰 배경, 표지·미션 카드는 16비트 RPG 픽셀아트 ([IMG_PROMPTS.md](IMG_PROMPTS.md))
- 비유 대신 작은 숫자 예시로 '왜 필요한가'를 먼저 보이고, 용어 이름은 마지막에 붙입니다.
- 수위: 프로젝트 공통 수위 기준(방송 수준까지 · 모든 인물 성인)

## 라이선스

CC BY-NC 4.0. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.

## 실측 기록 (data/)

| 폴더·파일 | 내용 |
|---|---|
| `measurements_2026-12-17.md` | 모든 실측 요약(단계 시간, VRAM, 단계별 멈춤, VAE 왕복, 단계 수 실행) |
| `steps_2026-12-17/` | 7-3 단계별 멈춤 그림·시간(잡음/예상), VAE 왕복 |
| `run_2026-12-17_1510/` | 7-7 로컬 실행 생성 로그(log_21.csv), nvidia-smi 1초 기록, 단계 수 실측, GPT 실행 기록, 결과 모아보기 |

## 그림 요청문 (specs/)

- `local_7-7_jobs.jsonl` — 로컬 24장(원본 16장 무드 대응 장면 + 로컬 한계 실험 표지 2)
- `gpt_jobs_7-7.jsonl`, `gpt_jobs_7-7_fix.jsonl` — GPT 표지·장면 6장과 손 개수 고치기
- 모든 요청문은 연구실 공통 수위 기준(성인·방송 수준)을 따르고, 다른 사람의 그림은 참고 그림으로 쓰지 않습니다.

## 도구 (tools/)

- `lab_check.py` — 연구소 규칙 검사기(7-7). `prompt`(요청문 기준선·금지 낱말), `pose`(관절점으로 두신·구도·다리÷몸통·손 개수), `vlm`(로컬 비전 모델에 예/아니요 6문항). 표준 라이브러리만 사용.
- `pose_extract.py` — 서버에서 그림 폴더의 관절점을 뽑아 `lab_check.py pose`가 읽는 JSON으로 저장(rtmlib).
- `build_lab.py`, `build_7_*.py`, `build_index.py` — 페이지 빌드.

---

<a id="en"></a>

# One minute for an image to pass through the GPU — Generative AI Series 03

> The Sakkwa-seonsaeng's request: "Without spending money, tonight, 71 images for a photorealistic anime lecture."
> A beginner-friendly series in which the lab members actually make images on an RTX 5060 Ti 16 GB server and follow what happens inside the GPU.

- View online: https://adminmrobo.github.io/ai_series_03/index.en.html (GitHub Pages: main / root)
- Previous series: [Motion AI 01](https://adminmrobo.github.io/motion_ai_series_01/) · [Generative AI Series Lab (01·02)](https://adminmrobo.github.io/motion_ai_series_lab/)
- Text · Ahn Sangsun (M-Robo Inc. CEO) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Language

This series is available in the Korean original and in six translations.

- How to choose: Pick from the 🌐 language selector in the top menu, or from the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: When you first open the Korean page, if your browser language is supported, it switches to that language version. If you open a translation URL directly, it opens as is.
- Append `?lang=en` (or similar) to the URL to open directly in that language.
- Language files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View online |
|---|---|---|
| 한국어 | `index.html` | [View online](https://adminmrobo.github.io/ai_series_03/index.html) |
| English | `index.en.html` | [View online](https://adminmrobo.github.io/ai_series_03/index.en.html) |
| 中文 | `index.zh.html` | [View online](https://adminmrobo.github.io/ai_series_03/index.zh.html) |
| 日本語 | `index.ja.html` | [View online](https://adminmrobo.github.io/ai_series_03/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View online](https://adminmrobo.github.io/ai_series_03/index.uz.html) |
| Русский | `index.ru.html` | [View online](https://adminmrobo.github.io/ai_series_03/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View online](https://adminmrobo.github.io/ai_series_03/index.vi.html) |
<!-- /i18n:langtable -->

## Episode structure (7-1 to 7-6 + special episode 7-7 + practice range)

Following Motion AI 5-1–5-5 and animation generation 6-1–6-6, episode numbers continue as 7-x.

| Episode | Title | Mission question | Status |
|---|---|---|---|
| 7-1 | [Turning text into numbers](7-1_text_to_numbers.en.html) (★) | What shape does the Sakkwa-seonsaeng's request take inside the GPU? | Public |
| 7-2 | [Draw small, then enlarge](7-2_small_then_large.en.html) (★★) | Why not draw 1024×1024 from the start? | Public |
| 7-3 | [From noise to image](7-3_noise_to_image.en.html) (★★★) | How does pure noise become Haru? | Public |
| 7-4 | [Inside the GPU during one step](7-4_one_step_gpu.en.html) (★★★★) | Why does one step take a second? Is the culprit calculation or memory? | Public |
| 7-5 | [Fitting into 16 GB](7-5_fit_16gb.en.html) (★★★★) | How does a 24.9 GB model run on a 16 GB card? | Public |
| 7-6 | [Swapping only the person in a received image](7-6_swap_person.en.html) (★★★★★) | How do I change only the people in 222 received images to Haru, Sia, and Moa? | Public |
| 7-7 | [Special episode · Lab court — the freedom and rules of local generation](7-7_lab_court.en.html) (★★★★) | A local model with no content filter: who draws the line? What can't local do? | Public |
| Practice | [At the dial panel](practice/index.en.html) | Finish the Sakkwa-seonsaeng's next request within the time limit | Public |

For details, see [PLAN.md](PLAN.md).

## Characters

Sakkwa-seonsaeng (client · reviewer) · Doctor (narration · judge in 7-7) · Haru (assistant, leads practice) · Fruit Fly Researcher (skeptic) · AbaBot (overconfident) · Sia and Moa (models) · X1–X3 (gallery)

## Image dashboard

[dashboard.html](dashboard.en.html) — View online: https://adminmrobo.github.io/ai_series_03/dashboard.en.html

- **API vs. local structure:** Shows, with moving dots, whether the calculation runs on the company GPU or on our RTX 5060 Ti.
- **A 43-second replay based on measurements:** step display (culprit marked), VRAM 16 GB bar (blocks loaded), 36 SMs, power and temperature logs, reading vs. calculating, a picture emerging from noise.
- **Commentary from the lab members:** AbaBot (hardware), Fruit Fly Researcher (algorithms · neural networks: text encoder, image model, VAE), Doctor (summary), Sakkwa-seonsaeng (the nature of images). Haru, Sia, and Moa watch excitedly as their own images are made, and X1–X3 help prepare the lecture backstage.
- Character art uses the master from the [Fruit Fly Lab expression library](https://adminmrobo.github.io/fruitfly-lab-expressions/), reduced to 240 px WebP and placed in `assets/cast/`.

## Tools to run on the server

- `tools/step_snapshots.py` — reads the last job in ComfyUI and saves images halted at steps 1·5·10·15·20·25 with the same seed (7-3); `--mode noise·guess·full` (raw noise · predicted result · run to the end with a changed step count); `--roundtrip` saves VAE round-trip images (7-2). Uses only the standard library.

## Measurement data

All numbers in the explanations are based on actual records from the user's server. The values gathered so far are in [data/measurements_2026-12-17.md](data/measurements_2026-12-17.md).

- RTX 5060 Ti 16 GB · Qwen-Image-2.1 · ComfyUI (port 8189)
- 25 steps, 1.03–1.28 s per step, about 43–51 s per image (five measured images)
- Image model 6,920 MB · text encoder 8,916 MB · KVCacheModel 8,411 MB · VAE 644 MB (about 24.9 GB total)

## Presentation principles

- Body text on a white background; covers and mission cards in 16-bit RPG pixel art ([IMG_PROMPTS.md](IMG_PROMPTS.md))
- Instead of analogies, show 'why it's needed' with small numerical examples first, and attach the technical term names at the end.
- Content level: the project-wide standard (up to broadcast level · all characters adults)

## License

CC BY-NC 4.0. Character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

## Measurement records (data/)

| Folders and files | Content |
|---|---|
| `measurements_2026-12-17.md` | Summary of all measurements (step times, VRAM, per-step halts, VAE round-trip, step-count runs) |
| `steps_2026-12-17/` | 7-3 per-step halted images and times (noise/predicted), VAE round-trip |
| `run_2026-12-17_1510/` | 7-7 local run generation log (log_21.csv), 1-second nvidia-smi log, step-count measurements, GPT run records, collected results |

## Image request files (specs/)

- `local_7-7_jobs.jsonl` — 24 local images (16 scenes matching the original mood + 2 local-limit experiment covers)
- `gpt_jobs_7-7.jsonl`, `gpt_jobs_7-7_fix.jsonl` — 6 GPT covers and scenes, plus fixes for hand counts
- All requests follow the lab-wide content standard (adults, broadcast level), and no other person's image is used as a reference.

## Tools (tools/)

- `lab_check.py` — lab rule checker (7-7). `prompt` (request baseline · forbidden words), `pose` (seven heads · composition · leg/torso ratio · hand count from keypoints), `vlm` (six yes/no questions to a local vision model). Uses only the standard library.
- `pose_extract.py` — extracts keypoints from the image folder on the server and saves them as JSON for `lab_check.py pose` to read (rtmlib).
- `build_lab.py`, `build_7_*.py`, `build_index.py` — page builds.

---

<a id="zh"></a>

# 一张图穿过GPU的一分钟 — 生成式AI系列03

> 作画先生的委托：“不要花钱，今晚之内，写实动漫风特别讲座的图71张。”
> 这是面向初学者的解说系列，研究所成员在RTX 5060 Ti 16GB服务器上实际生成图像，跟随GPU内部发生的事情。

- 直接访问：https://adminmrobo.github.io/ai_series_03/index.zh.html (GitHub Pages: main / 根目录)
- 前一系列：[动作AI 01](https://adminmrobo.github.io/motion_ai_series_01/) · [生成式AI系列研究室（01·02）](https://adminmrobo.github.io/motion_ai_series_lab/)
- 文 · 安相善（(株)M-Robo CEO） · [作者介绍](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 语言

本系列有韩语原版和6个外语版本可供阅读。

- 选择方法：在页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言为支持的语言，则会切换到对应语言版。通过译文地址访问则直接打开。
- 在地址末尾加上`?lang=en`等，可直接以该语言打开。
- 语言版文件格式为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ai_series_03/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ai_series_03/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ai_series_03/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ai_series_03/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ai_series_03/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ai_series_03/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ai_series_03/index.vi.html) |
<!-- /i18n:langtable -->

## 篇目结构（7-1 ~ 7-6 + 特别篇7-7 + 实战练习场）

延续动作AI 5-1~5-5、动画生成6-1~6-6，篇号写作7-x。

| 篇 | 标题 | 任务问题 | 状态 |
|---|---|---|---|
| 7-1 | [文字变成数字](7-1_text_to_numbers.zh.html) (★) | 作画先生的请求文本在GPU中是什么形态？ | 公开 |
| 7-2 | [先小后大](7-2_small_then_large.zh.html) (★★) | 为什么不从一开始就画1024×1024的图？ | 公开 |
| 7-3 | [从噪声到图像](7-3_noise_to_image.zh.html) (★★★) | 什么都没有的噪声，如何变成小哈鲁？ | 公开 |
| 7-4 | [一步期间的GPU内部](7-4_one_step_gpu.zh.html) (★★★★) | 一步为什么要花1秒？罪魁祸首是计算还是内存？ | 公开 |
| 7-5 | [16GB装不下时](7-5_fit_16gb.zh.html) (★★★★) | 合计24.9GB的模型如何在16GB显卡上运行？ | 公开 |
| 7-6 | [在收到的图中只换人物](7-6_swap_person.zh.html) (★★★★★) | 要把收到的222张图的人物只换成小哈鲁、西娅、茉雅，该怎么做？ | 公开 |
| 7-7 | [特别篇 · 研究所法庭 — 本地的自由与规则](7-7_lab_court.zh.html) (★★★★) | 没有审查过滤的本地，界线由谁划定？本地做不到的事是什么？ | 公开 |
| 练习场 | [在调节盘前](practice/index.zh.html) | 在时间内完成作画先生的下一个委托 | 公开 |

详细内容见[PLAN.md](PLAN.md)。

## 登场人物

作画先生（委托人·检验者） · 博士（讲解·7-7法官） · 小哈鲁（助手，主持实习） · 果蝇研究员（质疑） · 算盘宝（急于下结论） · 西娅·茉雅（模型） · X1~X3（旁听席）

## 一张图的仪表盘

[dashboard.html](dashboard.zh.html) — 直接查看：https://adminmrobo.github.io/ai_series_03/dashboard.zh.html

- **API与本地的结构：**以移动的点展示计算是由公司GPU还是我们的RTX 5060 Ti完成。
- **用实测重放的43秒：**步数显示（标出罪魁祸首）、VRAM 16GB条（已加载的组）、SM 36个、功耗·温度记录、读取与计算对比、从噪声中浮现的图
- **研究所成员的解说：**算盘宝（硬件），果蝇研究员（算法·神经网络：文本编码器·图像模型·VAE），博士（总结），作画先生（图像的特性）。小哈鲁、西娅、茉雅兴奋地看着自己的图被生成，X1~X3在幕后帮忙准备讲座。
- 角色图来自[果蝇实验室表情库](https://adminmrobo.github.io/fruitfly-lab-expressions/)的正本，缩小为240px WebP后放入`assets/cast/`。

## 服务器上运行的工具

- `tools/step_snapshots.py` — 读取ComfyUI最后一次任务，用相同种子在1·5·10·15·20·25步停止时保存图像（7-3），`--mode noise·guess·full`（保留噪声·预期成品·改变步数后运行到底），`--roundtrip`保存VAE往返图像（7-2）。仅使用标准库。

## 实测资料

所有说明中的数字都以您服务器的实际记录为准。目前收集的数值见[data/measurements_2026-12-17.md](data/measurements_2026-12-17.md)。

- RTX 5060 Ti 16GB · Qwen-Image-2.1 · ComfyUI（端口8189）
- 25步，每步1.03~1.28秒，单张约43~51秒（实测五张）
- 图像模型6,920MB · 文本编码器8,916MB · KVCacheModel 8,411MB · VAE 644MB（合计约24.9GB）

## 表现原则

- 正文为白底，封面和任务卡为16位RPG像素风（[IMG_PROMPTS.md](IMG_PROMPTS.md)）
- 不用比喻，先用小数字示例展示“为什么需要”，最后再给出术语名称。
- 分级：遵循项目通用分级标准（至播出级别 · 所有人物均为成年人）

## 许可

CC BY-NC 4.0。角色名称、设定与图像未经版权所有者安相善许可不得使用。

## 实测记录（data/）

| 文件夹·文件 | 内容 |
|---|---|
| `measurements_2026-12-17.md` | 所有实测汇总（每步时间、VRAM、按步停止、VAE往返、步数运行） |
| `steps_2026-12-17/` | 7-3按步停止图像·时间（噪声/预期），VAE往返 |
| `run_2026-12-17_1510/` | 7-7本地运行生成日志（log_21.csv）、nvidia-smi每秒记录、步数实测、GPT运行记录、结果汇总 |

## 图像请求文本 (specs/)

- `local_7-7_jobs.jsonl` — 本地24张（对应原始16张氛围的场景 + 本地局限实验封面2张）
- `gpt_jobs_7-7.jsonl`、`gpt_jobs_7-7_fix.jsonl` — GPT封面·场景6张及修正手指数量
- 所有请求文本均遵循研究所通用分级标准（成人·播出级别），且不将他人图像用作参考。

## 工具 (tools/)

- `lab_check.py` — 研究所规则检查器（7-7）。`prompt`（请求文本基准线·禁用词），`pose`（通过关节点检查姿势·构图·腿/躯干比·手指数量），`vlm`（让本地视觉模型回答6个是/否问题）。仅使用标准库。
- `pose_extract.py` — 在服务器上提取图像文件夹的关节点，保存为`lab_check.py pose`读取的JSON（rtmlib）。
- `build_lab.py`、`build_7_*.py`、`build_index.py` — 页面构建脚本。

---

<a id="ja"></a>

# 一枚の絵がGPUを通り抜ける1分 — 生成AIシリーズ03

> 作画先生の依頼：「お金をかけず、今夜中に、実写風アニメの特別講座の絵71枚。」
> 研究室の仲間たちが RTX 5060 Ti 16GB のサーバーで実際に絵を作りながら、GPUの中で何が起きているかを追いかける初心者向けの解説シリーズです。

- すぐ見る：https://adminmrobo.github.io/ai_series_03/index.ja.html (GitHub Pages: main / ルート)
- 前のシリーズ：[動作AI 01](https://adminmrobo.github.io/motion_ai_series_01/) · [生成AIシリーズ研究室（01・02）](https://adminmrobo.github.io/motion_ai_series_lab/)
- 文 · 安相善（(株)M-Robo 代表） · [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方：画面最上部のメニューにある🌐言語選択の箱か、右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語のときその言語版に移ります。翻訳版のアドレスで入ったときはそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/ai_series_03/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/ai_series_03/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/ai_series_03/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/ai_series_03/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/ai_series_03/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/ai_series_03/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/ai_series_03/index.vi.html) |
<!-- /i18n:langtable -->

## 編の構成（7-1〜7-6 + 特別編 7-7 + 実戦練習場）

動作AI 5-1〜5-5、アニメーション生成 6-1〜6-6に続けて、編の番号は7-xとします。

| 編 | タイトル | ミッションの問い | 状態 |
|---|---|---|---|
| 7-1 | [文が数字になる](7-1_text_to_numbers.ja.html) (★) | 作画先生の依頼文は、GPUにどんな形で入るのか？ | 公開 |
| 7-2 | [小さく描いて後で拡大する](7-2_small_then_large.ja.html) (★★) | 1024×1024の絵を、なぜ最初から描かないのか？ | 公開 |
| 7-3 | [ノイズから絵へ](7-3_noise_to_image.ja.html) (★★★) | 何もないノイズがどうやってハルになるのか？ | 公開 |
| 7-4 | [一ステップの間にGPUの中で](7-4_one_step_gpu.ja.html) (★★★★) | 一ステップになぜ1秒かかるのか？ 犯人は計算か、メモリか？ | 公開 |
| 7-5 | [16GBに収まりきらないとき](7-5_fit_16gb.ja.html) (★★★★) | 合計24.9GBのモデルが16GBのカードでどう動くのか？ | 公開 |
| 7-6 | [受け取った絵で人物だけ変える](7-6_swap_person.ja.html) (★★★★★) | 受け取った絵222枚の人物だけをハル・シア・モアに変えるには？ | 公開 |
| 7-7 | [特別編 · 研究所の法廷 — ローカルの自由と規則](7-7_lab_court.ja.html) (★★★★) | フィルターのないローカル、線は誰が引くのか？ ローカルにできないことは？ | 公開 |
| 練習場 | [調節盤の前で](practice/index.ja.html) | 作画先生の次の依頼を時間内に終わらせよ | 公開 |

詳しい内容は [PLAN.md](PLAN.md) にあります。

## 登場人物

作画先生（依頼人・検収者） · 博士（解説・7-7の裁判官） · ハル（助手、実習の進行） · ショウジョウバエ研究員（疑い役） · アバボット（早とちりの確信） · シア・モア（モデル） · X1〜X3（傍聴席）

## 絵一枚の計器盤

[dashboard.html](dashboard.ja.html) — すぐ見る：https://adminmrobo.github.io/ai_series_03/dashboard.ja.html

- **APIとローカルの構造：** 数字の計算を会社のGPUがするのか、私たちのRTX 5060 Tiがするのかを、動く点で見せます。
- **実測で再生する43秒：** ステップ表示（犯人の表示）、VRAM 16GBの棒（載っている塊）、SM 36基、電力・温度の記録、読み込み対計算、ノイズから浮かぶ絵
- **研究室の仲間の解説：** アバボット（ハードウェア）、ショウジョウバエ研究員（アルゴリズム・ニューラルネットワーク：テキストエンコーダ・絵のモデル・VAE）、博士（まとめ）、作画先生（絵の特性）。ハル・シア・モアは自分の絵ができていくのをわくわくしながら見守り、X1〜X3は舞台裏で講義の準備を手伝います。
- キャラクターの絵は [ショウジョウバエ研究室の表情ライブラリ](https://adminmrobo.github.io/fruitfly-lab-expressions/) の正本を240px WebPに縮めて `assets/cast/` に入れました。

## サーバーで動かすツール

- `tools/step_snapshots.py` — ComfyUIの最後の作業を読み、同じシードで1・5・10・15・20・25ステップで止めた絵を保存（7-3）。`--mode noise·guess·full`（ノイズのまま・予想される完成・ステップ数を変えて最後まで）、`--roundtrip` でVAEの往復の絵を保存（7-2）。標準ライブラリのみ使用。

## 実測データ

すべての説明の数字は、お客様のサーバーの実際の記録を基準にしています。これまでに集めた値は [data/measurements_2026-12-17.md](data/measurements_2026-12-17.md) にあります。

- RTX 5060 Ti 16GB · Qwen-Image-2.1 · ComfyUI（ポート8189）
- 25ステップ、一ステップ1.03〜1.28秒、一枚約43〜51秒（実測五枚）
- 絵のモデル6,920MB · テキストエンコーダ8,916MB · KVCacheModel 8,411MB · VAE 644MB（合計約24.9GB）

## 表現の原則

- 本文は白背景、表紙・ミッションカードは16ビットRPGのドット絵（[IMG_PROMPTS.md](IMG_PROMPTS.md)）
- たとえ話ではなく小さな数の例で「なぜ必要か」を先に見せ、用語の名前は最後に付けます。
- 表現の度合い：プロジェクト共通の基準（放送レベルまで · 全員成人）

## ライセンス

CC BY-NC 4.0。キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

## 実測記録 (data/)

| フォルダ・ファイル | 内容 |
|---|---|
| `measurements_2026-12-17.md` | すべての実測の要約（ステップ時間、VRAM、ステップごとの停止、VAEの往復、ステップ数の実行） |
| `steps_2026-12-17/` | 7-3 ステップごとの停止の絵・時間（ノイズ／予想）、VAEの往復 |
| `run_2026-12-17_1510/` | 7-7 ローカル実行の生成ログ（log_21.csv）、nvidia-smiの1秒記録、ステップ数の実測、GPT実行記録、結果のまとめ |

## 絵の依頼文 (specs/)

- `local_7-7_jobs.jsonl` — ローカル24枚（原本16枚の雰囲気に対応する場面＋ローカルの限界の実験の表紙2）
- `gpt_jobs_7-7.jsonl`、`gpt_jobs_7-7_fix.jsonl` — GPTの表紙・場面6枚と手の本数の修正
- すべての依頼文は研究室の共通基準（成人・放送レベル）に従い、他人の絵は参考画像として使いません。

## ツール (tools/)

- `lab_check.py` — 研究所の規則検査器（7-7）。`prompt`（依頼文の基準線・禁止語）、`pose`（関節点で七頭身・構図・脚÷胴・手の本数）、`vlm`（ローカルのビジョンモデルに、はい／いいえの6問）。標準ライブラリのみ使用。
- `pose_extract.py` — サーバーで絵のフォルダの関節点を抜き出し、`lab_check.py pose` が読むJSONとして保存（rtmlib）。
- `build_lab.py`、`build_7_*.py`、`build_index.py` — ページのビルド。

---

<a id="uz"></a>

# Bir rasmning GPU orqali o‘tadigan bir daqiqasi — Generativ AI seriyasi 03

> Animatsiya ustozining buyurtmasi: "Pulsiz, bugun tunda, realistik-anime maxsus dars uchun 71 ta rasm."
> Tadqiqot a’zolari RTX 5060 Ti 16 GB serverida haqiqiy rasm chizib, GPU ichida nima bo‘layotganini kuzatadigan boshlang‘ich seriya.

- Ko‘rish: https://adminmrobo.github.io/ai_series_03/index.uz.html (GitHub Pages: main / ildiz)
- Oldingi seriyalar: [Harakat AI 01](https://adminmrobo.github.io/motion_ai_series_01/) · [Generativ AI seriyasi tadqiqoti (01·02)](https://adminmrobo.github.io/motion_ai_series_lab/)
- Matn · Ahn Sangsun ((主)M-Robo rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi nusxada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxati yoki pastki o‘ng burchakdagi 🌐 belgidan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holatda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Til nusxasi fayl nomi `nom.tilkodi.html` ko‘rinishida bo‘ladi.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/ai_series_03/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/ai_series_03/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/ai_series_03/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/ai_series_03/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/ai_series_03/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/ai_series_03/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/ai_series_03/index.vi.html) |
<!-- /i18n:langtable -->

## Boblar tuzilishi (7-1 ~ 7-6 + maxsus qism 7-7 + mashq maydoni)

Harakat AI 5-1~5-5 va animatsiya yaratish 6-1~6-6 dan keyin bob raqamlari 7-x bilan belgilanadi.

| Bob | Sarlavha | Topshiriq savoli | Holat |
|---|---|---|---|
| 7-1 | [Matn qanday raqamga aylanadi](7-1_text_to_numbers.uz.html) (★) | Animatsiya ustozining so‘rov matni GPUga qanday shaklda kiradi? | Ochiq |
| 7-2 | [Kichik chizib keyin kattalashtirish](7-2_small_then_large.uz.html) (★★) | Nega 1024×1024 rasmni boshidan chizmaymiz? | Ochiq |
| 7-3 | [Shovqindan rasmgacha](7-3_noise_to_image.uz.html) (★★★) | Hech narsa yo‘q shovqin qanday qilib Harega aylanadi? | Ochiq |
| 7-4 | [Bir bosqich davomida GPU ichida](7-4_one_step_gpu.uz.html) (★★★★) | Nega bir bosqich 1 soniya oladi? Aybdor hisobmi, xotiramı? | Ochiq |
| 7-5 | [16 GB ga sig‘masa](7-5_fit_16gb.uz.html) (★★★★) | Jami 24,9 GB modelni 16 GB kartada qanday ishlatamiz? | Ochiq |
| 7-6 | [Olingan rasmda faqat odamni almashtirish](7-6_swap_person.uz.html) (★★★★★) | Olingan 222 rasmda faqat odamlarni Haru·Sia·Moa bilan almashtirish uchun nima qilish kerak? | Ochiq |
| 7-7 | [Maxsus qism · Tadqiqot sudi — mahalliy modelning erkinligi](7-7_lab_court.uz.html) (★★★★) | Filtri yo‘q mahalliy model, chegarani kim qo‘yadi? Mahalliy qila olmaydigan ishlar nima? | Ochiq |
| Mashq | [Sozlash paneli oldida](practice/index.uz.html) | Animatsiya ustozining keyingi buyurtmasini vaqt ichida bajaring | Ochiq |

Batafsil ma’lumot [PLAN.md](PLAN.md) faylida.

## Qatnashchilar

Animatsiya ustozi (buyurtmachi va tekshiruvchi) · Doktor (sharh va 7-7 sudyasi) · Haru (yordamchi, amaliyotni boshqaradi) · Meva pashshasi tadqiqotchisi (shubhali) · AbaBot (shoshqaloq ishonch) · Sia va Moa (modellar) · X1–X3 (tomoshabin o‘rindiqlari)

## Bir rasm boshqaruv paneli

[dashboard.html](dashboard.uz.html) — Ko‘rish: https://adminmrobo.github.io/ai_series_03/dashboard.uz.html

- **API va mahalliy tuzilishi:** Hisobni kompaniya GPUsi bajaradimi yoki bizning RTX 5060 Ti, harakatlanuvchi nuqtalar bilan ko‘rsatiladi.
- **Haqiqiy o‘lchovdan qayta o‘ynalgan 43 soniya:** bosqich ko‘rsatkichi (aybdor belgisi), VRAM 16 GB ustuni (yuklangan bo‘laklar), SM 36 ta, quvvat va harorat yozuvi, o‘qish va hisob, shovqindan ko‘tarilayotgan rasm
- **Tadqiqot a’zolarining sharhi:** AbaBot (apparat), Meva pashshasi tadqiqotchisi (algoritm va neyron tarmoq: matn kodlovchi, rasm modeli, VAE), Doktor (xulosa), Animatsiya ustozi (rasm xususiyatlari). Haru, Sia va Moa o‘z rasmlarining yaratilishini hayajon bilan kuzatadi, X1–X3 esa sahna ortida dars tayyorlashga yordam beradi.
- Personaj rasmlari [Meva pashshasi tadqiqot xonasi ifodalari kutubxonasi](https://adminmrobo.github.io/fruitfly-lab-expressions/) asl nusxasidan 240 px WebP ga kichraytirilib `assets/cast/` ga joylangan.

## Serverda ishlatiladigan vositalar

- `tools/step_snapshots.py` — ComfyUI oxirgi ishini o‘qib, bir xil seed bilan 1·5·10·15·20·25 bosqichda to‘xtagan rasmlarni saqlaydi (7-3), `--mode noise·guess·full` (shovqin o‘zicha · taxmin qilingan yakun · bosqichlar sonini o‘zgartirib oxirigacha), `--roundtrip` bilan VAE aylanma rasmini saqlaydi (7-2). Faqat standart kutubxona.

## Haqiqiy o‘lchov ma’lumotlari

Barcha tushuntirish raqamlari sizning serveringizdagi haqiqiy yozuvlarga asoslanadi. To‘plangan qiymatlar [data/measurements_2026-12-17.md](data/measurements_2026-12-17.md) da.

- RTX 5060 Ti 16 GB · Qwen-Image-2.1 · ComfyUI (port 8189)
- 25 bosqich, bir bosqich 1,03–1,28 s, bitta rasm taxminan 43–51 s (beshta haqiqiy o‘lchov)
- Rasm modeli 6 920 MB · matn kodlovchi 8 916 MB · KVCacheModel 8 411 MB · VAE 644 MB (jami taxminan 24,9 GB)

## Tasvirlash tamoyili

- Asosiy matn oq fonda, muqova va topshiriq kartalari 16 bitli RPG piksel san’at ([IMG_PROMPTS.md](IMG_PROMPTS.md))
- Taqqoslash o‘rniga kichik raqamli misol bilan avval “nega kerak” ko‘rsatiladi, atamalar oxirida nomlanadi.
- Daraja: loyihaning umumiy darajasi (ko‘rsatuvga oid darajagacha · barcha odamlar kattalar)

## Litsenziya

CC BY-NC 4.0. Personaj nomlari, sozlamalari va rasmlari muallif Ahn Sangsunning ruxsatisiz ishlatilmaydi.

## Haqiqiy o‘lchov yozuvlari (data/)

| Papka · fayllar | Mazmun |
|---|---|
| `measurements_2026-12-17.md` | Barcha o‘lchov xulosalari (bosqich vaqti, VRAM, bosqichma-bosqich to‘xtash, VAE aylanishi, bosqichlar sonini sinash) |
| `steps_2026-12-17/` | 7-3 bosqichma-bosqich to‘xtash rasmlari va vaqti (shovqin/taxmin), VAE aylanishi |
| `run_2026-12-17_1510/` | 7-7 mahalliy ishga tushirish generatsiya jurnali (log_21.csv), nvidia-smi 1 soniyalik yozuv, bosqichlar soni o‘lchovi, GPT ishga tushirish yozuvi, natijalar ko‘rinishi |

## Rasm so‘rovlari (specs/)

- `local_7-7_jobs.jsonl` — mahalliy 24 ta (asl 16 ta kayfiyatga mos sahna + mahalliy chegara tajribasi uchun 2 muqova)
- `gpt_jobs_7-7.jsonl`, `gpt_jobs_7-7_fix.jsonl` — GPT muqova va 6 sahna, qo‘l sonini tuzatish
- Barcha so‘rovlar tadqiqot xonasining umumiy darajasiga (kattalar · ko‘rsatuv darajasi) amal qiladi, boshqa odamlarning rasmlari malumot rasm sifatida ishlatilmaydi.

## Vositalar (tools/)

- `lab_check.py` — tadqiqot qoidalari tekshiruvchisi (7-7). `prompt` (so‘rov asosi · taqiqlangan so‘zlar), `pose` (bo‘g‘im nuqtalari bilan bosh nisbati · kompozitsiya · oyoq÷tana · qo‘l soni), `vlm` (mahalliy ko‘rish modeliga 6 savol: ha/yo‘q). Faqat standart kutubxona.
- `pose_extract.py` — serverda rasm papkasidan bo‘g‘im nuqtalarini olib, `lab_check.py pose` o‘qiydigan JSON ga saqlaydi (rtmlib).
- `build_lab.py`, `build_7_*.py`, `build_index.py` — sahifalarni yig‘ish.

---

<a id="ru"></a>

# Минута, в которую картинка проходит через GPU — Серия «Генеративный ИИ» 03

> Заказ Художника-наставника: «Без лишних трат, сегодня ночью, 71 картинка в стиле аниме-реализма для спецкурса.»
> Вводная серия для начинающих: члены лаборатории рисуют картинки на сервере RTX 5060 Ti 16 ГБ и шаг за шагом показывают, что происходит внутри GPU.

- Смотреть: https://adminmrobo.github.io/ai_series_03/index.ru.html (GitHub Pages: main / корень)
- Предыдущие серии: [Движение ИИ 01](https://adminmrobo.github.io/motion_ai_series_01/) · [Лаборатория серии «Генеративный ИИ» (01·02)](https://adminmrobo.github.io/motion_ai_series_lab/)
- Текст · Анщан Сун ((ООО) M-Robo, генеральный директор) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Язык

Эта серия доступна на корейском оригинале и шести иностранных языках.

- Как выбрать: в верхнем меню выберите 🌐 в списке языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вы переходите на версию на этом языке. Если открыт адрес перевода, страница открывается как есть.
- Добавив к адресу `?lang=en` и т. п., можно сразу открыть нужный язык.
- Файлы языков называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ai_series_03/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ai_series_03/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ai_series_03/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ai_series_03/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ai_series_03/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ai_series_03/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ai_series_03/index.vi.html) |
<!-- /i18n:langtable -->

## Структура глав (7-1 ~ 7-6 + спецвыпуск 7-7 + тренировочная площадка)

После движения ИИ 5-1–5-5 и генерации анимации 6-1–6-6 номера глав записываются как 7-x.

| Глава | Название | Вопрос миссии | Статус |
|---|---|---|---|
| 7-1 | [Как текст становится числами](7-1_text_to_numbers.ru.html) (★) | В каком виде запрос Художника-наставника попадает в GPU? | Открыто |
| 7-2 | [Рисуем маленькое, потом увеличиваем](7-2_small_then_large.ru.html) (★★) | Почему картинку 1024×1024 не рисуют сразу? | Открыто |
| 7-3 | [От шума к картинке](7-3_noise_to_image.ru.html) (★★★) | Как из пустого шума получается Харю? | Открыто |
| 7-4 | [Внутри GPU за один шаг](7-4_one_step_gpu.ru.html) (★★★★) | Почему один шаг занимает секунду? Виновато вычисление или память? | Открыто |
| 7-5 | [Когда всё не помещается в 16 ГБ](7-5_fit_16gb.ru.html) (★★★★) | Как модель на 24,9 ГБ работает на карте с 16 ГБ? | Открыто |
| 7-6 | [Замена персонажа на готовой картинке](7-6_swap_person.ru.html) (★★★★★) | Как заменить только персонажей на 222 готовых кадрах на Харю, Сию и Моа? | Открыто |
| 7-7 | [Спецвыпуск · Суд в лаборатории — свобода локальных моделей и правила](7-7_lab_court.ru.html) (★★★★) | Кто проводит черту у локальной модели без фильтра? Чего локальная модель не может? | Открыто |
| Тренировочная площадка | [У регулятора](practice/index.ru.html) | Выполните следующий заказ Художника-наставника в срок | Открыто |

Подробности — в [PLAN.md](PLAN.md).

## Персонажи

Художник-наставник (заказчик и проверяющий) · Доктор (объяснения и судья в 7-7) · Харю (ассистент, ведёт практику) · Исследователь-дрозофила (сомневается) · АбаБот (спешит с выводами) · Сия и Моа (модели) · X1–X3 (публика)

## Приборная панель одной картинки

[dashboard.html](dashboard.ru.html) — смотреть: https://adminmrobo.github.io/ai_series_03/dashboard.ru.html

- **Устройство API и локальной модели:** показывает точками, вычисляет ли числа GPU компании или наша RTX 5060 Ti.
- **43 секунды, пересобранные по измерениям:** метка шага (где виновник), полоска VRAM 16 ГБ (что загружено), 36 SM, запись мощности и температуры, чтение против вычислений, картинка, проступающая из шума.
- **Комментарии членов лаборатории:** АбаБот (железо), Исследователь-дрозофила (алгоритм и нейросети: текстовый энкодер, модель картинки, VAE), Доктор (итог), Художник-наставник (характер картинки). Харю, Сия и Моа с волнением смотрят, как рождается их картинка, а X1–X3 за кулисами готовят лекцию.
- Картинки персонажей — эталон из [библиотеки выражений лаборатории дрозофилы](https://adminmrobo.github.io/fruitfly-lab-expressions/), уменьшенный до 240 px WebP и положенный в `assets/cast/`.

## Инструменты для запуска на сервере

- `tools/step_snapshots.py` — читает последнюю задачу ComfyUI и сохраняет картинки, остановленные на 1, 5, 10, 15, 20, 25 шагах с одним seed (7-3), `--mode noise·guess·full` (шум как есть, прогноз готового, полный прогон с другим числом шагов), `--roundtrip` сохраняет картинку VAE-туда-обратно (7-2). Только стандартная библиотека.

## Данные измерений

Все цифры опираются на реальные записи вашего сервера. Собранные значения — в [data/measurements_2026-12-17.md](data/measurements_2026-12-17.md).

- RTX 5060 Ti 16 ГБ · Qwen-Image-2.1 · ComfyUI (порт 8189)
- 25 шагов, один шаг 1,03–1,28 с, одна картинка около 43–51 с (пять измеренных картинок)
- Модель картинки 6 920 МБ · текстовый энкодер 8 916 МБ · KVCacheModel 8 411 МБ · VAE 644 МБ (в сумме около 24,9 ГБ)

## Принципы подачи

- Основной текст — на белом фоне, обложки и карточки миссий — в пиксельном стиле RPG 16 бит ([IMG_PROMPTS.md](IMG_PROMPTS.md))
- Вместо аналогий сначала показываем маленький числовой пример, зачем это нужно, и только потом называем термин.
- Уровень: общий уровень проекта (до уровня телевидения · все персонажи взрослые)

## Лицензия

CC BY-NC 4.0. Имена, настройки и картинки персонажей нельзя использовать без разрешения правообладателя Анщан Суна.

## Данные измерений (data/)

| Папки и файлы | Содержание |
|---|---|
| `measurements_2026-12-17.md` | Все сводки измерений (время шагов, VRAM, остановки по шагам, VAE туда-обратно, запуски с разным числом шагов) |
| `steps_2026-12-17/` | 7-3 картинки и время остановок по шагам (шум/прогноз), VAE туда-обратно |
| `run_2026-12-17_1510/` | 7-7 логи генерации локальной модели (log_21.csv), записи nvidia-smi раз в секунду, измерения с разным числом шагов, записи GPT, сводки результатов |

## Запросы на картинки (specs/)

- `local_7-7_jobs.jsonl` — 24 задания для локальной модели (16 сцен по мотивам исходных, 2 локальных обложки для проверки ограничений)
- `gpt_jobs_7-7.jsonl`, `gpt_jobs_7-7_fix.jsonl` — 6 обложек и сцен для GPT и исправление числа пальцев
- Все запросы следуют общему уровню лаборатории (взрослые, до уровня телевидения), чужие картинки не используются как референсы.

## Инструменты (tools/)

- `lab_check.py` — проверка правил лаборатории (7-7). `prompt` (базовые линии запросов и запрещённые слова), `pose` (по ключевым точкам — семиглавый, композиция, соотношение ноги/туловища, число пальцев), `vlm` (шесть вопросов «да/нет» локальной визуальной модели). Только стандартная библиотека.
- `pose_extract.py` — на сервере извлекает ключевые точки из папки с картинками и сохраняет JSON, который читает `lab_check.py pose` (rtmlib).
- `build_lab.py`, `build_7_*.py`, `build_index.py` — сборка страниц.

---

<a id="vi"></a>

# Một phút để một bức ảnh đi qua GPU — Loạt AI tạo sinh 03

> Yêu cầu của Họa sư: "Đừng tốn tiền, trong đêm nay, 71 ảnh phong cách anime thực tế cho đặc biệt."
> Loạt giải thích cho người mới, theo chân các thành viên phòng thí nghiệm khi họ tạo ảnh thật trên máy chủ RTX 5060 Ti 16GB để xem điều gì xảy ra trong GPU.

- Xem trực tiếp: https://adminmrobo.github.io/ai_series_03/index.vi.html (GitHub Pages: main / thư mục gốc)
- Loạt trước: [AI chuyển động 01](https://adminmrobo.github.io/motion_ai_series_01/) · [Phòng thí nghiệm loạt AI tạo sinh (01·02)](https://adminmrobo.github.io/motion_ai_series_lab/)
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản dịch.

- Cách chọn: Dùng hộp 🌐 Ngôn ngữ ở menu trên cùng, hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: Khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở nguyên như vậy.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem trực tiếp |
|---|---|---|
| 한국어 | `index.html` | [Xem trực tiếp](https://adminmrobo.github.io/ai_series_03/index.html) |
| English | `index.en.html` | [Xem trực tiếp](https://adminmrobo.github.io/ai_series_03/index.en.html) |
| 中文 | `index.zh.html` | [Xem trực tiếp](https://adminmrobo.github.io/ai_series_03/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem trực tiếp](https://adminmrobo.github.io/ai_series_03/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem trực tiếp](https://adminmrobo.github.io/ai_series_03/index.uz.html) |
| Русский | `index.ru.html` | [Xem trực tiếp](https://adminmrobo.github.io/ai_series_03/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem trực tiếp](https://adminmrobo.github.io/ai_series_03/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc các chương (7-1 ~ 7-6 + đặc biệt 7-7 + sân tập)

Tiếp nối AI chuyển động 5-1~5-5 và tạo hoạt họa 6-1~6-6, số chương dùng dạng 7-x.

| Chương | Tiêu đề | Câu hỏi nhiệm vụ | Trạng thái |
|---|---|---|---|
| 7-1 | [Biến chữ thành số](7-1_text_to_numbers.vi.html) (★) | Yêu cầu văn bản của Họa sư đi vào GPU dưới dạng gì? | Công khai |
| 7-2 | [Vẽ nhỏ rồi phóng to](7-2_small_then_large.vi.html) (★★) | Vì sao không vẽ thẳng ảnh 1024×1024 từ đầu? | Công khai |
| 7-3 | [Từ nhiễu đến ảnh](7-3_noise_to_image.vi.html) (★★★) | Nhiễu không có gì làm sao thành Haru? | Công khai |
| 7-4 | [Trong GPU một bước](7-4_one_step_gpu.vi.html) (★★★★) | Vì sao một bước mất 1 giây? Thủ phạm là tính toán hay bộ nhớ? | Công khai |
| 7-5 | [Khi 16GB không đủ](7-5_fit_16gb.vi.html) (★★★★) | Mô hình tổng 24,9GB chạy trên card 16GB bằng cách nào? | Công khai |
| 7-6 | [Thay người trong ảnh đã nhận](7-6_swap_person.vi.html) (★★★★★) | Muốn đổi người trong 222 ảnh đã nhận thành Haru, Sia và Moa thì làm sao? | Công khai |
| 7-7 | [Đặc biệt · Phiên tòa viện nghiên cứu — Tự do và luật lệ của máy cục bộ](7-7_lab_court.vi.html) (★★★★) | Máy cục bộ không có bộ lọc, ai vạch ranh giới? Máy cục bộ không làm được gì? | Công khai |
| Sân tập | [Trước bảng điều chỉnh](practice/index.vi.html) | Hoàn thành yêu cầu tiếp theo của Họa sư trong thời gian cho phép | Công khai |

Chi tiết xem [PLAN.md](PLAN.md).

## Nhân vật

Họa sư (người yêu cầu · người kiểm duyệt) · Tiến sĩ (giải thích · thẩm phán đặc biệt 7-7) · Haru (trợ lý, hướng dẫn thực hành) · Ruồi giấm (nghi ngờ) · AbaBot (quá tự tin) · Sia·Moa (người mẫu) · X1–X3 (khán giả)

## Bảng đồng hồ một ảnh

[dashboard.html](dashboard.vi.html) — Xem trực tiếp: https://adminmrobo.github.io/ai_series_03/dashboard.vi.html

- **Cấu trúc API và cục bộ:** Cho thấy bằng chấm chuyển động GPU nào tính toán: GPU công ty hay RTX 5060 Ti của chúng ta.
- **43 giây phát lại từ thực đo:** Hiển thị bước (thủ phạm), thanh VRAM 16GB (khối đang nạp), 36 SM, ghi công suất và nhiệt độ, đọc so với tính, hình ảnh hiện ra từ nhiễu.
- **Giải thích của các thành viên viện:** AbaBot (phần cứng), Ruồi giấm (thuật toán · mạng nơ-ron: bộ mã hóa văn bản, mô hình ảnh, VAE), Tiến sĩ (tổng hợp), Họa sư (đặc tính của tranh). Haru, Sia và Moa háo hức theo dõi ảnh của mình được tạo ra, còn X1–X3 giúp chuẩn bị bài giảng sau sân khấu.
- Hình nhân vật lấy từ bản gốc trong [Thư viện biểu cảm phòng thí nghiệm Ruồi giấm](https://adminmrobo.github.io/fruitfly-lab-expressions/), thu nhỏ 240px WebP và đặt trong `assets/cast/`.

## Công cụ chạy trên máy chủ

- `tools/step_snapshots.py` — Đọc công việc cuối của ComfyUI, lưu ảnh dừng ở bước 1·5·10·15·20·25 với cùng hạt giống (7-3); `--mode noise·guess·full` (nhiễu nguyên, dự đoán hoàn thành, chạy đến cuối với số bước khác); `--roundtrip` lưu ảnh VAE khứ hồi (7-2). Chỉ dùng thư viện chuẩn.

## Dữ liệu thực đo

Mọi con số trong bài dựa trên bản ghi thực tế của máy chủ bạn. Các giá trị đã thu thập đến nay nằm ở [data/measurements_2026-12-17.md](data/measurements_2026-12-17.md).

- RTX 5060 Ti 16GB · Qwen-Image-2.1 · ComfyUI (cổng 8189)
- 25 bước, mỗi bước 1,03–1,28 giây, mỗi ảnh khoảng 43–51 giây (năm ảnh thực đo)
- Mô hình ảnh 6.920MB · Bộ mã hóa văn bản 8.916MB · KVCacheModel 8.411MB · VAE 644MB (tổng khoảng 24,9GB)

## Nguyên tắc thể hiện

- Nội dung nền trắng, bìa và thẻ nhiệm vụ dùng pixel art RPG 16-bit ([IMG_PROMPTS.md](IMG_PROMPTS.md))
- Thay vì ví von, trước hết chỉ ra 'vì sao cần' bằng ví dụ con số nhỏ, rồi mới gắn tên thuật ngữ ở cuối.
- Mức độ: tiêu chuẩn chung của dự án (đến mức phát sóng · tất cả nhân vật là người lớn)

## Giấy phép

CC BY-NC 4.0. Tên, thiết lập và hình nhân vật không được dùng nếu không có sự cho phép của tác giả Ahn Sangsun.

## Bản ghi thực đo (data/)

| Thư mục·tệp | Nội dung |
|---|---|
| `measurements_2026-12-17.md` | Tóm tắt mọi số đo thực tế (thời gian bước, VRAM, dừng theo bước, khứ hồi VAE, chạy với số bước khác) |
| `steps_2026-12-17/` | 7-3 Ảnh và thời gian dừng theo bước (nhiễu/dự đoán), khứ hồi VAE |
| `run_2026-12-17_1510/` | 7-7 Nhật ký sinh ảnh cục bộ (log_21.csv), ghi nvidia-smi mỗi giây, thực đo số bước, nhật ký chạy GPT, tổng hợp kết quả |

## Yêu cầu tạo ảnh (specs/)

- `local_7-7_jobs.jsonl` — 24 ảnh cục bộ (16 cảnh tương ứng không khí ảnh gốc + 2 bìa thí nghiệm giới hạn cục bộ)
- `gpt_jobs_7-7.jsonl`, `gpt_jobs_7-7_fix.jsonl` — 6 bìa và cảnh GPT, sửa số ngón tay
- Mọi yêu cầu tuân theo tiêu chuẩn chung của phòng thí nghiệm (người lớn · mức phát sóng), và không dùng ảnh người khác làm ảnh tham chiếu.

## Công cụ (tools/)

- `lab_check.py` — Máy kiểm tra quy tắc phòng thí nghiệm (7-7). `prompt` (cơ sở yêu cầu · từ cấm), `pose` (theo điểm khớp: góc·bố cục·tỷ lệ chân÷thân·số ngón tay), `vlm` (6 câu có/không bằng mô hình thị giác cục bộ). Chỉ dùng thư viện chuẩn.
- `pose_extract.py` — Trích điểm khớp từ thư mục ảnh trên máy chủ và lưu thành JSON để `lab_check.py pose` đọc (rtmlib).
- `build_lab.py`, `build_7_*.py`, `build_index.py` — Dựng trang.

## 이 과정을 실제로 쓴 곳

- [GPT 제작본 · 로컬 이미지 비교 갤러리](https://adminmrobo.github.io/fruitfly-lab-gpt-image-gallery/) — 샘플 82장을 GPT와 로컬 GPU로 그려 1:1 비교
- [여성 식구 포즈 라이브러리](https://adminmrobo.github.io/fruitfly-lab-pose-female-member/) — 포즈 · 카메라 · 컷 문장으로 로컬에서 192장 생성 · 뼈대 검사
