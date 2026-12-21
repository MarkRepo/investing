from prism.scripts.web_prescan import register_web_search_batch
S,V='cn-hygon-688041','opus5.5'; O='llm-judged-official'
def reg(q,addr,hits):
    r=register_web_search_batch(slug=S,variant=V,query=q,addresses=addr,triggered_by='01-deep-fetch',hits=hits)
    print(q[:28],r['n_high'],r['n_mid'],r['n_dropped_low'])
reg('海光信息 深度报告 DCU 出货量 单价 收入拆分 2026E 2027E',['K1','K4','K5'],[
 dict(title='海光信息(688041)深度研究报告——三季报刷新版 v2.0',url='https://www.diaifu.net/post/44337.html',snippet='(智能体生成，口径存疑) 在手订单680亿排至2027；DCU全年产能规划100万片；2025 CPU 95-100亿/毛利约65%，DCU 40-50亿/毛利约35%+；2026E 三情景 205-210/220/232亿，隐含Q4 56-82亿；拆分为估算',domain_tier='other',confidence=0.55),
 dict(title='华兴证券 首次覆盖海光：AI加速卡行业持续发展',url='https://finance.sina.com.cn/roll/2026-08-10/doc-inimvnpp4904768.shtml',snippet='预计海光DCU收入2026/2027年18.2亿/29.4亿元，高于Wind一致预期18亿/28亿；2025-28净利CAGR 68%，给108倍2028年PE',domain_tier='whitelist'),
 dict(title='海光信息深度研究报告——双芯共振的价值重估',url='https://www.diaifu.net/post/35634.html',snippet='公司上市以来未单独披露CPU/DCU收入，市面拆分均为估算；第三方口径2025年DCU出货约8.3万张、占国产约2%；CPU配比1:8→1:1为纪要转述',domain_tier='other',confidence=0.55),
 dict(title='海光信息2026中报深度解读：CPU压舱、DCU扬帆_东方财富财富号',url='https://caifuhao.eastmoney.com/news/20260811115342705166600',snippet='2025年CPU约98.5亿(68%)、DCU约45.27亿(32%)（估算）；CPU高端7000约2.5万元/颗，5000约1.2万，3000约0.5万',domain_tier=O,confidence=0.55)])
reg('海光 深算四号 工艺 代工 HBM 供应 产能瓶颈',['K2','K4'],[
 dict(title='字节AI芯片自研不及预期，申海光信息寒武纪或提升第三方采购比例',url='https://www.fxbaogao.com/detail/5875547',snippet='深算四号采用四Die合封，4Die性能对标Blackwell，已向头部客户送测；字节向第三方采购比例有望提升',domain_tier=O),
 dict(title='海光信息：深算四号研发进展顺利_问董秘',url='https://finance.sina.com.cn/stock/relnews/dongmiqa/2026-09-29/doc-initnsei2881688.shtml',snippet='2026-09-29 投资者问深算四号是否量产交付，董秘答：研发进展顺利（未确认量产）',domain_tier='whitelist'),
 dict(title='国内AI算力芯片，按营收排前十里，只有3家真赚钱 - 与非网',url='https://www.eefocus.com/article/2121607.html',snippet='应收+存货+预付合计208亿=前三季营收139%；HBM和先进制程代工产能是DCU主要瓶颈；寒武纪计提5.02亿存货跌价',domain_tier=O)])
reg('中国移动 中国电信 超节点 集采 中标 海光 份额',['K4'],[
 dict(title='昇腾向上：国产AI算力产业链的加速时刻_腾讯新闻',url='https://news.qq.com/rain/a/20261125A0E83M00',snippet='运营商集采中华为系生态厂商合计中标138.64亿、份额72.5%；H200获准出口后实际交付长期为零；2026H1 非GPU加速器出货101.6万颗首超GPU 99.1万颗',domain_tier='whitelist'),
 dict(title='今年前7个月数据中心亿元中标大单超158个，呈现八大趋势-36氪',url='https://m.36kr.com/p/3933058929671299',snippet='中国电信2026-27高性能服务器集采国产化100%：鲲鹏ARM 2.8万台(70.7%)、海光C86 1.2万台(29.3%)，总价约115亿',domain_tier='whitelist'),
 dict(title='再谈中国移动RoCE集采 自主可控账',url='https://zhuanlan.zhihu.com/p/2093082661971673095',snippet='移动推理型集采CANN路线约34亿占67%+；移动云已适配海光等9家国产AI芯片',domain_tier=O)])
reg('海光 x86 AMD 授权 管制 风险 THATIC',['K2'],[
 dict(title='海光信息和AMD的前世今生 - 雪球',url='https://xueqiu.com/1701766657/356591191',snippet='2019实体清单后AMD不再授权Zen2+；AMD仍确认许可收入2022约1.02亿/2023约0.34亿/2024约0.48亿美元；2025-09 BIS 50%规则；C86业内认为是Zen1改进',domain_tier=O,confidence=0.6),
 dict(title='AMD 2.93亿美元打包出售的GPU授权，长成国产8200亿算力航母 - 雪球',url='https://xueqiu.com/9076170576/388677651',snippet='授权含x86+GPU；合同2.93亿美元+2019起按销售额5%持续专利费；实体清单后海光流片切到三星（说法未经公司确认）',domain_tier=O,confidence=0.6),
 dict(title='AMD宣布不再对中国合资公司授权x86 IP-格隆汇',url='https://www.gelonghui.com/p/277095',snippet='苏姿丰：THATIC是单代技术许可证，不会扩展到Zen 2',domain_tier='whitelist')])
reg('华为海思 2020 制裁 台积电断供 营收暴跌',['K2'],[
 dict(title='美国四轮制裁令之后 华为海思“不重组 不裁员” 出路何在',url='https://tech.sina.cn/2021-06-20/detail-ikqcfnca2132827.d.html',snippet='2020-09-15后台积电停止代工；2021Q1海思手机处理器出货同比-88%、营收3.85亿美元同比-87%',domain_tier='whitelist'),
 dict(title='华为海思 2020 生死劫 | 雷峰网',url='https://m.leiphone.com/category/industrynews/Ksh9hjTIVKKfSN4g.html',snippet='2020-05-15 FDPR，120天宽限，9-15后断供；麒麟9000库存约1000万片撑6个月',domain_tier=O)])
