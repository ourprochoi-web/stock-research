# 팩트체크: @PolarisLog "메모리 반도체 5개사 장기공급계약(LTA) 현황 (노무라)"

- 포스트: https://x.com/PolarisLog/status/2130069152404742399 (2026-12-08 07:37 KST, 북극성)
- 검증일: 2026-12-08 KST / 투자 권유 아님
- 한 줄 결론: **텍스트에 적힌 삼성전자·SK하이닉스 내용은 회사 콜 발언과 거의 그대로 맞다.** 다만 (1) 이 포스트는 "노무라 표를 옮긴 것"이라 노무라 원문 PDF는 확인 못 했고, (2) 첨부 이미지 표에는 회사가 말한 사실 + 노무라의 추정/정리가 섞여 있으며, (3) 샌디스크 "고객 2곳 추가" 등 일부 칸은 회사 발언과 안 맞거나 확인이 안 된다. 작성자 본인의 해석·의견은 포스트에 없다(순수 요약).

## 0. 쉬운 용어 풀이
- **LTA(장기공급계약)**: 고객이 몇 년치 메모리 물량을 미리 사기로 약속하는 계약. 과거엔 그때그때 시세로 팔았다.
- **선수금/예치금(deposit)**: 고객이 계약 이행 보증으로 먼저 맡기는 돈. 약속한 물량을 안 사면 공급사가 지킬 수 있다.
- **가격 하한(floor)/상한(ceiling)**: 시세가 떨어져도 이 가격 밑으로는 안 팔고(하한), 올라도 이 가격 위로는 안 받는다(상한)는 가격 밴드.
- **Take-or-Pay**: 안 가져가도 돈은 내야 하는 조건.
- **RPO(잔여이행의무)**: 이미 계약했지만 아직 매출로 못 잡은 금액. 마이크론·샌디스크는 "최소 가격 기준"이라 보수적인 숫자라고 설명.
- **CSP**: 아마존·구글 같은 클라우드 사업자.

## 1. 출처 사슬 (시간은 KST)
1. 각 회사 실적 콜 (원천 사실)
   - 삼성전자 2Q26 콜 2026-07-30 → 선수금·가격 하한·5년 롤링 최초 설명
   - 샌디스크 FY4Q26 콜/8-K 2026-08-06 (US 8/5)
   - 마이크론 FY4Q26 콜 2026-10-01 (US 9/30)
   - SK하이닉스 3Q26 콜 2026-10-28 / 삼성전자 3Q26 콜 2026-10-29
   - 샌디스크 FY1Q27 2026-10-30 (US 10/29) / 키옥시아 2026-10-30
2. 노무라 보고서 (2026-12-03경 메모리 섹터 노트로 추정, Fig. 13) — **원문 미확보.** UnHideA의 12/3자 요약만 확인했고 그 요약에는 이 표 자체는 없음. 따라서 "이 표가 12/3 보고서의 Fig.13"이라는 것은 추정.
3. 한국어 텔레그램 채널이 표를 텍스트로 옮김 (그로쓰리서치/Wave Research, 2026-12-08 09:31 KST 전후) — 본 포스트(07:37 KST)보다 늦음. 같은 표 이미지를 각자 가공한 것으로 보임.
4. @PolarisLog 포스트 (2026-12-08 07:37 KST): 표 이미지 + 삼성·SK 요약 텍스트.

## 2. 포스트 텍스트 주장별 판정

