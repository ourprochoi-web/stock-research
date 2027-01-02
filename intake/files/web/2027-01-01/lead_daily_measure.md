# Lead 일일 정리 실측 기록 — 2027-01-01 (금, KST)

2027-01-01 한국·미국 증시 모두 휴장. 새 시장 데이터가 없어 최근 완료 거래일 기준을 유지한다. 한국은 2026-12-30, 미국은 2026-12-31(미 동부, 2027-01-01 06:00 KST 마감). 프리마켓·애프터마켓 가격은 종가로 쓰지 않는다.

## 1. 앤트로픽 (Nasdaq: ANT)
- 네이버 https://api.stock.naver.com/chart/foreign/item/ANT.O/day : 20261231 종가 144.70$, 시가 152.90$, 고가 152.90$, 저가 141.97$, 거래량 108,010,162주.
- 네이버 https://api.stock.naver.com/stock/ANT.O/price?pageSize=30&page=1 : 2026-12-31T16:00:00-05:00, 144.70$, -8.67$, -5.65% (전일 153.37$).
- Yahoo https://query1.finance.yahoo.com/v8/finance/chart/ANT : 2026-12-31 일봉 종가 144.70$, 일봉 거래량 107,566,800주. 종가 일치, 거래량은 집계 차이.
- Nasdaq: api.nasdaq.com/api/quote/ANT/historical 접속 시간 초과로 교차확인 실패.
- 네이버 basic의 애프터마켓 143.01$(2026-12-31 20:00 ET)는 종가에서 제외.
- 공모가 83$ 대비 (144.70/83−1) = +74.34%.
- 12/21 나스닥100 편입 후 완료 종가: 12/21 148.50 · 12/22 137.85 · 12/23 152.91 · 12/24 157.05 · 12/28 154.16 · 12/29 150.34 · 12/30 153.37 · 12/31 144.70 → 8거래일 모두 83$ 위, 83$ 아래 연속 0거래일.
- 보호예수(SEC 424B4): 2027-01-05 최대 3.03억 주, 01-19·02-02 각 최대 3.53억 주, FY26 실적 직후 약 17억 주. 모두 미도래. 오늘 자료에서 일정 변경은 확인되지 않음.
- 장부 j-20261123-01 중립 유지.

## 2. 국내 메모리
- 네이버 https://m.stock.naver.com/api/stock/005930/trend : 삼성전자 2026-12-30 176,500원, 외국인 12/28 +606,691주, 12/29 −2,039,941주, 12/30 −1,585,456주.
- 네이버 https://m.stock.naver.com/api/stock/000660/trend : SK하이닉스 2026-12-30 1,129,000원, 외국인 12/30 +4,773주.
- 12/31·1/1 한국 휴장으로 12/30 기준 유지.

## 3. 메모리 조기 하향 트리거
- (a) 꺼짐: 12/31~1/1 자료에서 CXMT 서버 D램의 구체적 공급·테스트 보도 없음.
- (b) 부분 경고: DDR5 16Gb 현물은 12/11 54.833$ → 12/18 51.333$ → 12/24 49.167$ → 12/31 47.729$로 하락(intake/files/web/2026-12-31/lead_daily_measure.md). 12월 DDR4 8Gb 계약가격은 28$로 보합(r-20270101-05), DDR5 16Gb 계약가격은 월간 −9.8%인 46$(r-20270101-36). 계약가의 2주 연속 하락은 확인되지 않음. 기존 기준(현물·계약가 동반 하락)으로는 꺼짐, 현물 하락만 세면 켜짐.
- (c) 꺼짐, 자금조달 경고: 하이퍼스케일러 설비투자 가이던스 하향이나 AI 데이터센터 전반의 자금 차단은 확인되지 않음. 콴타 서비스 수주잔고 637억 달러(r-20270101-59). 반대편: 1/1 유튜브 김열매 대표는 앤트로픽 사용 계약이 있어도 대출이 나오지 않는 경우가 있다고 말함(③, https://youtu.be/xpesEo0yewk).
- (d) 켜짐: 삼성전자 외국인 12/29·12/30 이틀 연속 순매도.
- 결과: 기존 기준 (d) 1/4. 현물 기준 (b)를 포함하면 2/4.

## 4. 스탠스 점검
- 티커와 연결된 열린 테제 카드 29개와 티커 없는 나머지 카드 3개, 장부 최신 티커 40개를 점검.
- 점검 카드: ai-infra/kr_cooling_optical_layer.html, ai-infra/optical_interconnect_layer.html, ai-infra/optical_valuechain_9.html, ai-sw/ai_sw_company_anthropic.html, consumer/consumer_sector_department.html, energy/us_energy_five.html, glp1/glp1_company_samsung_biologics.html, hbm-packaging/hbm_pkg_company_samsung.html, hbm-packaging/hbm_pkg_company_sk_hynix.html, k-beauty/k_beauty_company_pharmaresearch.html, space/space_update_2026.html, cybersecurity/cyber_ai_security.html, energy/us_energy_hegemony_17.html, payments/payments_company_robinhood.html, energy/oil_hedge_vehicles.html, ai-infra/us_merchant_power_vst_nrg.html, ai-infra/optical_light_source_cw.html, k-beauty/k_beauty_company_classys.html, ai-sw/ai_sw_company_amazon.html, ai-sw/ai_sw_company_microsoft.html, energy/energy_theme_hormuz.html, consumer/consumer_company_hyundai.html, consumer/consumer_company_kia.html, energy/energy_company_doosan_enerbility.html, ai-infra/ai_infra_company_seagate.html, auto/company_hyundai_motor_005380.html, shipbuilding/company_sungkwang_bend_014620.html, shipbuilding/company_hanwha_engine_082740.html, shipbuilding/company_stx_engine_077970.html, shipbuilding/company_hd_hms_443060.html, space/company_model_solution.html, ai-infra/ai_infra_theme_spot_compute.html.
- 장부 티커: 005930, 000660, AVGO.O, ORCL.K, SPCX.O, APLD.O, 353200, 222800, 195870, 6762.T, 006400, ORCL, GLW, STX, CAT, MU, GOOGL, APLD, IREN, QCOM, 126340, 417200, 161580, ETN, 6501.T, 7220.T, ON.O, NVTS.O, 6963.T, 6503.T, 5214.T, 7912.T, 6324.T, 6268.T, 6954.T, 6481.T, TER, 178320, ANT.O, 219130.
- 마이크론 장부 j-20261009-101의 breaks_if(D램 계약가 전월비 마이너스 전환)는 DDR5 16Gb 개별 품목의 월간 하락 보도와 일부 닿아 있음. DDR4는 보합이고 서버 D램 하락 근거는 없어 스탠스는 유지하되 Kenneth 확인 대상으로 남김.
- 스탠스 변경 없음. 메모리 1~3개월 모델은 r-20270101-21의 고원화 47%·박스권 34%·다운사이클 19% 유지.
