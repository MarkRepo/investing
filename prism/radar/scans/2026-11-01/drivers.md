# radar 驱动力清单 · 2026-11-01

- kind: monthly
- ⚠ 本文件必须在查看任何行情数据之前写完并 seal_drivers()；封印后不得改动。
- 宏观输入状态：macro topic `transmission_map` 停在 2026-07-28（过期 96 天，期间美联储 9 月已加息）。本期宏观以下表新检索为准。
- **污染声明（如实记录）**：检索新闻时，片段里夹带了少量价格信息，并非主动查询：GOOGL 10/29 单日 -12.6%、AMZN -4%；宇树科技科创板上市首日 +460%、市值 500 亿美元以上；黄金 10/23 收于约 3995 美元。商品价格（Brent、合约价）属于驱动力事实本身，不算污染。以下判断尽量不以这几条为依据；凡是受影响的行业，在 report 里单独标注。

## 宏观

| 事件 | 证据URL | 受益行业 | 受损行业 | 原型 | 时间窗 |
|---|---|---|---|---|---|
| M1 FOMC 10/28 维持 3.75–4.00%（10–2，Cook/Hammack 主张再加 25bp）；9 月已加息，为 2023-07 后首次；通胀源头在中东油价 | https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm ；https://fortune.com/2026/10/29/fed-rate-hold-monetary-policy-inflation-oil-supply-shock | cn-banks、us-regional-banks（息差） | 依赖融资、长久期的方向：us-biotech-smallcap、us-solar、us-clean-energy、us-homebuilders、us-mortgage-reit、us-quantum | — 体制过滤器 | 6–12 月 |
| M2 美国中期选举 11/3：共和党维持控制 → 国防开支、放松监管、AI/能源审批提速；民主党拿下 → 在伊朗问题和关税上制衡、医保立法 | https://think.ing.com/articles/us-midterm-elections-three-scenarios-for-markets | us-defense、us-ai-power、us-oil-gas-ep（共和党情景） | us-healthcare-services（民主党情景药价/医保） | policy_geo | 1–3 月事件 |
| M3 中国 Q3 GDP +4.5%；1–9 月高技术制造 +14.3%、工业机器人产量 +29.1%、出口 +16.4%；地产投资继续下滑 | https://www.facebook.com/ianmc1255/posts/122235351926310467（引国家统计局 10/19 数据）；https://sinocism.com/p/q3-gdp-growth-on-target-xi-on-compute | cn-humanoid-robot、cn-robot-components、cn-power-equipment-export、cn-home-appliance（出口链） | cn-real-estate、cn-building-materials、cn-steel（内需） | s_curve / turnaround | 12 月 |
| M4 超大厂 2026 年 capex 8030–8280 亿美元，2027 年预计超过 1 万亿；但 Meta 自由现金流转负并启动 950 亿美元股权融资，S&P 下调其展望至负面；Alphabet、Amazon 自由现金流为负；微软第三方算力交付推迟到 2027 上半年 | https://www.businessinsider.com/amazon-alphabet-meta-microsoft-spacex-capex-ai-spending-total-2026-10 ；https://www.cnbc.com/2026/10/29/microsoft-google-ai-capex-estimates.html ；https://www.tikr.com/blog/barclays-ai-capex-trillion-dollars-revenue-2028-amazon-stock | us-memory、us-ai-power、us-optical-interconnect、us-semi-equipment、cn-pcb-ccl、cn-optical-module、us-datacenter-reit | us-software-ai-agent（被资本开支挤占叙事）；融资链脆弱性是整个 AI 硬件链的共同反面 | supply_demand / s_curve | 12–24 月；融资断裂风险 6–12 月 |

## 地缘