| # | 주장 (포스트 원문) | 판정 | 원문 근거 (위치) | 비고 |
|---|---|---|---|---|
| 1 | "메모리 반도체 5개사 LTA 현황 (노무라)" | **일치(출처 표기)** / 노무라 원문은 확인불가 | 이미지: "Fig. 13: Summary of LTA disclosures by major companies … Source: Company data, Nomura research" | 표의 숫자 대부분은 회사 콜과 일치(아래 3장). 노무라 PDF는 못 구함 |
| 2 | 삼성: "5년 단위 장기계약, 매년 재협상" | **일치(뉘앙스 주의)** | 2Q콜(2026-07-30, 디일렉 전문): "당사가 체결하는 다년 공급계약은 5년이 기본이다. 매년 협상으로 추가 계약 기간 1년을 다시 연장하는 '롤링' 형태" / 영문: "subject to annual negotiations where the parties can agree to add on an additional year, effectively operating on a rolling basis" / 3Q콜(10-29): "기본 계약 기간 이후 매년 협상을 통해 계약 기간을 추가하는 롤링 방식" | "재협상"이라고 하면 조건을 매년 다시 깎는 것처럼 읽힐 수 있다. 회사 설명은 **매년 기간을 1년씩 연장하는 협상**. (노무라 표는 "renegotiated annually") |
| 3 | 삼성: "10건 체결, 10건 협상 중" | **일치** (단 "건"=고객 수) | 3Q콜 (Jaejune Kim): "we've already concluded contracts with 10 major accounts … we are in talks with 10 other major accounts for multi-year contracts, and we are near the final phase for several of these clients" / 국문: "대형 고객사 10곳과 이미 계약을 완료 … 또 다른 주요 고객사 10곳과 … 협상" | 계약 10건이 아니라 **고객 10곳**. 2Q콜(7/30)은 "5대 데이터센터 고객 완료 + 5곳 최종 단계"였으니 석 달 새 2배 |
| 4 | 삼성: "2030년 생산능력의 60~70% 장기계약 목표" | **일치** (목표일 뿐 달성치 아님) | 3Q콜: "2030년까지 생산능력 대비 장기공급계약 비중을 60~70% 수준으로 높인다는 목표의 달성 가능성이 더욱 가시화되고 있다" | 2Q콜은 연도 없이 "전체 생산능력 60~70%". "2030년"은 3Q콜에서 붙음 |
| 5 | 삼성: "상당수 계약에 선수금 조건 포함" | **일치(출처 시점·표현 주의)** | **2Q콜**(7/30): "계약 이행의 구속력을 높이고자 다년간 보유하는 예치금 성격의 선수금을 상당한 규모로 계약 조건에 포함했다. 전체 계약 선수금 가운데 약 4분의 1 수준을 이미 수취했다 … 선수금 규모는 공개하기 어렵다(NDA)" | ①회사는 "**상당한 규모의 선수금**"이라 했지 "상당수 계약"이라 하지 않음(노무라 표: "Prepayment terms on a large portion"의 한글 옮김). ②3Q콜 전문에는 선수금 언급 없음 → 7월 정보. ③금액 비공개, "약 1/4 수취"가 유일한 수치 |
| 6 | SK하이닉스: "통상 5년 계약, 일부 고객과 연장 협상" | **일치** | 3Q콜(10-28): "While LTAs typically operate on a 5-year basis, we are proactively discussing extension of existing contract periods with some customers." 보도자료도 동일 | |
| 7 | SK하이닉스: "글로벌 CSP 포함 주요 고객" (표: 14곳) | **일치** | 3Q콜: "we have signed LTAs with 14 key customers, including major global CSPs." | 포스트 텍스트는 이 줄에서 끊겨 14곳이라는 숫자는 이미지에만 있음 |

작성자 해석: 없음. 위 7개는 모두 사실 요약이다. 해석은 답글(제3자)에만 있다 ("메모리는 사이클 주식이라는 말도 반쯤은 옛말" 등) — 포스트 자체의 주장이 아님.

## 3. 첨부 이미지 표(5개사) 칸별 검증
(포스트 텍스트엔 없지만 "5개사 현황"의 핵심이라 함께 확인)

