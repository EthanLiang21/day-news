# -*- coding: utf-8 -*-
"""12-26 周末版 App.tsx 当期文案补丁：保留全部既有结构与 CSS，只换文案并新增一条纯 CSS 双口径对照条。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'src' / 'App.tsx'
s = P.read_text(encoding='utf-8')

PATCHES = [
    # 1. 特辑主线速览
    ('''        {/* 【12-25 晚间主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把圣诞节晚间四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；A 机保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">晚间主线</span>
          <span className="css-pill done"><i className="css-dot" />A 股 <b>收盘 −0.72% ·  ETF 天量托底</b></span>
          <span className="css-pill done"><i className="css-dot" />人民币 <b>中间价 6.7004 · 晚间离岸 6.6799</b></span>
          <span className="css-pill done"><i className="css-dot" />加密与黄金 <b>BTC 站上 5 万 · 金 3,634.34 僵持</b></span>
          <span className="css-pill wait"><i className="css-dot" />节后变量 <b>12-28 复市 · 12-31 纪要</b></span>
          <span className="css-note">四条主线同源归并 · 详见下方 16 条纵深</span>
        </div>''',
     '''        {/* 【12-26 周末主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把周末窗口四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；下期保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">周末主线</span>
          <span className="css-pill done"><i className="css-dot" />休市口径 <b>沿用 12-25 中间价 6.7004 · 美股 12-24 收</b></span>
          <span className="css-pill done"><i className="css-dot" />双值分列 <b>现货金 05:57:40 快照 3,634.34 · BTC 11:39 49,450</b></span>
          <span className="css-pill done"><i className="css-dot" />AI 与终端 <b>编码基准审计 · 具身 RSI · 鸿蒙 7 不限量</b></span>
          <span className="css-pill wait"><i className="css-dot" />下周变量 <b>12-28 复市 · 12-31 FOMC 纪要</b></span>
          <span className="css-note">四条主线同源归并 · 详见下方 16 条纵深</span>
        </div>'''),

    # 2. 行情带注释与 8 项（4 枚 em.closed × 2 组 = 8 枚）
    ('''              【12-25 晚间可改区】中间价为 12-25 09:15 官方值 6.7004（升 36bp，晚间沿用不重算）；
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
          ))}''',
     '''              【12-26 周末可改区】中间价为 12-25 09:15 官方值 6.7004（升 36bp，周末无新中间价沿用不重算）；
              A 股为 12-25 收盘定稿（em.closed，沪指−0.72%），港股 12-25/26 休市；
              恒指 em.closed 为 12-24 半日市收盘 22,697.41（+0.46%，12:08 收），不虚构周末收盘；
              美股为 12-24 平安夜提前收盘（em.closed，纳指+0.63%/标普+0.71%），12-25 圣诞与 12-26 周末休市；
              黄金为 05:57:40 现货金带秒停盘快照 3,634.34（0.00%）、美元 12-24 纽约尾盘 106.11（−0.20%）；
              第 7 项为 BTC 11:39 场外连续交易快照 49,450（+0.32%/24h，不标收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7004</b><em>12-25 09:15 · 周末沿用</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,557.74</b><em className="down closed">12-25 收 · −0.72%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,697.41</b><em className="up closed">12-24 收 · +0.46%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,634.34</b><em>05:57:40 · 0.00%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,187.15</b><em className="up closed">12-24 收 · +0.63%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.11</b><em className="down">12-24 尾盘 · −0.20%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>49,450</b><em className="up">11:39 · +0.32%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,430.93</b><em className="up closed">12-24 收 · +0.71%</em></span>
            </span>
          ))}'''),

    # 3. 周末提示条 + 4. 新增可见优化「周末双口径对照」条
    ('''      {/* 【周末休市提示条·12-20 周日版】明示周末休市口径，数据为最近交易日收盘或周末快照。
          本期可见优化：wn-day chip 改为「周日续更 · DAY 2」淡琥珀磨砂胶囊，与周六版一眼区分；纯 CSS、无竖条/无 WebGL。
          可写/可改：wn-txt 文案按当期时段改，wn-chip 为关键时点胶囊；三卡强调色由 CSS 自动处理勿手改。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="weekend-notice" role="note">
        <span className="wn-label">周末休市 · WEEKEND</span>
        <span className="wn-day">周日续更 · DAY 2</span>
        <span className="wn-txt">周日全球主要市场休市，无新中间价与美股收盘：人民币沿用最近交易日官方中间价 <span className="wn-chip">6.7004</span>，A 股/港股/美股为最近交易日收盘，黄金为现货金带时点快照，BTC 为场外连续交易品种。周末续更消息面与下周展望见下方四板块。</span>
        {/* 【12-20 B机本期可见排版优化】wn-next「下周一恢复交易」导航胶囊：淡青绿磨砂与琥珀周末标识形成语义对比，
            纯 CSS、999px、四周细描边、无竖条/WebGL、窄屏换行；文案可改、类名与结构勿删。 */}
        <span className="wn-next">下周一恢复交易 →</span>
      </div>}''',
     '''      {/* 【周末休市提示条·12-26 周六版】明示周末休市口径，数据为最近交易日收盘或周末快照。
          wn-day chip 改为「周六版 · DAY 1」淡琥珀磨砂胶囊，与周日版一眼区分；纯 CSS、无竖条/无 WebGL。
          可写/可改：wn-txt 文案按当期时段改，wn-chip 为关键时点胶囊；三卡强调色由 CSS 自动处理勿手改。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="weekend-notice" role="note">
        <span className="wn-label">周末休市 · WEEKEND</span>
        <span className="wn-day">周六版 · DAY 1</span>
        <span className="wn-txt">周六全球主要市场休市，无新中间价与美股收盘：人民币沿用 12-25 官方中间价 <span className="wn-chip">6.7004</span>，A 股 12-25 收盘、港股与美股为 12-24 最近真实收盘（12-25 圣诞节全天休市，不虚构周五收盘），黄金为现货金带秒停盘快照，BTC 为场外连续交易品种。周末消息面与下周展望见下方四板块。</span>
        {/* 【12-20 B机可见排版优化｜wn-next】「下周一恢复交易」导航胶囊：淡青绿磨砂与琥珀周末标识形成语义对比，
            纯 CSS、999px、四周细描边、无竖条/WebGL、窄屏换行；文案可改、类名与结构勿删。 */}
        <span className="wn-next">下周一 12-28 恢复交易 →</span>
      </div>}
      {/* 【12-26 B机本期可见排版优化｜周末双口径对照条】紧邻周末提示条下方新增一行「双口径·不混用」胶囊对照，
          把最容易混淆的「现货金带秒快照 vs RSI 日收盘序列」「CFETS 官方中间价 vs 场外连续品种」前置并列；
          复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          tabular-nums 等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；下期保留结构只换文案。
          可写/可改：四枚胶囊的时点与数值，以及末尾口径提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">双口径对照</span>
        <span className="css-pill done"><i className="css-dot" />现货金快照 <b>05:57:40 · 3,634.34</b></span>
        <span className="css-pill wait"><i className="css-dot" />日收盘序列 <b>RSI 12-24 · 3,642.24</b></span>
        <span className="css-pill done"><i className="css-dot" />官方中间价 <b>12-25 09:15 · 6.7004</b></span>
        <span className="css-pill wait"><i className="css-dot" />场外连续 <b>BTC 11:39 · 49,450</b></span>
        <span className="css-note">带秒时间戳仅指源端停盘快照而非实时撮合 · 快照与日收盘序列、中间价与即期均严格分列不混用</span>
      </div>}'''),

    # 5. 交易日行情时点条
    ('''      {/* 【交易日行情时点条·12-25 晚间】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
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
      </div>''',
     '''      {/* 【周末行情时点条·12-26】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-24 收盘（settled）/ A股 12-25 收盘 + 港股最近收盘（closed）/ 本周焦点。
          【12-26 周末可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">周末 · 休市</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>12-25 09:15</b><em>6.7004（周末沿用）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>05:57:40 快照</b><em>3,634.34 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-24 收盘</b><em>25,187.15 / 7,430.93</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>12-25 / 12-24 收</b><em>沪指 3,557.74 · 恒指 22,697.41</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>圣诞停火破裂</b><em>12-28 复市 · 12-31 03:00 FOMC 纪要 · 21:30 初请</em></span>
        </span>
      </div>'''),

    # 6. 时点胶囊条
    ('''      {/* 【12-25 B机晚间可改区】保留「今日时点」胶囊条结构与类名，只换晚间时点文案；
          可写/可改：胶囊中的时点与数值，圣诞休市说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">晚间时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7004（升 36bp）</b></span>
        <span className="css-pill done"><i className="css-dot" />15:00 <b>A 股收盘 · 沪指 −0.72%</b></span>
        <span className="css-pill done"><i className="css-dot" />15:24 <b>现货金 3,634.34（僵持）</b></span>
        <span className="css-pill done"><i className="css-dot" />20:11 <b>BTC 50,343（站上 5 万）</b></span>
        <span className="css-pill done"><i className="css-dot" />20:31 <b>美元 106.13 · 离岸 6.6799</b></span>
        <span className="css-note">圣诞节休市 · 12-24 21:30 无初请发布 · 下次初请 12-31 21:30</span>
      </div>''',
     '''      {/* 【12-26 B机周末可改区】保留「今日时点」胶囊条结构与类名，只换周末时点文案；
          可写/可改：胶囊中的时点与数值，周末休市说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">周末时点</span>
        <span className="css-pill done"><i className="css-dot" />05:57:40 <b>现货金 3,634.34（带秒快照）</b></span>
        <span className="css-pill done"><i className="css-dot" />11:39 <b>BTC 49,450（+0.32%/24h）</b></span>
        <span className="css-pill done"><i className="css-dot" />12-25 09:15 <b>官方中间价 6.7004（升 36bp）</b></span>
        <span className="css-pill done"><i className="css-dot" />12-25 15:00 <b>A 股收盘 · 沪指 −0.72%</b></span>
        <span className="css-pill done"><i className="css-dot" />12-24 <b>美股提前收盘 · 纳指 +0.63%</b></span>
        <span className="css-note">12-26/27 周末休市 · 无新中间价与美股收盘 · 下次初请 12-31 21:30</span>
      </div>'''),

    # 7. 假期时段胶囊条
    ('''      <div className="cal-status-strip" role="note">
        <span className="css-label">假期时段</span>
        <span className="css-pill done"><i className="css-dot" />12-25 <b>A 股 09:30–15:00 已收盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-25 <b>港股/美股/欧股/美债全天休市</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-28 <b>A 股/港股/美股同步复市</b></span>
        <span className="css-note">美股 12-24 美东 13:00＝北京 12-25 02:00 已提前收市 · 现货金报价假期停滞，不虚构 12-25 收盘价（12-26/27 为周末休市）</span>
      </div>''',
     '''      <div className="cal-status-strip" role="note">
        <span className="css-label">周末时段</span>
        <span className="css-pill done"><i className="css-dot" />12-25 <b>A 股已收盘 · 沪指 3,557.74</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-26/27 <b>A/H/美股/美债/欧股全天休市</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-28 <b>A 股/港股/美股同步复市</b></span>
        <span className="css-note">美股最近真实收盘为 12-24 平安夜提前收市（美东 13:00＝北京 12-25 02:00）· 12-25 圣诞节与 12-26/27 周末休市，不虚构新收盘价</span>
      </div>'''),

    # 8. 节后复市三节点横排（结构/CSS 保留，仅换文案）
    ('''      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 01</span><b>12-28（周一）</b><em>A 股 / 港股 / 美股同步恢复常规交易，港股通同步恢复服务</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 02</span><b>12-31 03:00</b><em>FOMC 12 月会议纪要公布，节后首个方向性宏观事件</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 03</span><b>12-31 21:30</b><em>当周初请失业金（前值 18.1 万 / 预期 18.5 万）</em></div>
      </div>''',
     '''      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 01</span><b>12-28（周一）</b><em>圣诞＋周末双休后 A 股 / 港股 / 美股同步复市，港股通恢复服务，节后首日量能与跳空为方向锚</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 02</span><b>12-31 03:00</b><em>FOMC 12 月会议纪要（12:0 加息 25bp 至 4.00%–4.25%），关注 2027 加息节奏分歧</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 03</span><b>12-31 21:30</b><em>当周初请失业金（前值 18.1 万 / 预期 18.5 万）与 12-30 芝加哥 PMI 前后接续</em></div>
      </div>'''),

    # 9. 今日焦点三卡
    ('''      {/* 【今日焦点·12-25 B机晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦 A 股放量普跌与 ETF 天量托底、汇率双口径与黄金/BTC 晚间快照、AI 编程与具身安全及停火分歧。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">A 股收盘</span><span className="focus-txt">沪指 <b className="down">3,557.74（−0.72%）</b>、深成指 <b className="down">−1.60%</b>、创业板 <b className="down">−2.18%</b>、科创50 <b className="down">−2.25%</b>；成交约 <b>1.23 万亿</b>、超 4700 股下跌，稀土 <b className="up">+5.12%</b> 领涨，宽基 ETF 爆量托底与 2750 亿定增护盘</span></div>
<div className="focus-chip"><span className="focus-tag">汇率与商品</span><span className="focus-txt">中间价 <b>6.7004（升 36bp）</b>晚间沿用，20:31 离岸 <b className="up">6.6799（−0.42%）</b>、美元 <b className="down">106.13（−0.19%）</b>；现货金 <b>3,634.34（15:24 僵持）</b>、BTC <b className="up">50,343（20:11 +4.21%）</b>站上 5 万；美股 12-24 纳指 <b className="up">+0.63%</b>、12-25 休市</span></div>
<div className="focus-chip"><span className="focus-tag">AI 与地缘</span><span className="focus-txt"><b>ChatGPT/Codex 声音生成</b>、<b>腾讯 Hy4.1 flash</b> 与 <b>ArmedAgent</b> 具身安全评测；美军拟撤部分驻中东兵力（未证实）与马克龙对伊施压并行，俄乌三轮停火监督机制存争议</span></div>
      </div>''',
     '''      {/* 【今日焦点·12-26 B机周末可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦周末休市双口径、现货金/BTC 场外快照与下周复市时钟、AI 编码基准审计/具身 RSI 与圣诞停火破裂。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">周末休市</span><span className="focus-txt">12-26/27 全球主要市场休市：人民币沿用 12-25 09:15 官方中间价 <b>6.7004（升 36bp）</b>，A 股 <b className="down">3,557.74（−0.72%）</b>为 12-25 收盘、恒指 <b className="up">22,697.41（+0.46%）</b>与美股纳指 <b className="up">25,187.15（+0.63%）</b>为 12-24 最近真实收盘，不虚构新收盘</span></div>
<div className="focus-chip"><span className="focus-tag">快照与时钟</span><span className="focus-txt">现货金 <b>3,634.34（05:57:40 带秒停盘快照，0.00%）</b>与 RSI 日收盘 <b>3,642.24</b> 分列；BTC <b className="up">49,450（11:39 +0.32%/24h）</b>自 5 万关口回落拉锯，Coinbase 失窃约 8,000 万美元压制情绪；<b>12-28 复市 · 12-31 03:00 FOMC 纪要</b></span></div>
<div className="focus-chip"><span className="focus-tag">AI 与地缘</span><span className="focus-txt"><b>《Goodhart mirage》基准审计</b>、<b>英伟达 nano-skill 降本</b>与 <b>优必选 RSI 真机闭环</b>；<b>HarmonyOS 7 不限量开放</b>；俄乌圣诞停火到期即破裂、霍尔木兹临时航道与 12-28 佛州会晤牵动油价</span></div>
      </div>'''),

    # 10. 矩阵口径与速览双值
    ('''      {/* 【矩阵口径·12-25 晚间】晚间沿用当日 09:15 官方中间价不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>，<strong>12-25 09:15</strong> 发布（1 美元对 <strong>6.7004</strong> 元，较 12-24 调升 36 基点；1 欧元对 7.1619 元、100 日元对 4.1342 元、1 港元对 0.85483 元、1 英镑对 8.5541 元、1 澳元对 4.3628 元；CFETS 官方接口与外管局官方表一致，上证报、中国经济网、中新网、同花顺交叉印证；央行官网中间价公告页本次未定位到 12-25 页面、如实标注）。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「人民币 1 元对 <strong>1.2054</strong> 澳门元」原始口径，未推算冒用。</div>''',
     '''      {/* 【矩阵口径·12-26 周末】周末无新 CFETS 中间价，沿用 12-25 09:15 官方值不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>，<strong>12-25 09:15</strong> 发布（1 美元对 <strong>6.7004</strong> 元，较 12-24 调升 36 基点；1 欧元对 7.1619 元、100 日元对 4.1342 元、1 港元对 0.85483 元、1 英镑对 8.5541 元、1 澳元对 4.3628 元；CFETS 官方接口与外管局官方表一致，上证报、中国经济网、中新网、同花顺交叉印证；央行官网中间价公告页本次未定位到 12-25 页面、如实标注）。<strong>12-26 周六无新官方中间价，周末沿用 12-25 官方值不重算</strong>。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「人民币 1 元对 <strong>1.2054</strong> 澳门元」原始口径，未推算冒用。</div>'''),

    ('''        <span className="css-note">12-25 09:15 官方中间价（晚间沿用不重算） · 20:31 离岸即期 6.6799（−0.42%）与中间价分层 · 完整 9×9 见下方矩阵</span>''',
     '''        <span className="css-note">12-25 09:15 官方中间价（周末无新值、沿用不重算） · 离岸即期与 CFETS 市场价约 6.6809 属不同口径，均不与中间价混用 · 完整 9×9 见下方矩阵</span>'''),

    # 11. 报价口径
    ('''      {/* 【报价口径·12-25 早间可改区】黄金为现货金 02:45 假期最后有效快照、美股为 12-24 平安夜提前收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向；0.00% 表示假期报价僵持）。美股为最近真实收盘 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；纳指 25,187.15 +158.19/+0.63%；标普 7,430.93 +52.49/+0.71%；道指 50,539.15 +432.69/+0.86%；费半 9,743.25 −88.0/−0.90%；东财/westock/Investing.com/第一财经多源一致，成交 104.2 亿股远低于 20 日均值 186 亿股；<strong>12-25 圣诞节美股全天休市，不虚构新收盘价</strong>）；黄金为<strong>现货金 XAU/USD</strong> <strong>15:24 假期僵持快照 3,634.34</strong>（0.00%，日内高 3,662.48 / 低 3,606.24，金投网；东财「隔夜欧美」COMEX 黄金 3,651.5/+0.91%、白银 42.81/+2.40% 为 12-24 13:45 美东延时旧价，westock fuGC 亦标 isDelayed；RSI Monitor UTC 12-24 日收盘 3,642.24 属独立日收盘序列，三者严格分列不混用）。COMEX 期货价仅在金融板块作期货说明，不冒充现货。</div>''',
     '''      {/* 【报价口径·12-26 周末可改区】黄金为现货金 05:57:40 带秒停盘快照、美股为 12-24 平安夜提前收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向；0.00% 表示周末报价停滞）。美股为最近真实收盘 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；纳指 25,187.15 +158.19/+0.63%；标普 7,430.93 +52.49/+0.71%；道指 50,539.15 +432.69/+0.86%；费半 9,743.25 −88.0/−0.90%；东财/westock/Investing.com/第一财经多源一致，成交 104.2 亿股远低于 20 日均值 186 亿股；<strong>12-25 圣诞节与 12-26/27 周末美股全天休市，不虚构新收盘价</strong>）；黄金为<strong>现货金 XAU/USD</strong> <strong>05:57:40 带秒停盘快照 3,634.34</strong>（0.00%，金投网/趣期货；11:39:13 金价查询网 3,636.76、11:59 Jin10 3,636.96 为不同停盘基准；带秒时间戳仅指源端停盘时刻而非实时撮合；RSI Monitor UTC 12-24 日收盘 3,642.24 属独立日收盘序列，严格分列不混用；COMEX 3,651.50/+0.91% 为 12-24 13:45 结算期货价，不冒充现货）。BTC 11:39 报 49,450.2（+0.32%/24h）为场外连续交易快照，不标收盘价。</div>'''),

    # 12. OVERNIGHT 胶囊条
    ('''      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A 股 <b>12-25 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-24 提前收盘两连阳</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>15:24 3,634.34 · BTC 20:11 50,343</b></span>
        <span className="css-note">沪指 −0.72% 放量普跌 · 费半 −0.90% · 美元 106.13 · 12-25 港美股/欧股/美债全天休市</span>
      </div>''',
     '''      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A 股 <b>12-25 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-24 提前收盘两连阳</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>05:57:40 3,634.34 · BTC 11:39 49,450</b></span>
        <span className="css-note">沪指 −0.72% · 费半 −0.90% · 美元 12-24 尾盘 106.11 · 12-26/27 全球主要市场周末休市</span>
      </div>'''),

    # 13. 口径四态
    ('''      {/* 【12-25 B机保留口径四态｜全天休市口径】保留四枚胶囊结构与类名，只换晚间时点文案；
          收盘定稿 / 带时点快照 / 待公布 / 全天休市四类口径并列前置。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>A 股 12-25 · 美股 12-24 · 港股 12-24</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 15:24 · 美元/BTC 20:31 · 离岸 20:31</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>12-28 复市 · 12-31 03:00 纪要 · 21:30 初请</b></span>
        <span className="css-pill wait"><i className="css-dot" />全天休市 <b>12-25 港美股/欧股/美债/CME</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7004 与离岸即期 6.6799 分层不混用</span>
      </div>''',
     '''      {/* 【12-26 B机保留口径四态｜周末休市口径】保留四枚胶囊结构与类名，只换周末时点文案；
          收盘定稿 / 带时点快照 / 待公布 / 全天休市四类口径并列前置。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>A 股 12-25 · 美股 12-24 · 港股 12-24</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 05:57:40 · BTC 11:39 · 美元 12-24 尾盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>12-28 复市 · 12-31 03:00 纪要 · 21:30 初请</b></span>
        <span className="css-pill wait"><i className="css-dot" />全天休市 <b>12-26/27 A/H/美股/欧股/美债/CME</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7004 与市场价约 6.6809 分层不混用</span>
      </div>'''),

    # 14. 折线说明
    ('''        {/* 【折线说明·12-25 晚间】日收盘序列末点为 12-24（黄金 RSI Monitor UTC 12-24 收 3,642.24，与现货 15:24 假期僵持快照口径不同）；与上方带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-24 收 3,642.24）；与上方 15:24 现货金假期僵持快照 3,634.34 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />''',
     '''        {/* 【折线说明·12-26 周末】日收盘序列末点为 12-24（黄金 RSI Monitor UTC 12-24 收 3,642.24，与现货 05:57:40 带秒停盘快照口径不同）；与上方带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-24 收 3,642.24）；与上方 05:57:40 现货金带秒停盘快照 3,634.34 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />'''),

    # 15. 复制要点
    ('''    /* 【复制要点·12-25 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版）2026-12-25｜USD/CNY 12-25 官方中间价 6.7004（升 36bp，晚间沿用；MOP 官方 1.2054），20:31 离岸 6.6799（−0.42%）、美元 106.13（−0.19%）；A 股 12-25 收盘：沪指 3,557.74（−0.72%）、深成指 10,310.05（−1.60%）、创业板 2,189.33（−2.18%）、科创50 −2.25%，成交约 1.23 万亿、超 4700 股下跌，港股圣诞休市；美股 12-24 提前收盘两连阳：纳指 25,187.15（+0.63%）、标普 7,430.93（+0.71%）、道指 +0.86%，费半 −0.90%，12-25 全天休市；现货黄金 3,634.34（15:24 假期僵持 0.00%）、BTC 50,343（20:11 +4.21%，站上 5 万）、10Y 美债 5.032%（12-24 尾盘）。焦点：12-28 跨市场复市、12-31 03:00 FOMC 纪要与 21:30 初请、2750 亿银行保险定增与宽基 ETF 天量托底、ChatGPT/Codex 声音生成与腾讯 Hy4.1 flash、美军拟撤中东兵力（未证实）与俄乌三轮停火分歧。`''',
     '''    /* 【复制要点·12-26 周末可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（周末版）2026-12-26｜周末休市口径：USD/CNY 沿用 12-25 09:15 官方中间价 6.7004（升 36bp，无新中间价；MOP 官方 1.2054），美元 12-24 尾盘 106.11（−0.20%）；A 股 12-25 收盘：沪指 3,557.74（−0.72%）、深成指 −1.60%、创业板 −2.18%、科创50 −2.25%，成交约 1.23 万亿；港股 12-24 半日市收恒指 22,697.41（+0.46%）；美股 12-24 平安夜提前收盘两连阳：纳指 25,187.15（+0.63%）、标普 7,430.93（+0.71%）、道指 +0.86%，费半 −0.90%，12-25 圣诞与 12-26/27 周末全天休市不虚构新收盘；现货黄金 3,634.34（05:57:40 带秒停盘快照 0.00%，与 RSI 12-24 日收 3,642.24 分列）、BTC 49,450（11:39 +0.32%/24h，场外连续）、10Y 美债 5.032%（12-24 尾盘）。焦点：12-28 三地复市、12-31 03:00 FOMC 纪要与 21:30 初请、编码基准审计与具身 RSI、鸿蒙 7 不限量开放、俄乌圣诞停火破裂与霍尔木兹临时航道。`'''),

    # 16. 首屏版本说明
    ('''            {/* 【首屏版本说明·12-25 早间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版（圣诞节）</strong> · 生成日期 2026-12-25（北京时间）｜行情截止：人民币为 12-25 09:15 官方中间价 6.7004（升 36bp，晚间沿用不重算；MOP 官方 1.2054；20:31 离岸 6.6799/−0.42% 与中间价分层）；A 股为 12-25 收盘定稿（沪指 3,557.74/−0.72%、深成指 −1.60%、创业板 −2.18%、科创50 −2.25%，成交约 1.23 万亿），港股 12-25 全天休市、最近收盘为 12-24 半日市恒指 22,697.41/+0.46%；美股为 12-24 平安夜提前收盘定稿（纳指 25,187.15/+0.63%、标普 7,430.93/+0.71%、费半 −0.90%），12-25 圣诞节全天休市不虚构新收盘；现货金 15:24 假期僵持快照 3,634.34、美元 20:31 报 106.13、BTC 20:11 报 50,343 均为带时点快照；12-28 复市，下次初请 12-31 21:30、FOMC 纪要 12-31 03:00</div>''',
     '''            {/* 【首屏版本说明·12-26 周末版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>周末版 · WEEKEND（周六 DAY 1）</strong> · 生成日期 2026-12-26（北京时间）｜周末休市口径：人民币沿用 12-25 09:15 官方中间价 6.7004（升 36bp，周末无新中间价、不重算；MOP 官方 1.2054；市场价约 6.6809 与中间价分层）；A 股为 12-25 收盘定稿（沪指 3,557.74/−0.72%、深成指 −1.60%、创业板 −2.18%、科创50 −2.25%，成交约 1.23 万亿），港股 12-25/26 休市、最近收盘为 12-24 半日市恒指 22,697.41/+0.46%；美股为 12-24 平安夜提前收盘定稿（纳指 25,187.15/+0.63%、标普 7,430.93/+0.71%、费半 −0.90%），12-25 圣诞节与 12-26/27 周末全天休市不虚构新收盘；现货金 05:57:40 带秒停盘快照 3,634.34（与 RSI Monitor UTC 12-24 日收盘 3,642.24 分列）、美元 12-24 尾盘 106.11、BTC 11:39 报 49,450.2 均为带时点快照；12-28 三地复市，12-31 21:30 初请、12-31 03:00 FOMC 纪要</div>'''),

    # 17. 口径弹窗
    ('''            {/* 【口径弹窗·12-25 早间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              晚间版口径：人民币为 <strong>12-25 09:15 央行授权 CFETS 官方值 6.7004</strong>（较 12-24 调升 36 基点，晚间沿用不重算；MOP 为官方 1.2054 原始口径，未推算；中国经济网、上证报、中新网多源一致；20:31 离岸 USD/CNY 6.6799 −0.42%、美元指数 106.13 −0.19% 为即期快照，与中间价分层不混用）；黄金为 <strong>现货金 XAU/USD</strong>「15:24 金投网假期僵持快照 3,634.34，0.00%，日内高 3,662.48/低 3,606.24；东财隔夜欧美 COMEX 3,651.5/+0.91% 与白银 42.81/+2.40% 实为 12-24 13:45 美东收盘延时旧价，westock fuGC 标注 isDelayed」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）分开不混用，圣诞假期报价停滞不可冒充实时成交；COMEX 期货价仅在金融板块作期货说明；BTC CoinGlass 20:11:05 报 50,343.24（+4.21%/24h，站上 5 万美元；24h 爆仓 3.08 亿美元空单占优）为带时点值，场外品种不标为收盘价；A 股为 <strong>12-25 收盘定稿</strong>（沪指 3,557.74 −0.72%、深成指 10,310.05 −1.60%、创业板 2,189.33 −2.18%、科创50 1,234.62 −2.25%、沪深300 3,902.84 −0.68%，734 涨/4786 跌/90 跌停，沪深京成交约 1.23–1.235 万亿；部分媒体写沪指 −0.73%，以行情接口价差 −0.72% 为准），港股 12-25 圣诞全天休市、最近收盘为 12-24 半日市（恒指 22,697.41 +0.46%、12:08 收）；美股为 <strong>12-24 周四平安夜提前收盘定稿</strong>（纳指 25,187.15 +0.63%、标普 7,430.93 +0.71%、道指 50,539.15 +0.86%、费半 9,743.25 −0.90%，成交 104.2 亿股），12-25 全天休市不虚构新收盘；官方 DOL 周报确认 12-24 21:30 无初请发布，最新 18.1 万出自 12-23，下次 12-31 21:30，FOMC 纪要为北京 12-31 03:00，12-28 跨市场复市。四板块与七姐妹、特辑、oracle 以 <strong>A 机 12-25 早间版（10:55）</strong>为锚点去重，只写其后新增进展或收盘定稿，同源数据在面板内只出现一次；四板块本期各核验到 15 条。
            </GlassDialogDescription>''',
     '''            {/* 【口径弹窗·12-26 周末版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              周末版口径：人民币为 <strong>12-25 09:15 央行授权 CFETS 官方值 6.7004</strong>（较 12-24 调升 36 基点，12-26 周六无新中间价、周末沿用不重算；MOP 为官方 1.2054 原始口径，未推算；中国经济网、上证报、中新网多源一致；CFETS 市场价约 6.68090 与离岸即期属不同口径，美元指数 12-24 纽约尾盘 106.11 −0.20%，均与中间价分层不混用；「离岸 7.1485」等冲突源已剔除）；黄金为 <strong>现货金 XAU/USD</strong>「金投网/趣期货 12-26 05:57:40 带秒停盘快照 3,634.34，0.00%；11:39:13 金价查询网 3,636.76、11:59 Jin10 3,636.96 为不同停盘基准；带秒时间戳仅表示源端停盘时刻而非实时撮合；「12-26 纽约时段现货金 4,531.1」等严重冲突摘要已剔除」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）分开不混用，COMEX 3,651.50/+0.91% 为 12-24 13:45 结算期货价、不冒充现货；BTC CoinGlass 12-26 11:39 报 49,450.2（+0.32%/24h，7d +5.11%；Coinbase 约 8,000 万美元失窃致自 50,259 回落）为场外连续交易快照，不标为收盘价；A 股为 <strong>12-25 收盘定稿</strong>（沪指 3,557.74 −0.72%、深成指 10,310.05 −1.60%、创业板 2,189.33 −2.18%、科创50 −2.25%，成交约 1.23 万亿、734 涨/4786 跌/90 跌停），港股 12-25/26 休市、最近收盘为 12-24 半日市（恒指 22,697.41 +0.46%、12:08 收）；美股为 <strong>12-24 周四平安夜提前收盘定稿</strong>（纳指 25,187.15 +0.63%、标普 7,430.93 +0.71%、道指 50,539.15 +0.86%、费半 9,743.25 −0.90%，成交 104.2 亿股），12-25 圣诞节与 12-26/27 周末全天休市，不虚构 12-25 周五收盘；最新初请 18.1 万出自 12-23，下次 12-31 21:30，FOMC 纪要为北京 12-31 03:00，12-28 三地同步复市。四板块与七姐妹、特辑、oracle 以 <strong>B 机 12-25 晚间版（20:35）</strong>为锚点去重，只写其后周末窗口新增进展或下周展望，同源数据在面板内只出现一次；四板块本期各核验到 15 条。
            </GlassDialogDescription>'''),

    # 18. 板块去重说明
    ('''                {/* 【板块去重说明·12-25 早间】锚点为 B 机 12-24 晚间版（20:40），角标数量从数据实时读取，可随期更新 */}
                <div className="legend">按 A 机 12-25 早间版（10:55）已推送锚点去重，四板块只写其后新增进展或 12-25 收盘定稿；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 GPU/显卡、CPU/DCU、操作系统、半导体、旗舰终端分品类，同源事件只在一处出现。四板块本期各核验到 <strong>15 条</strong>可核验信息，无凑数条目。</div>''',
     '''                {/* 【板块去重说明·12-26 周末】锚点为 B 机 12-25 晚间版（20:35），角标数量从数据实时读取，可随期更新 */}
                <div className="legend">按 B 机 12-25 晚间版（20:35）已推送锚点去重，四板块只写周末窗口新增进展或下周展望，已在锚点推送的圣诞休市与 12-25 收盘数据不重复计入；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 GPU/显卡、CPU/DCU、操作系统、半导体、旗舰终端分品类，同源事件只在一处出现。四板块本期各核验到 <strong>15 条</strong>可核验信息，无凑数条目。</div>'''),

    # 19. 七姐妹风向条与口径
    ('''              {/* 【12-22 B机新增｜美股七姐妹风向胶囊条】保留结构与类名，12-25 早间版只换当期文案，
                  读者无需逐卡翻看即可先看到 12-24 提前收盘七姐妹普涨与费半逆势收跌。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：
                  999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。
                  可写/可改：胶囊中的收盘数值与风险提示。 */}
              <div className="cal-status-strip" role="note">
                <span className="css-label">隔夜风向</span>
                <span className="css-pill done"><i className="css-dot" />费半 <b>−0.90%</b></span>
                <span className="css-pill done"><i className="css-dot" />英伟达 <b>+0.72% · 141.83</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-24 收盘定稿</b></span>
                <span className="css-note">12-24 平安夜提前收市两连阳，特朗普称将签署芯片出口管制法案令费半尾盘转跌；12-25 全天休市，各卡股价为 12-24 最近收盘</span>
              </div>
              {/* 【七姐妹口径·12-25 早间】股价为 12-24 周四提前收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；东财/westock/公开行情多源一致），各卡「动态」只写 A 机 12-25 早间版（10:55）之后的新增进展，延续事件不重复已推送锚点；12-25 美股全天休市不虚构新收盘，窗口内无实质本体公告的公司已如实标注。</div>''',
     '''              {/* 【12-22 B机新增｜美股七姐妹风向胶囊条】保留结构与类名，12-26 周末版只换当期文案，
                  读者无需逐卡翻看即可先看到 12-24 最近收盘七姐妹六涨一跌与费半逆势收跌。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：
                  999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。
                  可写/可改：胶囊中的收盘数值与风险提示。 */}
              <div className="cal-status-strip" role="note">
                <span className="css-label">周末风向</span>
                <span className="css-pill done"><i className="css-dot" />费半 <b>−0.90%</b></span>
                <span className="css-pill done"><i className="css-dot" />微软 <b>+1.40% · 领涨七姐妹</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-24 收盘定稿</b></span>
                <span className="css-note">12-24 平安夜提前收市两连阳，七姐妹六涨一跌（特斯拉 −0.13%）；12-25 圣诞与 12-26/27 周末休市，各卡股价为 12-24 最近真实收盘</span>
              </div>
              {/* 【七姐妹口径·12-26 周末】股价为 12-24 周四提前收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；东财/westock/公开行情多源一致），各卡「动态」只写 B 机 12-25 晚间版（20:35）之后的周末窗口新增进展，延续事件不重复已推送锚点；12-25 圣诞与 12-26/27 周末休市不虚构新收盘，窗口内无实质本体公告的公司已如实标注。</div>'''),

    # 20. 本周关键胶囊
    ('''                {/* 【12-22 A机本期可见排版优化｜本周关键胶囊】保留结构与类名，12-25 晚间版只换当期文案，
                    读者不逐行扫描日历即可先看到 12-25 圣诞休市与 12-28 复市、12-31 初请/FOMC 纪要。
                    复用既有 .css-pill/.css-dot 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字、
                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>12-28 复市 · 12-31 初请与纪要</b></span>
                <span className="css-note">官方 DOL 周报确认 12-24 21:30 无初请发布；最新初请 18.1 万出自 12-23 21:30，下次 12-31 21:30（预期 18.5 万）；FOMC 纪要为北京时间 12-31 03:00；12-25 欧美港休市，12-28 起恢复常规数据</span>''',
     '''                {/* 【12-22 A机本期可见排版优化｜本周关键胶囊】保留结构与类名，12-26 周末版只换当期文案，
                    读者不逐行扫描日历即可先看到 12-28 复市与 12-31 初请/FOMC 纪要及 1 月非农/CPI。
                    复用既有 .css-pill/.css-dot 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字、
                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>12-28 复市 · 12-31 纪要与初请</b></span>
                <span className="css-note">12-28 21:30 商品贸易与库存因圣诞顺延发布；12-30 22:45 芝加哥 PMI；12-31 03:00 FOMC 12 月会议纪要（12:0 加息 25bp）；12-31 21:30 初请失业金（前值 18.1 万/预期 18.5 万）；跨年周无就业报告与 CPI，1-8 非农、1-13 CPI</span>'''),

    # 21. 页脚
    ('''            {/* 【页脚·12-25 早间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-25 09:15 官方中间价 6.7004（较 12-24 升 36bp，晚间沿用不重算；MOP 官方 1.2054 原始口径），20:31 离岸即期 6.6799（−0.42%）与中间价分层；黄金为现货金 XAU/USD「15:24 假期僵持快照 3,634.34、0.00%」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）及东财 COMEX 12-24 延时旧价 3,651.5 分开不混用；美元 20:31 报 106.13（−0.19%）、BTC 20:11 报 50,343.24（+4.21%）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A 股为 12-25 收盘定稿（沪指 3,557.74 −0.72%、创业板 −2.18%，成交约 1.23 万亿），港股 12-25 圣诞休市、最近收盘为 12-24 半日市恒指 22,697.41（+0.46%）；美股为 12-24 平安夜提前收盘定稿（纳指 +0.63%、标普 +0.71%、费半 −0.90%），12-25 全天休市不虚构新收盘，12-28 跨市场复市。所有数值源自 12-25 晚间核验稿，以 A 机 12-25 早间版（10:55）为锚点只写新增或收盘定稿，同源数据在面板内只出现一次；四板块各 15 条。<br />''',
     '''            {/* 【页脚·12-26 周末】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-25 09:15 官方中间价 6.7004（较 12-24 升 36bp，12-26 周六无新中间价、周末沿用不重算；MOP 官方 1.2054 原始口径），CFETS 市场价约 6.68090 与中间价分层；黄金为现货金 XAU/USD「05:57:40 带秒停盘快照 3,634.34、0.00%」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）及 COMEX 12-24 结算期货价 3,651.50 分开不混用；美元 12-24 尾盘 106.11（−0.20%）、BTC 11:39 报 49,450.2（+0.32%/24h，场外连续）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A 股为 12-25 收盘定稿（沪指 3,557.74 −0.72%、创业板 −2.18%，成交约 1.23 万亿），港股 12-25/26 休市、最近收盘为 12-24 半日市恒指 22,697.41（+0.46%）；美股为 12-24 平安夜提前收盘定稿（纳指 +0.63%、标普 +0.71%、费半 −0.90%），12-25 圣诞与 12-26/27 周末全天休市不虚构新收盘，12-28 三地同步复市。所有数值源自 12-26 周末核验稿，以 B 机 12-25 晚间版（20:35）为锚点只写周末新增或下周展望，同源数据在面板内只出现一次；四板块各 15 条。<br />'''),
]

for i, (old, new) in enumerate(PATCHES, 1):
    c = s.count(old)
    assert c == 1, 'patch #%d matched %d times' % (i, c)
    s = s.replace(old, new, 1)

# 新增文字必带中文注释的硬检查
assert '【12-26 B机本期可见排版优化｜周末双口径对照条】' in s
assert '周末双口径对照' not in s or '可写/可改' in s
P.write_text(s, encoding='utf-8')
print('OK App.tsx patched, %d blocks replaced' % len(PATCHES))
