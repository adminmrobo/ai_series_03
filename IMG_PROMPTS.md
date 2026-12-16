# ai_series_03 · 표지·미션 카드 그림 지시문

모든 그림은 16비트 RPG 픽셀아트입니다. GPT 지침서 꾸러미로 요청합니다. 실제 요청문은 [specs/gpt_jobs_covers.jsonl](specs/gpt_jobs_covers.jsonl)이며, 참고 그림은 fruitfly-lab-expressions의 픽셀 설정 시트를 붙입니다.

공통 기준선: 16-bit RPG pixel art, crisp pixels, limited palette, clean white or light background where noted, no text, no letters, no logos, all characters are adults, broadcast-safe.

공통 인물 고정값
- 작화선생: late-30s adult woman, chin-length dark navy bob, yellow pencil tucked behind her left ear, grey work shirt with sleeves rolled to the elbows, black belt, dark slim trousers, holding a closed sketchbook
- 하루: 연구소 정본 착장 (fruitfly-lab-expressions 설정 시트)
- 박사·초파리 연구원·주판봇: 연구소 정본 설정 시트

| 키 | 비율·크기 | 장면 |
|---|---|---|
| cover_series | 5:4, 1100×880 | 밤의 연구실. 서버 앞에 작화선생이 크로키북을 들고 서 있고, 하루가 키보드 앞에 앉아 있다. 모니터에는 잡음 점들 가운데서 하루의 모습이 떠오르고 있다. 서버 옆면에 초록 불빛 36개가 나란히 켜져 있다 |
| card_7-1 | 2:1, 1120×560 | 작화선생이 건넨 쪽지(글자 없음)가 작은 색 블록 여러 개로 나뉘어 화면으로 날아 들어간다. 하루가 블록을 세고 있다 |
| card_7-2 | 2:1, 1120×560 | 큰 액자와 작은 액자가 나란히. 작은 액자 안의 촘촘한 점 그림을 박사가 가리키고, 주판봇이 큰 액자를 들고 자신만만하다 |
| card_7-3 | 2:1, 1120×560 | 모니터 여섯 대가 나란히, 왼쪽은 잡음, 오른쪽으로 갈수록 하루의 모습이 또렷해진다. 작화선생이 맨 오른쪽 모니터를 보며 연필을 든다 |
| card_7-4 | 2:1, 1120×560 | 열린 그래픽 카드 내부를 크게 보여 준다. 작은 작업 블록 36개가 동시에 빛나고, 초파리 연구원이 돋보기로 들여다본다 |
| card_7-5 | 2:1, 1120×560 | 16개 눈금이 있는 상자에 블록 네 개(크기가 다름)를 넣으려는 하루. 한 블록이 넘쳐 빨갛게 빛나고, 모래시계가 옆에 있다 |
| card_7-6 | 2:1, 1120×560 | 이젤 위 그림 속 인물 자리에 시아·모아가 바뀌어 들어가는 장면. 배경과 구도는 그대로. 작화선생이 합격 도장을 들고 있다 |

공유 미리보기(og_series·og_7-3·og_7-4, 1200×630)는 위 표지·카드를 잘라 만듭니다.

## 검수 기록 (2026-12-17, Genspark 결과 7장 반영)

| 키 | 결과 | 넣은 방법 |
|---|---|---|
| cover_series | 요청대로. 작화선생·하루·박사·주판봇·초파리·X1~X3 모두 나옴, 모니터에 잡음 속 하루 얼굴 | 1168×880 → 가운데 5:4 → 1100×880 WebP, og_series.jpg(1200×630) |
| card_7-1 | 요청대로. 쪽지가 색 블록으로 나뉘어 모니터로 | 가운데 2:1 → 1120×560 |
| card_7-2 | 큰 액자에는 같은 그림이 아니라 성이 있는 풍경이 나옴(그림 설명을 실제에 맞춤) | 가운데 2:1 |
| card_7-3 | 요청대로. 잡음 → 하루 얼굴 6단계 | 가운데 2:1 |
| card_7-4 | 요청대로. 6×6 = 36개 블록이 빛남 | 가운데 2:1 |
| card_7-5 | 빨간 블록이 '넘쳐 빛나기'보다 가장자리에 걸친 모습 | 아래쪽 2:1(아래 선반이 보이게) |
| card_7-6 | 시아·모아가 액자 속에 두 팔을 들고 섬. 모아의 왼쪽 귀 위 리본은 잘 보이지 않음 | 가운데 2:1 |

공통으로 다시 볼 점
- 작화선생의 연필이 보는 사람 기준 왼쪽(인물의 오른쪽 귀)에 있습니다. 고정값은 **왼쪽 귀**(보는 사람의 오른쪽)입니다. 다시 만들 때 "pencil behind her LEFT ear (on the viewer's right side)"로 적습니다.
- 그림 속 글자·숫자는 보이지 않습니다.
