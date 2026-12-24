# -*- coding: utf-8 -*-
"""2026-12-24 晚间版 App.tsx 当期文案补丁。
【可写/可改】下列文案中的数值、时点与焦点按当期核验稿修改；
红线：所有 .ss-focus/.settled/.closed/.q-badge/.tape em.closed/.weekend-notice
与 A 机「假期时段」胶囊条、B 机「口径三态」条结构均保留，新增文字加中文注释，
全站无左侧纯色竖条、零新增 WebGL。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "src" / "App.tsx"
IDX = ROOT / "index.html"
s = APP.read_text(encoding="utf-8")

PATCHES = [
    # 特辑主线速览：只换文案，数量与类名不动
    ("""          <span className="css-label">早间主线</span>
          <span className="css-pill done"><i className="css-dot" />人民币 <b>中间价 6.7040·升 41bp</b></span>
          <span className="css-pill done"><i className="css-dot" />美国数据 <b>核心 PCE 3.4%·GDP 4.3%</b></span>
          <span className="css-pill done"><i className="css-dot" />美股 <b>12-23 收盘·费半+1.75%</b></span>
          <span className="css-pill wait"><i className="css-dot" />地缘与能源 <b>俄乌停火生效·布油−3.46%</b></span>""",
     """          <span className="css-label">晚间主线</span>
          <span className="css-pill done"><i className="css-dot" />A/H <b>收盘双涨·沪深京 1.21 万亿</b></span>
          <span className="css-pill done"><i className="css-dot" />人民币 <b>中间价 6.7040 · 在岸 6.6786</b></span>
          <span className="css-pill wait"><i className="css-dot" />美国数据 <b>21:30 初请待公布</b></span>
          <span className="css-pill wait"><i className="css-dot" />假期与地缘 <b>美股提前收市 · 停火首日违约互控</b></span>"""),

    # 行情带 8 项：A/H 收盘加 em.closed，黄金/DXY/BTC 晚间快照，中间价沿用
    ("""              【12-24 早间可改区】中间价为 12-24 09:15 官方值 6.7040（升 41bp，2022-07-11 以来最高）；
              A/H 为 12-24 10:49 盘中快照（无 em.closed，沪指+0.14%/恒指+0.18%，港股半日市）；
              美股为 12-23 周三收盘（em.closed，纳指+1.14%/标普+0.82%，创至少两周新高）；
              黄金为 10:48 现货金快照 3,632.53（涨绿）；美元为 12-23 尾盘 106.37（+0.24%）；
              第 7 项为 BTC 12-23 盘中一度失守 4.7 万美元（场外连续交易不带收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7040</b><em>12-24 09:15 · 升 41bp</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,583.59</b><em className="up">10:49 盘中 · +0.14%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,633.16</b><em className="up">10:49 盘中 · +0.18%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,632.53</b><em className="up">10:48 · +0.23%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,028.96</b><em className="up closed">12-23 收 · +1.14%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.37</b><em className="up">12-23 尾盘 · +0.24%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>46,861</b><em className="down">12-23 尾盘 · −2.3%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,378.44</b><em className="up closed">12-23 收 · +0.82%</em></span>
            </span>
          ))}""",
     """              【12-24 晚间可改区】中间价为 12-24 09:15 官方值 6.7040（升 41bp，晚间沿用不重算）；
              A/H 为 12-24 收盘定稿（em.closed，沪指+0.14%/恒指+0.46%，港股半日市 12:08 收）；
              美股为 12-23 周三收盘（em.closed，纳指+1.14%/标普+0.82%），12-24 提前收市不虚构；
              黄金为 20:31 现货金快照 3,638.55（涨绿）、美元 20:35 报 106.207（−0.15%）；
              第 7 项为 BTC 19:51 报 48,238.9（+3.31%，场外连续交易不带收盘价）；数值可改、8 项结构与循环不动。 */}
          {[0, 1].map(k => (
            <span key={k} className="tape-group">
              <span className="tape-item"><span>USD/CNY 中间价</span><b>6.7040</b><em>12-24 09:15 · 升 41bp</em></span>
              <span className="tape-item"><span>上证指数</span><b>3,583.72</b><em className="up closed">15:00 收 · +0.14%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,697.41</b><em className="up closed">12:08 收 · +0.46%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,638.55</b><em className="up">20:31 · +0.40%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>25,028.96</b><em className="up closed">12-23 收 · +1.14%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.207</b><em className="down">20:35 · −0.15%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>48,239</b><em className="up">19:51 · +3.31%</em></span>
              <span className="tape-item"><span>标普500 SPX</span><b>7,378.44</b><em className="up closed">12-23 收 · +0.82%</em></span>
            </span>
          ))}"""),

    # 交易日行情时点条：5 胶囊与类名不动，A/H 收盘改 .closed，只换晚间口径
    ("""      {/* 【交易日行情时点条·12-24 早间】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-23 收盘（settled）/ A-H 12-24 盘中 / 本周焦点。
          【12-24 早间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">交易日 · 早间</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>09:15</b><em>6.7040（升 41bp）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>10:48 快照</b><em>3,632.53 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-23 收盘</b><em>25,028.96 / 7,378.44</em></span>
          <span className="ss-pill"><i className="ss-dot live" />A/H<b>10:49 盘中</b><em>沪指 3,583.59 · 恒指 22,633.16</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>平安夜缩短周</b><em>21:30 初请 · 美股提前3小时收盘 · 12-25 休市</em></span>
        </span>
      </div>""",
     """      {/* 【交易日行情时点条·12-24 晚间】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 带时点黄金快照 / 美股 12-23 收盘（settled）/ A-H 12-24 收盘（closed）/ 本周焦点。
          【12-24 晚间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">交易日 · 晚间</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>09:15</b><em>6.7040（晚间沿用）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>20:31 快照</b><em>3,638.55 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-23 收盘</b><em>25,028.96 / 7,378.44</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>15:00 / 12:08 收盘</b><em>沪指 3,583.72 · 恒指 22,697.41</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>平安夜缩短周</b><em>21:30 初请 · 美股提前3小时收盘 · 12-25 休市</em></span>
        </span>
      </div>"""),

    # 今日时点 → 晚间时点，保留 A 机胶囊条结构
    ("""      {/* 【12-24 早间可改区】保留 A 机「今日时点」胶囊条结构与类名，只换早间时点文案；
          可写/可改：胶囊中的时点与数值，圣诞缩短周说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">今日时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7040</b></span>
        <span className="css-pill done"><i className="css-dot" />10:49 <b>A/H 盘中·物理AI反弹</b></span>
        <span className="css-pill done"><i className="css-dot" />10:48 <b>现货金 3,632.53</b></span>
        <span className="css-pill done"><i className="css-dot" />昨夜 <b>核心PCE 3.4%·GDP 4.3%</b></span>
        <span className="css-pill wait"><i className="css-dot" />21:30 <b>当周初请失业金待公布</b></span>
        <span className="css-note">平安夜缩短周 · 12-25 港美股全天休市 · 12-23 美股收创两周新高</span>
      </div>""",
     """      {/* 【12-24 B机晚间可改区】保留 A 机「今日时点」胶囊条结构与类名，只换晚间时点文案；
          可写/可改：胶囊中的时点与数值，圣诞缩短周说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">晚间时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7040</b></span>
        <span className="css-pill done"><i className="css-dot" />15:00/12:08 <b>A/H 收盘双涨</b></span>
        <span className="css-pill done"><i className="css-dot" />20:31 <b>现货金 3,638.55</b></span>
        <span className="css-pill done"><i className="css-dot" />19:51 <b>BTC 48,239</b></span>
        <span className="css-pill wait"><i className="css-dot" />21:30 <b>当周初请失业金待公布</b></span>
        <span className="css-note">平安夜缩短周 · 12-25 港美股全天休市 · 12-23 美股收创两周新高</span>
      </div>"""),

    # 假期时段胶囊条：完整保留 A 机 12-24 新增结构，只把已发生的港股半日市改为已完成
    ("""        <span className="css-pill done"><i className="css-dot" />12-24 <b>港股半日市 · A 股正常交易</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-24 <b>美股 13:00 ET 提前收盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-25 <b>港美股/CME 全天休市</b></span>
        <span className="css-note">对应北京 12-25 02:00 美股提前收市 · 节前薄流动性易放大汇率与商品波动</span>""",
     """        <span className="css-pill done"><i className="css-dot" />12-24 <b>港股半日市 / A 股均已收盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-24 <b>美股 13:00 ET 提前收盘</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-25 <b>港美股/CME 全天休市</b></span>
        <span className="css-note">对应北京 12-25 02:00 美股提前收市 · 20:40 盘前期指涨 0.18%–0.20%，节前薄流动性易放大汇率与商品波动</span>"""),

    # 焦点三卡：晚间收盘定稿与晚间新增
    ("""      {/* 【今日焦点·12-24 早间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦人民币中间价升 41bp、核心 PCE 3.4% 与美股芯片反弹、俄乌停火与 AI 代码化具身策略。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">汇率与 A/H</span><span className="focus-txt">人民币中间价 <b className="up">6.7040（升 41bp）</b>创 2022-07 来最高；10:49 盘中沪指 <b className="up">3,583.59（+0.14%）</b>、创业板 <b className="up">+1.36%</b>、恒指 <b className="up">22,633.16（+0.18%）</b>，物理 AI 与算力芯片反弹，港股半日市</span></div>
<div className="focus-chip"><span className="focus-tag">美股与通胀</span><span className="focus-txt">11 月核心 PCE <b>3.4%</b> 创三年新高、Q3 GDP <b>4.3%</b>；12-23 纳指 <b className="up">25,028.96（+1.14%）</b>、标普 <b className="up">+0.82%</b>、费半 <b className="up">+1.75%</b>；现货金 <b className="up">3,632.53（+0.23%）</b>、布油 <b className="down">−3.46%</b>、10Y <b>约 5.02%</b></span></div>
<div className="focus-chip"><span className="focus-tag">AI 与地缘</span><span className="focus-txt"><b>DeepMind 安全监督智能体</b>提示注入减少近 3 倍、<b>AGenCode</b> 真机灵巧抓取 96%；俄乌首轮 <b>48 小时停火</b>生效，特朗普暗示倾向否决芯片出口管制法案</span></div>
      </div>""",
     """      {/* 【今日焦点·12-24 B机晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦 A/H 地量收盘双涨与人民币即期分层、黄金/美元/BTC 晚间快照、AI coding/具身与停火首日摩擦。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">A/H 收盘</span><span className="focus-txt">沪指 <b className="up">3,583.72（+0.14%）</b>、深成指 <b className="up">+0.39%</b>、创业板 <b className="up">+0.48%</b>、科创50 <b className="up">+1.35%</b>；恒指 <b className="up">22,697.41（+0.46%）</b>、恒科 <b className="up">+0.81%</b>；沪深京成交约 <b>1.21 万亿</b>处年内低位，机器人 <b className="up">+4.94%</b> 领涨</span></div>
<div className="focus-chip"><span className="focus-tag">汇率与商品</span><span className="focus-txt">中间价 <b>6.7040（升 41bp）</b>晚间沿用；20:35 在岸 <b className="up">6.6786（−0.38%）</b>、美元 <b>106.207（−0.15%）</b>；现货金 <b className="up">3,638.55（20:31 +0.40%）</b>、BTC <b className="up">48,239（19:51 +3.31%）</b>；美股 12-23 纳指 <b className="up">+1.14%</b>，21:30 初请待公布</span></div>
<div className="focus-chip"><span className="focus-tag">AI 与地缘</span><span className="focus-txt"><b>Claude Code 跨项目通信</b>、<b>Ling-Harness</b> 评测门禁与 <b>XR-Harness / LightManip-0</b> 具身落地；俄乌首轮停火首日出现 <b>346 起违约互控</b>，S.6088 参众零反对通过后待行政签署</span></div>
      </div>"""),

    # 矩阵口径注释换晚间 + 速览条补即期分层说明
    ("""      {/* 【矩阵口径·12-24 早间】采用当日 09:15 官方中间价，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}""",
     """      {/* 【矩阵口径·12-24 晚间】晚间沿用当日 09:15 官方中间价不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}"""),
    ("""        <span className="css-note">12-24 09:15 官方中间价（升 41bp，创 2022-07-11 以来最高） · 完整 9×9 见下方矩阵</span>""",
     """        <span className="css-note">12-24 09:15 官方中间价（升 41bp，晚间沿用不重算） · 20:35 在岸即期 6.6786（−0.38%）与中间价分层 · 完整 9×9 见下方矩阵</span>"""),

    # 报价口径 legend
    ("""      {/* 【报价口径·12-24 早间可改区】黄金为现货金 10:48 带时点快照、美股为 12-23 周三收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向）。美股为最近交易日 <strong>12-23 周三收盘</strong>（纳指 25,028.96 +282.98/+1.14%；标普 7,378.44 +60.37/+0.82%；道指 50,106.46 +325.23/+0.65%；费半 9,831.26 +1.75%；新华社/东财/westock/财联社多源一致，美东 16:00＝北京 12-24 05:00，三大指数创至少两周新高；12-24 美股提前至美东 13:00 收盘、12-25 休市，不虚构 12-24 收盘）；黄金为<strong>现货金 XAU/USD</strong> <strong>10:48:00 快照 3,632.53</strong>（+8.32/+0.23%，昨收 3,624.21 由新浪 hf_XAU 字段给出；10:44 金投网另一快照 3,612.73/−0.37%、09:15 Wind 报 3,614.15/−0.31%，存在源/时点差异已明示；与下方 RSI Monitor UTC 日收盘序列口径不同不混用）。COMEX 期货价仅在金融板块作期货说明，不冒充现货。</div>""",
     """      {/* 【报价口径·12-24 晚间可改区】黄金为现货金 20:31 带时点快照、美股为 12-23 周三收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向）。美股为最近交易日 <strong>12-23 周三收盘</strong>（纳指 25,028.96 +282.98/+1.14%；标普 7,378.44 +60.37/+0.82%；道指 50,106.46 +325.23/+0.65%；费半 9,831.26 +1.75%；新华社/东财/westock/财联社多源一致，美东 16:00＝北京 12-24 05:00，三大指数创至少两周新高；12-24 美股提前至美东 13:00 收盘、12-25 休市，盘前期指涨 0.18%–0.20%，不虚构 12-24 收盘）；黄金为<strong>现货金 XAU/USD</strong> <strong>20:31:04 快照 3,638.55</strong>（+14.34/约 +0.40%，由涨跌额反推前收约 3,624.21；金投网欧盘晚评 3,654.88、中新经纬盘前 3,616.87/−0.24%、财联社盘前 3,639.20/+0.41% 等源/时点分歧如实列出；与下方 RSI Monitor UTC 12-23 日收盘 3,613.19 序列口径不同不混用）。COMEX 期货价仅在金融板块作期货说明，不冒充现货。</div>"""),

    # OVERNIGHT 条 + 本期可见排版优化（口径三态 → 口径四态，前置节前收市时点）
    ("""      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-23 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />中间价 <b>12-24 6.7040</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>10:48 3,632.53</b></span>
        <span className="css-note">核心 PCE 3.4% · 费半 +1.75% · 布油 −3.46% · 美元 106.37 · 今晚 21:30 初请与俄乌停火执行为关键变量</span>
      </div>
      {/* 【12-23 B机本期可见排版优化｜收盘/快照/待公布三态语义速览】在报价卡前新增一行三态口径胶囊，
          读者无需在行情带、报价卡、时点条与日历间来回比对，即可一眼区分「已收盘定稿 / 带时点快照 / 待公布」
          三类数据。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          语义色圆点只区分数据类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；A 机下期保留结构只换文案。
          可写/可改：三枚胶囊的时点与品种说明，以及末尾的口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径三态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>美股 12-23（A/H 盘中）</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 10:48 · A/H 10:49 · BTC 昨夜</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>今晚 21:30 初请 · 12-30 FOMC 纪要</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 平安夜美股 13:00 ET 提前收盘、12-25 休市</span>
      </div>""",
     """      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-24 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-23 收盘定稿</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>20:31 3,638.55</b></span>
        <span className="css-note">沪深京 1.21 万亿 · 费半 +1.75% · 美元 106.207 · BTC 48,239 · 今晚 21:30 初请与美股提前收市为关键变量</span>
      </div>
      {/* 【12-24 B机本期可见排版优化｜口径三态升级为「口径四态」节前收市速览】在报价卡前原三态条内
          新增第 4 枚「节前收市」胶囊，把平安夜跨市场收市时钟（北京 12-25 02:00 美股提前收市、
          12-25 港美股/CME 全天休市）与「收盘定稿 / 带时点快照 / 待公布」并列前置；读者无需在
          假期时段条与日历间来回翻找即可确认下一收市节点。复用既有 .cal-status-strip/.css-pill
          纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、语义色圆点只区分数据类型不表示涨跌、
          无动画、无 WebGL、窄屏自动换行；A 机下期保留结构只换文案。
          可写/可改：四枚胶囊的时点与品种说明、末尾口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径四态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>A/H 12-24 · 美股 12-23</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 20:31 · 美元 20:35 · BTC 19:51</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>21:30 初请 · 22:30 库克 · 12-30 纪要</b></span>
        <span className="css-pill wait"><i className="css-dot" />节前收市 <b>北京 12-25 02:00 美股提前收 · 12-25 全天休市</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 官方中间价 6.7040 与在岸即期 6.6786 分层不混用</span>
      </div>"""),

    # 折线说明
    ("""        {/* 【折线说明·12-24 早间】日收盘序列末点为 12-23（黄金 RSI Monitor UTC 12-23 收 3,613.19，与现货昨收口径不同）；与上方 10:48 带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-23 收 3,613.19）；与上方 10:48 现货金现价快照 3,632.53 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />""",
     """        {/* 【折线说明·12-24 晚间】日收盘序列末点为 12-23（黄金 RSI Monitor UTC 12-23 收 3,613.19，与现货昨收口径不同）；与上方 20:31 带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-23 收 3,613.19）；与上方 20:31 现货金现价快照 3,638.55 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />"""),

    # 复制要点
    ("""    /* 【复制要点·12-23 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（早间版）2026-12-24｜USD/CNY 12-24 官方中间价 6.7040（升 41bp，创 2022-07-11 以来最高；MOP 1.2047）；A/H 10:49 盘中：沪指 3,583.59（+0.14%）、创业板 2,257.55（+1.36%）、恒指 22,633.16（+0.18%），港股平安夜半日市；美股 12-23 收盘：纳指 25,028.96（+1.14%）、标普 7,378.44（+0.82%）、道指 50,106.46（+0.65%）、费半 +1.75%；现货黄金 3,632.53（10:48 快照 +0.23%）、美元 106.37、WTI 81.29（−3.62%）、布油 90.65（−3.46%）、10Y 美债约 5.01%–5.038%。焦点：11 月核心 PCE 3.4% 创三年新高、特朗普暗示倾向否决芯片法案、俄乌首轮 48 小时停火生效、AGenCode 与 DeepMind 安全监督智能体。`""",
     """    /* 【复制要点·12-24 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版）2026-12-24｜USD/CNY 12-24 官方中间价 6.7040（升 41bp，晚间沿用；MOP 1.2047），20:35 在岸 6.6786（−0.38%）；A/H 收盘：沪指 3,583.72（+0.14%）、深成指 +0.39%、创业板 +0.48%、科创50 +1.35%、恒指 22,697.41（+0.46%）、恒科 +0.81%，沪深京成交约 1.21 万亿；美股 12-23 最近收盘：纳指 25,028.96（+1.14%）、标普 7,378.44（+0.82%）、费半 +1.75%，12-24 盘前期指涨 0.18%–0.20%；现货黄金 3,638.55（20:31 快照 +0.40%）、美元 106.207（−0.15%）、BTC 48,239（19:51 +3.31%）、10Y 美债约 5.01%–5.038%。焦点：今晚 21:30 初请待公布、美股 13:00 ET 提前收市、Claude Code 跨项目通信与 XR-Harness/LightManip-0 具身落地、俄乌停火首日 346 起违约互控。`"""),

    # 首屏版本说明 meta
    ("""            {/* 【首屏版本说明·12-24 早间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>早间版（交易日）</strong> · 生成日期 2026-12-24（北京时间）｜行情截止：人民币为 12-24 09:15 官方中间价 6.7040（升 41bp，创 2022-07-11 以来最高，MOP 官方 1.2047）；A/H 为 12-24 10:49 盘中快照（沪指 3,583.59/+0.14%、创业板 +1.36%、恒指 22,633.16/+0.18%，港股平安夜半日市）；美股为 12-23 周三真实收盘（纳指 25,028.96/+1.14%、标普 7,378.44/+0.82%、费半 +1.75%，创至少两周新高），12-24 提前收市、12-25 休市不虚构当日收盘；现货金 10:48 快照 3,632.53、美元 12-23 尾盘 106.37、BTC 昨夜约 46,861 均为带时点快照；11 月核心 PCE 3.4% 与 Q3 GDP 4.3% 已于 12-23 21:30 公布，今晚 21:30 待公布当周初请失业金</div>""",
     """            {/* 【首屏版本说明·12-24 晚间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版（交易日）</strong> · 生成日期 2026-12-24（北京时间）｜行情截止：人民币为 12-24 09:15 官方中间价 6.7040（升 41bp，晚间沿用不重算，MOP 官方 1.2047；20:35 在岸 6.6786/−0.38% 与中间价分层）；A/H 为 12-24 收盘定稿（沪指 3,583.72/+0.14%、深成指 +0.39%、创业板 +0.48%、科创50 +1.35%、恒指 22,697.41/+0.46%、恒科 +0.81%，港股半日市 12:08 收）；美股为 12-23 周三真实收盘（纳指 25,028.96/+1.14%、标普 7,378.44/+0.82%、费半 +1.75%），12-24 美东 13:00 提前收市、12-25 休市，盘前期指涨 0.18%–0.20% 不虚构当日收盘；现货金 20:31 快照 3,638.55、美元 20:35 报 106.207、BTC 19:51 报 48,239 均为带时点快照；今晚 21:30 待公布当周初请失业金与续请</div>"""),

    # 口径弹窗
    ("""            {/* 【口径弹窗·12-24 早间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              早间版口径：人民币为 <strong>12-24 09:15 央行授权 CFETS 官方值 6.7040</strong>（较 12-23 调升 41 基点，升值至 2022-07-11 以来最高；新华社、中国经济网、上证报、中国货币网、金十、同花顺多源一致；MOP 为官方 1.2047 原始口径，未推算）；黄金为 <strong>现货金 XAU/USD</strong>「10:48:00 快照 3,632.53，+8.32/+0.23%，昨收 3,624.21；10:44 金投网另一快照 3,612.73/−0.37%、09:15 Wind 报 3,614.15/−0.31%，存在源/时点差异」，与 RSI Monitor UTC 日收盘序列（12-23 收 3,613.19，单一来源）分开不混用；COMEX 期货价仅在金融板块作期货说明；美元指数 12-23 尾盘 106.37（+0.24%）、BTC 昨夜约 46,861（−2.3%，盘中失守 4.7 万美元）均为带时点值，场外品种不标为收盘价；A/H 为 <strong>12-24 10:49 盘中快照</strong>（沪指 3,583.59 +0.14%、创业板 2,257.55 +1.36%、恒指 22,633.16 +0.18%，港股平安夜半日市，非收盘）；美股为 <strong>12-23 周三真实收盘</strong>（纳指 25,028.96 +1.14%、标普 7,378.44 +0.82%、道指 50,106.46 +0.65%、费半 +1.75%，新华社/东财/westock/财联社多源一致），12-24 提前至美东 13:00 收盘、12-25 休市，不虚构 12-24 收盘；油价为 12-23 结算（WTI 81.29 −3.62%、布油 90.65 −3.46%）；11 月核心 PCE 3.4% 与 Q3 GDP 终值 4.3% 已于 12-23 21:30 公布，今晚 21:30 当周初请尚未公布。四板块以 <strong>B 机 12-23 晚间版（20:35）</strong>为锚点去重，只写其后新增进展或收盘定稿，同源数据在面板内只出现一次。
            </GlassDialogDescription>""",
     """            {/* 【口径弹窗·12-24 晚间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              晚间版口径：人民币为 <strong>12-24 09:15 央行授权 CFETS 官方值 6.7040</strong>（较 12-23 调升 41 基点、升值至 2022-07-11 以来最高，晚间沿用不重算；MOP 为官方 1.2047 原始口径，未推算；20:35 在岸 USD/CNY 6.6786 −0.38%、离岸 6.6811 −0.39% 为即期快照，与中间价分层不混用）；黄金为 <strong>现货金 XAU/USD</strong>「20:31:04 快照 3,638.55，+14.34/约 +0.40%，前收由涨跌额反推约 3,624.21；金投网欧盘晚评 3,654.88、中新经纬盘前 3,616.87/−0.24%、财联社盘前 3,639.20/+0.41% 为分歧源」，与 RSI Monitor UTC 日收盘序列（12-23 收 3,613.19，单一来源）分开不混用，公开源刷新约 1–3 分钟非逐笔秒级；COMEX 期货价仅在金融板块作期货说明；美元指数 20:35:34 报 106.2070（−0.15%，FXStreet 约 106.25 同向）、BTC MEXC 19:51:21 报 48,238.9（+3.31%，CoinGlass 19:31 报 48,286.3/+2.44% 同向）均为带时点值，场外品种不标为收盘价；A/H 为 <strong>12-24 收盘定稿</strong>（沪指 3,583.72 +0.14%、深成指 10,478.06 +0.39%、创业板 2,238.04 +0.48%、科创50 1,263.06 +1.35%、恒指 22,697.41 +0.46%、恒科 3,621.78 +0.81%，港股半日市 12:08 收，沪深京成交约 12,060 亿元）；美股为 <strong>12-23 周三真实收盘</strong>（纳指 25,028.96 +1.14%、标普 7,378.44 +0.82%、道指 50,106.46 +0.65%、费半 +1.75%），12-24 盘前期指涨 0.18%–0.20%，美东 13:00 提前收盘、12-25 休市，不虚构 12-24 收盘；21:30 当周初请/续请与 22:30 库克讲话尚未公布，仅列市场预期。四板块以 <strong>A 机 12-24 早间版（11:05）</strong>为锚点去重，只写其后新增进展或收盘定稿，同源数据在面板内只出现一次。
            </GlassDialogDescription>"""),

    # 板块去重说明
    ("""                {/* 【板块去重说明·12-24 早间】锚点为 B 机 12-23 晚间版（20:35），可随期更新 */}
                <div className="legend">按 B 机 12-23 晚间版（20:35）已推送锚点去重，四板块只写晚间之后的新增进展或 12-23 收盘定稿；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按 GPU/显卡、CPU/DCU、操作系统、半导体与旗舰终端分品类，同源事件只在一处出现。</div>""",
     """                {/* 【板块去重说明·12-24 晚间】锚点为 A 机 12-24 早间版（11:05），可随期更新 */}
                <div className="legend">按 A 机 12-24 早间版（11:05）已推送锚点去重，四板块只写早间之后的新增进展或 12-24 收盘定稿；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 GPU/显卡、CPU/DCU、操作系统、半导体、旗舰终端分品类，同源事件只在一处出现。</div>"""),

    # 七姐妹盘前风向条 + 口径
    ("""                <span className="css-label">隔夜风向</span>
                <span className="css-pill done"><i className="css-dot" />费半 <b>+1.75%</b></span>
                <span className="css-pill done"><i className="css-dot" />英伟达 <b>+4.36% · 276.50亿</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-23 收盘定稿</b></span>
                <span className="css-note">12-23 一强六平（谷歌 −0.17%、Meta −0.25%，其余微涨）；特朗普倾向否决芯片法案但未定案，12-24 提前收市前不虚构当日收盘</span>
              </div>
              {/* 【七姐妹口径·12-24 早间】股价为 12-23 周三收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-23 周三真实收盘</strong>（美东 16:00＝北京 12-24 05:00；westock-data 与公开行情双源一致），各卡「动态」只写 B 机 12-23 晚间版（20:35）之后的新增进展，延续事件不重复已推送锚点；窗口内无实质新增的公司已如实标注。</div>""",
     """                <span className="css-label">盘前风向</span>
                <span className="css-pill done"><i className="css-dot" />费半 <b>+1.75%</b></span>
                <span className="css-pill done"><i className="css-dot" />英伟达 <b>+4.36% · 盘后 −0.03%</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-23 收盘定稿</b></span>
                <span className="css-note">12-24 盘前期指涨 0.18%–0.20%，美东 13:00 提前收市；S.6088 参众零反对通过待行政签署，各卡股价为 12-23 最近收盘</span>
              </div>
              {/* 【七姐妹口径·12-24 晚间】股价为 12-23 周三收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-23 周三真实收盘</strong>（美东 16:00＝北京 12-24 05:00；westock-data 与公开行情双源一致），各卡「动态」只写 A 机 12-24 早间版（11:05）之后的新增进展与盘前变动，延续事件不重复已推送锚点；窗口内无实质本体公告的公司已如实标注。</div>"""),

    # 日历 DATA STATUS 注释与说明
    ("""                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机晚间保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>今晚21:30 初请 · 12-30 纪要</b></span>
                <span className="css-note">12-23 已公布：核心 PCE 3.4% / GDP 4.3% / 耐用品 −1.5% / 新屋销售 −11.1%；待公布：12-24 21:30 初请、22:30 库克讲话、12-30 FOMC 纪要；12-24 提前收盘、12-25 休市</span>""",
     """                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机 12-24 晚间保留结构只换文案。 */}
                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>今晚21:30 初请 · 12-30 纪要</b></span>
                <span className="css-note">截至 20:40：12-23 核心 PCE 3.4% / GDP 4.3% / 耐用品 −1.5% / 新屋销售 −11.1% 已公布；12-24 21:30 初请/续请（预期 18.4–18.8 万 / 约 169.9 万）与 22:30 库克讲话待公布；12-24 提前收盘、12-25 休市，12-28 起恢复常规数据</span>"""),

    # 页脚
    ("""            {/* 【页脚·12-24 早间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-24 09:15 官方中间价 6.7040（较 12-23 升 41bp，创 2022-07-11 以来最高；MOP 官方 1.2047 原始口径）；黄金为现货金 XAU/USD「10:48 快照 3,632.53、+0.23%」，与 RSI Monitor UTC 日收盘序列（12-23 收 3,613.19，单一来源）分开不混用；美元 12-23 尾盘 106.37（+0.24%）、BTC 昨夜约 46,861（−2.3%）、WTI 81.29（−3.62%）与布油 90.65（−3.46%）为带时点/结算快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-24 10:49 盘中快照（沪指 3,583.59 +0.14%、恒指 22,633.16 +0.18%，港股半日市），美股为 12-23 周三真实收盘（纳指 +1.14%、标普 +0.82%，创至少两周新高），12-24 提前收市、12-25 休市不虚构当日收盘，今晚 21:30 初请尚未公布。所有数值源自 12-24 早间核验稿，以 B 机 12-23 晚间版（20:35）为锚点只写新增或 12-23 收盘定稿，同源数据在面板内只出现一次。<br />""",
     """            {/* 【页脚·12-24 晚间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-24 09:15 官方中间价 6.7040（较 12-23 升 41bp，晚间沿用不重算；MOP 官方 1.2047 原始口径），20:35 在岸即期 6.6786（−0.38%）与中间价分层；黄金为现货金 XAU/USD「20:31:04 快照 3,638.55、约 +0.40%」，与 RSI Monitor UTC 日收盘序列（12-23 收 3,613.19，单一来源）分开不混用；美元 20:35 报 106.207（−0.15%）、BTC 19:51 报 48,238.9（+3.31%）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-24 收盘定稿（沪指 3,583.72 +0.14%、恒指 22,697.41 +0.46%，港股半日市 12:08 收），美股为 12-23 周三真实收盘（纳指 +1.14%、标普 +0.82%），12-24 美东 13:00 提前收市、12-25 休市不虚构当日收盘，今晚 21:30 初请尚未公布。所有数值源自 12-24 晚间核验稿，以 A 机 12-24 早间版（11:05）为锚点只写新增或收盘定稿，同源数据在面板内只出现一次。<br />"""),
]

if PATCHES[0][0] in s:
    for i, (old, new) in enumerate(PATCHES, 1):
        if old not in s:
            raise SystemExit("PATCH %d NOT FOUND:\n%s" % (i, old[:260]))
        if s.count(old) != 1:
            raise SystemExit("PATCH %d NOT UNIQUE: %d" % (i, s.count(old)))
        s = s.replace(old, new, 1)
    APP.write_text(s, encoding="utf-8", newline="\n")
    app_state = "patched"
else:
    app_state = "already-patched"

t = IDX.read_text(encoding="utf-8")
OLD_TITLE = "每日重点资讯与行情日报 · 2026-12-24 早间版"
NEW_TITLE = "每日重点资讯与行情日报 · 2026-12-24 晚间版"
if OLD_TITLE in t:
    t = t.replace(OLD_TITLE, NEW_TITLE, 1)
    IDX.write_text(t, encoding="utf-8", newline="\n")
assert NEW_TITLE in t
print("OK App.tsx + index.html for 12-24 evening; patches", len(PATCHES), "app:", app_state)
