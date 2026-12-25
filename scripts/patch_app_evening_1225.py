# -*- coding: utf-8 -*-
"""2026-12-25 工作日晚间版 App.tsx / report.css / index.html 当期文案与可见优化补丁。
【可写/可改】下列文案中的数值、时点与焦点按当期核验稿修改；
红线：所有 .ss-focus/.settled/.closed/.q-badge/.tape em.closed/.weekend-notice、
A 机「速览·双值」「今日/早间时点」「假期时段」、B 机「口径四态」「本周关键」「七姐妹盘前风向」
均完整保留，新增文字加中文注释，全站无左侧纯色竖条、零新增 WebGL。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "src" / "App.tsx"
CSS = ROOT / "src" / "report.css"
IDX = ROOT / "index.html"
s = APP.read_text(encoding="utf-8")

# ---------- 精确块替换 ----------
PATCHES = [
    # 1. 特辑主线速览：早间 → 晚间，只换文案与类名不动
    ("""        {/* 【12-25 早间主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把圣诞节早间四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；B 机保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">早间主线</span>
          <span className="css-pill done"><i className="css-dot" />人民币 <b>中间价 6.7004（升 36bp）</b></span>
          <span className="css-pill done"><i className="css-dot" />隔夜美股 <b>纳指 +0.63% · 标普 +0.71%</b></span>
          <span className="css-pill wait"><i className="css-dot" />假期时段 <b>港美股/欧股/美债全天休市</b></span>
          <span className="css-pill wait"><i className="css-dot" />地缘与政策 <b>芯片法案表态 · 以伊筹划</b></span>
          <span className="css-note">四条主线同源归并 · 详见下方 16 条纵深</span>
        </div>""",
     """        {/* 【12-25 晚间主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把圣诞节晚间四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；A 机保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">晚间主线</span>
          <span className="css-pill done"><i className="css-dot" />A 股 <b>收盘 −0.72% ·  ETF 天量托底</b></span>
          <span className="css-pill done"><i className="css-dot" />人民币 <b>中间价 6.7004 · 晚间离岸 6.6799</b></span>
          <span className="css-pill done"><i className="css-dot" />加密与黄金 <b>BTC 站上 5 万 · 金 3,634.34 僵持</b></span>
          <span className="css-pill wait"><i className="css-dot" />节后变量 <b>12-28 复市 · 12-31 纪要</b></span>
          <span className="css-note">四条主线同源归并 · 详见下方 16 条纵深</span>
        </div>"""),

    # 2. 行情带 8 项：A 股收盘定稿 + em.closed，港股保持 12-24 半日市，美股 12-24 收盘，黄金/BTC 晚间快照
    ("""              【12-25 早间可改区】中间价为 12-25 09:15 官方值 6.7004（升 36bp）；
              A 股为 12-25 10:55 盘中快照（非收盘，沪指−0.24%），港股 12-25 圣诞休市；
              恒指 em.closed 为 12-24 半日市收盘 22,697.41（+0.46%，12:08 收），不虚构 12-25 港股收盘；
              美股为 12-24 平安夜提前收盘（em.closed，纳指+0.63%/标普+0.71%），12-25 全天休市；
              黄金为 02:45 现货金假期快照 3,636.76（涨绿）、美元 10:40 报 106.13（−0.19%）；
              第 7 项为 BTC 约 49,400（09:43 +4.88%/24h，场外连续交易不带收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7004</b><em>12-25 09:15 · 升 36bp</em></span>
              <span className="tape-item"><span>上证指数（盘中）</span><b>3,575.10</b><em className="down">10:55 · −0.24%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,697.41</b><em className="up closed">12-24 12:08 收 · +0.46%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,636.76</b><em className="up">02:45 · +0.35%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,187.15</b><em className="up closed">12-24 收 · +0.63%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.13</b><em className="down">10:40 · −0.19%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>49,400</b><em className="up">09:43 · +4.88%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,430.93</b><em className="up closed">12-24 收 · +0.71%</em></span>
            </span>
          ))}""",
     """              【12-25 晚间可改区】中间价为 12-25 09:15 官方值 6.7004（升 36bp，晚间沿用不重算）；
              A 股为 12-25 收盘定稿（em.closed，沪指−0.72%，超 4700 股下跌），港股 12-25 圣诞休市；
              恒指 em.closed 为 12-24 半日市收盘 22,697.41（+0.46%，12:08 收），不虚构 12-25 港股收盘；
              美股为 12-24 平安夜提前收盘（em.closed，纳指+0.63%/标普+0.71%），12-25 全天休市；
              黄金为 15:24 现货金假期僵持快照 3,634.34（0.00%）、美元 20:31 报 106.13（−0.19%）；
              第 7 项为 BTC 50,343（20:11 +4.21%/24h，场外连续交易不带收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7004</b><em>12-25 09:15 · 升 36bp</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,557.74</b><em className="down closed">15:00 收 · −0.72%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,697.41</b><em className="up closed">12-24 12:08 收 · +0.46%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,634.34</b><em>15:24 · 0.00%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,187.15</b><em className="up closed">12-24 收 · +0.63%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.13</b><em className="down">20:31 · −0.19%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>50,343</b><em className="up">20:11 · +4.21%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,430.93</b><em className="up closed">12-24 收 · +0.71%</em></span>
            </span>
          ))}"""),

    # 3. 交易日行情时点条：5 胶囊与 .ss-focus/.settled/.closed 类名不动，A 股改收盘
    ("""      {/* 【交易日行情时点条·12-25 早间】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-24 收盘（settled）/ A股盘中+港股休市 / 本周焦点。
          【12-25 早间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">交易日 · 早间</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>09:15</b><em>6.7004（升 36bp）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>02:45 快照</b><em>3,636.76 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-24 收盘</b><em>25,187.15 / 7,430.93</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>10:55 盘中 / 港股休市</b><em>沪指 3,575.10 · 恒指 12-24 收</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>圣诞节休市</b><em>央行 2000 亿 MLF · 芯片法案表态 · 12-31 初请与纪要</em></span>
        </span>
      </div>""",
     """      {/* 【交易日行情时点条·12-25 晚间】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-24 收盘（settled）/ A股 12-25 收盘 + 港股休市（closed）/ 本周焦点。
          【12-25 晚间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">交易日 · 晚间</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>09:15</b><em>6.7004（晚间沿用）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>15:24 快照</b><em>3,634.34 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-24 收盘</b><em>25,187.15 / 7,430.93</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>15:00 收盘 / 港股休市</b><em>沪指 3,557.74 · 恒指 12-24 收</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>圣诞节休市</b><em>12-25 A 股放量普跌 · 12-28 复市 · 12-31 初请与纪要</em></span>
        </span>
      </div>"""),

    # 4. 早间时点 → 晚间时点，保留胶囊条结构
    ("""      {/* 【12-25 A机早间可改区】保留「今日时点」胶囊条结构与类名，只换早间时点文案；
          可写/可改：胶囊中的时点与数值，圣诞休市说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">早间时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7004（升 36bp）</b></span>
        <span className="css-pill done"><i className="css-dot" />02:00 <b>美股 12-24 提前收市两连阳</b></span>
        <span className="css-pill done"><i className="css-dot" />02:45 <b>现货金 3,636.76</b></span>
        <span className="css-pill done"><i className="css-dot" />10:40 <b>美元 106.13 · 离岸 6.6799</b></span>
        <span className="css-pill wait"><i className="css-dot" />10:55 <b>A 股盘中，15:00 收盘待定</b></span>
        <span className="css-note">圣诞节休市 · 12-24 21:30 无初请发布 · 下次初请 12-31 21:30</span>
      </div>""",
     """      {/* 【12-25 B机晚间可改区】保留「今日时点」胶囊条结构与类名，只换晚间时点文案；
          可写/可改：胶囊中的时点与数值，圣诞休市说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">晚间时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7004（升 36bp）</b></span>
        <span className="css-pill done"><i className="css-dot" />15:00 <b>A 股收盘 · 沪指 −0.72%</b></span>
        <span className="css-pill done"><i className="css-dot" />15:24 <b>现货金 3,634.34（僵持）</b></span>
        <span className="css-pill done"><i className="css-dot" />20:11 <b>BTC 50,343（站上 5 万）</b></span>
        <span className="css-pill done"><i className="css-dot" />20:31 <b>美元 106.13 · 离岸 6.6799</b></span>
        <span className="css-note">圣诞节休市 · 12-24 21:30 无初请发布 · 下次初请 12-31 21:30</span>
      </div>"""),

    # 5. 假期时段条：修正 A 机 12-26 复市日期为 12-28，并新增本期可见优化「复市时钟」三节点横排
    ("""      <div className="cal-status-strip" role="note">
        <span className="css-label">假期时段</span>
        <span className="css-pill done"><i className="css-dot" />12-25 <b>A 股 09:30–15:00 正常交易</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-25 <b>港股/美股/欧股/美债全天休市</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-26 <b>美股恢复 · 港股 12-26 复市</b></span>
        <span className="css-note">美股 12-24 美东 13:00＝北京 12-25 02:00 已提前收市 · 现货金报价假期停滞，不虚构 12-25 收盘价</span>
      </div>""",
     """      <div className="cal-status-strip" role="note">
        <span className="css-label">假期时段</span>
        <span className="css-pill done"><i className="css-dot" />12-25 <b>A 股 09:30–15:00 已收盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-25 <b>港股/美股/欧股/美债全天休市</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-28 <b>A 股/港股/美股同步复市</b></span>
        <span className="css-note">美股 12-24 美东 13:00＝北京 12-25 02:00 已提前收市 · 现货金报价假期停滞，不虚构 12-25 收盘价（12-26/27 为周末休市）</span>
      </div>
      {/* 【12-25 B机本期可见排版优化｜节后复市三节点横排】在「假期时段」胶囊条下方新增一行三等分横排卡片，
          把「12-28 跨市场复市 / 12-31 FOMC 纪要 / 12-31 初请」三个节后方向性节点并列前置；
          读者不必在日历 table 与假期说明之间来回比对即可确认下一交易与事件时点。
          复用纯 CSS 网格 .reopen-grid/.reopen-cell：桌面三列、820px 以下单列，顶部 2px 横向渐隐高光线、
          四周 1px 细描边（非左侧纯色竖条）、tabular-nums 等宽数字、无动画、无 WebGL；A 机下期保留结构只换文案。
          可写/可改：三张卡的时间与事件文案，以及卡片配色（在 src/report.css 的 .reopen-* 规则）。 */}
      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 01</span><b>12-28（周一）</b><em>A 股 / 港股 / 美股同步恢复常规交易，港股通同步恢复服务</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 02</span><b>12-31 03:00</b><em>FOMC 12 月会议纪要公布，节后首个方向性宏观事件</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 03</span><b>12-31 21:30</b><em>当周初请失业金（前值 18.1 万 / 预期 18.5 万）</em></div>
      </div>"""),

    # 6. 焦点三卡：晚间收盘定稿与晚间新增
    ("""      {/* 【今日焦点·12-25 A机早间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦人民币中间价升 36bp 与央行 MLF、隔夜美股两连阳与现货金假期快照、A股盘中回落与休市错位。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">汇率与政策</span><span className="focus-txt">USD/CNY 中间价 <b>6.7004（升 36bp）</b>、CNY/MOP 官方 <b>1.2054</b>；10:40 离岸 <b className="up">6.6799（−0.42%）</b>、美元 <b className="down">106.13（−0.19%）</b>；央行开展 <b>2000 亿元 MLF</b> 实现全月等量对冲</span></div>
<div className="focus-chip"><span className="focus-tag">隔夜美股与商品</span><span className="focus-txt">12-24 提前收市两连阳：纳指 <b className="up">25,187.15（+0.63%）</b>、标普 <b className="up">7,430.93（+0.71%）</b>、道指 <b className="up">+0.86%</b>，费半 <b className="down">9,743.25（−0.90%）</b>；现货金 <b className="up">3,636.76（02:45 +0.35%）</b>、BTC <b className="up">约 49,400（+4.88%）</b></span></div>
<div className="focus-chip"><span className="focus-tag">A 股与假期</span><span className="focus-txt">A 股 10:55 盘中：沪指 <b className="down">3,575.10（−0.24%）</b>、深成指 <b className="down">−0.97%</b>、创业板 <b className="down">−1.13%</b>；港美股/欧股/美债 <b>12-25 全天休市</b>；芯片出口管制法案签署表态与以伊筹划为节后变量</span></div>
      </div>""",
     """      {/* 【今日焦点·12-25 B机晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦 A 股放量普跌与 ETF 天量托底、汇率双口径与黄金/BTC 晚间快照、AI 编程与具身安全及停火分歧。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">A 股收盘</span><span className="focus-txt">沪指 <b className="down">3,557.74（−0.72%）</b>、深成指 <b className="down">−1.60%</b>、创业板 <b className="down">−2.18%</b>、科创50 <b className="down">−2.25%</b>；成交约 <b>1.23 万亿</b>、超 4700 股下跌，稀土 <b className="up">+5.12%</b> 领涨，宽基 ETF 爆量托底与 2750 亿定增护盘</span></div>
<div className="focus-chip"><span className="focus-tag">汇率与商品</span><span className="focus-txt">中间价 <b>6.7004（升 36bp）</b>晚间沿用，20:31 离岸 <b className="up">6.6799（−0.42%）</b>、美元 <b className="down">106.13（−0.19%）</b>；现货金 <b>3,634.34（15:24 僵持）</b>、BTC <b className="up">50,343（20:11 +4.21%）</b>站上 5 万；美股 12-24 纳指 <b className="up">+0.63%</b>、12-25 休市</span></div>
<div className="focus-chip"><span className="focus-tag">AI 与地缘</span><span className="focus-txt"><b>ChatGPT/Codex 声音生成</b>、<b>腾讯 Hy4.1 flash</b> 与 <b>ArmedAgent</b> 具身安全评测；美军拟撤部分驻中东兵力（未证实）与马克龙对伊施压并行，俄乌三轮停火监督机制存争议</span></div>
      </div>"""),

    # 7. 矩阵口径注释与速览·双值末尾说明
    ("""      {/* 【矩阵口径·12-25 早间】以当日 09:15 官方中间价为单一来源，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}""",
     """      {/* 【矩阵口径·12-25 晚间】晚间沿用当日 09:15 官方中间价不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}"""),
    ("""        <span className="css-note">12-25 09:15 官方中间价 · 10:40 离岸即期 6.6799（−0.42%）与中间价分层 · 完整 9×9 见下方矩阵</span>""",
     """        <span className="css-note">12-25 09:15 官方中间价（晚间沿用不重算） · 20:31 离岸即期 6.6799（−0.42%）与中间价分层 · 完整 9×9 见下方矩阵</span>"""),

    # 8. OVERNIGHT 条与口径四态
    ("""        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-24 提前收盘两连阳</b></span>
        <span className="css-pill done"><i className="css-dot" />港股 <b>12-24 半日市收 · 12-25 休市</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>02:45 3,636.76</b></span>
        <span className="css-note">费半 −0.90% 与芯片法案表态拉锯 · A 股 10:55 盘中三大指数回落 · 美元 106.13 · BTC 约 49,400 · 12-25 欧美港休市</span>
      </div>
      {/* 【12-24 B机本期可见排版优化｜口径四态】保留四枚胶囊结构与类名，只换 12-25 早间时点文案；
          收盘定稿 / 带时点快照 / 待公布 / 节前收市四类口径并列前置。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>美股 12-24 · 港股 12-24 半日市</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 02:45 · 美元 10:40 · A股 10:55 盘中</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>A 股 15:00 收盘 · 12-31 初请与纪要</b></span>
        <span className="css-pill wait"><i className="css-dot" />全天休市 <b>12-25 港美股/欧股/美债/CME</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7004 与离岸即期 6.6799 分层不混用</span>
      </div>""",
     """        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A 股 <b>12-25 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-24 提前收盘两连阳</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>15:24 3,634.34 · BTC 20:11 50,343</b></span>
        <span className="css-note">沪指 −0.72% 放量普跌 · 费半 −0.90% · 美元 106.13 · 12-25 港美股/欧股/美债全天休市</span>
      </div>
      {/* 【12-25 B机保留口径四态｜全天休市口径】保留四枚胶囊结构与类名，只换晚间时点文案；
          收盘定稿 / 带时点快照 / 待公布 / 全天休市四类口径并列前置。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>A 股 12-25 · 美股 12-24 · 港股 12-24</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 15:24 · 美元/BTC 20:31 · 离岸 20:31</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>12-28 复市 · 12-31 03:00 纪要 · 21:30 初请</b></span>
        <span className="css-pill wait"><i className="css-dot" />全天休市 <b>12-25 港美股/欧股/美债/CME</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7004 与离岸即期 6.6799 分层不混用</span>
      </div>"""),

    # 9. 折线说明黄金快照时点
    ("""        {/* 【折线说明·12-25 早间】日收盘序列末点为 12-24（黄金 RSI Monitor UTC 12-24 收 3,642.24，与现货 02:45 快照昨收口径不同）；与上方带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-24 收 3,642.24）；与上方 02:45 现货金假期快照 3,636.76 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />""",
     """        {/* 【折线说明·12-25 晚间】日收盘序列末点为 12-24（黄金 RSI Monitor UTC 12-24 收 3,642.24，与现货 15:24 假期僵持快照口径不同）；与上方带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-24 收 3,642.24）；与上方 15:24 现货金假期僵持快照 3,634.34 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />"""),

    # 10. 日历「本周关键」胶囊与说明
    ("""                {/* 【12-22 A机本期可见排版优化｜本周关键胶囊】保留结构与类名，12-25 早间版只换当期文案，
                    读者不逐行扫描日历即可先看到 12-24 无初请发布、12-25 圣诞休市与 12-31 初请/FOMC 纪要。
                    复用既有 .css-pill/.css-dot 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字、
                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>12-25 休市 · 12-31 初请与纪要</b></span>
                <span className="css-note">官方 DOL 周报确认 12-24 21:30 无初请发布；最新初请 18.1 万出自 12-23 21:30，下次 12-31 21:30；FOMC 纪要为北京时间 12-31 03:00（B 机 12-24 晚间版「12-30 03:00」系时区错位，本期更正）</span>""",
     """                {/* 【12-22 A机本期可见排版优化｜本周关键胶囊】保留结构与类名，12-25 晚间版只换当期文案，
                    读者不逐行扫描日历即可先看到 12-25 圣诞休市与 12-28 复市、12-31 初请/FOMC 纪要。
                    复用既有 .css-pill/.css-dot 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字、
                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>12-28 复市 · 12-31 初请与纪要</b></span>
                <span className="css-note">官方 DOL 周报确认 12-24 21:30 无初请发布；最新初请 18.1 万出自 12-23 21:30，下次 12-31 21:30（预期 18.5 万）；FOMC 纪要为北京时间 12-31 03:00；12-25 欧美港休市，12-28 起恢复常规数据</span>"""),
]

for i, (old, new) in enumerate(PATCHES, 1):
    if old not in s:
        raise SystemExit("PATCH %d NOT FOUND:\n%s" % (i, old[:300]))
    if s.count(old) != 1:
        raise SystemExit("PATCH %d NOT UNIQUE: %d" % (i, s.count(old)))
    s = s.replace(old, new, 1)

# ---------- 单行长文案替换（按唯一前缀定位整行） ----------
LINE_PATCHES = [
    # 报价口径 legend
    ('      <div className="legend">颜色约定：',
     '      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向；0.00% 表示假期报价僵持）。美股为最近真实收盘 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；纳指 25,187.15 +158.19/+0.63%；标普 7,430.93 +52.49/+0.71%；道指 50,539.15 +432.69/+0.86%；费半 9,743.25 −88.0/−0.90%；东财/westock/Investing.com/第一财经多源一致，成交 104.2 亿股远低于 20 日均值 186 亿股；<strong>12-25 圣诞节美股全天休市，不虚构新收盘价</strong>）；黄金为<strong>现货金 XAU/USD</strong> <strong>15:24 假期僵持快照 3,634.34</strong>（0.00%，日内高 3,662.48 / 低 3,606.24，金投网；东财「隔夜欧美」COMEX 黄金 3,651.5/+0.91%、白银 42.81/+2.40% 为 12-24 13:45 美东延时旧价，westock fuGC 亦标 isDelayed；RSI Monitor UTC 12-24 日收盘 3,642.24 属独立日收盘序列，三者严格分列不混用）。COMEX 期货价仅在金融板块作期货说明，不冒充现货。</div>'),
    # 复制要点
    ('    const text = `每日重点资讯与行情日报（早间版）2026-12-25｜',
     '    /* 【复制要点·12-25 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */\n'
     '    const text = `每日重点资讯与行情日报（晚间版）2026-12-25｜USD/CNY 12-25 官方中间价 6.7004（升 36bp，晚间沿用；MOP 官方 1.2054），20:31 离岸 6.6799（−0.42%）、美元 106.13（−0.19%）；A 股 12-25 收盘：沪指 3,557.74（−0.72%）、深成指 10,310.05（−1.60%）、创业板 2,189.33（−2.18%）、科创50 −2.25%，成交约 1.23 万亿、超 4700 股下跌，港股圣诞休市；美股 12-24 提前收盘两连阳：纳指 25,187.15（+0.63%）、标普 7,430.93（+0.71%）、道指 +0.86%，费半 −0.90%，12-25 全天休市；现货黄金 3,634.34（15:24 假期僵持 0.00%）、BTC 50,343（20:11 +4.21%，站上 5 万）、10Y 美债 5.032%（12-24 尾盘）。焦点：12-28 跨市场复市、12-31 03:00 FOMC 纪要与 21:30 初请、2750 亿银行保险定增与宽基 ETF 天量托底、ChatGPT/Codex 声音生成与腾讯 Hy4.1 flash、美军拟撤中东兵力（未证实）与俄乌三轮停火分歧。`'),
    # 首屏版本说明
    ('            <div className="meta">版本：<strong>早间版（圣诞节）</strong>',
     '            <div className="meta">版本：<strong>晚间版（圣诞节）</strong> · 生成日期 2026-12-25（北京时间）｜行情截止：人民币为 12-25 09:15 官方中间价 6.7004（升 36bp，晚间沿用不重算；MOP 官方 1.2054；20:31 离岸 6.6799/−0.42% 与中间价分层）；A 股为 12-25 收盘定稿（沪指 3,557.74/−0.72%、深成指 −1.60%、创业板 −2.18%、科创50 −2.25%，成交约 1.23 万亿），港股 12-25 全天休市、最近收盘为 12-24 半日市恒指 22,697.41/+0.46%；美股为 12-24 平安夜提前收盘定稿（纳指 25,187.15/+0.63%、标普 7,430.93/+0.71%、费半 −0.90%），12-25 圣诞节全天休市不虚构新收盘；现货金 15:24 假期僵持快照 3,634.34、美元 20:31 报 106.13、BTC 20:11 报 50,343 均为带时点快照；12-28 复市，下次初请 12-31 21:30、FOMC 纪要 12-31 03:00</div>'),
    # 口径弹窗
    ('              早间版口径：人民币为 <strong>12-25 09:15',
     '              晚间版口径：人民币为 <strong>12-25 09:15 央行授权 CFETS 官方值 6.7004</strong>（较 12-24 调升 36 基点，晚间沿用不重算；MOP 为官方 1.2054 原始口径，未推算；中国经济网、上证报、中新网多源一致；20:31 离岸 USD/CNY 6.6799 −0.42%、美元指数 106.13 −0.19% 为即期快照，与中间价分层不混用）；黄金为 <strong>现货金 XAU/USD</strong>「15:24 金投网假期僵持快照 3,634.34，0.00%，日内高 3,662.48/低 3,606.24；东财隔夜欧美 COMEX 3,651.5/+0.91% 与白银 42.81/+2.40% 实为 12-24 13:45 美东收盘延时旧价，westock fuGC 标注 isDelayed」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）分开不混用，圣诞假期报价停滞不可冒充实时成交；COMEX 期货价仅在金融板块作期货说明；BTC CoinGlass 20:11:05 报 50,343.24（+4.21%/24h，站上 5 万美元；24h 爆仓 3.08 亿美元空单占优）为带时点值，场外品种不标为收盘价；A 股为 <strong>12-25 收盘定稿</strong>（沪指 3,557.74 −0.72%、深成指 10,310.05 −1.60%、创业板 2,189.33 −2.18%、科创50 1,234.62 −2.25%、沪深300 3,902.84 −0.68%，734 涨/4786 跌/90 跌停，沪深京成交约 1.23–1.235 万亿；部分媒体写沪指 −0.73%，以行情接口价差 −0.72% 为准），港股 12-25 圣诞全天休市、最近收盘为 12-24 半日市（恒指 22,697.41 +0.46%、12:08 收）；美股为 <strong>12-24 周四平安夜提前收盘定稿</strong>（纳指 25,187.15 +0.63%、标普 7,430.93 +0.71%、道指 50,539.15 +0.86%、费半 9,743.25 −0.90%，成交 104.2 亿股），12-25 全天休市不虚构新收盘；官方 DOL 周报确认 12-24 21:30 无初请发布，最新 18.1 万出自 12-23，下次 12-31 21:30，FOMC 纪要为北京 12-31 03:00，12-28 跨市场复市。四板块与七姐妹、特辑、oracle 以 <strong>A 机 12-25 早间版（10:55）</strong>为锚点去重，只写其后新增进展或收盘定稿，同源数据在面板内只出现一次；四板块本期各核验到 15 条。'),
    # 板块去重说明
    ('                <div className="legend">按 B 机 12-24 晚间版（20:40）',
     '                <div className="legend">按 A 机 12-25 早间版（10:55）已推送锚点去重，四板块只写其后新增进展或 12-25 收盘定稿；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 GPU/显卡、CPU/DCU、操作系统、半导体、旗舰终端分品类，同源事件只在一处出现。四板块本期各核验到 <strong>15 条</strong>可核验信息，无凑数条目。</div>'),
    # 七姐妹口径
    ('              <div className="legend">股价为 <strong>12-24 周四平安夜提前收盘</strong>',
     '              <div className="legend">股价为 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；东财/westock/公开行情多源一致），各卡「动态」只写 A 机 12-25 早间版（10:55）之后的新增进展，延续事件不重复已推送锚点；12-25 美股全天休市不虚构新收盘，窗口内无实质本体公告的公司已如实标注。</div>'),
    # 页脚
    ('            <strong>口径与去重说明</strong>｜人民币为 12-25 09:15',
     '            <strong>口径与去重说明</strong>｜人民币为 12-25 09:15 官方中间价 6.7004（较 12-24 升 36bp，晚间沿用不重算；MOP 官方 1.2054 原始口径），20:31 离岸即期 6.6799（−0.42%）与中间价分层；黄金为现货金 XAU/USD「15:24 假期僵持快照 3,634.34、0.00%」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）及东财 COMEX 12-24 延时旧价 3,651.5 分开不混用；美元 20:31 报 106.13（−0.19%）、BTC 20:11 报 50,343.24（+4.21%）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A 股为 12-25 收盘定稿（沪指 3,557.74 −0.72%、创业板 −2.18%，成交约 1.23 万亿），港股 12-25 圣诞休市、最近收盘为 12-24 半日市恒指 22,697.41（+0.46%）；美股为 12-24 平安夜提前收盘定稿（纳指 +0.63%、标普 +0.71%、费半 −0.90%），12-25 全天休市不虚构新收盘，12-28 跨市场复市。所有数值源自 12-25 晚间核验稿，以 A 机 12-25 早间版（10:55）为锚点只写新增或收盘定稿，同源数据在面板内只出现一次；四板块各 15 条。<br />'),
]

