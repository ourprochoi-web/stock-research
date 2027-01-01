# Lead 일일 정리 실측 기록 — 2026-12-31 (목, KST)

기준: 한국은 12/31 휴장으로 최근 완료 거래일 12/30. 미국 최신 완료 정규장 = 2026-12-30(수, 미 동부), 한국시간 12/31 06:00 마감. 프리마켓 가격은 종가로 쓰지 않음.

## 1. 앤트로픽 (Nasdaq: ANT)
- 네이버 https://api.stock.naver.com/stock/ANT.O/price?pageSize=30&page=1 : 2026-12-30T16:00:00-05:00, 153.37$, +3.03$, +2.02% (전일 150.34$).
- 네이버 https://api.stock.naver.com/chart/foreign/item/ANT.O/day : 20261230 종가 153.37$, 거래량 113,165,345주.
- 네이버 basic의 프리마켓 152.53$(2026-12-31 07:57 ET)는 종가에서 제외.
- Yahoo Finance v8/finance/chart/ANT : 2026-12-30 일봉 종가 153.37$, 거래량 112,338,100주. 종가 일치, 거래량은 집계 차이.
- StatMuse https://www.statmuse.com/money/ask/ant-stock-price-2026 및 StockQuote https://www.stockquote.io/stocks/ANT/history 검색 결과도 12/30 종가 153.37$.
- Nasdaq 교차확인 실패: api.nasdaq.com/api/quote/ANT/historical — HTTP/2 오류 및 타임아웃, api.nasdaq.com/api/quote/ANT/info — 타임아웃, www.nasdaq.com/market-activity/stocks/ant/historical — 타임아웃.
- 공모가 83$ 대비 +84.78%.
- 12/21 나스닥100 편입 후 완료 종가: 12/21 148.50 · 12/22 137.85 · 12/23 152.91 · 12/24 157.05 · 12/28 154.16 · 12/29 150.34 · 12/30 153.37 → 7거래일 모두 83$ 위, 83$ 아래 연속 0거래일.
- 보호예수(SEC 424B4): 2027-01-05 최대 3.03억 주, 01-19·02-02 각 최대 3.53억 주, FY26 실적 직후 약 17억 주. 모두 미도래. 오늘 자료에서 일정 변경은 확인되지 않음.
- 장부 j-20261123-01 중립 유지.

## 2. 국내 메모리 (2026-12-30 KRX, 직전 기록과 동일)
- 삼성전자 176,500원, 외국인 12/29 −2,039,941주 · 12/30 −1,585,456주.
- SK하이닉스 1,129,000원, 외국인 12/30 +4,773주.
- 출처: https://m.stock.naver.com/api/stock/005930/trend , https://m.stock.naver.com/api/stock/000660/trend

## 3. D램 가격
- TrendForce https://www.trendforce.com/price/dram/dram_spot (Last Update 2026-12-31 18:10 GMT+8): DDR5 16Gb 4800/5600 현물 평균 47.729$(−1.38%), DDR4 16Gb 3200 60.625$(−1.82%).
- 기존 저장 기록: DDR5 16Gb 12/11 54.833$(intake/files/web/2026-12-11/dram_spot.md), 12/18 51.333$(intake/files/web/2026-12-18/lead_daily_measure.md), 12/24 49.167$(intake/files/web/2026-12-24/lead_daily_measure.md).
- TrendForce 공개 계약가 표는 11월 후반(11/30 갱신) 그대로이며, 12/31 업데이트된 12월 계약가는 회원 전용.
- TrendForce https://www.trendforce.com/presscenter/news/20261229-13376.html (12/29): 2027년 1분기 범용 D램 계약가격 전분기 대비 +3~8%, 낸드 −3~8% 전망. 중국 CSP와 해외 네오클라우드의 서버 조달 축소도 언급.

## 4. 메모리 조기 하향 트리거
- (a) CXMT 서버 D램 공급·테스트 구체 보도: 꺼짐. CXMT 점유율 전망과 HBM 수율 관련 전문가 발언만 있음.
- (b) DRAM 현물·계약가 2주 하락: 현물은 지속 하락이 확인됨. DDR5 16Gb 12/11→12/18→12/24→12/31 하락. 계약가는 2027년 1분기 상승 전망. 기존 기준(현물·계약가 동반 하락)으로는 꺼짐, 현물 하락만으로도 세면 켜짐.
- (c) 하이퍼스케일러 설비투자 하향·AI-DC 자금 차단: 꺼짐. NRG 전력 계약·샤론 AI 추가 조달. 반대편: FOMC 의사록상 일부 위험 AI 프로젝트 재검토, 이탈리아 AI 데이터센터 유치 철회, ERCOT 계통 탈락.
- (d) 삼성전자 외국인 매도 재개: 켜짐. 12/29·12/30 이틀 연속 순매도. 12/31 한국 휴장.
- 결과: 기존 기준으로 (d) 1/4. 현물 기준 (b)를 포함하면 2/4.
