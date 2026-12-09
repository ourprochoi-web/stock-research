---
name: 중국 프런티어 AI 모델 출시 이력
description: 중국 AI 모델(미니맥스·딥시크 등) 사양·가속기·가격 이력
aliases: ["MiniMax", "미니맥스"]
related:
  - ai-infra/ai_chip_architecture_war.html#T1
  - memory_cycle#T4
---
# 중국 프런티어 AI 모델 출시 이력

related: ai-infra/ai_chip_architecture_war.html#T1 · memory_cycle#T4

비정본 배경 위키. 판단은 brain/·routing. 날짜·출처·등급만, append-only.

| 날짜 | 출처 | 등급 | 내용 |
|---|---|---|---|
| 2026-12-03 | 삼성 글로벌 AI/SW 뉴스 t.me/Samsung_Global_AI_SW/5221 (c-20261204-t26, routing r-20261204-18) | B | 미니맥스 M4: 총 2.74조·활성 660억 파라미터, 컨텍스트 100만 토큰. 희소 어텐션 MSA2·MFlashKV로 KV 캐시를 HBM에서 SSD로 이전. 화웨이 Ascend 950DT·알리바바 T-Head Zhenwu M890 활용. |
| 2026-12-03 | 同 | C | (회사 자체 테스트) 950DT 기반 M4가 GB300 기반 Kimi K3.1 대비 같은 생성 속도에서 처리량 3배 — 서로 다른 모델 비교. 초당 100토큰, 100만 토큰당 입력 0.8$·출력 3.1$. |
| 2026-12-03 | 同 채널 5219 (c-20261204-t24) | B | 딥시크, 최고 성능 모델의 오픈웨이트 공개를 제한할 가능성 시사(보도 요약). |
| 2026-12-08 | 오픈라우터 State of AI 2026 정리 t.me/Samsung_Global_AI_SW/5256 (c-20261209-t75, routing r-20261209-08) | B | 25-12~26-11 3,130조 토큰: 오픈웨이트 토큰 점유 31%→78%(지출은 폐쇄형 약 75%), 중국 개발사가 오픈웨이트 토큰 83%(마지막 8주 87%). 딥시크 오픈웨이트 내 65%(11월), 코딩 토큰 3%→36%. 메타 Llama 33%→0.1% 미만. |
