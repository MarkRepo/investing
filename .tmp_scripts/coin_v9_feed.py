p='/Users/mark/investing/prism/topics/us-coinbase/opus4.8/outputs/08_living_feed.md'
t=open(p,encoding='utf-8').read()
t=t.replace("version: 8\ngenerated: 2026-07-15","version: 9\ngenerated: 2026-07-15",1)
hdr_end=t.index('---',t.index('#'))
new='''
## 2026-12-16 12 月再评 → case v9 / thesis_v6（Fed 加息+量子恐慌，base ~$100、EV +8.4%）

**来源**：CFO Haas 12-07 高盛 / 12-09 Nasdaq 会议转录（Investing.com、stockanalysis）· FOMC 12-09（CNBC/Barron's/Tapbit）· BTC 与 ETF 流向（CoinDesk/Farside/Cryptotimes）· COIN 行情与卖方目标（Yahoo/GuruFocus/MarketBeat/PrimeXBT/Arincen）· Fed 稳定币奖励函（Cointelegraph 经 aiying/tradersunion）· 永续合约（CNBC 12-15）· 10b5-1/回购（Armstrong X、Bankless、TIKR）。**本批新闻未登记 manifest、未跑 03 抽取。**

**关键信息**：
- **Fed 12-09 加息 25bp 至 4.00-4.25%（12:0）**；2027 年末点阵中位 4.6%（9 月 4.1%，= 再 2 次），部分官员看 3 次；Warsh 明确不在意股市下跌；1 月会议再加息 ~75% 计价。
- **BTC 二次下杀**：12-04 跌破 $50k（34 个月首次），12 月初低 ~$41.3k，12-08/09 反弹 ~$50k，12-15 再破 $45k（~$44.1k）。触发叙事为 12-08 Google Quantum AI/KTH 量子论文 + NSA 警告；11 月现货 BTC ETF 净流出 $58-62 亿（史上最大月），12-07/08 转 +$2.1/4.2 亿但未成趋势。
- **COIN 12-15 ≈$90.30（−4.64%，前收 $94.69，52 周新低 $88.85）**，市值 ~$23.9B；12-09 曾 +12.6% 至 $111.14 后一周回吐。Beta 3.4，空头占流通 12.9%（11-30）。
- **CFO 口径（Q4 至今）**：波动率 +30% vs Q3、链上交易量显著高于 Q3 均值、零售与非 ETF 企业净流入、托管避险流入；衍生品+预测市场占 Q3 交易收入 25%；One 订阅 +24% Y/Y；USDC 单位数跌幅远小于 BTC。**管理层口径、非财报数字。**
- **新产品**：12-15 美国上线 55 只美股 + SPY/QQQ 永续（24x5）；12-04「Code Red」后承诺 2027-01 中旬 100% 托管 BTC 后量子抗性。
- **监管**：Coinbase 11-30 致函 Fed 要求确认分销商稳定币奖励不构成间接付息；Fed 拟议推定未撤、ABA 要求保留并扩到分销商。Q3 USDC 奖励 $129M、USDC 相关收入 ~$181M（不含自持）、净 ~$52M。
- **卖方**：BofA $115、Baird $85、Wells $105、Monness $90(Sell)、MS UW $120、Needham $143、Jefferies Buy $151、Goldman $156；StockAnalysis 均值 ~$179（滞后）。
- **内部人/回购**：截至 12-08 无 Armstrong Form 4；公司本季回购（金额 2 月披露），剩余授权 ~$2.0B。

**对已有判断的影响**：
- 输入**结构性**下修两项、上修零项：倍数 14→**13x**（Fed 撤 put + 2027 再两次加息，理由来自折现环境不是股价）、桥 $5.82→**$5.61B**（自持币按 BTC ~$44k 重估）。正常化经营净利**维持 $1.4B**（Q4 量价无一手证据，不上修）。
- base **$110 → ~$100（$90-110）**；概率加权 **$111 → $97.9**；深熊概率 12%→15%，熊档价 $65→$57。
- **加仓梯作废重设**：v8 的 $95/$88/$80 → v9 的 **$84/$77/$70**（因 base 先降，不是因为股价跌了才挪）。若倍数仍取 14x，base ~$109、主力线 ~$89，现价 $90.30 仍略高于主力线——「不加仓」结论不依赖倍数这一步。
- **K 变化**：K2 由「偏多」改「有争议」（Fed 奖励推定未决）；K3 价格腿深度触发（BTC 远破 $65k）但成交量腿被管理层口径**不支持确认**；K1/K4/K5 待 Q4 财报。
- EV **+8.7% → +8.4%**（几乎不变），但现金利率升到 4.00-4.25% → 24 月年化 4.1% 与现金平手、18 月 5.6% 才过线。

**当前判断更新**：
维持中性偏谨慎 **5/10**、1% 试探、**不加仓**。价格 −12% 与 base −9% 基本对冲，说明这轮下跌是估值环境的重新定价、而非 Coinbase 经营信息；在这种下跌里追加只增加 beta 暴露，不增加胜率。主力等 ≤$84，强买 ≤$77。
'''
t=t[:hdr_end]+new+t[hdr_end:]
open(p,'w',encoding='utf-8').write(t)
print('fffd' if '�' in t else 'ok', len(t))
