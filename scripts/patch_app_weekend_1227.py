# -*- coding: utf-8 -*-
"""12-27 周日周末版 DAY 2 App.tsx 当期文案补丁：保留全部既有结构与 CSS，
只换文案，并在「周末双口径对照条」下方新增一行「周日增量 · 三组进展」纯 CSS 胶囊条作为本期可见优化。
"""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / 'src' / 'App.tsx'
PREV = ROOT / 'scripts' / 'patch_app_weekend_1226.py'

# 安全解析上一期补丁的 new 串作为本期 old 串（不执行上一期脚本，避免回写 App.tsx）
tree = ast.parse(PREV.read_text(encoding='utf-8'))
patches_1226 = None
for node in tree.body:
    if isinstance(node, ast.Assign) and any(getattr(t, 'id', '') == 'PATCHES' for t in node.targets):
        patches_1226 = ast.literal_eval(node.value)
assert patches_1226 and len(patches_1226) == 21
OLDS = [new for _, new in patches_1226]

NEW = [
    # 1. 特辑主线速览
    '''        {/* 【12-27 周日主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把周日续更四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；下期保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">周日主线</span>
          <span className="css-pill done"><i className="css-dot" />休市口径 <b>沿用 12-25 中间价 6.7004 · 美股 12-24 收</b></span>
          <span className="css-pill done"><i className="css-dot" />双值分列 <b>现货金 00:44:39 UTC 快照 3,636.99 · BTC 11:44:05 49,280</b></span>
          <span className="css-pill done"><i className="css-dot" />AI 与终端 <b>Qwen Code 0.32.0 · 优必选 5000 台 · 荣耀 WIN</b></span>
          <span className="css-pill wait"><i className="css-dot" />下周变量 <b>12-28 复市 · 1-2 芯片法案期限</b></span>
          <span className="css-note">四条主线同源归并 · 详见下方 16 条纵深</span>
        </div>''',

    # 2. 行情带（8 项 × 2 组 = 4 枚 em.closed × 2 = 8）
    '''              【12-27 周日可改区】中间价为 12-25 09:15 官方值 6.7004（升 36bp，周末无新中间价沿用不重算）；
              A 股为 12-25 收盘定稿（em.closed，沪指−0.72%），港股 12-25/26/27 休市；
              恒指 em.closed 为 12-24 半日市收盘 22,697.41（+0.46%，12:08 收），不虚构周末收盘；
              美股为 12-24 平安夜提前收盘（em.closed，纳指+0.63%/标普+0.71%），12-25 圣诞与 12-26/27 周末休市；
              黄金为 00:44:39 UTC 现货金带秒停盘快照 3,636.99（0.00%）、美元 12-24 纽约尾盘 106.11（−0.20%）；
              第 7 项为 BTC 11:44:05 场外连续交易快照 49,280（−0.43%/24h，跌红，不标收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7004</b><em>12-25 09:15 · 周末沿用</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,557.74</b><em className="down closed">12-25 收 · −0.72%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,697.41</b><em className="up closed">12-24 收 · +0.46%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,636.99</b><em>00:44:39 UTC · 0.00%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,187.15</b><em className="up closed">12-24 收 · +0.63%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.11</b><em className="down">12-24 尾盘 · −0.20%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>49,280</b><em className="down">11:44:05 · −0.43%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,430.93</b><em className="up closed">12-24 收 · +0.71%</em></span>
            </span>
          ))}''',

    # 3. 周末提示条 + 12-26 双口径对照条 + 12-27 新增周日增量条
    '''      {/* 【周末休市提示条·12-27 周日版】明示周末休市口径，数据为最近交易日收盘或周末快照。
          wn-day chip 改回「周日续更 · DAY 2」淡琥珀磨砂胶囊，与周六版一眼区分；纯 CSS、无竖条/无 WebGL。
          可写/可改：wn-txt 文案按当期时段改，wn-chip 为关键时点胶囊；三卡强调色由 CSS 自动处理勿手改。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="weekend-notice" role="note">
        <span className="wn-label">周末休市 · WEEKEND</span>
        <span className="wn-day">周日续更 · DAY 2</span>
        <span className="wn-txt">周日全球主要市场休市，无新中间价与美股收盘：人民币沿用 12-25 官方中间价 <span className="wn-chip">6.7004</span>，A 股 12-25 收盘、港股与美股为 12-24 最近真实收盘（12-25 圣诞节与 12-26/27 周末休市，不虚构新收盘），黄金为现货金带秒停盘快照，BTC 为场外连续交易品种。周日续更消息面与下周展望见下方四板块。</span>
        {/* 【12-20 B机可见排版优化｜wn-next】「下周一恢复交易」导航胶囊：淡青绿磨砂与琥珀周末标识形成语义对比，
            纯 CSS、999px、四周细描边、无竖条/WebGL、窄屏换行；文案可改、类名与结构勿删。 */}
        <span className="wn-next">下周一 12-28 恢复交易 →</span>
      </div>}
      {/* 【12-26 B机可见排版优化｜周末双口径对照条】紧邻周末提示条下方新增一行「双口径·不混用」胶囊对照，
          把最容易混淆的「现货金带秒快照 vs RSI 日收盘序列」「CFETS 官方中间价 vs 场外连续品种」前置并列；
          复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          tabular-nums 等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；下期保留结构只换文案。
          可写/可改：四枚胶囊的时点与数值，以及末尾口径提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">双口径对照</span>
        <span className="css-pill done"><i className="css-dot" />现货金快照 <b>00:44:39 UTC · 3,636.99</b></span>
        <span className="css-pill wait"><i className="css-dot" />日收盘序列 <b>RSI 12-24 · 3,642.24</b></span>
        <span className="css-pill done"><i className="css-dot" />官方中间价 <b>12-25 09:15 · 6.7004</b></span>
        <span className="css-pill wait"><i className="css-dot" />场外连续 <b>BTC 11:44:05 · 49,280</b></span>
        <span className="css-note">带秒时间戳仅指源端停盘快照而非实时撮合 · 快照与日收盘序列、中间价与即期均严格分列不混用</span>
      </div>}
      {/* 【12-27 B机本期可见排版优化｜周日增量三组进展】在双口径对照条下方再前置一行「窗口增量」纯 CSS 胶囊条，
          把 12-26 12:00 之后新增的 AI 编码/具身、终端/鸿蒙、宏观政策与地缘四条增量一眼可见地分组呈现，
          避免读者在 67 条正文里逐条比对去重锚点；复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：
          999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；
          edition 门控仅周末显示，下期保留结构只换文案。
          可写/可改：四枚胶囊的分组标签与增量摘要，以及末尾去重锚点提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">周日增量</span>
        <span className="css-pill done"><i className="css-dot" />AI 编码与具身 <b>Qwen Code 0.32.0 · 优必选第 5000 台下线</b></span>
        <span className="css-pill done"><i className="css-dot" />终端与鸿蒙 <b>荣耀 WIN 10000mAh · 开源鸿蒙 13.5 亿台</b></span>
        <span className="css-pill wait"><i className="css-dot" />宏观与政策 <b>1 月加息 85% · 1-2 芯片法案期限</b></span>
        <span className="css-pill wait"><i className="css-dot" />地缘两面 <b>基辅大规模空袭 · 泰柬立即停火</b></span>
        <span className="css-note">以 B 机 12-26 周末版（12:00）为去重锚点 · 只写其后新增或下周展望，同源事件不在四板块重复计入</span>
      </div>}''',

    # 4. 交易日/周末行情时点条
    '''      {/* 【周末行情时点条·12-27】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-24 收盘（settled）/ A股 12-25 收盘 + 港股最近收盘（closed）/ 本周焦点。
          【12-27 周日可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">周末 · 休市</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>12-25 09:15</b><em>6.7004（周末沿用）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>00:44:39 UTC 快照</b><em>3,636.99 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-24 收盘</b><em>25,187.15 / 7,430.93</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>12-25 / 12-24 收</b><em>沪指 3,557.74 · 恒指 22,697.41</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>跨年周与芯片法案</b><em>12-28 复市 · 12-31 03:00 FOMC 纪要 · 1-2 签署期限</em></span>
        </span>
      </div>''',

    # 5. 时点胶囊条
    '''      {/* 【12-27 B机周日可改区】保留「今日时点」胶囊条结构与类名，只换周日续更时点文案；
          可写/可改：胶囊中的时点与数值，周末休市说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">周日时点</span>
        <span className="css-pill done"><i className="css-dot" />00:44:39 UTC <b>现货金 3,636.99（带秒快照）</b></span>
        <span className="css-pill done"><i className="css-dot" />11:44:05 <b>BTC 49,280（−0.43%/24h）</b></span>
        <span className="css-pill done"><i className="css-dot" />12-25 09:15 <b>官方中间价 6.7004（升 36bp）</b></span>
        <span className="css-pill done"><i className="css-dot" />12-25 15:00 <b>A 股收盘 · 沪指 −0.72%</b></span>
        <span className="css-pill done"><i className="css-dot" />12-24 <b>美股提前收盘 · 纳指 +0.63%</b></span>
        <span className="css-note">12-25 圣诞与 12-26/27 周末休市 · 无新中间价与美股收盘 · 下次初请 12-31 21:30</span>
      </div>''',

    # 6. 周末时段胶囊条
    '''      <div className="cal-status-strip" role="note">
        <span className="css-label">周末时段</span>
        <span className="css-pill done"><i className="css-dot" />12-25 <b>A 股已收盘 · 沪指 3,557.74</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-25/26/27 <b>港美股/欧股/美债假日与周末休市</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-28 <b>A 股/港股/美股同步复市</b></span>
        <span className="css-note">美股最近真实收盘为 12-24 平安夜提前收市（美东 13:00＝北京 12-25 02:00）· 12-25 圣诞节与 12-26/27 周末休市，不虚构新收盘价</span>
      </div>''',

    # 7. 节后复市三节点横排（结构/CSS 保留，仅换文案）
    '''      <div className="reopen-grid" role="note">
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 01</span><b>12-28（周一）</b><em>圣诞＋周末双休后 A 股 / 港股 / 美股同步复市，港股通恢复服务，节后首日量能与跳空为方向锚</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 02</span><b>12-31 03:00</b><em>FOMC 12 月会议纪要（12:0 加息 25bp 至 4.00%–4.25%），关注 2027 加息节奏分歧与 1 月 85% 定价</em></div>
        <div className="reopen-cell"><span className="reopen-k">复市时钟 · 03</span><b>12-31 21:30</b><em>当周初请失业金（前值 18.1 万 / 预期 18.5 万）；1-2 芯片法案签署最后期限紧随其后</em></div>
      </div>''',

    # 8. 今日焦点三卡
    '''      {/* 【今日焦点·12-27 B机周日可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦周末休市双口径、现货金/BTC 周日续更快照与下周复市时钟、AI 工具链/具身量产与基辅空袭/泰柬停火。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">周末休市</span><span className="focus-txt">12-25 圣诞与 12-26/27 周末休市：人民币沿用 12-25 09:15 官方中间价 <b>6.7004（升 36bp）</b>，A 股 <b className="down">3,557.74（−0.72%）</b>为 12-25 收盘、恒指 <b className="up">22,697.41（+0.46%）</b>与美股纳指 <b className="up">25,187.15（+0.63%）</b>为 12-24 最近真实收盘，不虚构新收盘</span></div>
<div className="focus-chip"><span className="focus-tag">快照与时钟</span><span className="focus-txt">现货金 <b>3,636.99（00:44:39 UTC 带秒停盘快照，0.00%）</b>与 RSI 日收盘 <b>3,642.24</b> 分列；BTC <b className="down">49,280（11:44:05 −0.43%/24h）</b>在 4.9 万美元拉锯；<b>12-28 复市 · 12-31 03:00 FOMC 纪要 · 1-2 芯片法案期限</b></span></div>
<div className="focus-chip"><span className="focus-tag">AI 与地缘</span><span className="focus-txt"><b>Qwen Code 0.32.0 / DeepSeek Harness 0.4.0-rc.1</b>、<b>优必选第 5000 台下线</b>与 <b>荣耀 WIN 万毫安</b>、<b>开源鸿蒙 13.5 亿台</b>；12-27 基辅遭近 500 架无人机空袭与泰柬签署立即停火形成方向对照</span></div>
      </div>''',

    # 9. 矩阵口径
    '''      {/* 【矩阵口径·12-27 周日】周末无新 CFETS 中间价，沿用 12-25 09:15 官方值不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>，<strong>12-25 09:15</strong> 发布（1 美元对 <strong>6.7004</strong> 元，较 12-24 调升 36 基点；1 欧元对 7.1619 元、100 日元对 4.1342 元、1 港元对 0.85483 元、1 英镑对 8.5541 元、1 澳元对 4.3628 元；CFETS 官方接口与外管局官方表一致，上证报、中国经济网、中新网、同花顺交叉印证；央行官网中间价公告页本次未定位到 12-25 页面、如实标注）。<strong>12-26/27 周末无新官方中间价，沿用 12-25 官方值不重算</strong>；下次官方中间价待 12-28 09:15 发布。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「人民币 1 元对 <strong>1.2054</strong> 澳门元」原始口径，未推算冒用。</div>''',

    # 10. 速览双值 note
    '''        <span className="css-note">12-25 09:15 官方中间价（周末无新值、沿用不重算） · 离岸即期 6.6809 与中间价分层不混用 · 完整 9×9 见下方矩阵</span>''',

    # 11. 报价口径
    '''      {/* 【报价口径·12-27 周日可改区】黄金为现货金 00:44:39 UTC 带秒停盘快照、美股为 12-24 平安夜提前收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向；0.00% 表示周末报价停滞）。美股为最近真实收盘 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；纳指 25,187.15 +158.19/+0.63%；标普 7,430.93 +52.49/+0.71%；道指 50,539.15 +432.69/+0.86%；费半 9,743.25 −88.0/−0.90%；东财/westock/Investing.com/第一财经多源一致，成交 104.2 亿股远低于 20 日均值 186 亿股；<strong>12-25 圣诞节与 12-26/27 周末美股全天休市，不虚构新收盘价</strong>）；黄金为<strong>现货金 XAU/USD</strong> <strong>00:44:39 UTC 带秒停盘快照 3,636.99</strong>（0.00%，北京 08:44:39，Gold Price Desk 明示自 12-26 16:00 UTC 停盘不变；metals99、Goldify、gold-pricex、RM Intelligence 均报 3,636.99；金投网折算 12-27 12:08 报 3,636.96、Tindex 04:31 报 3,634 属不同停盘基准；带秒时间戳仅指源端停盘时刻而非实时撮合；RSI Monitor UTC 12-24 日收盘 3,642.24 属独立日收盘序列，严格分列不混用；COMEX 12-24 结算 3,631.10 为期货价，不冒充现货）。BTC 11:44:05 报 49,279.50（−0.43%/24h，CoinGlass；Binance/CoinCap/Bitrue 交叉印证区间约 49,280–49,422）为场外连续交易快照，不标收盘价。</div>''',

    # 12. OVERNIGHT 胶囊条
    '''      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A 股 <b>12-25 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-24 提前收盘两连阳</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>00:44:39 UTC 3,636.99 · BTC 11:44:05 49,280</b></span>
        <span className="css-note">沪指 −0.72% · 费半全周 −4.40% · 美元 12-24 尾盘 106.11 · 12-25 圣诞与 12-26/27 周末全球主要市场休市</span>
      </div>''',

    # 13. 口径四态
    '''      {/* 【12-27 B机保留口径四态｜周日休市口径】保留四枚胶囊结构与类名，只换周日续更时点文案；
          收盘定稿 / 带时点快照 / 待公布 / 全天休市四类口径并列前置。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>A 股 12-25 · 美股 12-24 · 港股 12-24</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 00:44:39 UTC · BTC 11:44:05 · 美元 12-24 尾盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>12-28 复市 · 12-31 03:00 纪要 · 21:30 初请</b></span>
        <span className="css-pill wait"><i className="css-dot" />全天休市 <b>12-25 圣诞与 12-26/27 A/H/美股/欧股/美债/CME</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7004 与离岸即期 6.6809 分层不混用</span>
      </div>''',

    # 14. 折线说明
    '''        {/* 【折线说明·12-27 周日】日收盘序列末点为 12-24（黄金 RSI Monitor UTC 12-24 收 3,642.24，与现货 00:44:39 UTC 带秒停盘快照口径不同）；与上方带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-24 收 3,642.24）；与上方 00:44:39 UTC 现货金带秒停盘快照 3,636.99 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />''',

    # 15. 复制要点
    '''    /* 【复制要点·12-27 周日可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（周末版）2026-12-27｜周日续更·周末休市口径：USD/CNY 沿用 12-25 09:15 官方中间价 6.7004（升 36bp，无新中间价；MOP 官方 1.2054），离岸 6.6809 与中间价分层、美元 12-24 尾盘 106.11（−0.20%）；A 股 12-25 收盘：沪指 3,557.74（−0.72%）、深成指 −1.60%、创业板 −2.18%、科创50 −2.25%，成交约 1.23 万亿；港股 12-24 半日市收恒指 22,697.41（+0.46%）；美股 12-24 平安夜提前收盘两连阳：纳指 25,187.15（+0.63%）、标普 7,430.93（+0.71%）、道指 +0.86%、标普 438 只成分股上涨创年内纪录，12-25 圣诞与 12-26/27 周末全天休市不虚构新收盘；现货黄金 3,636.99（00:44:39 UTC 带秒停盘快照 0.00%，与 RSI 12-24 日收 3,642.24 分列）、BTC 49,280（11:44:05 −0.43%/24h，场外连续）、10Y 美债 5.032%。焦点：12-28 三地复市、12-31 03:00 FOMC 纪要与 21:30 初请、1-2 芯片法案签署期限、Qwen Code 0.32.0 与优必选第 5000 台下线、荣耀 WIN 万毫安与开源鸿蒙 13.5 亿台、基辅大规模空袭与泰柬立即停火。`''',

    # 16. 首屏版本说明
    '''            {/* 【首屏版本说明·12-27 周日版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>周末版 · WEEKEND（周日续更 DAY 2）</strong> · 生成日期 2026-12-27（北京时间）｜周末休市口径：人民币沿用 12-25 09:15 官方中间价 6.7004（升 36bp，周末无新中间价、不重算；MOP 官方 1.2054；离岸约 6.6809 与中间价分层）；A 股为 12-25 收盘定稿（沪指 3,557.74/−0.72%、深成指 −1.60%、创业板 −2.18%、科创50 −2.25%，成交约 1.23 万亿），港股 12-25/26/27 假日与周末休市、最近收盘为 12-24 半日市恒指 22,697.41/+0.46%；美股为 12-24 平安夜提前收盘定稿（纳指 25,187.15/+0.63%、标普 7,430.93/+0.71%、费半全周 −4.40%），12-25 圣诞节与 12-26/27 周末全天休市不虚构新收盘；现货金 00:44:39 UTC 带秒停盘快照 3,636.99（与 RSI Monitor UTC 12-24 日收盘 3,642.24 分列）、美元 12-24 尾盘 106.11、BTC 11:44:05 报 49,279.50 均为带时点快照；12-28 三地复市，12-31 03:00 FOMC 纪要、21:30 初请与 1-2 芯片法案签署期限</div>''',

    # 17. 口径弹窗
    '''            {/* 【口径弹窗·12-27 周日版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              周末版口径：人民币为 <strong>12-25 09:15 央行授权 CFETS 官方值 6.7004</strong>（较 12-24 调升 36 基点，12-26/27 周末无新中间价、沿用不重算；MOP 为官方 1.2054 原始口径，未推算；中国经济网、上证报、中新网多源一致；离岸 6.6809、美元指数 12-24 纽约尾盘 106.11 −0.20% 与 12-26 约 106.13 属即期快照，均与中间价分层不混用；「离岸 7.1485」等冲突源已剔除）；黄金为 <strong>现货金 XAU/USD</strong>「Gold Price Desk 12-27 00:44:39 UTC（北京 08:44:39）带秒停盘快照 3,636.99，0.00%/24h，自 12-26 16:00 UTC 停盘不变；metals99、Goldify、gold-pricex、RM Intelligence 均报 3,636.99；金投网折算 12:08 报 3,636.96、Tindex 04:31 报 3,634 属不同停盘基准；带秒时间戳仅表示源端停盘时刻而非实时撮合；「4,323 / 4,646」等严重偏差源已剔除」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）分开不混用，COMEX 12-24 结算 3,631.10 为期货价、不冒充现货；BTC CoinGlass 12-27 11:44:05（GMT+8）报 49,279.50（−0.43%/24h，7d +4.68%；Binance 00:00 UTC 49,295.96、CoinCap 49,383.01、Bitrue 04:00 49,422.19）为场外连续交易快照，不标为收盘价；A 股为 <strong>12-25 收盘定稿</strong>（沪指 3,557.74 −0.72%、深成指 10,310.05 −1.60%、创业板 2,189.33 −2.18%、科创50 −2.25%，成交约 1.23 万亿），港股 12-25/26/27 休市、最近收盘为 12-24 半日市（恒指 22,697.41 +0.46%、12:08 收）；美股为 <strong>12-24 周四平安夜提前收盘定稿</strong>（纳指 25,187.15 +0.63%、标普 7,430.93 +0.71%、道指 50,539.15 +0.86%、标普 438 只成分股上涨刷新年内纪录、费半全周 −4.40%，12-24 成交 104.2 亿股），12-25 圣诞节与 12-26/27 周末全天休市，不虚构 12-25 周五收盘；最新初请 18.1 万出自 12-23，下次 12-31 21:30，FOMC 纪要为北京 12-31 03:00，12-28 三地同步复市。四板块与七姐妹、特辑、oracle 以 <strong>B 机 12-26 周末版（12:00）</strong>为锚点去重，只写其后周末窗口新增进展或下周展望，同源数据在面板内只出现一次；四板块本期各核验到 15 条。
            </GlassDialogDescription>''',

    # 18. 板块去重说明
    '''                {/* 【板块去重说明·12-27 周日】锚点为 B 机 12-26 周末版（12:00），角标数量从数据实时读取，可随期更新 */}
                <div className="legend">按 B 机 12-26 周末版（12:00）已推送锚点去重，四板块只写周日续更窗口新增进展或下周展望，已在锚点推送的圣诞休市、周末双口径对照与 12-25 收盘数据不重复计入；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 GPU/显卡、CPU/DCU、操作系统、半导体、旗舰终端分品类，同源事件只在一处出现。四板块本期各核验到 <strong>15 条</strong>可核验信息，无凑数条目。</div>''',

    # 19. 七姐妹风向条与口径
    '''              {/* 【12-22 B机新增｜美股七姐妹风向胶囊条】保留结构与类名，12-27 周日版只换当期文案，
                  读者无需逐卡翻看即可先看到 12-24 最近收盘七姐妹六涨一跌与费半逆势收跌。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：
                  999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。
                  可写/可改：胶囊中的收盘数值与风险提示。 */}
              <div className="cal-status-strip" role="note">
                <span className="css-label">周日风向</span>
                <span className="css-pill done"><i className="css-dot" />费半 <b>全周 −4.40%</b></span>
                <span className="css-pill done"><i className="css-dot" />微软 <b>+1.40% · 领涨七姐妹</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-24 收盘定稿</b></span>
                <span className="css-note">12-24 平安夜提前收市两连阳，标普 438 只成分股上涨创年内纪录；12-25 圣诞与 12-26/27 周末休市，各卡股价为 12-24 最近真实收盘</span>
              </div>
              {/* 【七姐妹口径·12-27 周日】股价为 12-24 周四提前收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-24 周四平安夜提前收盘</strong>（美东 13:00＝北京 12-25 02:00；东财/westock/公开行情多源一致），各卡「动态」只写 B 机 12-26 周末版（12:00）之后的周日续更窗口新增进展，延续事件不重复已推送锚点；12-25 圣诞与 12-26/27 周末休市不虚构新收盘，窗口内无实质本体公告的公司已如实标注。</div>''',

    # 20. 本周关键胶囊
    '''                {/* 【12-22 A机本期可见排版优化｜本周关键胶囊】保留结构与类名，12-27 周日版只换当期文案，
                    读者不逐行扫描日历即可先看到 12-28 复市与 12-31 初请/FOMC 纪要及 1-2 芯片法案期限。
                    复用既有 .css-pill/.css-dot 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、等宽数字、
                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>12-28 复市 · 12-31 纪要与初请</b></span>
                <span className="css-note">12-28 21:30 商品贸易与库存因圣诞顺延发布；12-30 22:45 芝加哥 PMI；12-31 03:00 FOMC 12 月会议纪要（12:0 加息 25bp，CME 定价 1 月加息 85%）；12-31 21:30 初请失业金（前值 18.1 万/预期 18.5 万）；2027-01-02 芯片法案签署最后期限，跨年周无就业报告与 CPI，1-8 非农、1-13 CPI</span>''',

    # 21. 页脚
    '''            {/* 【页脚·12-27 周日】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-25 09:15 官方中间价 6.7004（较 12-24 升 36bp，12-26/27 周末无新中间价、沿用不重算；MOP 官方 1.2054 原始口径），离岸 6.6809 与中间价分层；黄金为现货金 XAU/USD「00:44:39 UTC 带秒停盘快照 3,636.99、0.00%」，与 RSI Monitor UTC 日收盘序列（12-24 收 3,642.24，单一来源）及 COMEX 12-24 结算期货价 3,631.10 分开不混用；美元 12-24 尾盘 106.11（−0.20%）、BTC 11:44:05 报 49,279.50（−0.43%/24h，场外连续）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A 股为 12-25 收盘定稿（沪指 3,557.74 −0.72%、创业板 −2.18%，成交约 1.23 万亿），港股 12-25/26/27 休市、最近收盘为 12-24 半日市恒指 22,697.41（+0.46%）；美股为 12-24 平安夜提前收盘定稿（纳指 +0.63%、标普 +0.71%、标普 438 只上涨创年内纪录、费半全周 −4.40%），12-25 圣诞与 12-26/27 周末休市不虚构新收盘，12-28 三地同步复市。所有数值源自 12-27 周日续更核验稿，以 B 机 12-26 周末版（12:00）为锚点只写周末新增或下周展望，同源数据在面板内只出现一次；四板块各 15 条。<br />''',
]

assert len(OLDS) == len(NEW) == 21
s = P.read_text(encoding='utf-8')
for i, (old, new) in enumerate(zip(OLDS, NEW), 1):
    c = s.count(old)
    assert c == 1, 'patch #%d matched %d times' % (i, c)
    s = s.replace(old, new, 1)

# 新增文字必带中文注释的硬检查；可见优化与既有结构均须保留
assert '【12-27 B机本期可见排版优化｜周日增量三组进展】' in s
assert '可写/可改：四枚胶囊的分组标签与增量摘要' in s
assert '周末双口径对照' in s and 'reopen-grid' in s and 'wn-next' in s
assert '周末版 · WEEKEND' in s and '周日续更 · DAY 2' in s
assert '3,636.99' in s and '49,280' in s
assert '3,634.34' not in s and '49,450' not in s

P.write_text(s, encoding='utf-8')
print('OK App.tsx patched for 12-27, %d blocks replaced' % len(NEW))