| 칸 | 표 내용 | 판정 | 원문 근거 |
|---|---|---|---|
| SK하이닉스 커버리지 | 2027~28 총 생산능력의 50%+ | **일치** | 3Q콜: "more than 50% of our total capacity for 2027 and 2028" |
| SK하이닉스 가격 | 합의된 가격 범위 안에서 시장 반영, 고객/제품별 상이 | **일치** | 콜: "generally designed to reflect market conditions within a price range agreed upon with the customer" |
| SK하이닉스 보증 | 예치금 등 안전장치, 금액 비공개 | **일치** | 콜: "we have included safeguards, such as deposits" |
| SK하이닉스 "Purchase volume commitments" | 구매 물량 약정 | **부분 일치** | 콜: "volumes committed under LTAs account for more than 50%…"는 있으나 "구매 약정"·미달 조건 문구는 콜에서 못 찾음(노무라 해석 가능) |
| 마이크론 계약 26건·2031년까지 | | **일치** | FY4Q26 콜(CEO): "we have signed 26 SCAs"; "signed SCAs that extend into 2031" |
| 마이크론 매출 비중 | 2030년까지 매출의 35%+ (추정) | **일치** | "over 35% of our revenue through 2030" (회사도 "estimate") |
| 마이크론 RPO | 약 1,500억 달러(고정가/하한가 틀 있는 계약만) | **일치** | CFO: "RPO … approximately $150 billion … reflects the contract value for only SCAs that have a determined pricing framework … based on committed volumes and minimum pricing, and is inherently conservative" |
| 마이크론 고객 금융약정 / 예치금 | 320억 달러 / 예치금 잔액 127억 달러, 후반기 반환 | **일치** | "financial commitments from customers have increased to $32 billion, the vast majority of which are cash deposits"; CFO: "Customer cash deposits on our balance sheet … were $12.7 billion … returned … towards the latter half of each agreement's term" |
| 마이크론 가격 구조 | 약 3/4는 가격 틀(주로 하한·상한 밴드), 나머지는 주기적 시장 협상 | **일치** | "Three quarters of this estimated revenue has a defined pricing framework, a majority of which have pricing bands with floor and ceiling prices. The remaining quarter … negotiated periodically based on market prices" |
| 마이크론 Take-or-Pay 전 계약 | | **일치** | "All SCAs have take or pay contracted volumes" |
| 마이크론 하한가에서도 마진 과거 고점 이상 | | **일치** | "even at floor prices, we expect margins meaningfully above any prior cycle peak margins" |
| 마이크론 "Ceiling price: 2Q26 market (non-LTA) price" | 상한가 = 2Q26 시장가 | **확인불가** | 이번 콜 transcript엔 상한 수준 언급 없음(이전 콜/10-K 가능성). 미확인 |
| 마이크론 영업이익률 | 82.3% non-GAAP(GAAP 80.7%) | **일치** | CFO: "operating margin of 82.3%"; GAAP 80.7%는 보도자료(영업이익 $43.751bn/매출 $54.229bn). 단 DRAM+NAND **합산**이지 DRAM 단독 아님(표에도 그렇게 표기) |
| 샌디스크 기간·비중 | 최장 5년, 가중평균 4년+ / FY27 비트 ~50%, FY28 ~2/3 | **일치** | FY4Q26 콜: "up to five years with a weighted average duration of over four years … more than 50% of our bits in fiscal year 2027 and approximately two-thirds … in fiscal year 2028" |
| 샌디스크 최소매출 $93.9bn(하한가 기준) | | **일치** | 콜: "a minimum of $93.9 billion, assuming floor pricing" |
| 샌디스크 금융보증 $16.5bn, 대부분 제3 금융기관 보관 | | **일치** | 콜: "financial guarantees … totaling $16.5 billion … mostly held by or provided through third-party financial institutions" |
| 샌디스크 NBM 마진 80%(하한가에서) | | **일치(콜 맥락)** | 콜 Q&A 요약 "NBM margins approximately 80%" / "attractive margins even at floor pricing" |
| 샌디스크 "고객 8곳(8월), **이후 2곳 추가**" | | **불일치 가능성(오해)** | 8월 콜: "In total, we now have NBMs with eight diverse data center and edge customers"(5건 중 3건은 분기 내, 2건은 분기 후 체결 — 이미 8곳에 포함). 10월 콜(CFO): "In the first quarter, we closed two NBMs. Because both deals closed before our fourth quarter earnings call, we announced these partnerships on that call." → **8월 이후 신규 체결로 확인되는 것 없음.** 한국어 텔레그램 요약은 이를 "10개 고객사"로 적음 — 이중 집계로 보임 |
| 샌디스크 "선수금·예치금 $1.94bn" | | **오해 소지** | 8-K 8/5(EX-99.1): "Impact of NBM prepayments and deposits (1,938)" = FY4Q26 **분기 현금유입**이며 누적 잔액이 아님. FY1Q27은 465(백만달러). 표는 잔액처럼 읽힘 |
| 샌디스크 영업이익률 NAND 79.6%(GAAP) | | **일치** | FY1Q27 보도자료: GAAP 영업이익 $8,780m / 매출 $11,031m = 79.6% |
| 키옥시아 LTA 50%(CY27)·50%+(CY28) | | **일치** | 10-30 콜: "multi-year LTA covers over 50% of the gigabyte shipment volume … For calendar year 2027, the allocation has already been finished"; Q&A: "CY27 is sold out, and CY28, 50% plus is pretty much decided" |
| 키옥시아 "가격 하한만, 선수금·금융약정 없음(~CY28)" | | **부분 확인** | 선수금 없음: 콜 중 애널리스트가 "I do not think you are requesting for prepayment"라고 묻고 CFO는 반박하지 않음(경영진이 직접 "없다"고 한 문장은 못 찾음). 가격 하한: 골드만 콘퍼런스 보도(2차)에서만 확인, 콜 전문엔 "floor" 없음 → **2차 출처 수준** |
| 영업이익률 DRAM: 삼성 79.7% / SK 82.6%, NAND 71.4% / 71.7% | | **확인불가 → 노무라 추정** | 삼성·SK하이닉스는 DRAM/NAND 영업이익률을 따로 공시하지 않음(삼성 DS 부문 3Q: 매출 147.1조, 영업이익 106.5조 → 72.4%; SK하이닉스 전사 영업이익률 80%). UnHideA의 노무라 10/28 메모는 SK하이닉스 DRAM/NAND를 "Nomura estimates … 83% and 72%"로 표기 → 표의 숫자는 **회사 공시가 아니라 노무라 추정**. 표에는 추정이라는 표시가 없음 |
| 키옥시아 NAND 영업이익률 80.4% | | **대체로 일치(기준 불명)** | 콜: 비GAAP 영업이익 ¥1,988.3bn, 마진 80%(매출 ¥2,480bn 기준 80.2%). 80.4%는 산정 기준이 달라 재현 못 함(차이 0.2%p) |

