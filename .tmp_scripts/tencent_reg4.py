from pathlib import Path
from prism.scripts.manifest import add_material
from prism.scripts.web_prescan import register_web_search_batch
from prism.scripts.topic import mark_todo_fetch
S,V='cn-tencent-00700','opus5.5'
ib=Path(f'prism/topics/{S}/inbox')
m1=add_material(S,'data_tencent_pe_band_2018_2026_computed.md','manual-note',V,notes='自算 Non-IFRS TTM PE 带 2018-2026：当前10.2x为107个月最低；2023-25区间14.5-22.4x；HKDCNY 0.851（v0用0.91偏差+7%）',source_path=ib/'data_tencent_pe_band_2018_2026_computed.md',addresses=['K6'],rings=['valuation-percentile','valuation-anchor'],confidence=0.85)
m2=add_material(S,'mirror_tencent_2022_bottom_vs_2026_laohu8.md','web-article',V,notes='镜鉴：腾讯2022-10大底(198.6, 11.8x, Prosus减持+版号暂停+外资撤离+利润首降) vs 2026-02 调整；自媒体，含已知错误数字已注明',source_path=ib/'mirror_tencent_2022_bottom_vs_2026_laohu8.md',addresses=['K6','K4'],rings=['historical-mirror'],confidence=0.6)
m3=add_material(S,'mirror_baidu_ai_half_no_rerating_huxiu.md','web-article',V,notes='镜鉴：百度AI占收入50%但传统业务-24%、FCF-79.5亿、市值≈广义现金，无重估；"AI竞争税"假说——命门1入场费分支',source_path=ib/'mirror_baidu_ai_half_no_rerating_huxiu.md',addresses=['K1','K2'],rings=['historical-mirror'],confidence=0.7)
print(m1,m2,m3)
O='llm-judged-official'
def h(u,t,s,tier=O): return {'url':u,'title':t,'snippet':s,'domain_tier':tier}
B=[('南向资金 持有腾讯 占已发行股本 比例 2026',['K4'],[
 h('https://m.sohu.com/a/1104858228_122014422','南向资金最新调仓，大举买入这只热门股（e公司/证券时报数据宝，2026-11-22）','本周（11月16日至11月20日）……腾讯控股获南向资金净买入77.46亿港元居首……腾讯控股财报发布次日下跌6.55%，南向资金连续4个交易日持股量上升，最新持股量达到10.95亿股，占港股总股数12.04%，创历史新高。'),
 h('https://uobkh.com.hk/strapi-uploads/20261123_v1_1618f5fb51.pdf','大华继显 中港股市双周展望（2026-11-23）','腾讯控股 0700.HK 总买入30,466 总卖出23,551 净买入6,915（百万港元）占总成交24% 过去两周回报-18.1%……继前期净卖出 142.7 亿港元后，过去两周南向资金合计净流入 283.7 亿港元。'),
 h('https://i.ifeng.com/c/8xuGdIvFJDy','南向资金高比例持有港股名单（数据宝，截至2026-11-06）','南向资金对港股通标的股的整体持股比例为19.55%……合计持股市值57171.45亿港元，占标的股总市值的比例为14.15%。'),
]),('腾讯 2018 版号暂停 股价 下跌 估值 复盘',['K6'],[
 h('https://www.sohu.com/a/256482536_561871','3万亿市值攻防线背后 腾讯王国估值模式正在动摇（投资时报，2018-09）','2018年1月29日……腾讯当日……收盘报收475.6港元/股……截至2018年9月21日，今年以来恒生指数成分股表现最差的公司中，腾讯以20.62%的跌幅排在第5位……市值"打八折"的背后注定是目前30倍TTM（动态市盈率）的分崩和针对估值体系的全面修正。'),
 h('https://www.jiemian.com/article/7843720.html','腾讯跌破300港元，价值投资失效了吗？（界面新闻，2022）','此外，腾讯大股东开启长期减持计划，成为了腾讯本轮下跌的导火索……今年一季度腾讯净利润同比下降50.98%……一旦腾讯盈利增速能力发生了明显减速的迹象，那么市场也会用成熟型企业的估值进行定价。'),
])]
for q,a,hits in B:
    r=register_web_search_batch(S,V,q,a,'01-deep-fetch',hits); print(q[:20],r['n_high'],r['n_mid'],r['n_dropped_low'],r['mat_ids'])
mark_todo_fetch(S,V,'腾讯 PE 历史分位','fetched',note=f'01 补自算 PE 带 {m1}')
mark_todo_fetch(S,V,'历史镜鉴：Meta 2022','fetched',note=f'01 补腾讯2018/2022+百度镜鉴 {m2},{m3}')
mark_todo_fetch(S,V,'南向资金持股腾讯比例','fetched',note='01 补存量占比 12.04%（11-20，sohu/数据宝）')
