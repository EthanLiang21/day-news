# -*- coding: utf-8 -*-
"""B 机 2027-01-01 晚间版 App.tsx / index.html 当期文案补丁。
只替换当期文案与中文注释，保留全部组件结构、门控、类名与既有 UI 基线。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "src" / "App.tsx"
HTML = ROOT / "index.html"

# 【可写/可改】每条均为精确旧串 → 新串；注释说明当期口径与可改范围。
PATCHES = [
    # 行情带 8 项
    ("""              【12-31 早间可改区】中间价为 12-31 09:15 官方值 6.6988（调升 10bp，2022-07 以来首次升破 6.70）；
              A 股与港股为 12-31 盘中快照（非收盘、不标 em.closed；港股元旦前夕半日交易）；
              美股为 12-30 美东真实收盘定稿（em.closed，纳指 −0.83%/标普 −0.84%，三连跌）；
              黄金为 10:33:00 秒级快照（+0.36%，涨绿）、美元为 12-30 收盘 106.97（+0.17%）；
              第 7 项为 BTC 10:31:10 场外连续交易快照 50,951（+5.39%，涨绿，不标收盘价）；数值可改、8 项结构与循环不动。 */""",
     """              【2027-01-01 元旦假期晚间可改区】1 月 1 日 A/H/美股休市，无新中间价与新收盘：
              中间价沿用 12-31 09:15 官方值 6.6988（调升 10bp，2022-07 以来首次升破 6.70）；
              A 股与港股为 12-31 真实收盘定稿（em.closed，沪指 +0.76%、恒指半日市 +0.22%）；
              美股为 12-31 美东真实收盘定稿（em.closed，纳指 −0.96%/标普 −0.90%，四连跌）；
              黄金为 12-31 纽约尾盘收官价 3,577.76（+1.49%，涨绿；非带秒快照）、美元为 12-31 尾盘 107.47（+0.46%）；
              第 7 项为 BTC 01-01 10:40 场外连续交易快照 49,270（−3.17%，跌红，不标收盘价）；数值可改、8 项结构与循环不动。 */"""),
    ("""              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.6988</b><em>12-31 09:15 · 调升 10bp</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,580.33</b><em className="down">12-31 盘中 · −0.09%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,633.38</b><em className="down">12-31 半日盘中 · −0.40%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,538.97</b><em className="up">10:33:00 · +0.36%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>24,729.82</b><em className="down closed">12-30 收 · −0.83%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.97</b><em className="up">12-30 收 · +0.17%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>50,951</b><em className="up">10:31:10 · +5.39%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,331.44</b><em className="down closed">12-30 收 · −0.84%</em></span>""",
     """              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.6988</b><em>12-31 09:15 · 假日沿用</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,610.97</b><em className="up closed">12-31 收 · +0.76%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,773.48</b><em className="up closed">12-31 半日收 · +0.22%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（收官）</span><b>3,577.76</b><em className="up">12-31 尾盘 · +1.49%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>24,493.17</b><em className="down closed">12-31 收 · −0.96%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>107.47</b><em className="up">12-31 尾盘 · +0.46%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>49,270</b><em className="down">01-01 10:40 · −3.17%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,265.61</b><em className="down closed">12-31 收 · −0.90%</em></span>"""),
    # 时点条
    ("""      {/* 【早间行情时点条·12-31】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带秒黄金快照 / 美股 12-30 收盘（settled）/ A/H 12-31 盘中（closed）/ 本周焦点。
          【12-31 早间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">早间 · 快照</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>12-31 09:15</b><em>官方发布 · 调升 10bp</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>10:33:00 快照</b><em>现货带秒 · 见报价卡</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-30 收盘</b><em>真实定稿 · 见报价卡</em></span>
          <span className="ss-pill closed"><i className="ss-dot close" />A/H<b>12-31 盘中</b><em>非收盘 · 港股半日交易</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>年度收官</b><em>鹰派纪要落地 · 初请 · 元旦休市</em></span>
        </span>
      </div>""",
     """      {/* 【早间行情时点条·12-31 结构沿用｜2027-01-01 晚间换文案】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 黄金 12-31 收官价 / 美股 12-31 收盘（settled）/ A/H 12-31 收盘（closed）/ 本周焦点。
          【2027-01-01 晚间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">元旦 · 定稿</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>12-31 09:15</b><em>官方发布 · 假日沿用</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>12-31 尾盘</b><em>收官价 · 见报价卡</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-31 收盘</b><em>真实定稿 · 见报价卡</em></span>
          <span className="ss-pill closed"><i className="ss-dot close" />A/H<b>12-31 收盘</b><em>港股半日市 · 元旦休市</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>跨年收官</b><em>美股四连跌 · 油价金价反弹 · 1-4 复市</em></span>
        </span>
      </div>"""),
    # 晚间四态条
    ("""          【12-31 早间可改区】四枚胶囊的状态标签与当期数值、末尾口径提示（早间由 .theme-night 门控隐藏）。 */}
      {String(D.edition?.label || "").includes("晚间") && <div className="cal-status-strip evening-status" role="note">
        <span className="css-label">定稿与盘前</span>
        <span className="css-pill done"><i className="css-dot" />A/H 最近收盘 <b>12-30 沪指 +0.59% · 恒指 +1.01%（12-31 盘中非收盘）</b></span>
        <span className="css-pill done"><i className="css-dot" />黄金带秒快照 <b>10:33:00 · 见报价卡</b></span>
        <span className="css-pill wait"><i className="css-dot" />美股定稿 <b>12-30 三指数三连跌 · 纪要偏鹰</b></span>
        <span className="css-pill wait"><i className="css-dot" />跨年变量 <b>12-31 21:30 初请 · 元旦休市 · 1 月加息约 85%</b></span>
        <span className="css-note">收盘定稿与带秒快照严格分列 · 美东 22:30 开盘前不虚构 12-31 美股收盘，盘前仅作预期标注</span>
      </div>}""",
     """          【2027-01-01 晚间可改区】四枚胶囊的状态标签与当期口径、末尾说明（早间由 .theme-night 门控隐藏）。 */}
      {String(D.edition?.label || "").includes("晚间") && <div className="cal-status-strip evening-status" role="note">
        <span className="css-label">定稿与假期</span>
        <span className="css-pill done"><i className="css-dot" />A/H 收盘定稿 <b>12-31 沪指 +0.76% · 恒指半日市 +0.22%（元旦休市）</b></span>
        <span className="css-pill done"><i className="css-dot" />黄金收官 <b>12-31 纽约尾盘 · 与 RSI 日收序列分列</b></span>
        <span className="css-pill done"><i className="css-dot" />美股定稿 <b>12-31 四连跌收官 · 全年仍涨 3%—6%</b></span>
        <span className="css-pill wait"><i className="css-dot" />假期变量 <b>1-1 出口管制与铜关税生效 · 1-4 复市 · 1-8 非农</b></span>
        <span className="css-note">1 月 1 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿；现货金收官价、RSI UTC 日收盘序列与 COMEX 期货严格分列，BTC 场外连续不标收盘价</span>
      </div>}"""),
    # 焦点三卡
    ("""      {/* 【今日焦点·12-31 早间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦鹰派纪要与美股三连跌、年度收官 PMI 与人民币走升、AI 合规与具身兑现。按报价去重铁律只写口径/方向不重复点位。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">隔夜美股</span><span className="focus-txt"><b>12-30 三连跌</b>、道指失守 5 万点，成交仅为 20 日均值约 <b>83%</b>；费半 <b className="down">−1.49%</b>、中概金龙 <b className="down">−0.89%</b>，网安板块逆势走强。美股 12-31 尚未开盘，不虚构收盘</span></div>
<div className="focus-chip"><span className="focus-tag">议息与资金</span><span className="focus-txt"><b>12-31 03:00 FOMC 纪要偏鹰</b>：几乎所有与会者认为需进一步加息、两人曾考虑 50bp；1 月加息约 <b>85%—90%</b>，美元创约 22 个月新高，10Y 约 5.06% 压制黄金与高估值成长</span></div>
<div className="focus-chip"><span className="focus-tag">收官主线</span><span className="focus-txt">中国 <b>12 月制造业 PMI 49.5%</b> 连续两月回升、人民币中间价连续三日走升；港股元旦前夕<b>半日交易</b>；AI 编程数据合规与 NSA 后量子清单落地，具身产业链集中走强</span></div>
      </div>""",
     """      {/* 【今日焦点·2027-01-01 晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦美股四连跌与油价跳升、初请低位与 10Y 逼近 5.2%、出口管制生效与 AI/具身跨年突破。按报价去重铁律只写口径/方向不重复点位。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">跨年美股</span><span className="focus-txt"><b>12-31 四连跌收官</b>、三大指数全年仍涨 <b>3.03%—6.14%</b>（近四年最小）；WTI <b className="up">+5.91%</b>、布油 <b className="up">+7.13%</b> 与 10Y 逼近 <b>5.2%</b> 共振压制估值；1 月 1 日休市、1 月 4 日复市</span></div>
<div className="focus-chip"><span className="focus-tag">利率与汇率</span><span className="focus-txt"><b>12-31 21:30 初请 18.8 万</b>低于预期 19.0 万、10Y 创 1999 年来最高年终水平；DXY 尾盘 <b>107.47</b> 逼近 2025-02 以来高位，CME 1 月加息概率约 <b>87.3%</b></span></div>
<div className="focus-chip"><span className="focus-tag">假期主线</span><span className="focus-txt"><b>1 月 1 日出口管制现代化法案与精炼铜 15% 关税生效</b>、中美安排延至 1-10；Grok 5 Beta 与 Optimus Gen 3 同夜落地，微信鸿蒙版安装量破亿</span></div>
      </div>"""),
    # 矩阵口径
    ("""      {/* 【矩阵口径·12-31 早间】采用 12-31 09:15 央行授权 CFETS 官方中间价，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>（<strong>12-31 09:15</strong> 发布，USD/CNY 较前值调升 10 基点，2022-07 以来首次升破 6.70）。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「CNY/MOP」原始口径、未推算冒用；在岸/离岸即期与 DXY 带时点快照均与中间价分层不混用。具体点位见下方矩阵与速览。</div>""",
     """      {/* 【矩阵口径·2027-01-01 晚间】元旦无新中间价，沿用 12-31 09:15 央行授权 CFETS 官方中间价；套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>（<strong>12-31 09:15</strong> 发布，USD/CNY 较前值调升 10 基点、2022-07 以来首次升破 6.70；1 月 1 日元旦休市无新中间价，沿用该官方值不重算）。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「CNY/MOP」原始口径、未推算冒用；在岸/离岸即期与 DXY 带时点快照均与中间价分层不混用。具体点位见下方矩阵与速览。</div>"""),
    ("""        <span className="css-note">12-31 09:15 官方中间价 · 完整 9×9 见下方矩阵</span>""",
     """        <span className="css-note">12-31 09:15 官方中间价 · 元旦假期沿用 · 完整 9×9 见下方矩阵</span>"""),
    # 报价口径与 OVERNIGHT
    ("""      {/* 【报价口径·12-31 早间可改区】黄金为现货金 10:33:00 带秒快照、美股为 12-30 真实收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向着色）。美股为 <strong>12-30 周三真实收盘定稿</strong>（美东 12-31 开盘前不虚构当日收盘）；黄金为<strong>现货金 XAU/USD 10:33:00 带秒快照</strong>（前收由接口字段反推），与 RSI Monitor UTC 日收盘序列及 COMEX 期货严格分列不混用；现货 OTC 多源报价存在分歧，BTC 为场外连续交易快照不标收盘价。点位、涨跌与时间见下方三张报价卡。</div>""",
     """      {/* 【报价口径·2027-01-01 晚间可改区】元旦休市，黄金为 12-31 纽约尾盘收官价（源端非带秒快照）、美股为 12-31 真实收盘；价格金色、涨跌按 q.dir 方向。可改：收官时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向着色）。美股为 <strong>12-31 周四真实收盘定稿</strong>（1 月 1 日元旦休市、1 月 4 日复市，不虚构假日收盘）；黄金为<strong>现货金 XAU/USD 12-31 纽约尾盘收官价 3,577.76（+1.49%，前收由收盘价与涨幅反推，源端非带秒快照）</strong>，FXBus 3,577.03／中新经纬 3,577.17／GoldSpotPrice 1-1 09:53 休市最后成交价 3,576.45 与 COMEX 期金 3,588.9—3,596.7 多源分歧如实并列，并与 RSI Monitor UTC 12-30 日收盘序列 3,527.05 严格分列不混用；BTC 为场外连续交易快照不标收盘价。点位、涨跌与时间见下方三张报价卡。</div>"""),
    ("""        <span className="css-pill done"><i className="css-dot" />美股 <b>12-30 三连跌 · 鹰派纪要落地</b></span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-31 盘中非收盘 · 港股半日交易</b></span>
        <span className="css-pill wait"><i className="css-dot" />跨年 <b>美元盘中触及 107 · 10Y 高位 · 1 月加息约 85%</b></span>
        <span className="css-note">带秒快照、盘中与收盘定稿的时点见报价卡与版本说明，不混用</span>""",
     """        <span className="css-pill done"><i className="css-dot" />美股 <b>12-31 四连跌收官 · 全年仍涨 3%—6%</b></span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-31 收官普涨 · 元旦休市至 1-3</b></span>
        <span className="css-pill wait"><i className="css-dot" />假期 <b>DXY 107.47 · 10Y 约 5.21% · 1 月加息约 87.3%</b></span>
        <span className="css-note">收官价、日收盘序列与场外连续快照的时点见报价卡与版本说明，不混用</span>"""),
    # 隔夜风向四指标
    ("""          本期 VIX 12-30 官方收盘 16.82 已获 Cboe 与 Yahoo 交叉核验，第四格换回 VIX。可写/可改：四张卡的时间与指标数值以及涨跌方向类名（up/down）。 */}
      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 道指</span><b>49,962.51</b><em className="down">−493.43 / −0.98% · 12-30 收盘</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 费半</span><b>9,491.35</b><em className="down">−143.45 / −1.49% · 12-30 收盘</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 中概金龙</span><b>5,194.63</b><em className="down">−0.89% · 12-30 收盘</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · VIX</span><b>16.82</b><em className="up">+8.17% · 12-30 Cboe 收盘</em></div>
      </div>""",
     """          本期第四格换为 10Y 美债收益率（12-31 约 5.21%，1999 年来最高年终水平），因 VIX 12-31 收官值未独立核验故不编造。可写/可改：四张卡的时间与指标数值以及涨跌方向类名（up/down）。 */}
      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 道指</span><b>49,520.78</b><em className="down">−441.73 / −0.88% · 12-31 收盘</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 费半</span><b>−1.6%</b><em className="down">费城半导体 · 12-31 收盘</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 中概金龙</span><b>+0.36%</b><em className="up">12-31 收盘 · 全年 −30.77%</em></div>
        <div className="reopen-cell"><span className="reopen-k">隔夜风向 · 10Y 美债</span><b>5.21%</b><em className="up">约 +15bp · 12-31 尾盘</em></div>
      </div>"""),
    # 折线说明
    ("""        {/* 【折线说明·12-31 早间】日收盘序列末点为 12-30（黄金 RSI Monitor UTC 序列，与现货带秒快照口径不同）；与上方带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-31 全序列复核、末点 12-30 收 3,527.05）；与上方 10:33:00 现货金带秒快照口径不同、不混用；折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="ix" title="纳斯达克综合 IXIC · 日收盘" desc="Yahoo Finance ^IXIC 日收盘单一来源，截至最近交易日 12-30 真实收盘；末点见数据表，折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="sp" title="标普500 SPX · 日收盘" desc="Yahoo Finance ^GSPC 日收盘单一来源，截至最近交易日 12-30 真实收盘；末点见数据表，折线颜色按区间首末涨跌自动计算：涨绿跌红。" />""",
     """        {/* 【折线说明·2027-01-01 晚间】日收盘序列沿用上期定稿、末点仍为 12-30（单一来源未同步更新 12-31，故不以快照混插）；12-31 收官定稿见报价卡与行情带。可改：序列末日与收官价说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，末点 12-30 收 3,527.05；12-31 序列待更新）；与上方 12-31 纽约尾盘现货金收官价口径不同、不混用；折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="ix" title="纳斯达克综合 IXIC · 日收盘" desc="Yahoo Finance ^IXIC 日收盘单一来源，序列末点 12-30 真实收盘；12-31 收官 24,493.17（−0.96%）见报价卡与行情带，不混插不同来源；折线颜色按区间首末涨跌自动计算。" />
        <Sparkline code="sp" title="标普500 SPX · 日收盘" desc="Yahoo Finance ^GSPC 日收盘单一来源，序列末点 12-30 真实收盘；12-31 收官 7,265.61（−0.90%）见报价卡与行情带，不混插不同来源；折线颜色按区间首末涨跌自动计算：涨绿跌红。" />"""),
    # 复制要点
    ("""    /* 【复制要点·12-31 早间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（早间版）2026-12-31｜12-31 09:15 官方中间价 6.6988（调升 10bp、2022-07 以来首次升破 6.70），10:33:00 现货金快照 3,538.97（+12.57/+0.36%），DXY 12-30 收 106.97、BTC 10:31 约 50,951（+5.39%）；A/H 12-31 盘中非收盘：沪指 3,580.33（−0.09%）、恒指 22,633.38（−0.40%，半日交易）；美股 12-30 三连跌，纳指 24,729.82（−0.83%）、标普 7,331.44（−0.84%）；FOMC 纪要偏鹰、10Y 约 5.07%、CME 1 月加息约 85%。焦点：年度收官、鹰派纪要压低成长估值、美存储涨价与鸿蒙跨端升级。`""",
     """    /* 【复制要点·2027-01-01 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构假日收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版·元旦假期）2027-01-01｜1-1 A/H/美股休市，行情为 12-31 收官定稿：官方中间价沿用 6.6988（12-31 09:15、调升 10bp），现货金 12-31 纽约尾盘 3,577.76（+1.49%）、DXY 107.47（+0.46%）、BTC 01-01 10:40 约 49,270（−3.17%，场外连续）；A 股沪指 3,610.97（+0.76%）、恒指半日市 22,773.48（+0.22%）；美股四连跌，纳指 24,493.17（−0.96%）、标普 7,265.61（−0.90%）；初请 18.8 万低于预期、10Y 约 5.21%、CME 1 月加息约 87.3%。焦点：出口管制与铜关税 1-1 生效、油价大涨、Grok 5 与 Optimus Gen 3 跨年亮相、1-4 复市。`"""),
    # 首屏 meta
    ("""            {/* 【首屏版本说明·12-31 早间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>早间版 · MORNING（工作日）</strong> · 生成日期 2026-12-31（北京时间 10:35）｜口径：人民币为 09:15 官方中间价，与在岸/离岸即期、DXY 带时点快照分层；A/H 为 12-31 盘中非收盘（港股半日交易），美股为 12-30 真实收盘（美东 12-31 开盘前不虚构当日收盘）；现货金带秒快照与 RSI UTC 日收序列分列，BTC 不标收盘价。点位与日程见下方行情面板和经济日历</div>""",
     """            {/* 【首屏版本说明·2027-01-01 晚间版】可改版本性质与行情截止时点；不虚构假日收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版 · EVENING（元旦假期）</strong> · 生成日期 2027-01-01（北京时间 15:30）｜口径：1 月 1 日 A/H/美股休市，人民币沿用 12-31 09:15 官方中间价，与在岸/离岸即期、DXY 带时点快照分层；A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金 12-31 纽约尾盘收官价（源端非带秒快照）与 RSI UTC 日收序列及 COMEX 期货分列，BTC 不标收盘价。点位与日程见下方行情面板和经济日历</div>"""),
    # 口径弹窗
    ("""            {/* 【口径弹窗·12-31 早间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              早间版口径：人民币为 <strong>12-31 09:15 央行授权 CFETS 官方中间价</strong>（MOP 采用官方 CNY/MOP 原始口径未推算），与在岸/离岸即期及 DXY 带时点快照分层不混用；黄金为 <strong>现货金 XAU/USD 10:33:00 带秒快照</strong>（前收由接口字段反推；OTC 多源报价存在分歧，正文如实并列），与 RSI Monitor UTC 日收盘序列及 COMEX 期货严格分列；BTC 为场外连续快照，不标收盘价；美股为 <strong>12-30 周三真实收盘定稿</strong>（美东 12-31 开盘前不虚构当日收盘），A/H 为 <strong>12-31 盘中非收盘</strong>、港股元旦前夕半日交易。全部点位、涨跌与时间统一以行情面板三张报价卡与 9×9 矩阵为准，不在说明文字中重复。四板块、七姐妹、特辑与数字先知以 <strong>B 机 12-30 晚间版（20:35）</strong>为锚点去重，特辑 16 条与正文 60 条事件层面完全独立；四板块本期各核验到 15 条。
            </GlassDialogDescription>""",
     """            {/* 【口径弹窗·2027-01-01 晚间版】可改当期中间价/收官时点/收盘日说明；不虚构假日收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              晚间版（元旦假期）口径：1 月 1 日 A/H/美股休市，人民币沿用 <strong>12-31 09:15 央行授权 CFETS 官方中间价</strong>（MOP 采用官方 CNY/MOP 原始口径未推算，1-1 无新中间价不重算），与在岸/离岸即期及 DXY 带时点快照分层不混用；黄金为 <strong>现货金 XAU/USD 12-31 纽约尾盘收官价</strong>（格隆汇 3,577.76/+1.49% 为主口径，前收由收盘价与涨幅反推、源端非带秒快照；FXBus、中新经纬、GoldSpotPrice 及 COMEX 期金多源分歧如实并列），与 RSI Monitor UTC 12-30 日收盘序列严格分列；BTC 为场外连续快照，不标收盘价；美股与 A/H 均为 <strong>12-31 最近真实收盘定稿</strong>（港股半日市，1-4 复市，不虚构假日收盘）。全部点位、涨跌与时间统一以行情面板三张报价卡与 9×9 矩阵为准，不在说明文字中重复。四板块、七姐妹、特辑与数字先知以 <strong>A 机 12-31 早间版（10:35）</strong>为锚点去重，特辑 16 条与正文 60 条事件层面完全独立；四板块本期各核验到 15 条。
            </GlassDialogDescription>"""),
    # 四板块统一 legend
    ("""          <div className="legend">以 B 机 12-30 晚间版（20:35）为锚点，四板块只写其后新增或收盘定稿；延续事件仅补新进展，同源事实只在一处主叙、其余由独立事实替代；未官宣爆料与单方口径均在正文标注。四板块本期各核验到 <strong>15 条</strong>，无凑数条目。</div>""",
     """          <div className="legend">以 A 机 12-31 早间版（10:35）为锚点，四板块只写其后新增或收官定稿；延续事件仅补新进展，同源事实只在一处主叙、其余由独立事实替代；未官宣爆料与单方口径均在正文标注。四板块本期各核验到 <strong>15 条</strong>，无凑数条目。</div>"""),
    # 七姐妹风向与口径
    ("""                <span className="css-pill wait"><i className="css-dot" />七姐妹 <b>12-30 两涨五跌（特斯拉 +0.86%、微软 +0.07%；英伟达 −2.46%、Meta −2.34% 领跌）</b></span>
                <span className="css-pill done"><i className="css-dot" />驱动主线 <b>鹰派纪要 · TPU 竞争与代码安全 · 上海工厂年产破百万</b></span>
              </div>
              {/* 【七姐妹口径·12-31 早间｜股价驱动优先】每家以收盘表现与影响股价的核心催化为主，其余重要动态一句话带过；换期只改本句口径 */}
              <div className="legend">股价为 <strong>12-30 美东周三真实收盘定稿</strong>；每家聚焦影响股价的核心催化，其余重要动态仅一句带过，与正文同源事件以交叉引用代替复述。</div>""",
     """                <span className="css-pill wait"><i className="css-dot" />七姐妹 <b>12-31 一涨六跌（特斯拉 +0.63% 唯一收涨；英伟达 −1.33%、微软 −1.05% 领跌）</b></span>
                <span className="css-pill done"><i className="css-dot" />驱动主线 <b>Optimus Gen 3 演示 · 出口管制法案生效 · 10Y 5.21% 与存储涨价</b></span>
              </div>
              {/* 【七姐妹口径·2027-01-01 晚间｜股价驱动优先】每家以收盘表现与影响股价的核心催化为主，其余重要动态一句话带过；换期只改本句口径 */}
              <div className="legend">股价为 <strong>12-31 美东周四真实收盘定稿</strong>（1 月 1 日元旦休市、1 月 4 日复市）；每家聚焦影响股价的核心催化，其余重要动态仅一句带过，与正文同源事件以交叉引用代替复述。</div>"""),
    # 日历本周关键
    ("""                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>纪要偏鹰落地 · 12-31 初请 · 1 月非农/CPI</b></span>
                <span className="css-note">12-30 芝加哥 PMI 53.9、EIA 原油库存 +496 万桶与 12-31 03:00 FOMC 12 月纪要已公布；12-31 21:30 初请、23:30 EIA 天然气（即将公布）；1-5 ISM 制造业/JOLTS、1-6 ADP、1-7 ISM 服务业/贸易收支、1-8 非农与消费信贷、1-13 CPI、1-14 PPI、1-15 零售销售，12 月 PCE 待 BEA 后续公布</span>""",
     """                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>1-4 复市 · 1-8 非农 · 1-10 中美安排到期 · 1-13 CPI</b></span>
                <span className="css-note">12-31 03:00 FOMC 纪要、21:30 初请 18.8 万、23:30 EIA 天然气 −790 Bcf 与 12-30 贝克休斯 614 部已公布；1-5 ISM 制造业/JOLTS、1-6 ADP、1-7 ISM 服务业/贸易收支、1-8 非农与消费信贷、1-13 CPI、1-14 PPI、1-15 零售销售；12 月 PCE 与耐用品订单待 BEA／商务部公告具体日</span>"""),
    # 页脚
    ("""            {/* 【页脚·12-31 早间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为央行授权 CFETS 官方中间价（12-31 09:15 发布；MOP 为官方原始口径未推算），与在岸/离岸即期、DXY 带时点快照分层；黄金带秒快照与 RSI UTC 日收序列分列，BTC 不标收盘价；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-31 盘中非收盘（港股半日交易），美股为 12-30 真实收盘定稿（美东 12-31 开盘前不虚构当日收盘）；点位统一见行情面板，同源数据不在说明文字中重复。以 B 机 12-30 晚间版（20:35）为锚点只写新增或定稿，四板块各 15 条、特辑 16 条与正文事件层面完全独立。<br />""",
     """            {/* 【页脚·2027-01-01 晚间】可改当期口径文字；涨绿跌红、不虚构假日收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为央行授权 CFETS 官方中间价（12-31 09:15 发布、1-1 元旦沿用；MOP 为官方原始口径未推算），与在岸/离岸即期、DXY 带时点快照分层；黄金 12-31 纽约尾盘收官价（非带秒快照）与 RSI UTC 日收序列及 COMEX 期货分列，BTC 不标收盘价；折线颜色按区间首末涨跌自动计算（涨绿跌红）。1 月 1 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿（港股半日市，1-4 复市，不虚构假日收盘）；点位统一见行情面板，同源数据不在说明文字中重复。以 A 机 12-31 早间版（10:35）为锚点只写新增或定稿，四板块各 15 条、特辑 16 条与正文事件层面完全独立。<br />"""),
]

HTML_PATCH = (
    "<title>每日重点资讯与行情日报 · 2026-12-31 早间版</title>",
    "<title>每日重点资讯与行情日报 · 2027-01-01 晚间版（元旦假期）</title>",
)


def apply(path, patches):
    src = path.read_text(encoding="utf-8")
    for i, (old, new) in enumerate(patches):
        cnt = src.count(old)
        assert cnt == 1, f"{path.name} patch #{i+1}: expected 1 match, got {cnt}"
        src = src.replace(old, new, 1)
    path.write_text(src, encoding="utf-8")
    print(f"OK: {path.name} ({len(patches)} patches)")


if __name__ == "__main__":
    apply(APP, PATCHES)
    apply(HTML, [HTML_PATCH])