| 事件 | 证据URL | 受益行业 | 受损行业 | 原型 | 时间窗 |
|---|---|---|---|---|---|
| G1 美以-伊朗战争（2/28 起）+ 霍尔木兹受阻；Brent 10/30 收 117.64 美元，10 月 +13.6%；10 月船舶遇袭数创纪录；市场担心中期选举后升级；2027-10 远期 Brent 仍 > 90 | https://www.reuters.com/business/energy/oil-rises-supply-concerns-houthis-attack-saudi-arabia-2026-10-30 ；https://www.aljazeera.com/economy/2026/10/30/oil-flows-are-up-as-iran-war-turmoil-eases-why-do-prices-keep-rising | us-oil-gas-ep、us-oilfield-services、us-refining、cn-oil-petrochem、cn-coal、cn-shipping（运费最高 40 美元/桶）、us-defense | us-airlines、cn-tourism、cn-chemicals（原料端）、全部长久期资产 | supply_demand / policy_geo | 6–18 月；和谈是最大反面（卡塔尔斡旋 10/30 重启） |
| G2 霍尔木兹的二阶效应恢复更慢：卡塔尔 LNG 约占全球 20%，受损约 6% 的全球出口，影响延续到 2027；海湾约占全球尿素/硫磺出口一半，氮肥价格约翻倍；氦气（半导体）、铝受冲击；美国 DOE 把氦列为关键材料 | https://enterpriseam.com/logistics/2026/10/07/hormuzs-crude-recovery-hides-a-slower-one-for-lng-fertilizer-helium-and-aluminum ；https://www.capitaleconomics.com/blog/iran-war-forecasting-fallout-answering-your-questions ；https://www.spglobal.com/en/research-insights/special-reports/energy-disruption-and-el-nino-leading-to-a-global-food-crisis | us-natgas-lng、us-agriculture、cn-potash-phosphate、cn-aluminum、cn-chemicals（国内煤头尿素）、cn-semi-materials（电子特气国产替代） | 亚洲/欧洲化工下游 | supply_demand | 6–24 月 |
| G3 稀土：美方称休战延至 2027-01-10，但中方第 70 号公告的暂停期 11/10 到期，至 10/16 未见延期文本；Lynas 与美国战争部签带价格底的意向书 | https://www.technology.org/2026/10/19/china-rare-earth-export-pause-november-10 ；https://www.superhero.com.au/news-insights/rare-earths-and-the-truce-that-moved-a-date-the-deep-dive | cn-rare-earth、us-rare-earth、cn-minor-metals | 依赖进口磁材的美欧制造 | policy_geo | 11/10 事件 + 12 月 |
| G4 中国拟把部分 AI、生物医药、光伏技术列入禁止/限制出口目录（另有无人机、挖泥船）；登记要求即日生效，征求意见截止 11/15 | https://sinocism.com/p/q3-gdp-growth-on-target-xi-on-compute | cn-pv-anti-involution（技术外溢受限=护城河）、cn-drones 相关军工 | **cn-innovative-drug / cn-adc / cn-bispecific**（license-out 涉及技术转移，要登记甚至受限，这是 BD 叙事的直接反面） | policy_geo | 1–6 月 |
| G5 能源通胀推动全球同步收紧：RBI 加息 25bp（近四年首次），BOJ 9 月加到 1.25% | https://www.linkedin.com/posts/kit-yu-27753534_bok-governor-shin-said-further-gains-in-krw-activity-7516553403544571904-oyga | — | 全球流动性敏感资产 | — 体制过滤器 | 6–12 月 |

## 技术

