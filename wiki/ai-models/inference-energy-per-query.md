---
name: AI 쿼리당 전력·물 소비
description: AI 추론 쿼리당 전력·물 소비 실측 공개 이력
aliases: [쿼리당 전력, energy per query, AI water use]
related:
  - ai-sw/ai_sw_overview.html#T1
  - entity:OPENAI
---
# AI 쿼리당 전력·물 소비

비정본 배경 위키. append-only.

| 날짜 | 출처 | 등급 | 내용 |
|---|---|---|---|
| 2026-12-09 | 오픈AI 연구(채널 요약 t.me/Samsung_Global_AI_SW/, c-20261210-t21, routing r-20261210-09) | A/B | 2026년 7월 챗GPT·코덱스 실측: 쿼리당 전력 중앙값 0.33Wh·평균 2.9Wh·P90 2.7Wh, DC 직접 물 중앙값 0.002mL·평균 0.97mL, 발전 간접 물 중앙값 0.91mL·평균 11mL(미국). 3~7월 토큰 증가에도 평균 전력 −27%(3.95→2.90Wh)·직접 물 −49%(1.91→0.97mL), 대부분 소프트웨어 개선. 10억 쿼리 전력 < 미국 가정 TV 일평균의 3%. 범위: 추론 용량 25% 남짓, 학습·API·건설·칩 제조 제외. 플래그십 사전학습 전력 누적 쿼리당 2.43Wh. |
