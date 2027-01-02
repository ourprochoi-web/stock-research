# HBM·패키징 리서치 — 4대 테마 심화: 기술·전환·사이클·소재

> 목적: HBM/패키징 밸류체인의 4대 핵심 테마(첨단 패키징 기술 전쟁, 하이브리드 본딩 전환, 메모리 사이클과 CXMT, 기판과 소재) 심화 분석
> 작성일: 2026-06-22
> 최종 갱신: 2026-06-22
> 커버리지: research_hbm_pkg_themes (Part 1-2 시리즈 테마 Deep Dive)
> 상태: 초안

---

## 1. 개요 — 4대 테마 소개

본 문서는 `research_hbm_pkg_part12_overview.md`에서 도출한 4대 투자 테마를 심화 분석한다.

| 테마 | 핵심 질문 | 시간축 |
|------|----------|--------|
| **A. 첨단 패키징 기술 전쟁** | CoWoS vs EMIB vs I-Cube — 누가 AI 패키징의 표준이 되는가? | 2024→2029 |
| **B. 하이브리드 본딩 전환** | TCB에서 하이브리드 본딩으로의 전환이 언제, 어떤 세대에서 일어나는가? | 2025→2028+ |
| **C. 메모리 사이클과 CXMT** | 이 사이클은 과거와 구조적으로 다른가? CXMT 진입은 언제 현실화되는가? | 2018~2028 |
| **D. 기판과 소재** | ABF 독점과 글라스코어 전환 — 소재 병목은 얼마나 지속되는가? | 2025→2032 |

**테마 간 연결**: A(패키징 CAPA 부족) → B(본딩 전환으로 CAPA 효율 변화) → C(수요/가격 사이클이 CAPEX를 좌우) → D(기판/소재가 최종 병목). 이 4개 테마는 독립적이 아니라 순환적 인과 구조를 형성한다.

---

## 2. Theme A: CoWoS/InFO/SoIC — 첨단 패키징 기술 전쟁

### 2.1 TSMC 패키징 기술 비교: CoWoS-S vs CoWoS-L vs CoWoS-R

| 항목 | CoWoS-S (Standard) | CoWoS-L (Large) | CoWoS-R (Redistribution) |
|------|-------------------|-----------------|-------------------------|
| **구조** | 단일 실리콘 인터포저 위에 다이 배치 | LSI 기술로 복수 인터포저 세그먼트 접합 (3,000mm²+) | RDL 인터포저 + 유기 기판 기반 |
| **인터포저 크기** | 1~2 레티클 | 5.5 레티클 (2026) → 9.5 레티클 (2027) → 14 레티클 (2028) | 2~3 레티클 |
| **적용 칩** | NVIDIA H100, AMD MI300X | NVIDIA Blackwell (B200/GB200), Rubin (R100) | Broadcom, 통신/엣지 컴퓨팅 |
| **비용** | 중간 ($300~500/칩) | 고가 ($900~1,000/칩, Rubin급) | 저가 (유기 기판 기반) |
| **핵심 장점** | 검증된 양산성, 높은 수율 | 초대면적, 다수 HBM 스택 통합 | 비용 효율, 범용성 |
| **2026 비중** | 레거시 유지 (축소 추세) | 본격 양산 (Blackwell/Rubin) | 통신/ASIC 중심 유지 |

