from prism.scripts.web_prescan import register_web_search_batch
from prism.scripts.topic import mark_todo_fetch, update_user_todo_status
S, V, TB = 'cn-tencent-00700', 'opus5.5', '00-prescan'
O = 'llm-judged-official'
def h(url, title, snip, tier=O): return {'url': url, 'title': title, 'snippet': snip, 'domain_tier': tier}
B = [
 ('腾讯 市盈率 历史分位 估值 底部 2022年 对比 阿里 美团 网易 2026', ['K6'], [
  h('https://m.36kr.com/p/4092084589902467','互联网市值 Top5，又是被字节碾压的一年（36氪）','腾讯，市值从 7287 亿美元降至约 4084 亿美元，缩水约 44%...QuestMobile 的数据称，2026年7月，在中国移动互联网使用时长排名前 50 的 App 中，抖音以 19.4%的份额首次超过微信的 18.8%；整个字节系占比 40.9%，腾讯系为 29.1%...字节...二级市场股权交易中的估值，已达到 5500 亿至 6000 亿美元区间。'),
  h('https://www.sohu.com/a/1097643077_130887','恒科五连阳、阿里腾讯暴涨！港股价值重估开始了？','恒生科技指数上月的远期市盈率一度降至约13倍，为2024年以来最低水平。...阿里巴巴周四涨逾8%，腾讯涨超7%'),
  h('http://www.nbd.com.cn/rss/toutiao/articles/4662561.html','美团-W三季度扭亏为盈（每日经济新闻）','港股恒生指数的风险溢价率...为4.96%，为3年滚动均值-0.35倍标准差，处于2010年以来17%分位。'),
 ]),
 ('腾讯 新AI产品 经营利润 拖累 二季度 105亿 三季度 152亿 2027 AI投入预测', ['K1'], [
  h('https://www.sohu.com/a/1103506537_130887','华尔街解读腾讯季报：游戏增速放缓、AI成本大增与转负的现金流','摩根大通指出，剔除新AI产品后，非国际财务报告准则经营利润为833亿元，同比增长8%，但环比下降3%；相比之下，二季度同比增速高达19%...新AI产品造成的亏损拖累已从二季度的105亿元扩大至三季度的152亿元。...待上线的游戏管线包括《隐秘的前线》（预计2026年12月）和《穿越火线：彩虹》（2027年预期）'),
  h('https://www.moomoo.com/hans/news/post/1005140183','腾讯不佛了：每天砸7亿，全力搞AI','趋势更明显：Q1是88亿，Q2是105亿，到Q3变成了152亿...三个季度吃掉了345亿利润...仅WorkBuddy日均100万亿Token的调用成本，一年就可能需要140亿以上的算力支出，而它带来的年化收入目前换算过来只有35亿人民币左右。...用10年、20年、30年期的长债'),
  h('https://es.tradingview.com/news/gelonghui:4b4349713e3f9:0','瑞银：预计2027年腾讯AI投入翻倍至1100亿元，盈利下修仍给买入','三季度AI产品投入150亿元，全年预计550亿元、2027年1100亿元。...广告52.4%（-4.3个百分点）、增值服务64.1%'),
 ]),
 ('腾讯游戏 2027 新游戏 储备 版号 三角洲行动 流水 王者荣耀 2026年11月', ['K3'], [
  h('https://www.sohu.com/a/1103814500_115362','腾讯游戏第三季度收入665亿元、国际游戏收入同比下滑9%（每日经济新闻）','腾讯本土产品池已有储备：《异人之下》定档12月、《雪中悍刀行》获得版号...《怪物猎人：旅人》...该作79%收入来自日本、美国仅13%'),
  h('https://www.163.com/dy/article/LCTEHQAL0511CVBI.html','12月乐元素米哈游腾讯B站大战（HOT周报）','截至2026年11月29日，2026年共计下发游戏版号1,766个...腾讯大约有29款，包括《异人之下》《雪中悍刀行之世子多娇》《奥星热浪》以及进口版号的《彩虹六号：攻势》'),
  h('https://timeline.sohu.com/news/JkOcUJHxBG','腾讯Q3游戏：本土476亿、海外189亿','2025年Q3，腾讯游戏总收入636亿元、同比涨22%，海外收入208亿元、同比猛增43%。'),
 ]),
 ('Treasury NS-CMIC list Tencent outbound investment rule COINS Act 2026 US investors', ['K5'], [
  h('https://www.wilmerhale.com/en/insights/client-alerts/20260611-pentagon-adds-65-new-entities-to-the-1260h-list-of-chinese-military-companies','Pentagon Adds 65 New Entities to the 1260H List (WilmerHale)','Section 8531 of the NDAA for FY 2026 (part of the so-called COINS Act...) requires the President, within two years, to submit a report to Congress assessing whether any Chinese entity on the 1260H List qualifies for inclusion on Treasury\'s NS-CMIC List. Inclusion of a company on that list would prohibit US persons from purchasing or selling the publicly traded securities of that company.'),
  h('https://www.gunder.com/en/news-insights/insights/client-insight-us-outbound-investment-rules-under-the-coins-act-to-be-expanded-by-treasury-proposal','US Outbound Investment Rules Under the COINS Act to be Expanded (Gunderson)','An otherwise notifiable transaction would become prohibited if the covered foreign person, or any of its affiliates or subsidiaries, appears on certain U.S. government lists. Two lists would be added: the Department of War\'s Section 1260H list of Chinese military companies (which includes, for example, Alibaba and Tencent)'),
  h('https://chinaselectcommittee.house.gov/sites/evo-subsites/selectcommitteeontheccp.house.gov/files/evo-media-document/coins-implementation-letter-02.26.2026.pdf','House Select Committee letter to Treasury on COINS implementation (2026-02-26)','There is strong reason to believe that multiple companies already on U.S. government blacklists may qualify for inclusion on the NS-CMIC List, including but not limited to: ... Tencent has been identified by the Department of War as a Chinese military company.'),
  h('https://www.tencent.com/wp-content/uploads/2026/10/e700_Joshua-PS-Publication-Announcement.pdf','Tencent HKEX announcement (Oct 2026) — US outbound investment rule disclosure','On 18 December 2025, the Comprehensive Outbound Investment National Security Act of 2025 (“COINS Act”) was enacted as part of the 2026 National Defense Authorization Act. The COINS Act requires the Treasury Department to make certain changes to the Outbound Investment Rule, with implementing regulations required within 450 days of enactment.'),
 ]),
 ('Meta 2022 capex metaverse stock crash 2023 year of efficiency buyback recovery lesson for Tencent AI capex', ['K2','K6'], [
  h('https://realgrowthmatters.com/learn/case-studies/meta-brand-repositioning-campaign','Meta\'s Year of Efficiency case study','The stock fell from ~$378 in September 2021 to $88 in October 2022, a 77% decline... Reality Labs was burning $13.7B operating loss in 2022... Stock recovered to $625+ by late 2024, more than 7x off the low.', 'other'),
  h('https://finance.yahoo.com/news/meta-investors-laser-focus-capex-133831639.html','Meta Investors Have Laser-Focus on Capex After Microsoft Letdown','It turned that around in 2023 by proclaiming a year of efficiency marked by heavy cost cuts, and pleased Wall Street in January with a $50 billion buyback and its first-ever quarterly dividend.'),
 ]),
 ('视频号 广告加载率 ad load eCPM 短剧 营销服务毛利率 腾讯 2026 卖方测算', ['K3','K7'], [
  h('https://www.eet-china.com/mp/a537149.html','连续九年坐稳榜首，没人敢说腾讯掉队了（转虎嗅）','视频号广告加载率仍在4%—5%的区间，电商相关广告已占视频号整体收入超过52%，微信小店全域带货GMV在4200亿至4400亿元量级。...二季度短剧及小说生态变现规模同比增长4倍'),
  h('https://news.qq.com/rain/a/20261128A0E8F400','中信建投：AI&互联网2027年投资展望','WorkBuddy MAU 2000万、DAU超1300万...付费用户留存率超80%...基准情景净增收入约716亿元。2030年假设小微采用率60%、DAU约5.59亿...净增广告收入550.5亿元...交易侧...165.2亿元。'),
 ]),
]
for q, addr, hits in B:
    r = register_web_search_batch(S, V, q, addr, TB, hits)
    print(q[:30], r['n_high'], r['n_mid'], r['n_dropped_low'], r['mat_ids'])