| 事件 | 证据URL | 受益行业 | 受损行业 | 原型 | 时间窗 |
|---|---|---|---|---|---|
| T1 存储：TrendForce 预计 Q4 常规 DRAM 合约价 +10–15%（含 HBM 约 +20%），NAND +15–20%，企业级 SSD +23–28%；但涨幅在放缓（Q2 约 +80% → Q3 约 +40% → Q4 约 +20%），**二阶导已经转负** | https://www.aetrixelec.com/blog/dram-nand-prices-q4-2026-memory-cost-pass-through ；https://tech-insider.org/ca/black-friday-pc-parts-canada-ddr5-ssd-prices-2026 | us-memory、cn-memory-chain（价格仍涨） | 终端厂（cn-consumer-electronics-ai 成本端） | supply_demand（后段） | 6–12 月 |
| T2 电力瓶颈：2026 年燃机订单约 134GW 创纪录；GE Vernova 积压超过 100GW，交期到 2030 年代初；高压变压器交期 2–4 年；AEP 资本开支计划 +30%；但同日出现"燃机订单放缓"、GEV 90 亿美元收购高压厂的报道 | https://www.utilitydive.com/news/the-data-center-boom-continues-apace-but-projects-face-mounting-obstacles/830496 ；https://www.linkedin.com/posts/mackinnonlawrence_weekly-brief-october-9-2026-activity-7514354235669463041-0yEN | us-ai-power、us-smart-grid、us-utilities、us-nuclear-uranium（Google 核电增容 20 年协议）、cn-power-equipment-export、cn-grid-equipment、cn-gas-turbine-aeroengine | — | supply_demand | 12–36 月 |
| T3 中国算力：DeepSeek 计划在乌兰察布部署至少 16 万颗昇腾 950DT（约 1GW）；10/16 习近平考察乌兰察布，称算力产业"处于加速发展阶段"；反面是 CAICT 统计智算中心上架率超过 75% 的只有 7 个省（过剩隐忧） | https://chinamodelapi.com/news/deepseek-160k-ascend-950dt-ulanqab ；https://chinaaibulletin.substack.com/p/china-ai-bulletin-14 | cn-domestic-ai-chip、cn-advanced-packaging-hbm、cn-memory-chain、cn-cloud-idc | — | policy_geo / s_curve | 12–24 月 |
| T4 人形机器人：宇树科创板上市（价格信息被污染，见页首）；超过 140 家公司在做、2025–26 年融资 138 亿美元以上；BTIG 称已进入工厂/仓库/餐饮场景；SpaceX 与 Tesla 独董委员会讨论合并（含 Optimus） | https://www.drfutureshow.com/links ；https://harveyorganblog.com/2026/10/23/ | cn-humanoid-robot、cn-roller-screw、cn-robot-components、us-robotics | — | s_curve | 12–24 月 |
| T5 中国创新药 BD：2025 年 157 笔对外授权、合计 1357 亿美元；2026 上半年跨境交易首次多于境内；多管线大单（阿斯利康/石药 185 亿、BMS/恒瑞 152 亿）首付比例只有约 4–6%；诺华/艾博 mRNA 78 亿；Moderna/默沙东个体化癌症疫苗三期阳性 | https://www.drugpatentwatch.com/blog/from-patent-cliff-to-partnership-pipeline-a-7-step-framework-built-on-2026-deal-data ；https://www.sphericalinsights.com/blogs/china-s-pharma-industry-goes-global-from-low-cost-generics-to-innovative-biotech ；https://www.fiercebiotech.com/biotech/hengrui-has-become-go-source-china-biopharma-innovation-whats-its-secret | cn-innovative-drug、cn-adc、cn-bispecific、us-biotech-smallcap（mRNA） | — | catalyst | 12–24 月；G4 出口管制是反面 |

## 政策

| 事件 | 证据URL | 受益行业 | 受损行业 | 原型 | 时间窗 |
|---|---|---|---|---|---|
| P1 中国"十五五"（2026–2030）已在执行；十月五中全会以党建为主，2027 下半年召开二十一大；规划重点：AI、半导体、生物技术、机器人、供应链安全、能源创新、科技自立 | https://www.ottawalife.com/article/chinas-fifth-plenum-explained-what-beijings-economic-strategy-means-for-canada-trade-and-the-global-economy ；https://asiasociety.org/policy-institute/limits-xis-control-what-watch-chinas-fifth-plenum | cn-semi-equipment、cn-chip-design、cn-domestic-ai-chip、cn-humanoid-robot、cn-industrial-machine-tool、cn-eda-ip | — | policy_geo | 12–36 月 |
| P2 美国电网与大负荷：BAAJA 法案给联邦监管更大权力打破输电阻塞；DOE 要求 PJM 让大用户为新增电源付费 | https://www.utilitydive.com/news/the-data-center-boom-continues-apace-but-projects-face-mounting-obstacles/830496 | us-smart-grid、us-utilities | 数据中心开发商（成本上升） | policy_geo | 12–24 月 |
| P3 反内卷：有卖方把它视为利润修复的催化剂（证据弱，仅转述） | https://www.facebook.com/focus.tw/posts/1537724438398288 | cn-pv-anti-involution、cn-steel、cn-chemicals | — | turnaround | 证据不足，待补 |
