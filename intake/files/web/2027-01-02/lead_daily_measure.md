# Lead 일일 정리 실측 기록 — 2027-01-02 (토, KST)

2027-01-01(금, 미 동부) 미국 신정 휴장. 따라서 1/2 06:00 KST에 끝난 미국 정규장이 없다. 1/2는 한국·미국 모두 토요일로 휴장. 프리마켓·애프터마켓 가격은 종가로 쓰지 않는다.

## 1. 앤트로픽 (Nasdaq: ANT)
- 네이버 https://api.stock.naver.com/chart/foreign/item/ANT.O/day?startDateTime=202612150000&endDateTime=202701022359 : 20261231 종가 144.70$, 시가 152.90$, 고가 152.90$, 저가 141.97$, 거래량 108,010,162주. 1/1·1/2 일봉 없음.
- 네이버 https://api.stock.naver.com/stock/ANT.O/price?pageSize=30&page=1 : 2026-12-31T16:00:00-05:00, 144.70$, -8.67$, -5.65% (전일 153.37$).
- Yahoo https://query1.finance.yahoo.com/v8/finance/chart/ANT?range=1mo&interval=1d : 2026-12-31 일봉 종가 144.70$, 거래량 107,566,800주. 종가 일치, 거래량은 집계 차이.
- Nasdaq https://api.nasdaq.com/api/quote/ANT/historical?assetclass=stocks&fromdate=2026-12-20&todate=2027-01-02&limit=30 : 접속 시간 초과로 교차확인 실패.
- 공모가 83$ 대비 (144.70/83−1) = +74.34%.
- 12/21 나스닥100 편입 후 완료 종가: 12/21 148.50 · 12/22 137.85 · 12/23 152.91 · 12/24 157.05 · 12/28 154.16 · 12/29 150.34 · 12/30 153.37 · 12/31 144.70 → 8거래일 모두 83$ 위, 83$ 아래 연속 0거래일.
- 보호예수(SEC 424B4, wiki/ai-finance/anthropic-ipo-timeline.md): 2027-01-05 최대 3.03억 주(3일 뒤), 01-19·02-02 각 최대 3.53억 주, FY26 실적 직후 약 17억 주. 모두 미도래. 최근 자료에서 일정 변경 확인 안 됨.
- 장부 j-20261123-01 중립 유지.

## 2. 국내 수급
- 네이버 https://m.stock.naver.com/api/stock/005930/trend : 삼성전자 2026-12-30 176,500원, 외국인 12/28 +606,691주, 12/29 -2,039,941주, 12/30 -1,585,456주.
- 네이버 https://m.stock.naver.com/api/stock/000660/trend : SK하이닉스 2026-12-30 1,129,000원, 외국인 12/30 +4,773주.
- 한국은 12/30 이후 완료 거래일 없음.

## 3. 메모리 조기 하향 트리거
- (a) 꺼짐: 1/1~1/2 수집 자료와 1/2 텔레그램 pull·X 패킷에서 CXMT의 구체적 서버 공급·테스트 보고 없음.
- (b) 부분 경고: DDR5 16Gb 현물 12/11 54.833$ → 12/18 51.333$ → 12/24 49.167$ → 12/31 47.729$(intake/files/web/2026-12-31/lead_daily_measure.md). 12월 DDR4 8Gb 계약가격 28$ 보합(r-20270101-05), DDR5 16Gb 계약가격 월간 −9.8%인 46$(r-20270101-36). 계약가의 2주 연속 하락은 미확인. 기존 기준(현물·계약가 동반 하락)으로는 꺼짐, 현물 하락만 세면 켜짐.
- (c) 꺼짐: 하이퍼스케일러 설비투자 가이던스 하향이나 AI 데이터센터 전반의 자금 차단 미확인. 뱅가드도 AI 투자 증가율 둔화를 전망했을 뿐 삭감을 뜻하지 않음(r-20270102-18).
- (d) 켜짐: 삼성전자 외국인 12/29·12/30 이틀 연속 순매도.
- 결과: 기존 기준 1/4. 현물 기준 (b)를 포함하면 2/4.

## 4. 스탠스 점검
- 열린 테제 카드 32개와 장부 최신 티커 40개 점검.
- 카드: ai-infra/kr_cooling_optical_layer.html, ai-infra/optical_interconnect_layer.html, ai-infra/optical_valuechain_9.html, ai-sw/ai_sw_company_anthropic.html, consumer/consumer_sector_department.html, energy/us_energy_five.html, glp1/glp1_company_samsung_biologics.html, hbm-packaging/hbm_pkg_company_samsung.html, hbm-packaging/hbm_pkg_company_sk_hynix.html, k-beauty/k_beauty_company_pharmaresearch.html, space/space_update_2026.html, cybersecurity/cyber_ai_security.html, energy/us_energy_hegemony_17.html, payments/payments_company_robinhood.html, energy/oil_hedge_vehicles.html, ai-infra/us_merchant_power_vst_nrg.html, ai-infra/optical_light_source_cw.html, k-beauty/k_beauty_company_classys.html, ai-sw/ai_sw_company_amazon.html, ai-sw/ai_sw_company_microsoft.html, energy/energy_theme_hormuz.html, consumer/consumer_company_hyundai.html, consumer/consumer_company_kia.html, energy/energy_company_doosan_enerbility.html, ai-infra/ai_infra_company_seagate.html, auto/company_hyundai_motor_005380.html, shipbuilding/company_sungkwang_bend_014620.html, shipbuilding/company_hanwha_engine_082740.html, shipbuilding/company_stx_engine_077970.html, shipbuilding/company_hd_hms_443060.html, space/company_model_solution.html, ai-infra/ai_infra_theme_spot_compute.html.
- 장부 티커: 005930, 000660, AVGO.O, ORCL.K, SPCX.O, APLD.O, 353200, 222800, 195870, 6762.T, 006400, ORCL, GLW, STX, CAT, MU, GOOGL, APLD, IREN, QCOM, 126340, 417200, 161580, ETN, 6501.T, 7220.T, ON.O, NVTS.O, 6963.T, 6503.T, 5214.T, 7912.T, 6324.T, 6268.T, 6954.T, 6481.T, TER, 178320, ANT.O, 219130.
- 마이크론 장부 j-20261009-101의 breaks_if(D램 계약가 전월비 마이너스 전환)는 DDR5 16Gb 개별 품목의 월간 하락 보도와 일부 닿아 있음. DDR4는 보합이고 서버 D램 하락 근거는 없어 확인 대상으로 남김.
- 1/2 이란 공습 관련 자료는 #252에 반영됨. 오후 채널에 IRGC의 페르시아만·오만만 원유 부두 유조선 접안 금지 발표가 추가로 전해졌으나(②, r-20270102-22) 호르무즈 반증 조건인 재개방·휴전에는 해당하지 않음.
- 스탠스 변경 없음. 메모리 모델은 r-20270101-21 및 r-20270102-19의 고원화 47%·박스권 34%·다운사이클 19% 유지.