## 4. 놓치기 쉬운 점 (맥락·주의)
1. **"계약 많음 = 하방 안전"이 아니다.** 표의 "Not disclosed"가 중요하다. 삼성은 "범용 제품에 가격 하한을 설정"했다고만 하고 수준은 비공개, SK하이닉스도 하한/상한 비공개. 노무라 12/3 보고서(UnHideA 요약, 2차)는 "삼성·SK하이닉스가 LTA 가격 하한·마진 하한을 공개하지 않아 기존 영업이익률 바닥 ~70% 추정에 대한 확신이 떨어졌다"며 목표주가를 삼성 67만→59만원, SK하이닉스 470만→380만원으로 낮춤. 즉 **포스트가 옮긴 표의 원 보고서는 오히려 'LTA 조건 불투명'을 감점 요인으로 본 것**(요약본 기준, 원문 미확인).
2. **커버리지가 100%가 아님.** 삼성 60~70%(목표), SK 50%+, 마이크론 매출의 35%+(2030년, 추정), 샌디스크 FY27 ~50%. 나머지는 시황에 노출. 마이크론 RPO($150bn)도 "최소 가격 기준".
3. **조건이 회사마다 다르다.** Take-or-Pay를 명시한 곳은 마이크론뿐(표 기준). 삼성·키옥시아는 "구속력 있는 계약", SK하이닉스는 예치금, 샌디스크는 연/분기 물량 약정 + 금융보증. 표의 "Not disclosed" 칸을 "없다"로 읽으면 오해.
4. **기준 시점이 섞여 있다.** 삼성 선수금(7월), SK·삼성 고객 수(10월), 마이크론(9월 말), 샌디스크(8월·10월), 키옥시아(10월). 표 머리글에 "Reference disclosure"가 따로 적혀 있음.
5. **공시 건수 용어**: 삼성 "10건"은 고객 수, 마이크론 "26건"은 계약 수(고객 수 비공개).

## 5. 반도체·AI 인프라 관련 사실 정리 (판단 없음)
- 회사들이 밝힌 확정/목표 수치: 삼성 대형 고객 10곳 체결+10곳 협상, SK하이닉스 고객 14곳·2027~28 생산능력 50%+, 마이크론 SCA 26건·RPO 약 $150bn·고객 예치금 잔액 $12.7bn, 샌디스크 NBM 고객 8곳·최소매출 $93.9bn·금융보증 $16.5bn, 키옥시아 CY27 물량 배정 완료·CY28 50%+.
- SK하이닉스: "기존 LTA 물량 + 협의 중 수요를 합치면 DRAM·HBM은 2029년까지 사실상 완판(effectively sold out)" (3Q콜 Q&A).
- 마이크론: "2027년 출력의 75% 이상 이미 약정"(콜 Q&A).
- 삼성 3Q 재무제표 주석 14: 계약부채 24.15조원(전기말 13.98조원) — 선수금·미지급비용·기타유동부채 등을 포함한 합계라 **LTA 선수금만 분리할 수 없음**.
- 공시상 이 계약 구조가 반영되는 곳: 마이크론은 고객 예치금을 재무활동 현금흐름으로 분류해 FCF에서 제외, 샌디스크도 NBM 예치금·선수금을 조정 FCF에서 제외.

## 6. 확인하지 못한 것
1. **노무라 원문 PDF(Fig. 13 포함)** — 미확보. 표의 작성 시점·정확한 문구 확인 불가.
2. 마이크론 "Ceiling price = 2Q26 시장가" 칸의 근거.
3. 삼성·SK하이닉스 DRAM/NAND 영업이익률(79.7/71.4, 82.6/71.7) — 노무라 추정으로 보이나 노무라 산식 미확인.
4. 샌디스크 "2곳 추가"의 노무라 의도(8월 이후 신규 체결인지, 8월 콜 내 2건 확장 계약을 센 것인지).
5. 키옥시아 "선수금·금융약정 없음", "가격 하한만" — 경영진의 직접 발언은 못 찾음(Q&A 전문 일부·IR 슬라이드 미확인).
6. SK하이닉스 "Purchase volume commitments"의 직접 문구.
7. 회사 공식 영문 transcript PDF는 받지 못해 전문 재게시 사이트·국내 매체 전문을 사용(전사·번역 오류 가능). 삼성 3Q콜은 국문 전문(디일렉)을 우선 사용했고, 영문 발언은 stockanalysis/exa 발췌로 교차 확인.
