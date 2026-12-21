from prism.scripts.web_prescan import register_web_search_batch, log_search_skipped
S,V='cn-hygon-688041','opus5.5'; O='llm-judged-official'
def reg(q,addr,hits):
    r=register_web_search_batch(slug=S,variant=V,query=q,addresses=addr,triggered_by='01-prescan',hits=hits)
    print(q[:28],r['n_high'],r['n_mid'])
reg('中科曙光 减持 海光信息 关联交易 前五大客户',['K6'],[
 dict(title='员工套现27亿，股东浮盈80亿：海光信息AI盛宴绕不开中科曙光？',url='https://zhuanlan.zhihu.com/p/2075752221434761907',snippet='关联销售占比超56%；2026H1合同负债同比-99.4%至1935.82万元；蓝海轻舟611名员工；自然人李金阳持6573万股',domain_tier=O),
 dict(title='国产CPU巨头“换帅”，历军同时掌舵海光和中科曙光_新浪财经',url='https://finance.sina.com.cn/roll/2026-09-30/doc-initqquz7041685.shtml',snippet='2026-09-29 历军任海光董事长(同时任曙光董事长)；原董事长孟宪棠2025-05辞职空缺17个月；2026-09中央国采台式机海光C86中标1951台占46%居首；IPO募资全部用完',domain_tier='whitelist'),
 dict(title='谁在为7600亿海光信息“抬轿”？_腾讯新闻',url='https://news.qq.com/rain/a/20260618A09Z1B00',snippet='曙光上市以来持股6.5亿股27.96%未变；2025对第一大关联方销售81.49亿占营收56.68%，指向曙光；沙超群、徐文超均出自曙光管理层',domain_tier='whitelist')])
reg('海光信息 四季度 交付 合同负债 存货 现金流 调研纪要',['K3'],[
 dict(title='AI行业每日新闻汇总分析(2026-11-25)_东方财富财富号',url='https://caifuhao.eastmoney.com/news/20261126072426028497660',snippet='海光CPU累计销量超500万片、DCU超50万片；切入教育信创',domain_tier=O,confidence=0.6)])
for q,a in [('海光 DCU 出货量 深算三号 单价 收入占比','K1'),('海光 代工 中芯 HBM 来源 深算四号 工艺','K2'),('中国移动 超节点 中标 海光 腾讯 采购 深算三号','K4'),('海光信息 市盈率 历史分位 寒武纪 2027E PE','K5')]:
    log_search_skipped(S,V,query=q,triggered_by='01-prescan',n_results=5,reason='skipped-covered')
print('logged')
