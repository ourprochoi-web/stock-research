---
name: 하이퍼스케일러 자체칩·TPU 외부 유통 이력
description: AWS Trainium·구글 TPU·MS Maia 등 자체 AI 칩 로드맵과 외부 유통(임대·파트너) 사실 이력
aliases: [hyperscaler-custom-silicon, 자체칩, trainium, tpu 외부 판매]
related:
  - entity:AMZN
  - entity:GOOGL
  - ai-sw/ai_sw_company_amazon.html#T4
  - national-strategy/ns_bigtech_capex_roi.html#T5
  - ai-infra/ai_chip_architecture_war.html#T1
---
# 하이퍼스케일러 자체칩·TPU 외부 유통 이력

배경만 둔다 — 판단은 brain/·routing.

| 날짜 | 출처 | 등급 | 회사 | 내용 |
|---|---|---|---|---|
| 2026-12-01 | 로이터 NEXT 발언 요약 채널 (c-20261203-t91, routing r-20261203-33) | B | 구글 | AI·인프라 CTO 아민 바흐닷: 오라클·블랙스톤 지원 크럭스 AI에 이어 추가 TPU 유통 파트너십 예상, 「구글이 TPU 기술의 유일한 공급자가 되지는 않을 것」. |
| 2026-12-02 | aboutamazon.com re:Invent 2026 브리핑 · intake/files/web/2026-12-03/aws_reinvent.md (routing r-20261203-31·32) | A | 아마존 | Trainium3SR = Trainium3 + 신규 SRAM 기반 칩 결합 추론 시스템(더 빠르고 전력 효율). Trainium4(작년 발표)는 2027 출시 전 성능 목표 초과. Ergo(오픈 웨이트)는 Bedrock에서 Trainium3로 서빙, 초당 400+ 출력 토큰. P7-VeraRubin UltraServers·P7-Rubin 인스턴스 동시 출시. |
| 2026-12-02 | 채널 요약 (c-20261203-t88) | B | 아마존 | (채널 표기) Trainium3SR Ergo 기준 초당 최대 2,200토큰 · Trainium4 Trainium3 대비 10배 — 공식 브리핑 본문에는 없음. 순살 12/3 「HBM 없이 SRAM」 표현은 공식 문구(「pairs Trainium3 with」)와 다름. |
| 2026-12-03 | 블룸버그 인용 채널 (c-20261203-t95) | B | 구글·메타 | 메타–크럭스 AI 약 375MW TPU 임대(크럭스 2027 목표 500MW의 75%) 임박, 메타–구글 클라우드 별도 수백억$ 용량·TPU 5년 임대 논의 — 미서명. |
| 2026-12-30 | https://t.me/insidertracking/72712 (routing r-20261230-05) | B | 로이터 등: 구글은 2027년 자체 AI 칩 생산 물량이 엔비디아와 비슷한 수준일 것으로 예상. 메타는 구글·블랙스톤 합작회사의 내년 TPU 연산능력 대부분 임대. |
| 2026-12-30 | https://t.me/aethersemiconductor/28003 (routing r-20261230-25) | B | 오라클, 오픈AI·브로드컴 공동 개발 추론용 칩 Jalapeño 구매를 위해 브로드컴에서 최대 157억 달러 차입 보도. 금리 5.5%, 2029년까지 분할 실행 가능, 구매 장비 선순위 담보. 공시에는 거래 상대방과 칩이 명시되지 않음. |
| 2026-12-31 | https://t.me/Samsung_Global_AI_SW/5469 (routing r-20261231-53) | B | Semafor 인터뷰: 오픈AI는 자체 AI로 Jalapeño 가속기 설계, 냉각, 칩 간 네트워킹, 서버 랙을 최적화. AMD와 신규 AI 칩 공동 설계 중. |
| 2027-01-02 | https://t.me/Samsung_Global_AI_SW/5462 (c-20261230-t53, routing r-20270102-36) | B/C | — | (채널 전달, 12/30) 오라클이 오픈AI·브로드컴 공동 개발 추론 칩 Jalapeño 구매를 위해 브로드컴으로부터 최대 157억 달러를 차입하기로 했다는 보도. 금리 5.5%, 2029년까지 분할 실행 가능, 11월 말 실제 차입 없음. |
