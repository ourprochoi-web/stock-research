# AI 모델 벤치마크 점수 이력
related: ai-sw/ai_sw_overview.html#T1 · entity:ANTHROPIC · entity:OPENAI · entity:META

비정본 배경 위키. 회사 발표 점수는 C(미검증), 독립 평가(AA 등)는 B. append-only. 이전 점수(AA Opus 58·Sonnet 56·Muse Wonder 52 등)는 brain watch r-20261016-556·r-20261013-206에 있다.

| 날짜 | 출처 | 등급 | 모델 | 벤치 | 점수 | 비교 |
|---|---|---|---|---|---|---|
| 2026-10-17 | 딥시크 공지 x.com/deepseek_ai/status/2111375640717033777 via intake/files/telegram/Samsung_Global_AI_SW/2026-10-17/4801.txt | C | DeepSeek-V4.1-Flash-1017(MIT 가중치·100만 토큰) | Terminal-Bench 4.0 | 31.2→42.3 | GPT-5.6 Sol 39.9 · Claude Opus 5 51.8 |
| 2026-10-17 | 同 | C | 同 | ProgramBench | 20.3→29.1 | — |
| 2026-10-17 | 同 | C | 同 | Automation-Bench / Agents' Last Exam / Apex | 54.8→60.5 / 31.8→35.4 / 64.6→72.1 | 세 지표 모두 Sol·Opus 5 상회 주장 |
| 2026-10-17 | 同 | C | 同 | HLE / Chartography | 36.8→42.6 / 78.9→83.0 | HLE: Sol 44.5 · Opus 5 56.3 |
| 2026-10-13 | intake/files/telegram/Samsung_Global_AI_SW/2026-10-13/4769.txt | B | Meta Muse Wonder / Wonder Full | AAII | 52 / 56 | Muse Spark 1.3(6주 전) 48 |
| 2026-10-16 | c-20261016-t86(채널 요약) | B | Meta Muse Spark Open(816B·활성 42B) | AAII | 39 | Mistral Large 4 38 |
| 2026-10-04 | 씨티 via c-20261004-t01 | B | Gemini 4 Argon(9/30) | AA | 53 | Fable 5.1·GPT-6 Astra와 같은 수준(씨티 서술) |
| 2026-10-19 | 손경제 김아람 7J8fmfx-9m8 · intake/files/youtube/sonkyung/2026-10-19/today_02.md | C/ASR | Gemini 4 Argon | 아레나 / Vals / 환각률 | 종합·지시이행 1위·웹개발 8위 / 1위(구글 첫 1위) / 15%(정답률 50%) | 오픈AI 환각 50%대(정답 63%) ·  AA 지수 Opus 5.5 58·Muse Wonder Full 56·Argon 53(방송). 앱 기본 미디엄 vs 발표 하이 모드. API 반값 11/30까지 |
| 2026-10-19 | minimax.io/blog/minimax-m31f via intake/files/telegram/2026-10-19/pull_214157/samsung_4813.txt | B | MiniMax M3.1 Flash(익명 Space Bunny 정식판) | DeepSWE v1.1 / OSWorld V2 / ALE / CyberGym / BankerToolBench | 73.7% / 61.7 / 29.6 / 82% / 76.2 | 가격 입력 $0.15·출력 $0.60(100만 토큰), 출력 170~200TPS, 가중치 10/23 공개, Pro 예고 |
| 2026-10-24 | t.me/Samsung_Global_AI_SW/4861(채널 요약, 미대조) (routing r-20261024-15) | B | Moonshot Kimi K3.1 Pro(2.8T·활성 104B) | AAII | 55(4위) | 오픈·클로즈드 격차 12→3점 주장, 가중치 11/4까지 공개 예정 |
| 2026-10-28 | 구글 발표 요약(채널 t.me/Samsung_Global_AI_SW/4890, blog.google 미대조) (routing r-20261029-29) | B | Gemini 4 Carbon | AAII v5 / 코딩 에이전트 지수 / 작업당 비용 | 59(1위, Argon +9) / 59(Opus 5.5 62에 이어 2위) / 7.76$ vs Opus 5.5 10.04$ | 사이버 취약점 탐지 88.2%·악용 54.8%·수정 71.0%, 초기 제한 제공 |
| 2026-12-02 | 채널 요약 t.me/Samsung_Global_AI_SW/5193·5194 (routing r-20261202-08) | B | 아마존 Ergo(오픈 웨이트, MoE 1.1조/활성 550억) | AAII / Terminal-Bench 4.1 / FrontierCode 2.0.1 / AutomationBench | 38 / 49% / 29% / 부분 69%·완전 40% | 미 오픈 웨이트 1위(Inkling 2 Small 31), GPT-6.1 Terra(medium)와 동점. 가격 입력 1$·출력 3$/100만 토큰 |
| 2026-12-02 | 오픈라우터 인용 t.me/Samsung_Global_AI_SW/5192 (routing r-20261202-10) | B | Gemini 4 Neon | 토큰 중 코딩·SW 비중 | 77% | 3.8 Flash 20%·Argon 28%·Carbon 65%, GPT-6.2 Sol 71%·Astra 65% |
| 2026-12-03 | 채널 요약 (c-20261203-t89, routing r-20261203-34) | B | Claude Fable 5.2 / GPT-6.2 Astra / Gemini 4 Neon | Artificial Analysis Progress Index | 368 / 365 / 361 | 구글 최고 점수 주당 상승 2/19~9/2 0.8점 → 9/29 이후 4.5점(5.6배) |
| 2026-12-04 | 채널 t.me/Samsung_Global_AI_SW/5229 (routing r-20261205-10) | B | Z.ai GLM-5.4(7,500억, 루프 트랜스포머) | AAII | 42 | GLM-5.3 32 · Qwen4 Max 43 · Step 5 40 · 태스크당 5.08$ |
| 2026-12-04 | 채널 t.me/Samsung_Global_AI_SW/5230 (routing r-20261205-10) | B | 미니맥스 M4(2.74조/활성 660억, 100만 토큰) | AAII | 47 | M3 19 · Kimi K3.1 Pro 와 중국 공동 1위 · 화웨이 Ascend 950DT·T-Head M890 활용 |
| 2026-12-04 | 피차이 X 인용 t.me/Samsung_Global_AI_SW/5228 (routing r-20261205-07) | B | Gemini 4 Neon | API 누적 토큰 | 100조(2주) | 기존 최단 대비 50% 빠름 · Ultra 유료 구독 2배+ · Antigravity DAU +60% · 퍼플렉시티 2주 1.11조 |
| 2026-12-08 | research.meta.ai/blog/muse-ember-1-1 via t.me/Samsung_Global_AI_SW/5252 (c-20261209-t71, routing r-20261209-08) | C | Meta Muse Ember 1.1 | AAII / Terminal-Bench 4.1 / AutomationBench | 40.8 / 54.0 / 42.2 | Ember 1.0 36.1·41.9·37.8 · Claude Haiku 5.5 36.5 · GPT-6 Luna 27.9 · 작업당 0.077$(−43%) |
| 2026-12-11 | openai.com/index/introducing-gpt-6-3-astra via t.me/Samsung_Global_AI_SW/5278 (c-20261212-t79, routing r-20261212-19) | C | OpenAI GPT-6.3 Astra | Terminal-Bench 4.1 | 67.3% | Claude Fable 5.2 65.8% · Gemini 4 Neon 61.2% · 작업당 4.4$(Fable 49.98$) · Vals 71.7% · LVBench 90.6% |
| 2026-12-11 | Artificial Analysis x.com/artificialanlys/status/2131467789378683090 via t.me/Samsung_Global_AI_SW/5279 (c-20261212-t80) | B | OpenAI GPT-6.3 Astra(max) | AAII | 64 | Fable 5.2 65 · Gemini 4 Neon 62 · GPT-6.2 Astra 62 · 작업당 6.13$(Fable 26.54$) · 환각률 59→64% · Terminal-Bench-Science 83% · FrontierCode-AA 2.0 48% |
| 2026-12-19 | 채널 전재 t.me/Samsung_Global_AI_SW/5361·5370 (c-20261219-t03·t43, routing r-20261219-23·08) | B | 구글 Gemini Helium 공개(AAII v5.1 xhigh 55점 vs Hydrogen 50점, 동일 지능 대비 출력 토큰 40%+ 절감, HLE-Diamond 64.7%, Agents' Last Exam 74.3%, GraphWalks 86.8%, Zapier AutomationBench v1.5 52.0%). 오픈AI GPT-Live-1.2(실시간 음성·영상) 공개(τ-Voice 2.0 다국어 88.3%·영어 91.3%, 원문 미대조). |
| 2026-12-27 | 머스크 X 전재 t.me/Samsung_Global_AI_SW/5444·5448 (c-20261227-t35·c-20261228-t37, routing r-20261228-09·82) | C | xAI Grok 1.8T 루프 모델(미출시) \| AA Intelligence Index v5.1.1 \| 56.8점, 6위 수준 \| Claude Opus 5.6 65.2 · Claude Fable 5.2 61.9 · GPT-6.3 Astra 61.5 · Gemini 4 Neon 59.4 · Claude Sonnet 5.6 59.3. Grok 4.7 34.4점(26위). 500B 모델 46.7점(13위). 머스크 공개 잠정 수치, 공식 순위 아님. |
| 2026-12-31 | https://t.me/Samsung_Global_AI_SW/5468 (routing r-20261231-52) | C | (주장) 머스크: 차세대 모델 명칭을 Grok 5로 정하고 일부 사용자에게 베타 제공. 테슬라·스페이스X 엔지니어링 업무 기반 일부 벤치마크에서 우위를 주장했으나 점수와 평가 방법은 미공개. |
| 2027-01-01 | https://t.me/Samsung_Global_AI_SW/5472 · https://t.me/Samsung_Global_AI_SW/5473 (routing r-20270101-03) | B/C | — | — | — | ② 스페이스X는 12/31 코딩·엔지니어링·지식노동용 Grok 5 베타를 공개했다. 공식 발표의 AA 지능지수는 Grok 5 60점, Grok 4.7 34점, Claude Opus 5.6 65점, GPT-6.3 Astra 61점, Gemini 4 Neon 59점이다. 채널에 따르면 1.8조 파라미터 루프형 트랜스포머를 엔비디아 GPU 22만 개로 학습했고, GPU당 토큰 처리량은 Grok 4.7의 5배다. 가격은 100만 토큰당 입력 2달러·출력 6달러·캐시 0.2달러이며 CodeBench 작업당 비용은 4.27달러로 Opus 5.6(15.62달러)보다 73% 낮다. ④ 머스크는 세계 1위 모델에 도달할 경로가 확보됐다고 했고, 3.6조 파라미터 차기 모델의 학습 진행률이 35%이며 사전학습에 18일이 걸릴 것으로 예상했다. |
| 2027-01-01 | https://t.me/Samsung_Global_AI_SW/5478 (routing r-20270101-31) | B/C | — | — | — | ② 일론 머스크는 Grok 5가 12월 12일에 학습을 시작했다고 밝혔다. 12월 31일 베타 공개까지 19일이다. 처음부터 진행한 사전학습인지 기존 모델 기반 추가 학습인지는 공개되지 않았다. |