**출처**: [LoveChip](https://www.lovechip.com/blog/cowos-vs-copos-vs-cowop-tsmc-advanced-packaging-explained), [AMI Next](https://www.aminext.blog/en/post/tsmc-cowos-s-r-l-differences), [ChipStrat](https://www.chipstrat.com/p/advanced-packaging-intels-emib-vs)

- **CoWoS-L이 주류로 부상**: 2026년부터 NVIDIA Blackwell/Rubin 플랫폼이 CoWoS-L을 채택하면서, TSMC 첨단 패키징 매출의 주력이 CoWoS-S에서 CoWoS-L로 전환 중
- **비용 급등**: CoWoS-L 웨이퍼 ASP가 7nm 파운드리 웨이퍼에 근접 — 패키징이 단순 후공정이 아닌 "고부가 제조 공정"으로 격상 ([TrendForce](https://www.trendforce.com/news/2026/04/28/news-tsmc-cowos-wafer-asp-reportedly-nears-7nm-levels-advanced-packaging-poised-to-become-a-key-profit-driver/))
- **수율 이슈**: 초기 CoWoS-L 수율 난항이 2026년 들어 대부분 해소, 그러나 정밀도 요구 수준이 파운드리급으로 상승

### 2.2 인텔 EMIB/Foveros — 경쟁 기술 비교

| 비교 항목 | TSMC CoWoS | Intel EMIB | Intel Foveros |
|----------|-----------|-----------|--------------|
| **유형** | 2.5D (실리콘 인터포저) | 2.5D (임베디드 실리콘 브릿지) | 3D (다이-투-다이 직접 본딩) |
| **비용** | $900~1,000 (Rubin급) | 수백 달러 (CoWoS 대비 크게 저가) | 고가 (3D 적층) |
| **웨이퍼 이용률** | ~60% (대형 인터포저) | ~90% (브릿지 다이 소형) | — |
| **레티클 스케일** | 5.5x (2026) → 14x (2028) | 6x→8x (2026) → 12x+ (2028) | 다이 크기 의존 |
| **시장 점유율** | 사실상 독점 (NVIDIA, AMD) | 급성장 중 (Amazon, Cisco, SpaceX, Tesla) | 니치 (Intel CPU Meteor Lake 등) |
| **2026 CAPA** | 110~130K WPM | 비공개 (수십억 달러 고객 커밋) | 소규모 |

**출처**: [ChipStrat](https://www.chipstrat.com/p/advanced-packaging-intels-emib-vs), [Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/intels-emib-t-heads-for-fab-rollout-this-year), [TrendForce](https://www.trendforce.com/news/2026/05/12/news-mediatek-reportedly-adopts-dual-packaging-strategy-with-intel-emib-tsmc-cowos-for-ai-asic-push/)

- **EMIB의 부상**: TSMC CoWoS CAPA 부족이 장기화되면서, **인텔 EMIB이 대안으로 급부상**. MediaTek이 CoWoS + EMIB 이중 전략을 채택한 것이 대표 사례
- **비용 우위**: EMIB는 CoWoS 대비 비용이 크게 낮고 웨이퍼 이용률이 90%로 높아, ASIC/커스텀칩 시장에서 가격 경쟁력 보유
- **한계**: NVIDIA/AMD와 같은 최고성능 AI 가속기는 여전히 CoWoS-L 선호 — 초대면적 인터포저 + HBM 다수 스택 통합에서 EMIB 대비 우위
- **Intel 18A 패키징 전략**: EMIB-T(Thick)를 2026년 팹 롤아웃하며, Intel 18A 파운드리 고객에게 패키징 번들 제공 추진

### 2.3 삼성 I-Cube4/FOPLP — 삼성의 첨단 패키징 로드맵

| 기술 | 설명 | 현황 (2026.06) |
|------|------|---------------|
| **I-Cube4** | 2.5D 실리콘 인터포저 기반, HBM 4개 스택 통합 | HBM3E/HBM4 적용, 자사 Exynos + 고객칩 |
| **FOPLP** | 팬아웃 패널 레벨 패키징, 플라스틱 기반 | 모바일 칩 경험 활용, 대면적 전환 추진 |
| **SAINT (3D)** | 삼성 독자 3D 적층 기술 | 개발 중, SoIC 대항 |

**출처**: [DIGITIMES](https://www.digitimes.com/news/a20241225PD212/samsung-tsmc-foplp-packaging-materials.html), [SemiconductorX](https://semiconductorx.com/packaging-matrix.html)

- **TSMC 대비 격차**: 삼성 I-Cube는 기술적으로 CoWoS와 유사하나, **CAPA·수율·고객 기반에서 현저한 격차**. NVIDIA·AMD가 TSMC CoWoS에 집중하면서 삼성은 자사 HBM 패키징과 2·3티어 고객 대응에 집중
- **FOPLP 차별화**: 삼성은 플라스틱 패널을 고수하는 반면, TSMC는 유리 패널(CoPoS)을 추진 — 소재 접근법의 차이가 수율·비용에 미치는 영향은 아직 미검증
- **파운드리 시너지**: 삼성 파운드리(GAA 2nm) + I-Cube 패키징 번들 전략으로 Intel과 유사한 '원스톱' 제공 시도

### 2.4 CoPoS (Chip-on-Panel-on-Substrate) — 차세대 패키징

| 항목 | 내용 |
|------|------|
| **정의** | 유리 패널 위에 칩을 배치하고 기판에 실장하는 패널 레벨 패키징 |
| **TSMC 파일럿** | 2026년 6월 파일럿 라인 완공 |
| **양산 목표** | 2028~2029년 |
| **핵심 장점** | CoWoS 대비 대면적 확장 용이, 비용 효율, 유리 패널의 치수 안정성 |
| **적용 전망** | 14 레티클 이상 초대면적 패키지, 차세대 GPU/ASIC |

**출처**: [TrendForce](https://www.trendforce.com/news/2026/04/13/news-tsmc-advances-panel-level-packaging-copos-pilot-line-reportedly-set-for-june-completion-2028-29-ramp-eyed/)

- CoPoS는 CoWoS의 CAPA·비용 한계를 극복하기 위한 TSMC의 중장기 해법
- 유리 패널은 실리콘 웨이퍼 대비 면적 효율이 높아 단위 비용 절감 가능
- **2028~2029 양산 시 패키징 CAPA 병목이 구조적으로 완화**될 가능성 — 투자 타이밍 주의

### 2.5 CoWoS 용량 전쟁 타임라인

| 시점 | CoWoS CAPA (WPM) | 주요 이벤트 | 수급 상황 | 출처 |
|------|------------------|-----------|----------|------|
| 2024 말 | 35K | Blackwell 양산 시작 | 심각한 부족 | TrendForce |
| 2025 말 | ~70~80K | CAPA 2배 확대, 외주 가속 | 20%+ 부족 | TrendForce |
| **2026 초** | ~110K | Rubin 양산 준비, NVIDIA 50%+ 예약 | **20% 부족** | TrendForce (2026.06) |
| **2026 말** | **120~130K** | 신규 라인 가동, Amkor/SPIL 외주 확대 | **10% 부족으로 축소** | TrendForce (2026.06) |
| 2027 | 170K | CoPoS 파일럿 → 양산 준비 | 균형 접근 | SemiWiki, 업계 |
| 2028~2029 | 200K+ (추정) | CoPoS 양산, 패널 레벨 전환 | 균형~소폭 과잉 가능 | 업계 추정 |

**출처**: [TrendForce](https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands/), [36Kr](https://eu.36kr.com/en/p/3580962946874242), [FinancialContent](https://markets.financialcontent.com/stocks/article/tokenring-2026-1-1-the-great-packaging-pivot-how-tsmc-is-doubling-cowos-capacity-to-break-the-ai-supply-bottleneck-through-2026)

- **외주 비중 확대**: Amkor ~80K WPM, SPIL 6~8만장 — TSMC 자체 CAPA만으로는 수요를 감당할 수 없어 외주 비중이 구조적으로 증가
- **NVIDIA 독점 예약**: NVIDIA가 CoWoS CAPA의 **50%+** 예약 (SiliconAnalysts) → 나머지 고객(AMD, Broadcom, Google)은 EMIB 등 대안 모색 불가피
- **리드타임**: 52~78주로 여전히 길어, 2026년 발주 물량이 2027~2028년에야 납품 → 선행 지표로서 2025 발주 데이터가 핵심

### 2.6 Theme A 투자 시사점

1. **TSMC(CoWoS)**: 대안 부재 + 수급갭 지속 → 가장 강한 해자. 다만 2028~2029 CoPoS 양산 시 CAPA 병목 완화 가능성
2. **인텔(EMIB)**: CoWoS 대안으로 부상, 비용 우위. Intel 18A 파운드리 성공 여부가 EMIB 가치의 핵심 변수
3. **삼성(I-Cube)**: 자사 HBM 패키징에 특화, 글로벌 범용 시장에서의 경쟁력은 제한적
4. **OSAT(ASE/SPIL, Amkor)**: CoWoS 외주 확대의 직접 수혜. SPIL의 NT$2.8B 공장 인수가 신호

---

## 3. Theme B: 하이브리드 본딩 — TCB에서 하이브리드 본딩으로의 전환

### 3.1 TCB→하이브리드 본딩 전환 타임라인

| 시점 | 본딩 기술 | HBM 세대 | 비중 | 출처 |
|------|----------|---------|------|------|
| 2024~2025 | **TCB 주류** (솔더 범프) | HBM3/HBM3E | 솔더 범프 58.9% | TrendForce |
| 2026 | TCB 주류, 하이브리드 본딩 도입 시작 | HBM4 (12-Hi) | TCB 80%+, HB 파일럿 | BESI IR |
| **2027** | TCB + 하이브리드 본딩 혼재 | HBM4E (12-Hi→16-Hi) | HB 비중 증가 시작 | TrendForce |
| **2028** | 하이브리드 본딩 본격화 | HBM4E/HBM5 (16-Hi→20-Hi) | **HB ~36~50%** | TrendForce, 업계 |
| 2029+ | 하이브리드 본딩 주류 | HBM5 (20-Hi+) | HB 50%+ | Semi Engineering |

**출처**: [TrendForce](https://www.trendforce.com/news/2025/10/07/news-hybrid-bonder-equipment-market-reportedly-near-2b-by-2028-as-korean-makers-race-to-next-gen-hbm-tools/), [Semi Engineering](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/)

- **HBM4는 마이크로범프 유지**: JEDEC 두께 규격 완화 검토로 인해 HBM4에서는 TCB(마이크로범프)가 계속 사용될 가능성이 높아짐 — 하이브리드 본딩 본격 채택은 **HBM4E(2027~2028)부터**
- **20-Hi 이상 스택이 전환점**: 16-Hi까지는 TCB로 대응 가능하나, 20-Hi 이상에서는 피치 한계로 하이브리드 본딩이 사실상 필수

### 3.2 기술 비교: TCB vs 하이브리드 본딩

| 비교 항목 | TCB (열압착 본딩) | 하이브리드 본딩 |
|----------|-----------------|---------------|
| **접합 방식** | 솔더 범프(Cu 필러 + Sn) | Cu-Cu 직접 접합 (범프리스) |
| **피치** | 28~30μm (HBM3E) → 20~25μm (HBM4) | 15μm → <10μm (HBM4E → HBM5) |
| **정밀도** | ±1~2μm | **<10nm** (BESI 기준) |
| **장점** | 검증된 양산성, 낮은 비용, 높은 처리량 | 미세 피치, 고밀도 인터커넥트, 전기적 성능 |
| **단점** | 피치 한계 (~15μm 벽), 열적 스트레스 | 높은 비용, 낮은 처리량(UPH), 표면 평탄도 요구 |
| **비용** | 기준 (1x) | ~3~5x (장비+공정 비용) |
| **적용 세대** | HBM3 ~ HBM4E (16-Hi) | HBM4E (일부) ~ HBM5+ |

### 3.3 피치 로드맵

| HBM 세대 | 범프 피치 | 본딩 방식 | 시점 |
|----------|----------|----------|------|
| HBM3 | 35~40μm | TCB | 2024 양산 |
| HBM3E | 28~30μm | TCB | 2024 H2~ 양산 |
| HBM4 | 20~25μm | TCB (주류) | 2026.02 양산 |
| **HBM4E** | **15μm 이하** | **TCB + HB 혼재** | 2027~2028 |
| **HBM5** | **<10μm** | **하이브리드 본딩 주류** | 2028~2029 |

- **15μm 피치가 전환 임계점**: 솔더 범프 기반 TCB의 물리적 한계가 ~15μm이며, 이 피치에서 브릿징(단락) 리스크가 급증 → 하이브리드 본딩 전환의 기술적 필연성

### 3.4 주요 업체 경쟁

| 업체 | 기술 | 시장 포지션 | 핵심 데이터 | 출처 |
|------|------|-----------|------------|------|
| **한미반도체** | TC본더 | 글로벌 M/S **71.2%** (2025) | 2026E 매출 ₩1.08T (+64%), SK하이닉스 M/S 50→60%, 인천 하이브리드 본더 공장 ₩1,000억 투자 (2026 H2 가동) | EBN뉴스, 소뮤어 |
| **BESI** | 하이브리드 본더 | 하이브리드 본딩 **선두** | Q1'26 매출 €184.9M (+28%), 수주 €269.7M (2x YoY), 하이브리드 본딩 매출 €476M (2026E, 전체의 1/3), 정밀도 <10nm | BESI IR, TipRanks |
| **Applied Materials** | Kinex 하이브리드 본딩 시스템 | **도전자** | BESI 인수 입찰 참여, 패널 레벨 패키징 증착 장비 확장 | SEC 8-K |
| **Lam Research** | TSV 식각 + 하이브리드 본딩 전처리 | **도전자** | BESI 인수 입찰 참여, 20년+ 첨단 패키징 경력 | Tiger Brokers |
| **ASMPT** | TCB + 하이브리드 본더 | **추격자** | HBM 본딩 수요 증가 수혜 | TrendForce |

**출처**: [TrendForce](https://www.trendforce.com/news/2026/03/13/news-hybrid-bonding-leader-besi-reportedly-draws-takeover-interest-lam-applied-materials-rumored/), [EBN뉴스](https://www.ebn.co.kr/news/articleView.html?idxno=1700474)

### 3.5 하이브리드 본더 시장 규모 전망

| 시점 | 하이브리드 본더 시장 | 비고 | 출처 |
|------|-------------------|------|------|
| 2025 | ~$0.5B | BESI 중심 초기 시장 | TrendForce |
| 2026E | ~$0.8~1.0B | BESI €476M + 경쟁사 | TipRanks |
| **2028E** | **~$2.0B (₩2.8T)** | HBM 생산의 50%에 적용 시 | TrendForce (2025.10) |

### 3.6 HBM4E/HBM5 적용 전망 — 하이브리드 본딩 의무화 시점

- **HBM4 (2026)**: 마이크로범프 유지 확정적. JEDEC 두께 규격 완화 검토로 TCB 수명 연장
- **HBM4E (2027~2028)**: 하이브리드 본딩이 **16-Hi 이상 고스택 제품의 일부**에 적용 시작. 그러나 한미반도체는 HBM4E 16-Hi까지 TC본더로 대응 가능하다고 주장
- **HBM5 (2028~2029)**: 20-Hi 스택, <10μm 피치 → 하이브리드 본딩이 사실상 **의무화**되는 세대
- **결론**: "의무화" 시점은 **HBM5(2028~2029)**이나, **HBM4E(2027~2028)부터 혼재** 구간 진입

### 3.7 Theme B 투자 시사점

| 업체 | 시나리오 | 판단 |
|------|---------|------|
| **한미반도체** | TCB 해자가 HBM4E 16-Hi까지 유효 (2027~2028). Wide TC Bonder(HBM5/6용) 2026 H2 출시로 차세대 대응. 인천 하이브리드 본더 공장 투자로 전환 대비 | **2027년까지 강세, 2028년부터 전환 리스크** — 하이브리드 본딩 내재화 성공 여부가 중장기 해자의 핵심 |
| **BESI** | 하이브리드 본딩 시장의 구조적 수혜자. 2028년 시장 $2B 도달 시 최대 수혜. 다만 Applied Materials·Lam Research의 인수 경합(수십억 유로)이 불확실성 | **중장기 강세** — 하이브리드 본딩 채택 지연 리스크 있으나, 방향성은 확정적 |
| **Applied Materials** | Kinex 시스템 + BESI 인수 시 하이브리드 본딩 시장 지배 가능. 패키징 장비 포트폴리오 완성 | **인수 성공 시 게임 체인저** |

---

## 4. Theme C: 메모리 사이클과 CXMT

### 4.1 DRAM 사이클 역사 — 2018 피크 vs 현재 사이클 비교

| 비교 항목 | 2017~2019 사이클 | 2024~2026 현재 사이클 |
|----------|----------------|-------------------|
| **피크 시점** | 2018 H2 | 2026 (진행 중) |
| **주요 수요 동인** | 서버 업그레이드, 클라우드 확장 | **AI 훈련·추론** (HBM), 데이터센터 |
| **피크 후 하락** | 2019년 ASP **-47%** | ? (아직 미도래) |
| **하락 촉발 요인** | 과잉 공급 + 스마트폰 수요 둔화 | 잠재: 공급 확대 + AI CAPEX 둔화 |
| **제품 구조** | 범용 DRAM 중심 (DDR4) | **HBM 특화** (DRAM 내 비중 20%→50%) |
| **가격 결정 방식** | 스팟 시장 주도 | **장기 계약(LTA) 주도** |
| **공급 유연성** | 빠른 전환 가능 | HBM 전환에 3~4x 웨이퍼 소요, 전환 느림 |

**출처**: [Uncover Alpha](https://www.uncoveralpha.com/p/every-memory-cycle-ends-the-same), [Luminix](https://www.useluminix.com/reports/industry-analysis/dram-cycle-position-analysis-peak-timing-indicators), [Silicon Analysts](https://siliconanalysts.com/market-data)

### 4.2 HBM ASP 추이

| 시점 | HBM3 ($/GB) | HBM3E ($/GB) | HBM4 ($/GB) | 출처 |
|------|------------|-------------|-------------|------|
| 2024 H2 | — | $17~20 (피크) | — | Silicon Analysts |
| 2025 H1 | $8~10 ($200/24GB) | $15~17 | — | Silicon Analysts |
| 2025 H2 | $8~10 | $13~17 | — | Silicon Analysts |
| 2026 계약가 | — | **+20% 인상 합의** | HBM3E 대비 **+30%+ 프리미엄** | TrendForce (2025.12) |
| 2026 스팟 | 하락 압력 | 하락 압력 | 계약 중심 (스팟 제한) | 업계 |

**출처**: [TrendForce](https://www.trendforce.com/news/2025/12/24/news-samsung-sk-hynix-reportedly-plan-20-hbm3e-price-hike-for-2026-as-nvidia-h200-asic-demand-rises/), [Silicon Analysts](https://siliconanalysts.com/market-data/hbm-pricing)

- **계약가 vs 스팟가 괴리**: 2026년 HBM3E 계약가는 +20% 인상이 합의되었으나, 스팟 시장에서는 삼성의 30% 할인 공세로 실질 가격 하락 압력 존재. 이 괴리는 시장이 "계약 기반 안정 구간"과 "스팟 기반 변동 구간"으로 이원화되었음을 시사
- **HBM4 프리미엄**: 제조 복잡성(TSV·본딩·테스트 난이도 증가)으로 HBM3E 대비 30%+ ASP 프리미엄 → 믹스 개선으로 전체 매출 성장 견인

### 4.3 범용 DRAM 가격 동향 (2025~2026)

| 지표 | 수치 | 출처 |
|------|------|------|
| DDR5 스팟 가격 변동 (2025 H2) | 분기별 +30~50% | TrendForce |
| DRAM 계약가 인상 (2026 Q2) | **+58~63%** (일부 세그먼트 2배) | Luminix |
| DRAM 스팟 가격 (2025 Q4 vs 전년) | **~3배** 상승 | Avnet |

**출처**: [TrendForce](https://www.trendforce.com/price/dram/dram_spot), [Avnet](https://www.avnet.com/integrated/resources/article/2026-memory-shortage-ai-supercycle/)

- **HBM 생산 확대 → 범용 DRAM 공급 감소**: HBM 1GB 생산에 범용 DRAM 대비 ~4배 웨이퍼 면적 소요 (Micron 기준 3:1 변환비). HBM 램프가 범용 DRAM 공급을 구조적으로 압축
- **SemiAnalysis**: "40년 만의 한 번 있을 메모리 부족"으로 표현 — AI 수요 + HBM 전환 + 공급 비탄력성의 삼중 구조

### 4.4 공급/수요 밸런스 전환 시점

| 시나리오 | 전환 시점 | 전제 조건 |
|---------|----------|----------|
| **기본(Base)** | 2027 H2~2028 H1 | 삼성 CAPA +47%, SK하이닉스 M15X, Micron 확대 정상 진행 |
| **강세(Bull)** | 2028 H2+ | AI 모델 스케일링 지속, 추론 워크로드 폭증, 공급 확대 지연 |
| **약세(Bear)** | 2027 H1 | AI CAPEX 둔화, 모델 경량화 가속, 삼성 할인 확대 |

- **구조적 차이**: 과거 사이클은 스팟 시장 의존도가 높아 가격 변동성이 컸으나, 현재는 **다년 장기 계약(LTA)**이 일반화. SK하이닉스는 2027년까지 공급 계약 완료, Micron은 2026년 HBM 전량 고정가 매진 → **스팟 시장의 영향력 구조적 축소**
- **판단**: 공급 > 수요 전환은 2027 H2~2028 H1이 기본 시나리오이나, LTA 구조로 인해 **ASP 급락(-47% 급)은 발생하기 어려움** — 2018~2019년 사이클과의 핵심적 차이

### 4.5 CXMT 진입 타임라인과 영향

#### CXMT 현황 (2026.06)

| 항목 | 내용 | 출처 |
|------|------|------|
| **HBM3 양산 목표** | 2026년 말 → **일정 밀림, 2026 양산 불확실** | DIGITIMES |
| **현실적 양산 시점** | HBM3: 2027~2028, HBM3E: 2028+ | 업계 종합 |
| **12-Hi HBM 목표** | 2027년 | DIGITIMES |
| **HBM 전용 CAPA** | 월 **6만장** (총 CAPA의 20%) 전환 계획 | Tom's Hardware |
| **IPO 규모** | **$4.2B** (추진 중) | FinancialContent |
| **핵심 난제** | TSV 스태킹 수율, 본딩 워피지, 열관리, 패키지 수율 학습 곡선 | 업계 |

**출처**: [DIGITIMES](https://www.digitimes.com/news/a20260421PD230/cxmt-hbm3-dram-production-2026.html), [Tom's Hardware](https://www.tomshardware.com/pc-components/dram/chinese-semiconductor-industry-gears-up-for-domestic-hbm3-production-by-the-end-of-2026-cxmt-to-produce-chips-while-naura-maxwell-and-u-preseason-design-tools-for-assembly), [DIGITIMES](https://www.digitimes.com/news/a20260409PD229/cxmt-hbm-production-2027-market.html)

#### CXMT 가격 파괴 시나리오

| 시나리오 | 시점 | 영향 |
|---------|------|------|
| **시나리오 1: DDR4 반복** | 2028+ | CXMT가 HBM3를 반값에 출시 → 저사양 AI 가속기 시장(Huawei, Biren) 잠식. 한국 업체 HBM3/3E 마진 압박 |
| **시나리오 2: 제한적 성공** | 2027~2028 | 수율 50% 이하로 경쟁력 없는 가격. 중국 내수 시장만 타겟 |
| **시나리오 3: 규제 강화** | 불확정 | 미국 수출 규제 확대로 장비 조달 차질 → 일정 추가 지연 |

- **현실적 평가**: CXMT의 HBM3 양산은 2026년 내 불가능에 가까움. TSV 스태킹에서 단 하나의 다이 불량이 전체 스택을 폐기시키는 구조적 수율 문제가 핵심 난제
- **중기 리스크**: 2028년 이후 HBM3 수준의 저사양 HBM 시장에서 가격 파괴 가능성은 열려 있음. DDR4에서 이미 반값 공세 사례가 있어, 기술 성숙 시 반복 가능
- **한국 업체 영향**: SK하이닉스·삼성은 HBM4/HBM4E로 이미 세대 이동 중이므로, **HBM3 수준의 CXMT 진입은 직접 경쟁보다 저가 시장 분리를 촉발**

### 4.6 사이클 판정 심화 — 과거 vs 현재의 구조적 차이

| 차이점 | 2017~2019 사이클 | 2024~2026 현재 사이클 |
|--------|----------------|-------------------|
| **수요 구조** | PC/모바일 업그레이드 (일회성) | AI 추론·훈련 (구조적, 지속적 스케일링) |
| **가격 결정** | 스팟 시장 지배 | **장기 계약(LTA)** 지배 — 변동성 축소 |
| **공급 전환 비용** | DDR3→DDR4 (상대적 용이) | DDR5→HBM (4x 웨이퍼, 후공정 복잡) |
| **생산자 행동** | 과잉 투자 → 과잉 공급 | **CAPEX 규율 강화** (학습 효과) |
| **고객 커밋** | 단기 발주 | **3년+ 장기 계약** (SK하이닉스, Micron) |
| **새 진입자** | 없음 | CXMT (but 기술 격차 2~3세대) |
| **DRAM 내 HBM 비중** | 0% | **20% (2024) → 50% (2030E)** |

**결론**: 현 사이클은 과거와 **구조적으로 다른 특징**(LTA, AI 수요, 전환 비용)을 보유. "사이클 피크 → 급락" 패턴의 반복 확률은 과거보다 낮으나, **완전 면역은 아님**. AI CAPEX 둔화 + 공급 확대 + 삼성 가격 경쟁이 동시 발생할 경우, 완만한 하락(soft landing)은 가능.

---

## 5. Theme D: 기판과 소재 — ABF 필름에서 글라스코어까지

### 5.1 ABF 필름 독점 구조

| 지표 | 수치 | 출처 |
|------|------|------|
| Ajinomoto ABF 필름 글로벌 M/S | **95%+** (사실상 독점) | BigGo Finance |
| ABF 필름 마진 | **50%+** | TrendForce |
| 2026 가격 인상 | **+30%** (Q3 2026 적용) | DIGITIMES, BigGo Finance |
| 부족 시점 | **2026 H1부터 재진입** | BigGo Finance |
| AI칩 기판 레이어 진화 | 3+3 → 11+11 → **13+13** | TrendForce |
| ABF 소요량 변화 | 레이어 진화로 **4배+ 증가** | 업계 |
| 신공장 용지 매입 | ¥1.2B (기후현) | TrendForce |
| 신공장 가동 목표 | **2032년** | TrendForce |

**출처**: [BigGo Finance](https://finance.biggo.com/news/ZU2KJZ4BpwxG186NIOsE), [TrendForce](https://www.trendforce.com/news/2026/05/08/news-ajinomoto-ramps-chip-packaging-push-with-%C2%A51-2b-land-buy-for-new-plant-in-2032-abf-margins-top-50-on-ai-boom/), [DIGITIMES](https://www.digitimes.com/news/a20260513PD230/ic-substrate-abf-substrate-demand-substrate-2026.html)

- **독점의 배경**: ABF 필름은 Ajinomoto가 아미노산 발효 기술에서 파생한 정밀 화학 소재. 경쟁사가 진입하려면 소재 배합·코팅·경화 공정의 수십 년 노하우가 필요
- **대체재 부재**: ABF 필름의 유전 특성(low Dk/Df)이 기판 성능의 핵심이며, 현재 동등 성능의 대체 소재가 부재
- **가격결정력**: 95% 독점 + 50%+ 마진 + 30% 가격 인상 → **밸류체인에서 가장 은밀하고 강력한 해자**
- **공급 불안**: 신공장 가동이 2032년이므로, 2026~2031년까지 **6년간 공급 타이트 구간** 지속

### 5.2 글라스코어(Glass Core) 기판 전환

#### 기술 비교: 글라스코어 vs 유기(ABF) 기판

| 비교 항목 | 유기 기판 (ABF) | 글라스코어 기판 |
|----------|---------------|--------------|
| **열팽창계수 (CTE)** | 12~17 ppm/°C | **3~5 ppm/°C** (실리콘 2.6에 근접) |
| **유전율 (Dk)** | 3.5~4.5 | **4.5~5.0** |
| **유전 손실 (Df)** | 0.005~0.015 | **0.002~0.005** |
| **신호 손실** | 기준 (1x) | **~40% 감소** |
| **열팽창 불일치** | 실리콘 대비 큰 불일치 (워피지 원인) | **~90% 개선** (실리콘에 근접) |
| **대면적 적합성** | 대면적 시 워피지 심화 | 대면적에서도 치수 안정 |
| **비용** | 성숙 (저가) | 고가 (초기 단계) |
| **양산 성숙도** | 수십 년 양산 경력 | 2026~2027 양산 시작 단계 |

**출처**: [FinancialContent](https://markets.financialcontent.com/wral/article/tokenring-2025-12-23-glass-substrates-the-new-frontier-for-high-performance-computing), [TechTicker](https://techticker.fyi/glass-core-substrate-explained-the-5b-packaging-tech-making-abf-obsolete/), [SDxCentral](https://www.sdxcentral.com/news/intel-announces-glass-core-substrate-expected-before-2030/)

#### 글라스코어 양산 타임라인

| 업체 | 시점 | 내용 | 출처 |
|------|------|------|------|
| **Intel** | 2026.01 (NEPCON Japan) | EMIB + 글라스코어 결합 샘플 공개 (78x77mm, 10-2-10 스택) | TrendForce |
| **Intel** | 2026 H2~2027 초 | Rio Rancho 공장에서 세계 최초 글라스코어 양산 목표 | TrendForce |
| **삼성전기** | **2027년** (기존 2026→조정) | 글라스코어 기판 양산 개시 — 기술 완성도 확보에 시간 소요 | 대신증권, 더빅데이터 |
| **Unimicron** | 2027 Q2 | Corning과 JV로 글라스 기판 파일럿 (2nm 샘플 제작) | 업계 |
| **2030 전망** | — | 모든 칩렛 기반 아키텍처에서 글라스가 **표준 기판**이 될 것 | FinancialContent |

**출처**: [TrendForce](https://www.trendforce.com/news/2026/05/26/news-intel-reportedly-eyes-worlds-first-glass-substrate-output-at-rio-rancho-offers-silicon-photonics-to-customers/), [Photon Cap](https://photoncap.net/p/investment-map-15-companies-in-the)

- **핵심 인사이트**: 글라스코어는 ABF 필름의 "대체재"가 아니라 **"보완재"** 가능성이 높음. 글라스코어 + ABF 빌드업 레이어의 하이브리드 구조가 유력 — Ajinomoto에게는 오히려 **긍정적**
- **2030 이후**: 고성능 AI칩에서는 글라스코어가 표준이 되되, ABF 빌드업 레이어는 계속 사용 → ABF 수요 감소보다 구조 변화에 가까움

### 5.3 ABF 기판 Big 5 경쟁

| 순위 | 업체 | 국가 | ABF 기판 M/S | 핵심 CAPA/투자 | 출처 |
|------|------|------|------------|--------------|------|
| 1 | **Unimicron** | 대만 | **~22%** | NVIDIA GPU ABF 35%, ASIC 50%+, AI 매출 비중 60% (2026), CAPA +40%, Corning JV | DIGITIMES |
| 2 | **Ibiden** | 일본 | ~18% (추정) | **¥500B ($3.2B) 3년 투자** (CAPA 2.5배), Phoenix 신공장 $1.2B (30K 패널/월, 2027 말), 고층수(20+) 기판 70~80% 점유 | Kantenna, Nikhs |
| 3 | **AT&S** | 오스트리아 | ~12% (추정) | EU Chips JU €500M ($565M) 지원, Leoben 공장 +20K 패널/월 (2027) | 업계 |
| 4 | **Nan Ya PCB** | 대만 | ~11% (추정) | Formosa Plastics 그룹, CAPA 확대 중 | 업계 |
| 5 | **Shinko** | 일본 | ~11% (추정) | Fujitsu 계열, Intel 패키징 핵심 벤더 | 업계 |
| — | **합산** | — | **~74%** | — | QY Research |

**출처**: [DIGITIMES](https://www.digitimes.com/news/a20260529PD239/unimicron-revenue-2026-demand-substrate.html), [Kantenna](https://kantenna.com/topic/ibiden-5-billion-dollar-investment-ai-ic-package-substrate), [Nikhs Substack](https://nikhs.substack.com/p/ibiden-the-hidden-bottleneck-beneath)

#### ABF 기판 시장 전망

| 시점 | ABF 기판 시장 | 성장률 | 출처 |
|------|-------------|-------|------|
| 2024 | $4.9B | — | Semiconductor Insight |
| **2026E** | **$7.2B** | +47% (2년) | Semiconductor Insight |
| 2030E | $10.2B | CAGR 9.9% | Semiconductor Insight |
| 2032E | $9.5B | CAGR 10.6% | Business Research Insights |

- **3년 슈퍼 확장 사이클**: 업계는 2026 H1부터 ABF 기판이 다시 수급 불균형에 진입하며, 2027~2028년까지 갭이 확대될 것으로 전망 — AI 고객들의 장기 계약(LTA) 체결 러시 중
- **투자 규모 비교**: Ibiden $3.2B (3년), AT&S $565M (EU 지원), Unimicron (CAPA +40%) — 과거 사이클 대비 역대급 투자, AI 수요에 대한 확신의 신호

### 5.4 한국 기업: 삼성전기 FC-BGA

| 지표 | 수치 | 출처 |
|------|------|------|
| 2026E 매출 | ₩13.1T | 더빅데이터 |
| 2026E 영업이익 | ₩1.48T (+62.5% YoY) | 데일리머니 |
| FC-BGA 매출 | **₩2T+ 돌파** 전망 | 더빅데이터 |
| 서버 매출 비중 | 36% | 삼성전기 IR |
| 고부가 FC-BGA 비중 목표 | 50%+ | 삼성전기 |
| 베트남 투자 | ₩1.8T | 업계 |
| **글라스코어 기판** | **2027 양산 개시** (기존 2026→조정) | 대신증권, 더빅데이터 |

**출처**: [더빅데이터](https://www.thebigdata.co.kr/view.php?ud=202603271001066483bbceadc3c9_23), [데일리머니](http://www.thedailymoney.com/news/articleView.html?idxno=1138174)

- **글로벌 유일한 복합 해자**: 삼성전기는 FC-BGA 기판 + MLCC를 동시에 공급할 수 있는 세계 유일 기업 → AI 서버 패키지 모듈 번들 제안 가능
- **글라스코어 선점**: 2027년 양산 개시로 Intel/Unimicron과 함께 글라스코어 초기 시장 진입. 유기 기판→글라스코어 전환에서 한국 기업 중 유일한 플레이어
- **국내 4사 FC-BGA**: ₩1.6T (2025) → **₩2.4T (2026, +48%)** → ₩3.1T (2027, +32%)

### 5.5 CCL(동박적층판)/동박 소재

| 소재 | 역할 | 현황 (2026) |
|------|------|------------|
| **CCL (Copper Clad Laminate)** | ABF 기판의 기초 원재료 — 동박 + 유리섬유 + 수지 적층 | AI 기판 고층수화로 CCL 소요량 증가 |
| **동박 (Copper Foil)** | CCL의 핵심 소재 — 전기 전도층 | 일진머티리얼즈, SK넥실리스 등 한국 업체 강세 |
| **유리섬유 (Glass Fiber)** | CCL/ABF 기판의 보강 소재 | **2026년 부족 발생** — 기판 가격 인상 요인 |

- **유리섬유 부족 (2026)**: AI 패키징 수요 급증 + 기판 고층수화로 유리섬유 소요량 폭증. Unimicron 등 기판 업체들이 유리섬유 부족을 기판 가격 인상의 근거로 활용 중
- **CCL 공급망**: 범용 CCL은 중국 업체(Shengyi Technology 등)가 가격 경쟁 중이나, 고성능 CCL(low-Dk/Df)은 일본/대만 업체의 기술 장벽 존재

### 5.6 Theme D 투자 시사점

| 업체/소재 | 해자 강도 | 투자 판단 |
|---------|---------|----------|
| **Ajinomoto (ABF 필름)** | ★★★★★ — 95% 독점, 대체재 부재, 50%+ 마진, 30% 가격 인상 | **최강 해자** — 글라스코어 전환 시에도 ABF 빌드업 레이어 수요 유지. 2026~2031 공급 타이트 구간. 식품 사업 혼재로 퓨어플레이 아닌 점이 투자 시 고려사항 |
| **Unimicron (#1)** | ★★★★☆ — NVIDIA GPU/ASIC 핵심 벤더, AI 60% 비중 | **강세** — AI 기판 사이클의 직접 수혜. 글라스 기판 JV로 차세대 대비. BofA 목표가 상향 |
| **Ibiden (#2)** | ★★★★☆ — $3.2B 역대급 투자, 고층수 기판 70~80% 점유 | **강세** — 고층수(20+) 기판의 과점적 지위. AI 확신의 투자 규모 |
| **삼성전기** | ★★★★☆ — FC-BGA+MLCC 유일, 글라스코어 2027 양산 | **강세** — 기판+MLCC 번들 해자 + 글라스코어 선점. 국내 최선호주 |
| **AT&S (#3)** | ★★★☆☆ — EU 지원, 유럽 유일 | **중립~긍정** — 지역 다변화 수혜, EU 보조금 |
| **유리섬유/CCL** | ★★☆☆☆ — 범용 소재, 경쟁 치열 | **선별적** — 2026 부족 구간 단기 수혜, 구조적 해자 약함 |

---

## 6. 테마 간 교차 시사점 — 테마 연결 분석

### 6.1 A↔B: 패키징 기술 전쟁과 본딩 전환의 상호작용

- CoWoS-L의 초대면적화(5.5x→14x 레티클)는 **더 많은 HBM 스택을 탑재**하게 하며, 이는 곧 **더 많은 본딩 공정**을 요구
- 하이브리드 본딩은 미세 피치로 **단위 면적당 인터커넥트 밀도를 높여** CoWoS-L의 면적 효율을 극대화 → 두 기술은 **상호 강화 관계**
- CoPoS(패널 레벨)가 2028~2029 양산 시, 하이브리드 본딩과 결합하면 **패키징 CAPA 병목과 본딩 병목을 동시에 해소**할 가능성

### 6.2 B↔C: 본딩 전환과 메모리 사이클의 타이밍

- HBM4E/HBM5에서 하이브리드 본딩이 의무화되는 시점(2028~2029)은 **메모리 사이클이 공급 > 수요로 전환될 수 있는 시점과 겹침**
- 시나리오: 수요 둔화 + 신규 본딩 장비 투자(CAPEX 부담) → 메모리 업체 수익성 이중 압박 가능
- 반대 시나리오: HBM5 20-Hi의 성능 점프가 새로운 수요 웨이브를 만들어 사이클 연장

### 6.3 C↔D: CXMT 진입과 기판/소재 공급

- CXMT가 HBM3 양산에 성공하더라도, **ABF 기판과 ABF 필름은 일본·대만 업체 독점** → 소재 조달이 CXMT의 추가 병목
- 미국 수출 규제가 장비에 집중되어 있으나, 향후 **소재 규제로 확대될 경우** CXMT 일정이 더욱 지연
- CXMT의 현실적 대안: 중국 국산 소재(低사양) + 기존 DDR5 기판 활용 → 성능 타협

### 6.4 A↔D: 패키징 기술과 기판의 공진화

- CoWoS-L의 대면적화 → ABF 기판도 대형화 필요 → **ABF 필름 소요량 비례 증가**
- 글라스코어 기판은 CoWoS-L의 워피지 문제를 근본적으로 해결 → **패키징 수율 개선 + 비용 절감**의 핵심 인에이블러
- 2028~2030 시나리오: CoPoS(유리 패널) + 글라스코어 기판 + 하이브리드 본딩 = **차세대 패키징 트라이앵글**

### 6.5 종합: 시간축별 투자 우선순위

| 시간축 | 최우선 테마 | 핵심 종목/섹터 | 근거 |
|--------|-----------|-------------|------|
| **2026 H2~2027** | A (CoWoS CAPA) + D (ABF 부족) | TSMC, Amkor/SPIL, Unimicron, Ajinomoto, 삼성전기 | 패키징+기판 수급갭 최대 구간 |
| **2027~2028** | B (하이브리드 본딩) + C (사이클 전환점) | BESI, 한미반도체 (전환 대비), SK하이닉스 (LTA 보호) | 본딩 기술 전환 + 수급 밸런스 접근 |
| **2028~2030** | A→CoPoS 전환 + D→글라스코어 | 삼성전기 (글라스), Intel (EMIB+글라스), Applied Materials | 차세대 기술 표준 확립기 |

---

## 7. 출처 목록

### TSMC 패키징 기술
- LoveChip, *CoWoS vs CoPoS vs CoWoP: TSMC Advanced Packaging Explained* — [링크](https://www.lovechip.com/blog/cowos-vs-copos-vs-cowop-tsmc-advanced-packaging-explained)
- AMI Next, *CoWoS-S, R, L Explained* — [링크](https://www.aminext.blog/en/post/tsmc-cowos-s-r-l-differences)
- ChipStrat, *Advanced Packaging: Intel's EMIB vs TSMC's CoWoS* — [링크](https://www.chipstrat.com/p/advanced-packaging-intels-emib-vs)
- TrendForce, *CoWoS Wafer ASP Nears 7nm* (2026.04) — [링크](https://www.trendforce.com/news/2026/04/28/news-tsmc-cowos-wafer-asp-reportedly-nears-7nm-levels-advanced-packaging-poised-to-become-a-key-profit-driver/)
- TrendForce, *CoWoS Supply-Demand Gap 20%→10%* (2026.06) — [링크](https://www.trendforce.com/news/2026/06/15/news-tsmc-cowos-supply-demand-gap-reportedly-seen-narrowing-from-20-to-10-by-end-2026-as-capacity-expands/)
- TrendForce, *CoPoS Pilot Line June Completion* (2026.04) — [링크](https://www.trendforce.com/news/2026/04/13/news-tsmc-advances-panel-level-packaging-copos-pilot-line-reportedly-set-for-june-completion-2028-29-ramp-eyed/)
- 36Kr, *Who Will Divide Up CoWoS Production Capacity in 2026?* — [링크](https://eu.36kr.com/en/p/3580962946874242)
- FinancialContent, *TSMC Doubling CoWoS Capacity* — [링크](https://markets.financialcontent.com/stocks/article/tokenring-2026-1-1-the-great-packaging-pivot-how-tsmc-is-doubling-cowos-capacity-to-break-the-ai-supply-bottleneck-through-2026)
- SemiconductorX, *Advanced Packaging Comparison Matrix* — [링크](https://semiconductorx.com/packaging-matrix.html)

### 인텔 EMIB/Foveros
- Tom's Hardware, *Intel EMIB-T Heads for Fab Rollout* — [링크](https://www.tomshardware.com/tech-industry/semiconductors/intels-emib-t-heads-for-fab-rollout-this-year)
- Tom's Hardware, *Intel Gains Ground in AI Packaging* — [링크](https://www.tomshardware.com/tech-industry/semiconductors/intel-gains-ground-in-ai-packaging-as-cowos-capacity-remains-stretched)
- TrendForce, *MediaTek Dual Packaging Strategy* (2026.05) — [링크](https://www.trendforce.com/news/2026/05/12/news-mediatek-reportedly-adopts-dual-packaging-strategy-with-intel-emib-tsmc-cowos-for-ai-asic-push/)
- EE Times, *Intel's Embarrassment of Riches: Advanced Packaging* — [링크](https://www.eetimes.com/intels-embarrassment-of-riches-advanced-packaging/)

### 삼성 패키징
- DIGITIMES, *Samsung, TSMC Diverge on Panel Materials* — [링크](https://www.digitimes.com/news/a20241225PD212/samsung-tsmc-foplp-packaging-materials.html)
- TrendForce, *Samsung Eyes 2029 CPO Turnkey* — [링크](https://www.trendforce.com/news/2026/04/01/news-silicon-photonics-race-intensifies-as-tsmc-targets-2026-coupe-production-samsung-eyes-2029-cpo-turnkey/)

### 하이브리드 본딩
- TrendForce, *Hybrid Bonder Market Near $2B by 2028* (2025.10) — [링크](https://www.trendforce.com/news/2025/10/07/news-hybrid-bonder-equipment-market-reportedly-near-2b-by-2028-as-korean-makers-race-to-next-gen-hbm-tools/)
- TrendForce, *BESI Draws Takeover Interest* (2026.03) — [링크](https://www.trendforce.com/news/2026/03/13/news-hybrid-bonding-leader-besi-reportedly-draws-takeover-interest-lam-applied-materials-rumored/)
- Semi Engineering, *HBM4 Sticks With Microbumps* — [링크](https://semiengineering.com/hbm4-sticks-with-microbumps-postponing-hybrid-bonding/)
- EBN뉴스, *한미반도체 2028년 겨냥 재평가* — [링크](https://www.ebn.co.kr/news/articleView.html?idxno=1700474)
- BESI IR, *Q1'26 Results* — [링크](https://www.besi.com/investor-relations/press-releases/details/be-semiconductor-industries-nv-announces-q1-26-results/)
- TipRanks, *BESI Rides Hybrid Bonding Wave* — [링크](https://www.tipranks.com/news/company-announcements/be-semiconductor-rides-hybrid-bonding-wave-in-earnings)
- Photon Cap, *7 Bonding Equipment Companies Behind HBM4* — [링크](https://photoncap.net/p/7-bonding-equipment-companies-behind)
- TSPA Semiconductor, *Hybrid Bonding at Scale: BESI's Vision* — [링크](https://tspasemiconductor.substack.com/p/hybrid-bonding-at-scale-besis-vision)

### 메모리 사이클/HBM 가격
- Uncover Alpha, *Every Memory Cycle Ends the Same. Until It Doesn't.* — [링크](https://www.uncoveralpha.com/p/every-memory-cycle-ends-the-same)
- Luminix, *DRAM Cycle Analysis 2026* — [링크](https://www.useluminix.com/reports/industry-analysis/dram-cycle-position-analysis-peak-timing-indicators)
- Silicon Analysts, *Historical Semiconductor Market Data* — [링크](https://siliconanalysts.com/market-data)
- SemiAnalysis, *Memory Mania: Once-in-Four-Decades Shortage* — [링크](https://newsletter.semianalysis.com/p/memory-mania-how-a-once-in-four-decades)
- Avnet, *Riding the AI Supercycle: 2026 Memory & Storage Market* — [링크](https://www.avnet.com/integrated/resources/article/2026-memory-shortage-ai-supercycle/)
- TrendForce, *Samsung·SK hynix HBM3E Price Hike +20%* (2025.12) — [링크](https://www.trendforce.com/news/2025/12/24/news-samsung-sk-hynix-reportedly-plan-20-hbm3e-price-hike-for-2026-as-nvidia-h200-asic-demand-rises/)
- Silicon Analysts, *HBM Pricing* — [링크](https://siliconanalysts.com/market-data/hbm-pricing)

### CXMT/중국 메모리
- DIGITIMES, *CXMT HBM3 Timeline Slips* — [링크](https://www.digitimes.com/news/a20260421PD230/cxmt-hbm3-dram-production-2026.html)
- DIGITIMES, *CXMT Targets 12-Layer HBM by 2027* — [링크](https://www.digitimes.com/news/a20260409PD229/cxmt-hbm-production-2027-market.html)
- Tom's Hardware, *Chinese HBM3 Production Gears Up* — [링크](https://www.tomshardware.com/pc-components/dram/chinese-semiconductor-industry-gears-up-for-domestic-hbm3-production-by-the-end-of-2026-cxmt-to-produce-chips-while-naura-maxwell-and-u-preseason-design-tools-for-assembly)
- FinancialContent, *CXMT $4.2B IPO* — [링크](https://markets.financialcontent.com/stocks/article/tokenring-2026-1-23-chinas-cxmt-targets-2026-hbm3-production-with-42-billion-ipo)
- Digital Today, *China Low-Spec HBM Front Expands* — [링크](https://www.digitaltoday.co.kr/en/view/57201/china-led-low-spec-hbm-front-expands-raising-concerns-over-impact-on-korean-memory-profits)
- ChinaTalk, *Mapping China's HBM Advances* — [링크](https://www.chinatalk.media/p/mapping-chinas-hbm-advancement)

### ABF 필름/Ajinomoto
- BigGo Finance, *Ajinomoto ABF Film 95% M/S, 30% Price Hike* — [링크](https://finance.biggo.com/news/ZU2KJZ4BpwxG186NIOsE)
- TrendForce, *Ajinomoto ¥1.2B Land Buy for New Plant* (2026.05) — [링크](https://www.trendforce.com/news/2026/05/08/news-ajinomoto-ramps-chip-packaging-push-with-%C2%A51-2b-land-buy-for-new-plant-in-2032-abf-margins-top-50-on-ai-boom/)
- DIGITIMES, *Ajinomoto Raises ABF Film Prices 30%* — [링크](https://www.digitimes.com/news/a20260513PD230/ic-substrate-abf-substrate-demand-substrate-2026.html)
- Nikhs Substack, *ABF: The Material Beneath the Model* — [링크](https://nikhs.substack.com/p/abf-the-material-beneath-the-model)

### 글라스코어 기판
- FinancialContent, *Glass Substrates: New Frontier for HPC* — [링크](https://markets.financialcontent.com/wral/article/tokenring-2025-12-23-glass-substrates-the-new-frontier-for-high-performance-computing)
- TechTicker, *Glass Core Substrate Explained* — [링크](https://techticker.fyi/glass-core-substrate-explained-the-5b-packaging-tech-making-abf-obsolete/)
- TrendForce, *Intel Eyes World's First Glass Substrate Output* (2026.05) — [링크](https://www.trendforce.com/news/2026/05/26/news-intel-reportedly-eyes-worlds-first-glass-substrate-output-at-rio-rancho-offers-silicon-photonics-to-customers/)
- SDxCentral, *Intel Glass Core Substrate Before 2030* — [링크](https://www.sdxcentral.com/news/intel-announces-glass-core-substrate-expected-before-2030/)
- Photon Cap, *15 Companies in the Glass Substrate Cycle* — [링크](https://photoncap.net/p/investment-map-15-companies-in-the)
- TrendForce Insights, *Glass Substrates Breaking Through AI Packaging Bottleneck* — [링크](https://insights.trendforce.com/p/glass-substrate-development)

### ABF 기판 시장/Big 5
- DIGITIMES, *Unimicron Revenue 2026 Demand* — [링크](https://www.digitimes.com/news/a20260529PD239/unimicron-revenue-2026-demand-substrate.html)
- DIGITIMES, *Unimicron ABF Substrate AI Server Capacity* — [링크](https://www.digitimes.com/news/a20260130PD220/unimicron-abf-substrate-ai-server-market-capacity.html)
- Kantenna, *Ibiden $5B Investment AI IC Package Substrate* — [링크](https://kantenna.com/topic/ibiden-5-billion-dollar-investment-ai-ic-package-substrate)
- Nikhs Substack, *Ibiden: The Hidden Bottleneck Beneath AI* — [링크](https://nikhs.substack.com/p/ibiden-the-hidden-bottleneck-beneath)
- Semiconductor Insight, *ABF Substrate Market* — [링크](https://semiconductorinsight.com/report/abf-substrate-market/)
- Business Research Insights, *ABF Market 2026-2035* — [링크](https://www.businessresearchinsights.com/market-reports/ajinomoto-build-up-film-abf-market-122893)
- Intel Market Research, *ABF Substrate Market Outlook 2026-2032* — [링크](https://www.intelmarketresearch.com/abf-substrate-market-21855)

### 한국 기업
- 더빅데이터, *삼성전기 FC-BGA* — [링크](https://www.thebigdata.co.kr/view.php?ud=202603271001066483bbceadc3c9_23)
- 데일리머니, *삼성전기 실적 전망* — [링크](http://www.thedailymoney.com/news/articleView.html?idxno=1138174)
- 소뮤어, *한미반도체 TC본더 M/S* — [링크](https://somsap.somsap.com/2026/05/01/한미반도체-hbm-tc본더-시장-점유율-2026/)

### 기존 시리즈 참조
- `data/research_hbm_pkg_part12_overview.md` — Part 1-2 산업구조와 투자 좌표
- `data/note-ai-money-flow_20260618.md` — 투자 사고 프레임워크 (병목/해자/비대칭성)

---

## 8. 변경 이력

| 날짜 | 변경 내용 |
|------|----------|
| 2026-06-22 | 초안 작성 — 4대 테마(A: 첨단 패키징 기술 전쟁, B: 하이브리드 본딩 전환, C: 메모리 사이클과 CXMT, D: 기판과 소재) 심화 분석. 테마 간 교차 시사점 포함. 시간축별 투자 우선순위 도출 |
| 2026-10-27 | 기판 테마 D 관련 기록만(본문 불변): LG이노텍 3Q26 잠정 영업이익 948억(OPM 1.49%, 연합인포맥스 컨센 1,155억 하회) — 기판 T6 관측→도전(routing r-20261027-58). 코닝 3Q26 핵심 매출 +19%·광통신 +44%(r-20261027-91, 글라스 기판 JV 상대 Corning 참고). 배경은 wiki/companies/lg-innotek-quarterly.md·corning-quarterly.md |
| 2026-10-28 | 기판 테마 D 기록만(본문 불변): 글라스 기판 시계 — 삼성전기 콜 「28년 전면 가동 목표」·명시 수주 없음(② r-20261028-47), SKC 앱솔릭스 임베딩 제품 신뢰성 평가 중·「내년 상반기 결과 확보·인증 수율 달성 목표」(①② r-20261028-85). ABF 첨단 장비 납기 18~24개월·유니미크론 NT$509억 장비 승인(② Goldman 인용, r-20261028-20). 메모리 테마 C: CXMT HBM3E 제한 생산·수율 20~30%(② 로이터, r-20261028-66). 배경은 wiki/materials/glass-substrate-timeline.md·abf-substrate.md·memory/cxmt-progress.md |
| 2026-10-31 | 기판 테마 D 기록만(본문 불변): 인텔 3Q 콜 ① 「industry-wide shortage of advanced organic substrates for our EMIB packaging」, 업계 공급 제약 2027 내내·2028까지(r-20261031-17). Futurum ②: 인텔 기판 캐파 +40% 추가 확보, 대부분 2027 하반기 도착. 「삼성전기도 기판 부족」 발언은 ③ 미확인. 배경은 wiki/materials/abf-substrate.md |
| 2026-11-02 | 광통신 축 기록만(본문 불변): ② 마벨이 루멘텀을 전액 주식교환으로 인수 합의 — LITE 1주당 MRVL 4.5주(약 $1,132, 10/28 비영향 종가 대비 +23.9%), 기업가치 약 1,150억$, 합병 후 지분 67:33, 연 비용 시너지 10억$+, 2028년 상반기 종료(주주·규제 승인). ② 루멘텀 두 번째 NPO/CPO 주요 고객·구매약정 50억$ 초과. ② 타워세미 일본 300mm 증설 가속(r-20261102-41 → optical_interconnect_layer#T4). 배경은 wiki/optics/optical-deals-ma.md |
| 2026-11-02 | 기판 테마 기록만(본문 불변): ② TRASS 10월 잠정(메리츠 전달) PCB 수출 +54.3%·단가 +29.3%, 리드프레임 +45.5%·단가 +82.3%, 솔더볼 +101.8%, MLCC +38.5%·단가 +11.6%, 카메라모듈 −6.7%(r-20261102-43). ③ 해성디에스 3Q OP 338억(+52.7%), 패키지기판 흑자전환(r-20261102-44). ② 삼성전자 8인치 파운드리 2030년 말 전 라인 종료 통보(r-20261102-34). 배경은 wiki/industry/kr-electronics-exports-trass.md |

## 2026-11-03 덧붙임 — 마벨–루멘텀 계약 조건 · 루멘텀 FQ1 · BofA 마벨 하향 (Lead · 판단은 brain/routing)

| 항목 | 내용 | 등급 (routing) |
|---|---|---|
| 계약 조건 | 해지수수료 MRVL 58억$ · LITE 29억$, 규제 역해지 32억$(MRVL 부담), 기한 2027-11-01(규제만 남으면 2028-02-01→05-01→08-01 자동 연장), HSR 15영업일 내 신고, MRVL은 매각·라이선스·공급 약속까지 수용 의무(Burdensome Condition만 거부) | ① 8-K·EX-2.1 (r-20261103-35) |
| 중국 노출 | 10-K 배송지: MRVL 중국 29.7억$(36%), LITE 중국 9.4%+홍콩 17.2% → SAMR 승인 사실상 필요 추정 | ① / ③ 추정 (r-20261103-35) |
| 스프레드 | 11/2 종가 MRVL 171.41$ · LITE 684.40$ → 4.5주 = 771.3$, 총 스프레드 약 12.7% | ② (r-20261103-35) |
| 루멘텀 FQ1 | EPS 4.57$(컨센 4.21$) · 매출 12.6억$(컨센 12.5억$), FQ2 가이던스 실적 전 컨센 대비 매출 약 +8%·EPS 약 +22% | ② X 컨센 비교 (r-20261103-16) |
| BofA | 마벨 Buy→Neutral, 목표주가 400$→225$ — 전액 주식교환에 따른 오버행·멀티플 축소 | ② 노트 전언 (r-20261103-25) |
| 한국 공급망 | RF머트리얼즈 루멘텀향 펌프레이저 패키지 공급계약 공시 3건(4/10 73억 · 6/30 76억 · 9/28 133억, 상대 Metallife-USA) | ② 공시 목록 집계 (r-20261103-36) |

## 2026-11-11 덧붙임 — 메모리 조기 하향 (a)~(d) 입력값 · 10/16 재등급 (Lead · 판단은 brain/routing)

| 항목 | 내용 | 등급 (routing) |
|---|---|---|
| 외국인 수급 | 연합 [표] 삼성전자 11/10 순매도 449.2억 → 11/11 순매수 5,374.8억(1위), SK하이닉스 11/10 +1,069.7억 → 11/11 +1,306.3억(2위). 정규장 종가 11/11 삼성전자 206,000(+3.57%)·SK하이닉스 1,277,000(+5.36%)·코스피 5,375.36(+2.60%) | ① (r-20261111-163) |
| D램 현물 | TrendForce 11/11 DDR5 16Gb $60.233(+0.11%). DDRWatcher 46주 누계 DDR5 $60.19(−1.4% w/w)·DDR4 $46.66(−2.4% w/w, 4주 연속 하락), 계약가 최신 인쇄 9/30 | ② (r-20261111-163) |
| CXMT | 10/30 3Q 발표: 4F² 6세대 ES 검증 완료, 연말 서버용 DDR5 RDIMM 샘플 공급 계획(고객 검증 결과·수율 미공개) | ② (r-20261111-163 근거 · 위키 cxmt-progress) |
| 세트 원가 | 10/16 서울경제 제목: 메모리값 급등에 삼성 DX 갤S27 울트라 엑시노스 철회·DX FTE 20% 감축 지시(본문 미열람) | ② (r-20261111-164) |
| 서버 가격 | 10/16 한경 제목: AI DC 메모리 흡수로 일부 서버 가격 1년 만에 최대 4배 | ② (r-20261111-165) |
| 조기 하향 상태 | (a) 켜짐 · (b) 꺼짐(경계, 46주 미마감) · (c) 꺼짐 · (d) 켜짐 유지(순매수 1일, 되돌림은 2거래일 연속) → 삼성전자 부정 유지·SK하이닉스 중립 유지 | 판정 r-20261111-163 |

읽기(구조만): 수급 불 (d)는 11/12 하루가 더 순매수면 꺼지는 자리에 왔고, 현물 불 (b)는 반대로 11/13 주간 마감이 2주 연속 하락이면 켜지는 자리에 왔다. 둘이 동시에 바뀌면 켜진 조건 수는 그대로다.

## 2026-11-23 덧붙임 — 골드만 하향·씨티·JPM TIG·조기 하향 (a)~(d) (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 골드만 | 삼성전자 50만→35만·SK하이닉스 350만→200만(매수 유지). D램 부족률 2027 5.1%→2028 1.2%(CXMT 증산), 2028 범용 D램 −20%/−19%, 낸드 −20%, 2028 OP −26%/−23%. HBM 2026 600억$→2027 2,000억$→2028 2,370억$ | ② 연합 AKR20261123166100008 (r-20261123-03) |
| 씨티 | 매도 과도 — 1H27 현물 약세·2H27 반등, NVDA 금융 중단 시 D램 수요 −12%·낸드 −7% | ③ (r-20261123-04) |
| 회사 쪽 | JPM TIG 삼성·하이닉스·키옥시아 「주문 변화 없음」 · 마이크론 27년 75% 판매 · 삼성 2029 계약·2031 LTA(단독) | ②③ (r-20261123-05) |
| 수출 | 11/1~20 메모리 수출 253.1억$(+374.8% YoY·전월비 +33.8%) | ② 관세청→메리츠 (r-20261123-06) |
| 가격 | 11/23 삼성전자 17만7,500원(−3.06%)·SK하이닉스 108만5,000원(−2.52%) · 코스피 4,708.54(−3.31%) | ① 연합 |
| 트리거 | (a) 켜짐 · (b) 꺼짐(48주 11/27) · (c) 꺼짐(경계) · (d) 켜짐(6거래일, 11/23 −45,179주) | ①② (r-20261123-35) |

```mermaid
flowchart TD
GS[골드만: 2028 균형 · CXMT] --> A[(a) 켜짐]
F[외국인 6일 순매도 · 규모 급감] --> D[(d) 켜짐]
S[48주 현물 11/27] --> B[(b) ?]
T[TSMC 오더컷 없음 · JPM capex 상향] --> C[(c) 꺼짐]
A & D --> X[넷 중 둘 → 삼성전자 부정 유지]
```

읽기(구조만): 하우스는 「2027 이익, 2028 둔화」 시간축으로 모였다. 회사 쪽 말(계약 고정)은 공시가 아니다. 12월 계약가 인쇄가 다음 판정.

## 2026-11-26 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| T7 가격 경로 | TrendForce 11/25: 일부 중국 CSP가 4Q26 초부터 LTA 밖 2027 서버 D램 비트를 줄였고 북미 CSP가 즉시 흡수. 분기 계약가 상승폭은 점차 좁아져 2H27 보합 가능 — 「가격이 먼저 꺾이나」에 ⓑ쪽 입력, 반대편은 비트 수요 강세 유지 | ①-리서치 (r-20261126-04) |
| T4 NAND 분리 | NAND 계약가 1Q27 −0~5%, 2Q27부터 전 품목 하락. 2027 NAND capex +26.7%(299억$), 비트 공급 +25~30%, 유통 현물 최근 20%+ 급락 | ①-리서치 (r-20261126-04) |
| 수급 | 외국인 11/26 삼성 −971.0억·하이닉스 +3,140.9억 — 삼성전자 조기 경보 (d) 점등, 스탠스 부정 | ① (r-20261126-02) |

```mermaid
flowchart TD
  CN["중국 CSP 2027 주문 축소(4Q26 초~)"] --> NAND["NAND: 공급 +25~30% > 수요 → 1Q27부터 하락"]
  CN --> DR["D램: 비LTA 물량 이동"] --> NA["북미 CSP 흡수"] --> TIGHT["2027 타이트 유지"]
  TIGHT --> NARROW["분기 계약가 상승폭 축소 → 2H27 보합 가능"]
```

읽기(구조만): 원인은 수요 붕괴가 아니라 고객 구성 이동이다. NAND가 먼저 맞고, D램은 「상승폭 축소」 — T7의 「P→Q 국면」 서술과 같은 모양.

## 2026-11-27 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 국내 메모리 | 11/27 코스피 4,915.68(+4.34%) · 삼성전자 179,100(+4.55%)·SK하이닉스 1,110,000(+5.41%, 배당락일) · 외국인 유가증권 +1조1,298억, 삼성 +4,424억·하이닉스 +3,783억 순매수 1·2위 · 촉매 증안펀드 확대 기대(11/29~30 회의) | ① (r-20261127-01) |
| D램 현물 | DDR5 칩 48주 주간 평균 60.73달러 +0.4% w/w(MemWatcher) · TrendForce 11/27 일간 DDR5 16Gb 60.333(−0.71%)·DDR4 16Gb 76.625(−1.13%) · DDR4 6주 연속 하락 | ①② (r-20261127-02·03) |
| NAND·키옥시아 | 닛케이: 삼성·하이닉스 YMTC 낸드 적층 기술 채택 · 엔비디아–키옥시아 AI 서버 메모리 협력, SSD로 GPU 메모리 확장 시연 → 키옥시아 11/26 +14.5% | ② (r-20261127-18) |
| 하우스 | 골드만 11/22 「부족 2027년까지, 2028 상당 부분 해소」 · 메모리주 평균 기록 종가 대비 −54.5%(psinvestor ④) · 앰바렐라 다음 분기 매출 1/3+ 감소 가이던스(메모리 원가) | ②③④ (r-20261127-29) |
| 기판 | 해성디에스 CEO IR(메리츠 ③): 국내 고객 1곳 4월보다 공격적 판가 인상 확정·1곳 1Q27, LTA 요구 확대, DDR5 기판 국내 2번째·북미 신규, 1,900억 4-Layer+ 투자 · 심텍 영구 CB·BW 3,000억(다올 제목) | ③ (r-20261127-13·14) |

```mermaid
flowchart LR
  a["(a) CXMT 서버 진입 — 켜짐"] --> R{"넷 중 둘?"}
  b["(b) DDR5 칩 주간 2주 하락 — 꺼짐(48주 +0.4%)"] --> R
  c["(c) capex 컷·DC 자금 봉쇄 — 경계(아시아 DC 보류·은행 AI 대출 매각)"] --> R
  d["(d) 외국인 005930 순매도 — 리셋 1일차(11/27 +4,424억)"] --> R
  R -- "11/27: 아직 둘" --> D["삼성전자 부정 유지"]
  d -- "11/30도 순매수면" --> N["부정→중립 재검토(12/1 이벤트)"]
```

읽기(구조만): 반등의 원인이 메모리 가격이 아니라 정책 기대·배당금·숏커버라 (d) 소등은 11/30 하루에 달렸다. Lead 예측 11/30 순매수 지속 50%(증안펀드 확대 발표 시 60%). 기판 층은 판가 인상이 IR로 확인됐으나 LTA는 아직 「요구」.

## 2026-11-28 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 국내 메모리 | 11/28(토) 세션 없음 — 마지막 정규장 11/27: 삼성전자 179,100·SK하이닉스 1,110,000, 외국인 삼성 +4,424억·하이닉스 +3,783억 | ① (r-20261128-16) |
| D램 현물 | TrendForce 재조회(Last Update 11/27 18:10 GMT+8) DDR5 16Gb 60.333달러(−0.71%) 동일 · 49주 판정 12/4 | ① (r-20261128-16) |
| 중국 HBM | 화웨이, 데이터 핀 2배 밀도 자체 HBM 설계를 2027-02 학회에서 공개 예정 — 양산 시점 미공개(순살 11/27) | ② (r-20261128-14) |
| 커스텀 HBM | 구글 10세대 TPU용 맞춤형 HBM5 계획, 미디어텍이 베이스 다이·SerDes 유력 협력사(업계 소식통) | ② (r-20261128-09) |
| 대형 롱 서한 | 시추에이셔널 어웨어니스 3Q: 관심 10곳에 SK하이닉스·키옥시아·샌디스크 포함, 설계사(엔비디아·브로드컴·ASML) 신중 | ③ (r-20261128-08) |
| 포지션 | 코베이시: 나스닥100 투기 선물 6주 −17% OI(2022년 뒤 최대), 반도체 ETF 옵션 포지셔닝 5년 저점 근접 | ③ (r-20261128-07) |

```mermaid
flowchart LR
  a["(a) CXMT 서버 진입 — 켜짐"] --> R{"넷 중 둘?"}
  b["(b) DDR5 칩 주간 2주 하락 — 꺼짐"] --> R
  c["(c) capex 컷·DC 자금 봉쇄 — 경계"] --> R
  d["(d) 외국인 005930 순매도 — 리셋 1일차"] --> R
  R -- "11/28: 둘(a·d)" --> S["삼성전자 부정 유지"]
  d -- "11/30 순매수면 소등" --> N["부정→중립 재검토(12/1)"]
  H["화웨이 HBM 설계(②)"] -.별개 항목.-> a
  G["구글 HBM5 베이스 다이=미디어텍(②)"] -.가치 배분.-> M["HBM 공급사 로직 다이 몫"]
```

읽기(구조만): 화웨이 HBM은 중국 내수 대체라 비중국 HBM 수요를 직접 깎지 않는다. 구글–미디어텍 베이스 다이는 2028+ HBM 공급사의 로직 다이 몫을 줄이는 경로 — 메모리사가 「코어 다이 공급자」로 남는 시나리오. 둘 다 ② 1건.

## 2026-11-29 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 마이크론 일본 | 노사카 고타 대표(닛케이 11/28): D램 수급 2027~28년이 2026년보다 한층 빡빡, 고객은 2026년 희망 물량의 약 50%만 조달. 히로시마 신공장 장비 반입 2028 하반기. CEO 11/18 「2027년 75% 판매·2028 배정 협의 중」 — 채널의 「2027 전체 완판」은 과장 | ② (r-20261129-01) |
| BofA 2028 | 2028 글로벌 D램 매출 1,580억$(+10%), B/G +19%·ASP −8% 가정, 제조사 OPM 60~70% · 현재 D램 OPM 삼성 80%·SK하이닉스 82% · 고사양 메모리 공급충족률 60~70% | ③ 채널 요약 (r-20261129-01) |
| D램 현물 | TrendForce 11/27 DDR5 16Gb 60.333달러(−0.71%) · DDRWatcher 48주 평균 60.73달러 +0.4% · DDR4 주간 45.10달러 −1.7%(6주 연속 하락) | ①② (r-20261129-02) |
| CXMT | 4F² DDR5 RDIMM 고객 샘플 연말 목표, LTA 「협상 vs 체결」 보도 상충, 고객 퀄 결과 미공개 | ② TrendForce 11/12·VLSI (r-20261129-02) |
| 신용 | 오라클 5년 CDS 356bp 기록, 알파벳·스페이스X·코어위브 기록, 소프트뱅크 501bp(로이터 11/25) | ② (r-20261129-04) |

```mermaid
flowchart LR
  S["공급사: 2027~28 더 빡빡<br/>충족률 50%(②)"] --> T1["T1 LTA 배정 권력 유지"]
  S --> T2{"정점 2027?"}
  G["골드만: 2028 상당 해소(②③)"] --> T2
  P["DDR5 현물 보합·DDR4 6주 하락"] --> T2
  C["AI 신용 CDS 기록(②)"] --> c["(c) 경계 강도↑ — 미점등"]
  c --> H{"(a)와 겹치면"}
  H -- "점등" --> X["SK하이닉스 중립→부정 검토"]
```

읽기(구조만): 공급사 발언과 가격(보합)이 아직 같은 쪽이다. 정점 논쟁을 끝내는 것은 발언이 아니라 49·50주 현물과 마이크론 F1Q27의 2028 배정 숫자다. (c)는 신용 할인이 하이퍼스케일러 본체까지 왔지만 capex 컷 공시가 없어 미점등.

## 2026-11-30 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| D램 현물 | TrendForce 11/30 DDR5 16Gb 60.00달러(−0.55%, 49주 첫날 · 48주 평균 60.73 대비 −1.2%) · DDR4 16Gb 76.125달러(−0.65%) | ① (r-20261130-05) |
| 모듈 현물 | DDR5 RDIMM 32GB 주간 1,645달러 −11.8%, 고점 대비 −33% — TrendForce 표 갱신일 표기 11/23 vs 채널 「11/30 집계」 불일치 | ①② (r-20261130-05) |
| 외국인 수급 | 11/30 외국인 SK하이닉스 +13,805억·삼성전자 +9,500.1억, 유가증권 +2조8,791억(8/14 이후 최대). 삼성전자 11/27·11/30 2거래일 연속 순매수 | ① (r-20261130-01·03) |
| 스탠스 | 삼성전자 부정→중립(j-20261130-01) — 경보 (d) 소등, 켜진 불 (a) 하나. SK하이닉스 중립 유지 | 판정 (r-20261130-02) |
| 아셴브레너 서한 | 사전학습 비중 67%→7%, RL 4%→55% · GW당 HBM·D램 지출 2026 67억$→2027E 100억$ · 2027 AI가 3사 D램 웨이퍼 약 75% | ③ 채널 요약 (r-20261130-06) |
| 프로브카드 | 글로벌 시장 2026 약 39억$ → 2031 57.4억$(CAGR 8%), 국내 메모리 2사 발주 약 1.5조 — HBM 스택 단위 검사가 P·Q 동시 | ③ 메리츠 피엠티 탐방 (r-20261130-13) |

```mermaid
flowchart LR
  F["외국인 11/27·11/30<br/>2거래일 순매수(①)"] --> d["(d) 소등"]
  d --> S["삼성 부정→중립"]
  a["(a) CXMT 서버 RDIMM 켜짐"] --> S
  M["모듈 RDIMM −11.8%(②)"] --> b{"49주 DDR5 칩 주간 평균"}
  C["칩 일간 60.00 −0.55%(①)"] --> b
  b -- "하락(12/4)" --> b1["(b) 1주차"]
  b1 -- "50주도 하락" --> N["(a)+(b) → 다시 부정"]
  b -- "상승" --> K["중립 유지"]
```

읽기(구조만): 같은 날 수급(외국인 매수)과 가격(모듈·칩 현물 약세)이 반대로 움직였다. 중립 복귀는 수급 경로의 결론이고, 다음 판정은 12/4 49주 칩 주간 평균이다.

| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 11월 계약가(추가) | PC D램 DDR4 8Gb 28달러 +1.8%(8개월 연속·둔화) · 낸드 MLC 128Gb 28.2달러 −8.0%(23개월 만 첫 하락) · 소비자용 D램 보합 · 10월 반도체 재고 +32.9% YoY | ①② DRAMeXchange·통계청 (r-20261130-20) |

읽기(구조만, 추가): 범용 D램은 오르되 둔화, 낸드는 먼저 꺾였다 — memory_cycle T4(낸드 분리)·T7(Q국면 가격) 방향. 서버 D램 계약가가 빈칸이라 T1은 유지.

## 2026-12-01 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 11월 수출 | 반도체 629.8억$(+264.9%) 역대 최대 · 메모리 고정가 DDR5 16Gb 50.0→51.0$(+2.0%) · NAND 128Gb 30.6→28.2$(−7.8%) | ① 산업부 11월 수출입동향 (r-20261201-01) |
| TRASS 11월 | D램 수출 218.0억$(+21.4% MoM)·단가 97,815$/kg(+22.4% MoM) · D램 모듈 단가 60,386$/kg(−0.2% MoM) | ③ 메리츠 가공(TRASS) (r-20261201-01) |
| 현물 12/1 | DDR5 16Gb 59.433$(−0.95%) · 49주 2일 평균 59.72$ vs 48주 60.73$ | ① TrendForce (r-20261201-03) |
| 수급 12/1 | 외국인 삼성전자 +5,932.9억(3거래일 연속)·SK하이닉스 +1,464.9억(4거래일) · 종가 193,200원·1,260,000원(장중 상승 대부분 반납) | ① 연합 [표] (r-20261201-02) |
| 스탠스 | 삼성전자·SK하이닉스 중립 유지 — 조기 하향 넷 중 (a)만 켜짐, (b) 49주 경계 | 판정 r-20261201-03 (장부 행 없음) |

```mermaid
flowchart LR
  X["11월 고정가 D램 +2.0%"] --> T1["T1 하방 고정 유지"]
  N["11월 NAND 고정가 −7.8%"] --> T4["T4 NAND 분리 확인"]
  M["D램 모듈 단가 −0.2% MoM · 현물 칩 49주 하락 진행"] --> B["(b) 경계 → 12/4·12/11 주간 평균"]
  F["외국인 3거래일 순매수"] --> D["(d) 꺼짐"]
```

읽기(구조만): 계약 단가(수출 통계)는 아직 오르는데 모듈·현물이 먼저 멈췄다. 12/4(49주)·12/11(50주) 칩 주간 평균이 (b)를 정한다.

## 2026-12-02 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 현물 12/2 | DDR5 16Gb 59.00$(−0.73%) · 49주 3일 평균 59.48$ vs 48주 60.73$(−2.1%) | ① TrendForce (r-20261202-02) |
| 수급 12/2 | 외국인 SK하이닉스 +3,613.2억(5거래일)·삼성전자 +2,413.6억(4거래일, 강도 사흘째 둔화) · 종가 195,500원·1,291,000원(장중 상승 절반 이상 반납) | ① 연합 [표] (r-20261202-01) |
| 공급사 발언 | 마이크론 CEO 「계약가 하한 마진 > 과거 피크 마진」(UBS) | ② X 인용 (r-20261202-03) |
| 수요 경로 리스크 | 닛케이: 수출통제 준수 점검으로 대만 ODM 엔비디아 서버 출하 정지(채널: 최소 8주) | ② (r-20261202-05) |
| 스탠스 | 삼성전자·SK하이닉스 중립 유지 — (a)만 켜짐, (b) 49주 1주차 확실시·2주 미충족, (c) 꺼짐(출하 정지 경계), (d) 꺼짐 | 판정 r-20261202-02 (장부 행 없음) |

```mermaid
flowchart LR
  S["현물 칩 49주 사흘 하락 59.48$"] --> B["(b) 1주차 → 12/11 50주가 점등 여부"]
  F["외국인 4~5거래일 순매수(강도 둔화)"] --> D["(d) 꺼짐"]
  N["NVDA 서버 출하 정지 ②"] --> H["HBM 인수 일정 지연 경로"]
  H -. "(c) 정의 밖 · 경계" .-> C["(c) capex 컷·조달 차단"]
  M["MU: 하한 마진 > 과거 피크"] --> T1["T1 하방 고정 ⓐ"]
```

읽기(구조만): 수급(외국인)과 현물(칩)이 반대로 간다. 새 변수는 수요 쪽 — 출하 정지가 확인되면 (b)·(c)가 같은 원인으로 동시에 켜질 수 있다.

## 2026-12-03 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 현물 12/3 | DDR5 16Gb 58.30$(−1.19%) · 49주 4일 평균 59.18$ vs 48주 60.73$(−2.55%) — 12/4 마감 1주차 하락 확실 | ① TrendForce (r-20261203-27) |
| 수급 12/3 | 외국인 삼성전자 +3,033억(5거래일·1위)·SK하이닉스 −297억(순매도 2위) · 종가 201,000원(+2.81%)·1,337,000원(+3.56%) · 전날 SOX −2.59% | ① 연합 [표] (r-20261203-26) |
| 추론 메모리 구성 | 아마존 Trainium3SR = Trainium3 + SRAM 기반 칩 결합(추론 속도·전력 효율) | ① aboutamazon (r-20261203-32) |
| 대역폭 병목 | 테슬라 AI4.5 칩 메모리 대역폭 문제로 개발 중단 보도 | ② 채널 (r-20261203-32) |
| 스탠스 | 삼성전자·SK하이닉스 중립 유지 — (a)만 켜짐, (b) 49주 1주차 확실·2주 미충족, (c) 꺼짐(메타–크럭스 TPU·구글 170억$ DC·미 DC 건설 연율 1,052억$), (d) 꺼짐 | 판정 r-20261203-27 (장부 행 없음) |

```mermaid
flowchart LR
  S["현물 49주 4일 59.18$ (−2.55%)"] --> B["(b) 1주차 확실 → 12/11 50주가 점등 여부"]
  F["외국인 삼성전자 +3,033억 · 하이닉스 −297억"] --> D["(d) 꺼짐"]
  T["Trainium3SR: Trainium3 + SRAM 칩"] --> P["추론 디코드 분리 → HBM 프리미엄 희석 경로 (하이닉스 T4)"]
  Q["테슬라 AI4.5 대역폭 문제 중단 ②"] --> V["대역폭이 설계 병목 (수혜 경로)"]
  C["메타–크럭스 TPU 375MW · DC 건설 사상 최고"] --> C2["(c) 꺼짐"]
```

읽기(구조만): 수급은 하이닉스에서 삼성으로 하루 만에 되돌아갔고, 현물은 49주 내내 내렸다. 메모리 수요 쪽에서는 같은 날 두 방향이 나왔다. 대역폭 부족이 칩 설계를 멈출 만큼 메모리가 병목이라는 신호가 있었고, 추론 디코드를 SRAM으로 떼어 내는 설계도 나왔다.

## 2026-12-06 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| NAND 분리 | 마이크론 메로트라(12/1 UBS): 스마트폰용 낸드 사실상 철수·DC SSD로 캐파 전환, 스마트폰용 D램은 유지 | ② (r-20261206-03, T4 ⓐ) |
| 가격 | 주간 MU +12.39% · SNDK +20.03% · 12/4 SMH −6.05% · MU 727.08$(−4.47%) | ①② (r-20261206-03·05) |
| 경보 상태(12/6) | (a) 켜짐 · (b) 49주 하락 1주차 → 50주 12/11 판정 · (c) 꺼짐(S&P 하이퍼스케일러 2026~30 지출 5.8조$로 상향, MSFT 2Q capex 500억$+) · (d) 12/4 1일차 → 12/7 판정 | ①② (r-20261206-18) |

```mermaid
flowchart LR
  A["(a) CXMT 켜짐"] --> S{"켜짐 2개?"}
  D["(d) 12/7 외국인 삼성전자 순매도?"] --> S
  B["(b) 12/11 50주 현물 하락?"] --> S
  O["오픈AI 매출 미달 WSJ ②"] -. "약정 연기 보도 시" .-> C["(c) capex 컷·자금 차단"]
  C --> S
  S -- "예" --> N["삼성전자 중립→부정 (장부 행)"]
  S -- "아니오" --> K["중립 유지"]
```

읽기(구조만): 오픈AI 미달은 수요(capex) 축이 아니라 약정 이행(자금) 축의 위험이다 — (c)가 켜질 첫 경로는 2,500억$(Azure)·7,500억$(컴퓨트) 약정의 연기 보도다.

## 2026-12-04 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 현물 | DDR5 16Gb 12/4 57.833$(−0.80%) · 49주 평균 58.913$(48주 60.73$ 대비 −2.99%) — (b) 1주차 점등 · 11월 계약가 DDR4 16Gb +3.85% | ① TrendForce (r-20261204-10·11) |
| 수급 | 12/4 코스피 −5.01% · 외국인 SK하이닉스 −7,769.7억·삼성전자 −2,246.9억 — (d) 1일차 | ① 연합 표 (r-20261204-09) |
| 셀사이드 | 골드만 마이크론 Buy(TP 1,100$) — 타이트 2027까지·2028 수요 리스크·향후 18개월 출력 대폭 증가 | ② CNBC (r-20261204-12) |
| NAND LTA | 샌디스크: 하이퍼스케일러 3사 LTA가 FY27 출력 약 절반·다음 해 약 2/3, 바닥가 GM 약 80% | ② 회사 발언 (r-20261204-12) |
| 수요 쪽 | 오픈AI 연환산 매출 500억$ 정체(내부 목표 −20%) — (c) 정의 밖, 경계 | ② WSJ (r-20261204-14) |
| 판정 | 스탠스 불변(삼성전자·SK하이닉스 중립) · 12/7 외국인 2일차·12/11 50주 마감이 판정점 | r-20261204-10 |

```mermaid
flowchart LR
  S["현물 49주 −2.99% ①"] --> B["(b) 1주차"]
  F["외국인 삼성전자 −2,247억 ①"] --> D["(d) 1일차"]
  C["계약가 +3.85% · LTA 바닥가 ②"] -. "반대편" .-> B
  O["오픈AI 매출 정체 ②"] -. "(c) 경계" .-> X["capex 컷·조달 차단"]
  B --> J{"12/7 · 12/11"}
  D --> J
  J --> R["둘 충족 시 조기 하향"]
```

읽기(구조만): 현물(b)과 수급(d)이 같은 날 1단계씩 켜졌다. 계약가와 LTA 바닥가는 반대 방향 증거다. 판정은 두 날짜에서 난다. 오픈AI 매출은 (c)의 정의(capex 컷·조달 차단) 밖에 있다.

## 2026-12-05 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 구매자 확대 | AWS가 트레이니엄4(2H27)용 HBM4·HBM4E를 삼성전자·SK하이닉스와 공동 개발, 엔비디아 NVHBM 첫 파트너로 AWS 거론 | ② 채널 (r-20261205-03) |
| 낸드 공급 | 솔리다임 뉴욕 낸드 팹 계획 철회(주지사실 확인) — 미국 내 낸드 증설 하나 제거 | ② 레피니티브 (r-20261205-04) |
| 낸드 수요 | 미니맥스 M4가 KV 캐시를 HBM에서 SSD로 이전(MFlashKV) — 크기 없음 | ② (r-20261205-10) |
| 베타 | 엔비디아 NT 10-Q(ICFR 중대한 취약점, 12/9 연장) — 12/4 NVDA −7.8% | ① SEC (r-20261205-01) |
| 경보 | (a) 켜짐 · (b) 49주 −2.99% 1주차 · (c) 꺼짐(테라울프 HY 50억$ 추진 = 조달 창 열림) · (d) 12/4 1일차 → 스탠스 불변, 12/7·12/11 판정 | r-20261205-06·17 |

```mermaid
flowchart LR
  A["AWS HBM4/4E 삼성·하이닉스 ②"] --> B["구매자: NVDA 경유 → 하이퍼스케일러 직접"]
  B --> C["2028+ 협상력 메모리 쪽(주장 ③)"]
  S["솔리다임 NY 철회 ②"] --> N["낸드 공급 규율"]
  M["M4 KV캐시 SSD ②"] --> N
  V["NVDA NT 10-Q ①"] -. "단기 베타" .-> K["삼성·하이닉스 12/7"]
```

읽기(구조만): 이번 주 재료는 2027 판가가 아니라 2028+ 구매 구조와 낸드 쪽에 몰렸다. 단기 가격은 엔비디아 10-Q(12/9)와 경보 (b)·(d)의 판정일이 정한다.

## 2026-12-07 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| (d) 수급 | 외국인 삼성전자 12/4 −2,246.9억 → 12/7 −1,469.0억(77.1만주) 정규장 2거래일 연속 순매도 · 하이닉스 12/7 −3,415.2억(1위) | ① 연합 [표] KRX (r-20261207-07) |
| (b) 현물 | DDR5 16Gb 칩 12/7 57.10$(−1.27%) — 50주 1일차가 49주 평균 58.913$ 아래 · RDIMM 32GB 현물 3주 연속 하락(1,645→1,365$, 고점 대비 −37.5%) | ① TrendForce · ② 채널 (r-20261207-06) |
| 종가 | 삼성전자 185,500원(−1.75%) · SK하이닉스 1,234,000원(−1.52%) | ① (r-20261207-07) |
| 스탠스 | 삼성전자 중립→부정(장부 j-20261207-01) · SK하이닉스 중립 유지, 12/11 (b) 판정 | 판단 (r-20261207-07) |

```mermaid
flowchart LR
  A["(a) CXMT 켜짐"] --> S{"켜짐 2개"}
  D["(d) 외국인 삼성 2일 순매도 ✔"] --> S
  S --> N["삼성전자 중립→부정 (j-20261207-01)"]
  B["(b) 50주 1일 57.10$ < 58.913$"] -- "12/11 마감" --> H{"(a)+(b)?"}
  H -- "예" --> K["SK하이닉스 부정 검토"]
  C["(c) capex 컷 — 꺼짐<br/>AWS 구축 30→12개월"] -.-> H
```

읽기(구조만): 계약가(+3.85%)와 현물(−3%대)의 괴리가 커진다. 경보 정의상 남은 변수는 수급과 현물 — FOMC(12/10 KST) 뒤 외국인 흐름과 12/11 현물 마감이 다음 두 판정점.

## 2026-12-08 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| (d) 수급 | 외국인 삼성전자 12/4 −2,246.9억 → 12/7 −1,469.0억 → 12/8 −1,906.0억(104.6만주) 3거래일 연속 · 하이닉스 12/8 −4,966.3억(1위) | ① 연합 [표] KRX (r-20261208-11) |
| (b) 현물 | DDR5 16Gb 칩 12/8 56.50$(−1.05%) — 50주 누적 평균 56.80$ < 49주 58.913$(−3.59%), 12/11 마감 | ① TrendForce (r-20261208-11) |
| (a) CXMT | 11월 HBM3E 양산·초기 수율 40%(하이닉스 70%), 2Q27 50~70% 거론 · EUV 없는 4F² W2W 본딩(밀도 +10%) | ② SK증권 요약 (r-20261208-12) |
| (c) 자금 | 코어위브 95억$+ 조달(30억$ 지분 @60$·DDTL 4.5 43억$ SOFR+300) — 차단의 반대 증거 | ① IR (r-20261208-19) |
| 판가·정점 | 삼성 4Q D램 +20%(②) · 메리츠 「Prolonged Upcycle」 1Q27 모바일 급등(③) vs 번스타인 낸드 6개월·D램 12개월 내 고점(②) | r-20261208-13 |
| 낸드 기술 | 중국 3D 낸드 본딩 수출통제 초안 — 삼성 400단·SK V10 포함 가능, YMTC 특허 라이선스도 기술 수출 | ② (r-20261208-14) |
| 종가 | 삼성전자 187,000원(+0.81%) · SK하이닉스 1,270,000원(+2.92%, 자사주 일 70만주·75.4% 체결) | ① (r-20261208-11) |
| 스탠스 | 삼성전자 부정 유지 · SK하이닉스 중립 유지, 12/11 (b) 점등 시 부정(사전 약속) | 판단 (r-20261208-11) |

```mermaid
flowchart LR
  A["(a) CXMT 켜짐<br/>+HBM3E 수율 40%"] --> S{"켜짐 2개"}
  D["(d) 외국인 삼성 3일 순매도"] --> S
  S --> N["삼성전자 부정 유지"]
  B["(b) 50주 누적 56.80$ < 58.913$"] -- "12/11 마감" --> H{"(a)+(b)?"}
  H -- "예(Lead 80%)" --> K["SK하이닉스 중립→부정"]
  C["(c) 꺼짐<br/>코어위브 95억$ 조달"] -.-> H
```

## 2026-12-09 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| (d) 수급 | 외국인 삼성전자 12/4 −2,246.9억 → 12/7 −1,469.0억 → 12/8 −1,906.0억 → 12/9 −1,282억 = 4거래일 연속 · 하이닉스 12/9 −6,293억(1위) · 코스피 외국인 4일 누적 약 −3.5조 | ① 연합·머니투데이 KRX (r-20261209-01) |
| (b) 현물 | DDR5 16Gb 칩 12/9 56.167$(−0.59%) — 50주 3일 누적 평균 56.589$ < 49주 58.913$(−3.94%). 남은 이틀 평균 62.40$ 넘어야 리셋 | ① TrendForce (r-20261209-01) |
| (c) 자금 | 블랙스톤·코튜 람다 라운드 철회 · 엔스케일 애니스케일 16.5억$ 인수 철회 · 네오클라우드 IPO 5곳 보류 vs 코어위브 95억$ 조달(12/7 ①)·하이퍼스케일러 capex 삭감 없음 → 경계 상향·미점등 | ② (r-20261209-05) |
| 2027~28 경로 | TrendForce 기본: 계약가 상승폭 2027 분기마다 축소·2H27 보합·1Q28 하락 / 약세: 네오클라우드 축소·서버 재고 조정 시 4Q27 하락 | ③ 보도자료 11/27 (r-20261209-02) |
| 낸드 | 스티펠 마이크론 TP 1,500→1,000$ — 낸드 계약가 하락 전환 우려·모바일/중국 CSP 약화, D램 부족은 지속 vs 넷앱 「DC 낸드 부족 지속」 | ②③ (r-20261209-03) |
| 공급측 | KLA 2027 WFE 약 +30%·2,000억$+, 고객 2028 인도 논의 — 1Q28 하락 시나리오의 공급 증가 근거와 같은 사건 | ② (r-20261209-16) |
| 종가 | 삼성전자 182,400원(−2.46%) · SK하이닉스 1,229,000원(−3.23%) | ① (r-20261209-01) |
| 스탠스 | 삼성전자 부정 유지 · SK하이닉스 중립 유지, 12/11 (b) 점등 시 부정(사전 약속, Lead 95%). (c) 점등 조건: 람다 라운드 무산·앤트로픽 430억$ 취소 행사·하이퍼스케일러 capex 하향 | 판단 (r-20261209-01) |

```mermaid
flowchart LR
  A["(a) CXMT 켜짐"] --> S{"켜짐 2개"}
  D["(d) 외국인 삼성 4일 순매도"] --> S
  S --> N["삼성전자 부정 유지"]
  B["(b) 50주 3일 평균 56.589$ < 58.913$"] -- "12/11 마감" --> H{"(a)+(b)?"}
  H -- "예(Lead 95%)" --> K["SK하이닉스 중립→부정"]
  C["(c) 경계 상향<br/>람다·엔스케일 조달 철회<br/>vs 코어위브 조달"] -.->|"점등 조건 3개"| H
  TF["TrendForce 약세 시나리오<br/>네오클라우드 축소 → 서버 재고 조정"] -.-> C
```

## 2026-12-10 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| (b) 현물 | DDR5 16Gb 칩 12/10 55.833$(−0.60%) — 50주 4일 평균 56.400$ < 49주 58.913$(−4.27%). 12/11 하루 평균 68.965$ 이상이어야 리셋 → 일중 고가 70$ 수준이라 산술 확정 | ① TrendForce (r-20261210-01) |
| (d) 수급 | 외국인 삼성전자 12/10 +629.9억 순매수 — 4거래일 연속 매도 끊김(1일차). SK하이닉스 −4,275.4억(순매도 1위). 코스피 외국인 −4,568억 5거래일 연속 | ① 연합 KRX (r-20261210-01) |
| 스탠스 | SK하이닉스 중립→부정(j-20261210-01, (a)+(b)) · 삼성전자 부정 유지((a)+(b), (d) 1일 끊김) | 판단 (r-20261210-01) |
| 반대편 | 마이크론 +11.1%(CHIPS 자사주 제한 만료, 351.6억$) · 삼성증권 「다운턴은 짧고 약함, 1GW당 메모리 예산 69→81억$」 · 브로드컴 메모리 선급(방송) | ②③ (r-20261210-04·10) |
| NAND | 512Gb TLC 웨이퍼 11/30 12.659$(−8.18%) ① · 12/7 10.07$(−20%/주) ② 미대조 — DRAM 칩보다 빠른 낙폭 | ①② (r-20261210-02) |
| MLCC | 삼성전기·무라타 AI향 재배분 → 범용 MLCC 부족, 삼화콘덴서 판가 일부 +100% 초과, 4Q26E MLCC 매출 430억(+27.9%) | ③ 메리츠 (r-20261210-13) |
| 종가 | 삼성전자 186,900원(+2.47%) · SK하이닉스 1,268,000원(+3.17%) | ① (r-20261210-01) |

```mermaid
flowchart LR
  A["(a) CXMT 켜짐"] --> S{"켜짐 2개?"}
  B["(b) 50주 4일 평균 56.400$<br/>12/11 68.965$ 필요 → 확정"] --> S
  D["(d) 외국인 삼성 +629.9억<br/>연속 매도 끊김"] -.->|"2일 연속 매수 시 소등"| S
  S --> K["SK하이닉스 중립→부정<br/>j-20261210-01"]
  S --> N["삼성전자 부정 유지"]
  BB["마이크론 자사주·SK하이닉스 자사주(83.2%)"] -.->|"반대편: 가격 지지"| K
  E["SK하이닉스 자사주 종료(다음 주 ②)"] -->|"지지 소멸"| K

## 2026-12-11 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| (b) 현물 | DDR5 16Gb 칩 12/11 54.833$(−1.79%) — 50주 확정 평균 56.087$ < 49주 58.913$(−4.80%). 주간 2주 연속 하락, 리셋 실패 | ① TrendForce (r-20261211-01) |
| (c) 자금 | 엔스케일 모나크(앤트로픽 1단계 최대 446억$) 공사 단계 중단 — 「전체 조달 미확보」 성명. 엔비디아 10-Q 「네오클라우드 조달 지연」·CSA 320억$ | ① 회사 성명·10-Q (r-20261211-02) |
| (d) 수급 | 외국인 삼성전자 −9,261.5억(522.8만주)·SK하이닉스 −9,371.1억 — 삼성 순매도 재개(12/10 +629.9억 하루) | ① 연합 KRX (r-20261211-01) |
| 스탠스 | 4개 경보 모두 점등 — SK하이닉스 부정(j-20261210-01)·삼성전자 부정(j-20261207-01) 유지, 장부 새 행 없음 | 판단 (r-20261211-01) |
| 반대편 | 11월 계약가 DDR4 16Gb +3.85% 플러스 유지 · 브로드컴 +2.0%(AI 가이던스 상향) | ①② |
| 종가 | 삼성전자 175,900원(−5.89%) · SK하이닉스 1,165,000원(−8.12%) · 코스피 5,064.32(−5.36%) | ① |
| TrendForce 서술 | PC OEM 2027 주문 축소·다운그레이드, 공급은 서버로 전환, 「CSP 자금 조달·부족 이슈」 리스크 | ① (dram_spot 페이지) |

```mermaid
flowchart LR
  A["(a) CXMT 켜짐"] --> S{"4개 점등"}
  B["(b) 50주 56.087$ < 49주 58.913$<br/>2주 연속 하락 확정"] --> S
  C["(c) 엔스케일 조달 미확보<br/>공사 중단(①)"] --> S
  D["(d) 외국인 삼성 −9,261.5억"] --> S
  S --> H["SK하이닉스 부정 유지"]
  S --> N["삼성전자 부정 유지"]
  C -.->|"1Q27 계약 협상력 고객 쪽"| K["계약가 리스크"]
  CP["11월 계약가 +3.85%"] -.->|"반대편"| K
  MU["마이크론 FQ1 12/17"] -->|"가이던스로 판정"| K
```

## 2026-12-12 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 수출(계약 경로) | 관세청 12/1~10 반도체 181.23억$(+243.8%, 1~10일 역대 최대)·전체의 48.1%. 일평균 약 18.1억$로 11월(약 21억$)보다 낮음 | ① 관세청·연합 / ② vlsi.kr 계산 (r-20261212-05) |
| D램 단가 | TRASS 1~10일 D램 수출 71.76억$(+7.7% MoM)·단가 134,529$/kg(+43.8% MoM), D램 모듈 단가 −5.7% MoM | ② 메리츠 (r-20261212-05) |
| 셀사이드 | 골드만: 2027 AI capex 1.3조$·2028 2.0조$, WFE 2026~28 1,550/2,180/2,810억$, 메모리 긴축 2027 지속, 마이크론 매수 상향 | ③ (r-20261212-06) |
| 기판·MLCC | 대만 서버 ODM 11월 사상 최고, Tripod(모듈 PCB) +30.7% MoM, Unimicron 2027 capex +50%, Walsin 범용 MLCC 최대 +93% | ② 메리츠 (r-20261212-07) |
| 이벤트 판정 | D램 현물 50주 56.087$ < 49주 58.913$ — 사전 약속 조건 충족으로 종료 | ① TrendForce (r-20261212-12) |
| 스탠스 | SK하이닉스·삼성전자 부정 유지(장부 새 행 없음). 다음 판정 12/18 마이크론 FQ1 | 판단 (r-20261212-33) |
| 반대편 | 마이크론 12/11 756.75$(+6.6%)·SMH +3.3% | ① 네이버 |

```mermaid
flowchart LR
  SP["현물 2주 하락<br/>(b) 점등"] --> N["부정 유지"]
  EX["수출 단가 D램 +43.8% MoM(②)"] -.->|"반대편: 계약가 상승 가능성"| CT{"12월 계약가 인쇄"}
  GS["골드만 2027 긴축(③)"] -.-> CT
  CT -->|"상승 + 1월 현물 회복"| R["중립 재검토"]
  MU["마이크론 FQ1 12/18"] --> CT
  MOD["D램 모듈 단가 −5.7%"] -.->|"모듈 층 둔화"| N
```

## 2026-12-13 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| HBM 점유(매출) | 3Q26 SK하이닉스 44%(전년 56%) · 삼성전자 35%(전년 23%) · 마이크론 21%(전년 21%). 삼성 1Q 21% → 2Q 31% → 3Q 35%. 3Q부터 3사 모두 HBM4 매출 | ② 카운터포인트(조선 12/13) (r-20261213-01) |
| 차세대 D램 | IEDM 2026: 삼성 셀 16단 수직 적층(VS-DRAM) 실물 검증 · SK하이닉스 커패시터리스 4F² 수직 게이트(85℃ 170초 유지) | ② 아주경제 (r-20261213-01) |
| 현물(경보 b) | DDR5 칩 주평균 11/30주 −2.8% · 12/7주 −4.9%(56.15$, 조정 5주째) · 모듈 −0.1% · 계약 리셋 10/30 이후 없음 | ② MemWatcher·vlsi.kr / ① DRAMeXchange 12/11 54.833$ (r-20261213-08) |
| CXMT(경보 a) | 32Gb DDR5 양산(12/2 보도) · 4F² 서버 RDIMM 연내 목표 — 고객 퀄 보도 없음 | ② (r-20261213-08) |
| 수급(경보 d) | 네이버 외국인 삼성 12/10 +25.7만주 → 12/11 −506.7만주(순매수 리셋 뒤 1일차). 금액 CONFLICT: −9,261.5억(r-20261211-01) vs −8,986억(TV조선) | ①② (r-20261213-08) |
| 스탠스 | SK하이닉스·삼성전자 부정 유지(장부 새 행 없음). 다음 판정 12/14 외국인 · 12/18 마이크론 FQ1 | 판단 (r-20261213-08) |

```mermaid
flowchart LR
  SH["삼성 HBM 점유 35%(②)"] -.->|"반대편: 상대 우위"| SS["삼성전자 부정"]
  SP["현물 2주 연속 하락 (b)"] --> SS
  SP --> SK["SK하이닉스 부정"]
  CX["CXMT 32Gb·4F² (a)"] --> SK
  FL{"12/14 외국인 순매도?"} -->|"예 60%"| D["(d) 2일 충족"]
  FL -->|"2일 순매수"| RV["부정→중립 재검토"]
  MU["마이크론 FQ1 12/18"] --> RV
```

## 2026-12-14 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 경보 (d) | 외국인 삼성전자 12/11 −506.7만주 · 12/14 −538.9만주 — 정규장 2거래일 연속 순매도(정의상 충족). 보유율 45.86% → 45.77% | ① 네이버 trend (r-20261214-13) |
| 반대편 수급 | SK하이닉스 12/14 외국인 +9.0만주 · 종가 1,187,000(+22,000) — 자사주 매입 종료 12/18 전 | ① 네이버 trend (r-20261214-13) |
| 경보 (b) | DDR5 16Gb 현물 12/14 세션 평균 54.000$(−1.52%) — 12/11 54.833$ 아래 | ① DRAMeXchange 18:10 GMT+8 (r-20261214-02·13) |
| 세트 가격 | AI 수요로 컴퓨터 가격 상승폭 사상 최고(수치 미기재) — 원가 전가는 진행, 현물은 반대 | ② FT 전재 (r-20261214-02) |
| 애플 2027 | 아이폰 20주년 역대 최대 라인업(18·18e 3월 · 20 프로 가을 · 글래스 · M7) — 모바일 D램 물량 상방 재료 | ② 블룸버그 거먼 (r-20261214-05) |
| 장부 | 삼성전자·SK하이닉스 부정 유지(새 행 없음) — 경보 넷 중 셋 켜짐 + (c) 부분. 12/13 예측 「외국인 순매도 지속 60%」 적중 | 판단 (r-20261214-13) |

```mermaid
flowchart LR
  A["(a) CXMT 서버 RDIMM 목표"] --> NEG["메모리 부정 유지"]
  B["(b) 현물 54.000$"] --> NEG
  D["(d) 외국인 2일 순매도"] --> NEG
  BOJ["BoJ 인상 12/19?"] -.->|"자금 축일 수 있음"| D
  MU["마이크론 FQ2 가이드 12/18"] -->|"ASP 두 자릿수 + 계약가 상승 + 현물 58.9$ 회복"| RV["부정→중립 재검토"]
  FB["외국인 2일 순매수"] --> RV
```

## 2026-12-15 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 경보 (d) | 외국인 삼성전자 12/15 −7,881.3억원(459.6만주) — 12/11·12/14·12/15 3거래일 연속 순매도. SK하이닉스 −8,504.0억원(74.4만주) | ① 연합 [표] AKR20261215142900008 (r-20261215-19) |
| 종가 | 삼성전자 172,000원(−1.83%) · SK하이닉스 1,150,000원(−3.12%) · 코스피 5,010.04(−2.36%) | ① KRX via 뉴시스 (r-20261215-19) |
| 12월 누적 | 12/1~12/15 외국인 삼성전자 −2조1,661억 · SK하이닉스 −4조183억. 하이닉스는 기타법인(자사주) 9조5,219억 순매수가 흡수 | ② 뉴시스 (r-20261215-19) |
| 경보 (b) | DDR5 16Gb 현물 12/15 세션 평균 53.200$(−1.48%) — 12/11 54.833$ → 12/14 54.000$ → 53.200$ | ① DRAMeXchange 18:10 GMT+8 (r-20261215-19) |
| 고정가 | D램 고정가 상승률 1%대 둔화, 낸드 고정가 하락 전환. 스마트폰 출하 2026 −14% · 2027 −12.6%(9억5,300만 대) 전망, 스마트폰 메모리 비용 YoY +300% | ③ 압권 권순우 12/15 (r-20261215-19) |
| 경보 (c) | 오라클 FY27 capex 900억~950억$ 유지 · 선수금/벤더 파이낸싱 1,100억$+ — 삭감 아님, (c) 약화 | ① 오라클 보도자료 (r-20261215-01) |
| HBM 탑재량 | 구글 TPU v10i(2029 1Q) HBM4E 512GB 보도 | ② (r-20261215-10) |
| 장부 | 삼성전자·SK하이닉스 부정 유지(새 행 없음). 마이크론 FQ2 D램 ASP 상승 가이드 확률 60%(12/14 65%) | 판단 (r-20261215-19) |

```mermaid
flowchart LR
  A["(a) CXMT 서버 RDIMM"] --> NEG["메모리 부정 유지"]
  B["(b) 현물 53.200$ · 고정가 1%대"] --> NEG
  D["(d) 외국인 3일 순매도"] --> NEG
  C["(c) 오라클 capex 유지 → 약화"] -.-> NEG
  BB["SK하이닉스 자사주 종료 12/18 전후"] -->|"흡수 소멸"| D
  MU["마이크론 FQ2 12/18"] -->|"ASP 두 자릿수 + 계약가 상승 + 현물 반등"| RV["부정→중립 재검토"]
```

## 2026-12-17 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| SoCAMM 확산 | 삼성전자 12/16 컨퍼런스: 2027년부터 다수 GPU·CPU 업체가 LPDDR6 기반 SoCAMM 채택 전망. 현재 LPDDR5X SoCAMM은 엔비디아 베라 CPU 한정 | ② 삼성 발언(메리츠 전재 ③, r-20261217-69) |
| SoCAMM 모듈 PCB TAM | 2026 3,061억 → 2027 7,922억 → 2028 1조3,816억 원(베라만), 채택 확대 시 2배+ 여력. 중국 HBM 부족 → LPDDR 대체 | ③ 메리츠 (r-20261217-69) |
| 가격 반응 | 12/16 티엘비 45,000원(+10.84%)·심텍 105,800원(+8.29%), 12/17 45,900·111,900원 | ① 네이버 KRX |
| ABF 증설 창 | 기가비스 잔고 3,820억·2027E 매출 3,062억(+237.5%), 신규 수주 2028 매출·2029 증설 협의 — 대만 기판사 투자 최속 | ③ 메리츠 NDR (r-20261217-81) |
| 파운드리 순위 | 3Q26 TSMC 74%·삼성 5.4%·SMIC 5.1% — 삼성 3Q 파운드리 +5.2% QoQ는 HBM 베이스다이 덕 | ② 순살(TrendForce 인용, r-20261218-20) |

```mermaid
flowchart LR
  LP6["LPDDR6 SoCAMM 다수 고객 채택(삼성 전망 ②)"] -->|"고객 발표로 확인"| TAM["모듈 PCB TAM 2배+ (T5 ⓐ)"]
  LP6 -->|"엔비디아만 유지"| REV["12/16 급등 되돌림"]
  TAM --> TLB["티엘비·심텍·코리아써키트"]
  DIV["공급사 다변화"] -.->|"마진 둔화"| TLB
  LTA["메모리 기판 LTA에 SoCAMM 포함"] -.->|"판가 안정"| TLB
  ABF["ABF 증설 2028~29 장기화(기가비스)"] -->|"BT 이전 지속"| T4["기판 T4 반사이익 연장"]
```

## 2026-12-18 덧붙임 (Lead · 판단은 brain/routing)
| 항목 | 내용 | 등급·출처 |
|---|---|---|
| 가격 | 12/18 티엘비 136,000원(−2.02%)·심텍 109,300원(−2.32%)·삼성전기 980,000원(−1.41%)·티에스이 182,300원(−3.70%, 종가=저가) — 12/17 반등 뒤 되돌림 | ① 네이버 KRX (r-20261218-71) |
| HBM 시야 | 메리츠: 마이크론 2027 HBM 생산능력 전량 판매, 2027년 이후 고객 계약 확대 — HBM 기판·검사 수요 시야 유지 | ③ 메리츠 (r-20261218-75) |

## 2026-12-30 덧붙임 (Lead · 판단은 brain/routing)

| 티엘비 메모리 기판 | 메리츠증권: 티엘비 4Q26 매출 1,205억 원·영업이익 244억 원 전망. SoCAMM 등 고부가 비중 확대와 eSSD 기판 고사양화가 근거. | ③ (r-20261230-22) |
| ABF 기판 공급 | JP모건: 대만 PCB·동박적층판·기판 공급이 더 타이트해졌으며 엔지니어링 인력이 제약. | ③ (r-20261230-55) |

## 2026-12-31 덧붙임 (Lead · 판단은 brain/routing)

| HBM 웨이퍼 소모 | 이건규가 전한 마이크론 언급: HBM3·HBM4·HBM5의 웨이퍼 소모량은 기존 D램의 3배·4배·5배. 중국과의 기술 격차는 데이터센터 D램 1~2년, HBM 3년 이상으로 평가. | ③ (r-20261231-72) |
| 메모리 점유율 전망 | 권석준 교수 강연의 X 전언: 한국 HBM 점유율은 작년 79.9%에서 2029년 55~60%, D램은 66%에서 약 50%로, CXMT D램 점유율은 9%에서 2028년 17%로 변할 수 있음. | ③ (r-20261231-31) |

## 2027-01-01 덧붙임 (Lead · 판단은 brain/routing)

| 라우팅 | 내용 | 등급 | 출처 |
|---|---|---|---|
| r-20270101-05 | ② 뉴스1(12/31 18:19)에 따르면 트렌드포스는 12월 PC용 범용 D램(DDR4 8Gb) 평균 고정거래가격이 28달러로 전월과 같았고, 4월부터 11월까지 이어진 상승이 멈췄다고 밝혔다. 2027년 1분기 PC용 D램 고정거래가격 상승률 전망은 기존 3~8%에서 0~5%로 낮아졌고, 2분기는 0~5% 상승, 3~4분기는 보합으로 제시됐다. TechFlow도 12월 PC D램 계약가격이 대체로 보합이며 1분기 전망이 0~5%로 낮아졌다고 전했다. ④ @NURadu_가 답한 원글은 계약가격이 처음으로 하락했다고 썼지만, 확인된 보도는 하락이 아니라 보합이다. 12/29 트렌드포스 발표의 범용 D램 전체 1분기 전망은 3~8% 상승이었고, 서버 D램은 상승 지속, 모바일 D램은 상승, HBM의 별도 하향은 그 발표에 없었다. | ②(뉴스1·TechFlow가 전한 트렌드포스 12/31 자료 · 원 보고서 미대조) ④(X 게시자의 하락 표현) | https://x.com/NURadu_/status/2138783358092206321 |
| r-20270101-06 | ② 한겨레(12/31 19:53 수정)는 업계 설명을 종합해 미국 정부가 이날까지 삼성전자 시안 낸드 공장과 SK하이닉스 우시 D램·다롄 낸드 공장의 2027년분 장비 반입을 승인하지 않았다고 보도했다. 기존 허가는 미국 현지시간 12/31까지이고, 1년 전에는 12/30에 승인이 나왔다. 갱신되지 않으면 규제 대상 장비·부품을 들일 때마다 개별 승인을 받아야 한다. 업계는 기존 라인 가동은 당장 멈추지 않는다고 봤다. 1/1 이후 갱신 또는 미갱신을 확인한 후속 보도는 찾지 못했다. | ②(한겨레·머니투데이 12/31 보도 · 미국 정부 공식 발표 없음) | https://x.com/jinseongeo83473/status/2138741992159105415 |
| r-20270101-36 | ② 하나증권 정리는 DRAMeXchange 자료를 인용해 12월 DDR4 계약가격이 전월과 같아 8개월 연속 상승이 끝났고 DDR5 16Gb 계약가격은 9.8% 하락한 46달러라고 전했다. 낸드는 최근 두 달간 누적 20.8% 하락했다. 트렌드포스는 2027년 1분기 PC용 D램 가격 상승률 전망을 0~5%로 낮췄지만 HBM 공급은 여전히 타이트하다고 했다. | ②(월스트리트CN·하나 정리, DRAMeXchange 인용) | https://t.me/YeouidoStory2/121906 |
| r-20270101-79 | 1/1 휴장일 스탠스 점검: 티커와 연결된 열린 테제 카드 29개와 장부 최신 티커 40개를 반증 조건과 대조했다. 메모리 조기 하향 트리거는 기존 기준 (d) 1/4, 현물 하락을 (b)로 세면 2/4. 스탠스 변경 없음. 메모리 시나리오 고원화 47%·박스권 34%·다운사이클 19% 유지. | ①②③ | intake/files/web/2027-01-01/lead_daily_measure.md |
