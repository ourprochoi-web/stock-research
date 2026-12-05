# HBM 구조·수요 산식
related: memory 테제 · hbm-packaging

## 수요 산식 이력
| 날짜 | 출처 | 등급 | 내용 |
|---|---|---|---|
| 2026-10-13 | X @Liberty0918, /workspace/x-intake/packets/2026-10-14-a-tier-lead.txt | C(미검증) | MS 2027년부터 자체 칩 Maia 300 수 GW 확대 계획, 100만 개 배치 시 HBM4 약 800만 스택 필요(칩당 ~8스택 산식) |
| 2026-10-08 | X, /workspace/x-intake/packets/2026-10-08-a-tier-lead.txt | C | AMD MI455X HBM4 주요 공급 협력에 삼성 공식화(게시자 주장) |
| 2026-10-13 | /workspace/telegram-intake/pull_20261013_093820_new.md | B | CoWoS 등 첨단 패키징·HBM4·CPO 도입으로 칩 통합 난이도와 테스트 시간 동시 증가 |
| 2026-10-18 | 서울경제 단독 https://www.sedaily.com/article/20102940 · 영문 en.sedaily.com 2026/10/18 · 로이터 인용(boursorama) · intake/collected.jsonl c-20261018-t52 (PR #141) | B | NVHBM(2026-08 공개, HBM4E 기반 커스텀): 엔비디아가 공급 3사(삼성·SK하이닉스·마이크론)에 베이스다이 TSMC 3나노·코어다이 1c D램 통일 요구, 삼성 DS 수용 — HBM 제조 단계에서 삼성–TSMC 첫 협업. 표준 HBM4·HBM4E와 AMD 등 다른 커스텀은 삼성 4나노 베이스다이 턴키 유지, NVHBM도 자사 파운드리(2나노) 생산 검증 중 |
| 2026-10-18 | 서울경제 영문판(同) | B | NVHBM 구조: GPU에 있던 메모리 컨트롤러를 베이스다이로 옮기고 PHY를 표준 대비 60% 줄임 → 표준 HBM4E 대비 대역폭 최대 +30%·전력 −15%(기사 서술). 업계 추정 수율 TSMC 3나노 90%+ 대 삼성 SF2 약 60%. 삼성 4나노 베이스다이 라인은 화성 17라인·평택 P3 일부뿐 |
| 2026-10-18 | UBS via 서울경제 영문판 | B | 2027 HBM 수요 약 615억Gb(+91% YoY) 대 메모리 3사 신규 출하 약 546억Gb → 수요 대비 약 10% 부족 |
| 2026-10-18 | 로이터 via Business Standard(서울경제 인용) · intake/files/web/2026-10-19/nvhbm_sedaily_reuters.md | B | NVHBM 베이스다이: 엔비디아가 공급 3사에 TSMC 3nm 베이스다이·1c 코어다이 통일 요구, 삼성 수용 보도. 표준 HBM·다른 고객 커스텀은 자체 생산 유지, TSMC 캐파 초과 시 자사 파운드리 생산 평가(익명 소식통). 회사 확인 없음 |
| 2026-08-28 | 서울경제 20084484 · 同 | B | NVHBM은 HBM4E 8단 기반, 속도 사양 17~18Gbps(삼성 초기 HBM4E 샘플 14.4Gbps), 루빈 울트라부터 적용 가능성(기사 서술) |
| 2026-10-19 | JP모건 APAC via aether · intake/files/telegram/2026-10-19/pull_133857/aether_25924.txt | C | NVHBM 생산은 TSMC N3 캐파 여유가 생기는 FY28에 대부분(하우스). 엔비디아 주장 스택당 대역폭 +30%, 로직 베이스다이 조달은 사실상 엔비디아 통제 |
| 2026-10-21 | 이효석아카데미 이형수 HlcCoFd6sOM · /home/box/youtube-wiki/data/econ-youtube-wiki/이효석아카데미/daily/2026-10-21.md · intake/files/youtube/hyoseok/2026-10-21/today_packet.md | C/ASR | (주장) HBM 디스펙: 12단 수율이 낮아 8단으로 낮추면 생산수율 약 +5%p, 칩당 용량 288GB→192GB 식 감소. 추론용 KV 캐시 공간 부족 → 하이퍼스케일러가 내년 계획보다 서버 D램(RDIMM) 추가 요청 → 캐파 한정으로 PC용 D램 출하 최대 약 −20% 가능(발언). 신규 메모리 팹 본격 가동 2027년 말~2028년 초 |
| 2026-10-21 | 이효석아카데미 이형수 HlcCoFd6sOM · /home/box/youtube-wiki/data/econ-youtube-wiki/이효석아카데미/daily/2026-10-21.md · intake/files/youtube/hyoseok/2026-10-21/today_packet.md | C/ASR | (주장) HBM 시장 성장률 작년 +100%+ → 올해 +40~50%(범용 가격 급등으로 상대 소외). 2027 HBM ASP(Gb당) 인상폭 전망 분포: 보수 50~60% · 공격 120%+ · 모건스탠리 121%, ASIC 고객향은 엔비디아향(50~70% 가정)의 2배 이상(100~150%) 시각 — 물량 작고 프로젝트 중단 위험에 대한 프리미엄 논리 |
| 2026-10-21 | 이효석아카데미 이형수 HlcCoFd6sOM · /home/box/youtube-wiki/data/econ-youtube-wiki/이효석아카데미/daily/2026-10-21.md · intake/files/youtube/hyoseok/2026-10-21/today_packet.md | C/ASR | (주장) 마이크론 공개 사례 SCA 26건·수주잔고 1,500억 달러·테이크오어페이 vs 국내 양사는 계약 조건 비공개. 브로드컴 요청 약 40GW 중 대응 가능 약 40%, 메모리가 병목(발언, 원문 미대조) |
| 2026-10-22 | 이효석아카데미 이형수 6yKGQn4olaw · intake/files/youtube/hyoseok/2026-10-22/today_packet.md | C/ASR(④) | (주장) GPU 다이 중 메모리 인터페이스(PHY·컨트롤러) 16% → NVHBM 4%, 확보 면적을 연산에 투입 시 +25%. 베이스다이 웨이퍼 단가는 코어다이의 약 3배이고 설계 복잡화로 더 오를 것. NVHBM 핀당 17~18Gbps vs HBM4E 약 14Gbps. 삼성 HBM4 베이스다이 4나노, NVHBM 베이스다이 TSMC 3나노(서울경제 10/18 보도). AI 인프라 비용 중 메모리 30% → 20%, 네트워크 10% → 20% 전망(인용, 출처 미표기). |
| 2026-10-26 | X @news2082680 전언 · t.me/beluga_investment/3752 (routing r-20261026-22) | C | (주장) 마이크론 vHBM(프로세서 위 직접 적층) 1·2·3을 2028·2029·2030, 같은 시기 HBM5·HBM5E·HBM6. HBM4 스택당 2.8TB/s, vEIM 1은 비트당 1pJ 미만·2TB/s 목표. 회사 자료 미대조 |
| 2026-10-20 | TechRadar·Converge Digest·마벨 블로그 · X @USAnt_IDEA 2112495278725243070 (routing r-20261026-42) | B | 마벨 포토닉 패브릭 메모리 모듈(프리실리콘): 모듈당 DDR5 DIMM 최대 8개(2TB)+HBM3e 36GB×2, 7.2Tbps 광 연결, CXL 3.1/PCIe Gen6, 16개로 32TB 공유 메모리. 50m는 연결 능력·실설계 약 25~30m, 고객 샘플 2027 목표 |
| 2026-10-26 | 엔비디아 Vera Rubin NVL72 사양 페이지 nvidia.com/en-us/data-center/vera-rubin-nvl72/ · t.me/aetherjapanresearch/26050 (routing r-20261026-105) | A(사양)/C(해석) | 루빈 GPU 288GB HBM4·19.2TB/s, 슈퍼칩 576GB·38.5TB/s, NVL72 20.7TB·1,400TB/s. 채널: 이전 22TB/s·1,580TB/s 대비 약 13% 하향. (해석, 미검증) 19.2TB/s÷(8스택×2,048비트)=핀당 9.6Gbps |
| 2026-11-08 | 공상시보 해설 채널 전달 t.me/aethersemiconductor/26716 (routing r-20261109-03) | B | (보도 해설) 3D DRAM을 메모리 셀 수직적층으로 보면 저장 어레이는 메모리 제조사 몫이고, TSMC 역할은 하단 제어 로직·하이브리드 본딩이라는 구분. 셀 라인 투자 여부는 회사 공시가 아님 |
| 2026-11-08 | 메리츠 양승수 니토보 메모 meritz_research/45054 (routing r-20261109-20) | B | (회사 발표의 채널 전달) T-글라스 추가 투자 약 200억엔, 2029회계연도 생산능력을 2025년 대비 3.6배. 기존 150억엔으로 2028년까지 3배·2027년 7월 출하 시작은 같은 메모의 서술 |
| 2026-11-19 | 뉴시스(KB증권) t.me/YeouidoStory2/120036 · 순살 11/18 · 문화일보 t.me/BrainlessCollector/3884 (routing r-20261119-13) | B/C | KB: 2027 삼성 HBM 출하 비엔비디아 약 65%·엔비디아 35%(추정). 베라 루빈 HBM4 점유 하이닉스 60~70%·삼성 25~30%(업계 추산 C). 하이닉스 청주 하이브리드 본더 2대, 20단 HBM 테스트. |
| 2026-11-27 | 순살 2026-11-27 soonsal.com/newsletters/2026/1127.html · 채널 t.me/insidertracking/70365 (routing r-20261128-14·r-20261128-09) | B/C | 화웨이, 데이터 핀 2배 밀도 자체 HBM 설계를 2027-02 반도체 학회에서 공개 예정(양산 시점 미공개). (업계 소식통) 구글 10세대 TPU용 맞춤형 HBM5 계획 — 미디어텍이 베이스 다이·SerDes 유력 협력사. |
| 2026-09 | Bain Technology Report 2026 p.32~38 (Bain/BofA/New Street) · intake/files/broker/2026-12-03/bain_tech_report_2026_요약.md | B | HBM 매출 2023 40억$·2024 170억$·2025 350억$·2026E 770억$(추정)·2027F 1,060억$(추정, +38% 둔화). 패키징 총이익 2018 61억$→2022 120억$→2025 215억$(증가분 대부분 HBM 업체·TSMC). |
| 2026-12-04 | 채널 t.me/insidertracking/70945·70949 (c-20261205-t01·t05, routing r-20261205-03) | B | AWS, 차세대 자체 AI 칩용 HBM4·HBM4E 개발에 삼성전자·SK하이닉스와 협력. 트레이니엄4 2027년 하반기 출시 전망(브샤라). 엔비디아는 맞춤형 NVHBM 첫 협력 파트너로 AWS 선정(채널 표현 그대로). |
| 2026-12-04 | 삼프로 김장열 p8uFdzfyflc (유튜브 12/4 daily) | ASR/C | (주장) 엔비디아가 재고를 들고 원가 100에 약 15를 붙여 팔던 구조에서, 추론 시대 MS·아마존·구글·메타가 자체 ASIC으로 메모리 업체와 직접(다이 투 다이) 협상 → 2028~30 관점에서 메모리 업체 유리. 현 주가는 DRAM 마진 30%까지 하락 확률 약 70% 반영(발언). |