for prefix, newline in LINE_PATCHES:
    hits = [i for i, l in enumerate(s.splitlines()) if l.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit("LINE PREFIX NOT UNIQUE (%d): %s" % (len(hits), prefix[:90]))
    lines = s.splitlines(keepends=True)
    lines[hits[0]] = newline + "\n"
    # 复制要点上一行已有中文注释，避免重复注释：若新行自带注释则删除紧邻的旧注释行
    if newline.lstrip().startswith('/* 【复制要点') and hits[0] > 0 and '复制要点' in lines[hits[0] - 1]:
        del lines[hits[0] - 1]
    s = "".join(lines)

APP.write_text(s, encoding="utf-8", newline="\n")

# ---------- report.css：新增「节后复市三节点横排」样式 ----------
c = CSS.read_text(encoding="utf-8")
MARK = "/* 【引擎级无障碍·减少动态效果】"
CSS_ADD = """/* 【12-25 B机本期可见排版优化｜节后复市三节点横排】.reopen-grid 为三等分卡片网格，
   桌面三列并排、820px 以下单列，顶部 2px 横向渐隐高光线（非左侧纯色竖条）、四周 1px 细描边、
   tabular-nums 等宽数字、纯 CSS 无动画无 WebGL；可改：卡片背景/描边/文字颜色与列数。 */
.reopen-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0 0 16px}
.reopen-cell{position:relative;display:flex;flex-direction:column;gap:4px;padding:10px 13px 11px;
  border:1px solid rgba(91,110,225,.22);border-radius:14px;background:rgba(241,245,249,.62);
  backdrop-filter:blur(8px);min-width:0;overflow:hidden}
.reopen-cell::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;
  background:linear-gradient(90deg,var(--ui-bar),rgba(91,110,225,0) 78%)}
.reopen-k{font-size:10px;font-weight:800;letter-spacing:.1em;color:#64748b}
.reopen-cell b{font-size:14px;font-weight:800;color:var(--ui-num);font-variant-numeric:tabular-nums}
.reopen-cell em{font-style:normal;font-size:11.5px;line-height:1.5;color:#475569}
@media(max-width:820px){.reopen-grid{grid-template-columns:1fr}}

"""
if ".reopen-grid" not in c:
    assert MARK in c, "CSS anchor not found"
    c = c.replace(MARK, CSS_ADD + MARK, 1)
    CSS.write_text(c, encoding="utf-8", newline="\n")

# ---------- index.html 标题 ----------
t = IDX.read_text(encoding="utf-8")
t = t.replace("每日重点资讯与行情日报 · 2026-12-25 早间版",
              "每日重点资讯与行情日报 · 2026-12-25 晚间版", 1)
assert "每日重点资讯与行情日报 · 2026-12-25 晚间版" in t
IDX.write_text(t, encoding="utf-8", newline="\n")

# ---------- 硬断言：关键晚间标识与早间残留 ----------
assert "早间版（圣诞节）" not in s and "早间主线" not in s
assert "晚间版（圣诞节）" in s and "晚间主线" in s and "晚间时点" in s
assert "口径四态" in s and "速览·双值" in s and "reopen-grid" in s
assert "3,575.10" not in s and "3,636.76" not in s and "49,400" not in s
print("OK: App.tsx + report.css + index.html patched for 12-25 evening; blocks", len(PATCHES),
      "lines", len(LINE_PATCHES), "css added", ".reopen-grid" in c)
