# -*- coding: utf-8 -*-
"""2027-01-02 12:15 周末版 App.tsx / index.html / report.css 当期文案与可见优化补丁。

原则：只替换当期文案与新增一项纯 CSS 可见优化，不动组件结构、玻璃引擎与此前 UI 基线；
所有新写文字均附中文注释说明「可写什么/可改什么」。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "src" / "App.tsx"
CSS = ROOT / "src" / "report.css"
IDX = ROOT / "index.html"

s = APP.read_text(encoding="utf-8")
REPS = [
    # 0. 行情带注释与 8 项数值
    ("""              【2027-01-02 元旦假期·周末晚间可改区】1 月 1—2 日 A/H/美股与主要期货休市，无新中间价与新收盘：
              中间价沿用 12-31 09:15 官方值 6.6988（1-4 恢复发布）；
              A 股与港股为 12-31 真实收盘定稿（em.closed，沪指 +0.76%、恒指半日市 +0.22%）；
              美股为 12-31 美东真实收盘定稿（em.closed，纳指 −0.96%/标普 −0.90%，四连跌）；
              黄金为休市最后成交价 3,577.03（+1.47%，涨绿；源端时点仍标 1-1 05:57，非带秒快照）、美元为 12-31 收盘 107.47（+0.46%）；
              第 7 项为 BTC 01-02 08:19 场外连续交易快照 47,264（−4.26%，跌红，不标收盘价）；数值可改、8 项结构与循环不动。 */}""",
     """              【2027-01-02 周末版 12:15 可改区】1 月 1—2 日 A/H/美股与主要期货休市，无新中间价与新收盘：
              中间价沿用 12-31 09:15 官方值 6.6988（1-4 恢复发布）；
              A 股与港股为 12-31 真实收盘定稿（em.closed，沪指 +0.76%、恒指半日市 +0.22%）；
              美股为 12-31 美东真实收盘定稿（em.closed，纳指 −0.96%/标普 −0.90%，四连跌）；
              黄金为休市最后成交价 3,577.03（+1.44%，涨绿；源端时点仍标 1-1 05:57，非带秒快照）、美元为 12-31 收盘 107.47（+0.46%）；
              第 7 项为 BTC 01-02 11:08 场外连续交易快照 47,150（−4.55%，跌红，不标收盘价）；数值可改、8 项结构与循环不动。 */}"""),
    ("""              <span className="tape-item"><span>现货黄金 XAU（休市）</span><b>3,577.03</b><em className="up">休市冻结 · +1.47%</em></span>""",
     """              <span className="tape-item"><span>现货黄金 XAU（休市）</span><b>3,577.03</b><em className="up">休市冻结 · +1.44%</em></span>"""),
    ("""              <span className="tape-item"><span>比特币 BTC（快照）</span><b>47,264</b><em className="down">01-02 08:19 · −4.26%</em></span>""",
     """              <span className="tape-item"><span>比特币 BTC（快照）</span><b>47,150</b><em className="down">01-02 11:08 · −4.55%</em></span>"""),

    # 1. 周末休市提示条正文（11:08 BTC 场外快照、12:03 黄金折算参考）
    ("""        <span className="wn-txt">元旦假期第二天，A/H、美股与主要期货休市，无新中间价与新收盘：人民币沿用 12-31 09:15 官方中间价 <span className="wn-chip">6.6988</span>，A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金为休市最后成交价 3,577.03（源端时点 1-1 05:57，非带秒快照），BTC 为场外连续交易品种。美以空袭伊朗与油价暗盘、AI 编码与鸿蒙新进展见下方四板块。</span>""",
     """        <span className="wn-txt">元旦假期第二天，A/H、美股与主要期货休市，无新中间价与新收盘：人民币沿用 12-31 09:15 官方中间价 <span className="wn-chip">6.6988</span>，A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金为休市最后成交价 3,577.03（源端时点 1-1 05:57，非带秒快照；12:03 折算参考 3,577.46），BTC 为场外连续交易品种（11:08 报 47,150）。美以空袭伊朗与油价暗盘冲高回落、AI 架构之辩与微信鸿蒙版破亿见下方四板块。</span>"""),

    # 2. 周末双口径对照条
    ("""        <span className="css-pill wait"><i className="css-dot" />场外连续 <b>BTC 1-2 08:19 · 47,264</b></span>
        <span className="css-note">假日现货金不伪装带秒快照 · 休市冻结价／12-31 收官价 3,577.76／COMEX 3,588.9 与日收盘序列严格分列不混用</span>""",
     """        <span className="css-pill wait"><i className="css-dot" />场外连续 <b>BTC 1-2 11:08 · 47,150</b></span>
        <span className="css-note">假日现货金不伪装带秒快照 · 休市冻结价／12:03 折算参考 3,577.46／12-31 收官价 3,577.76／COMEX 3,588.9 与日收盘序列严格分列不混用</span>"""),

    # 3. 假期增量四组进展：换 12:15 窗口文案 + 新增 weekend-delta 类名（对应 report.css 可见优化）
    ("""      {/* 【12-27 B机可见排版优化｜假期增量四组进展（2027-01-02 保留结构换文案）】在双口径对照条下方前置一行「窗口增量」纯 CSS 胶囊条，""",
     """      {/* 【12-27 B机可见排版优化｜假期增量四组进展（2027-01-02 12:15 周末版升级为桌面四列等分栅格）】在双口径对照条下方前置一行「窗口增量」纯 CSS 胶囊条，
          本期新增 .weekend-delta 类名：桌面四列等分、顶部 2px 横向渐隐高光线（done 青绿 / wait 靛蓝），
          820px 两列 / 480px 单列，标签与去重锚点各占整行；纯 CSS 横向、无左侧竖条/动画/WebGL、.theme-night 门控早间自动失效。"""),
    ("""      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">假期增量</span>
        <span className="css-pill done"><i className="css-dot" />AI 编码与具身 <b>Qwen4-35B-A3B · webProgramBench 0/40</b></span>
        <span className="css-pill done"><i className="css-dot" />终端与鸿蒙 <b>国补退场首日 · 荣耀 X90 Pro Max 1-4 发布</b></span>
        <span className="css-pill wait"><i className="css-dot" />油价与市场 <b>布油暗盘 94.5 · BTC 47,264</b></span>
        <span className="css-pill wait"><i className="css-dot" />地缘升级 <b>美以「真正同盟」空袭 · 伊朗导弹回击</b></span>
        <span className="css-note">以 B 机 2027-01-01 晚间版（15:30）为去重锚点 · 只写其后新增或新进展，同源事件不在四板块重复计入</span>
      </div>}""",
     """      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip weekend-delta" role="note">
        <span className="css-label">午间增量</span>
        <span className="css-pill done"><i className="css-dot" />AI 编码与具身 <b>马斯克×杨立昆 50ms 架构 · 1X/优必选/元点量产</b></span>
        <span className="css-pill done"><i className="css-dot" />终端与鸿蒙 <b>微信鸿蒙版破亿 · iPhone Duo 减产 · CES 物理 AI</b></span>
        <span className="css-pill wait"><i className="css-dot" />油价与市场 <b>布油暗盘 95.62→90.16 · BTC 47,150 · 10Y 5.21%</b></span>
        <span className="css-pill wait"><i className="css-dot" />地缘升级 <b>B-1/B-2 与 GBU-43 · 「明确胜利」反击 · 今晚 22:00 发布会</b></span>
        <span className="css-note">以 B 机 2027-01-02 08:45 晚间版（元旦假期·周末）为去重锚点 · 只写其后新增或新进展，同源事件不在四板块重复计入</span>
      </div>}"""),

    # 4. 时点条、四态条（晚间门控，仅同步文案防残留）与焦点三卡
    ("""        <span className="css-pill wait"><i className="css-dot" />复市变量 <b>美以空袭伊朗 · 布油暗盘 94.5 · 1-4 复市 · 1-8 非农</b></span>""",
     """        <span className="css-pill wait"><i className="css-dot" />复市变量 <b>美以空袭伊朗 · 布油暗盘高点 95.62→90.16 · 1-4 复市 · 1-8 非农</b></span>"""),
    ("""          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>美伊升级</b><em>美以空袭 · 布油暗盘 94.5 · 1-4 复市</em></span>""",
     """          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>美伊升级</b><em>美以空袭 · 布油暗盘高点 95.62 · 1-4 复市</em></span>"""),
    ("""      {/* 【今日焦点·2027-01-02 晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦美以空袭伊朗与油价暗盘、休市分层口径与 BTC 回落、1-4 复市与 AI/终端新进展。按报价去重铁律只写口径/方向不重复点位。""",
     """      {/* 【今日焦点·2027-01-02 周末版 12:15 可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦美以空袭伊朗与油价暗盘冲高回落、休市分层口径与 BTC 午前快照、1-4 复市与 AI 架构/鸿蒙新进展。按报价去重铁律只写口径/方向不重复点位。"""),
    ("""<div className="focus-chip"><span className="focus-tag hot">美伊升级</span><span className="focus-txt"><b>特朗普证实美以对伊朗发动「真正同盟」空袭</b>、伊朗导弹回击并关闭领空；布油暗盘一度涨超 <b className="up">5%</b> 报 <b>94.5</b> 美元（暗盘非结算价），知情人士称行动或持续 <b>3—7 天</b>（美官方未证实）</span></div>
<div className="focus-chip"><span className="focus-tag">休市口径</span><span className="focus-txt"><b>A/H/美股 1-1—1-2 无新收盘</b>，沿用 12-31 定稿与官方中间价 <b>6.6988</b>；现货金休市冻结 <b>3,577.03</b> 非带秒快照，BTC 场外连续 <b className="down">47,264（−4.26%）</b></span></div>
<div className="focus-chip"><span className="focus-tag">复市前瞻</span><span className="focus-txt"><b>1 月 4 日全球主要市场同步复市</b>；上游 Qwen4-35B-A3B 与 Qwen Code v0.36.0 落地、webProgramBench <b>0/40</b> 揭示编码天花板，国补退场首日苹果与安卓价格分化</span></div>""",
     """<div className="focus-chip"><span className="focus-tag hot">美伊升级</span><span className="focus-txt"><b>美以空袭动用 B-1 与 GBU-43、B-2 待命</b>，伊朗启动「明确胜利」反击；布油暗盘 10:04 一度涨超 <b className="up">6%</b> 报 <b>95.62</b>、12:03 电子盘回落 <b>90.16</b>（非结算价）；特朗普预告<b>今晚 22:00</b> 发布会</span></div>
<div className="focus-chip"><span className="focus-tag">休市口径</span><span className="focus-txt"><b>A/H/美股 1-1—1-2 无新收盘</b>，沿用 12-31 定稿与官方中间价 <b>6.6988</b>；现货金休市冻结 <b>3,577.03</b>（+1.44%，非带秒快照），BTC 场外连续 <b className="down">47,150（−4.55%）</b></span></div>
<div className="focus-chip"><span className="focus-tag">复市前瞻</span><span className="focus-txt"><b>1 月 4 日全球主要市场同步复市</b>；50ms 具身架构之辩与 1X/优必选/元点交付、微信鸿蒙版安装量破亿、CES 2027 押注「物理 AI」，10Y 站上 <b>5.21%</b></span></div>"""),

    # 5. 报价口径与 OVERNIGHT 胶囊条
    ("""      {/* 【报价口径·2027-01-02 晚间可改区】元旦假期休市，黄金为休市最后成交价（源端非带秒快照）、美股为 12-31 真实收盘；价格金色、涨跌按 q.dir 方向。可改：休市时点、收盘日与口径说明。 */}""",
     """      {/* 【报价口径·2027-01-02 周末版 12:15 可改区】元旦假期休市，黄金为休市最后成交价（源端非带秒快照）、美股为 12-31 真实收盘；价格金色、涨跌按 q.dir 方向。可改：休市时点、收盘日与口径说明。 */}"""),
    ("""黄金主口径为<strong>现货金 XAU/USD 休市最后成交价 3,577.03（+1.47%，源端报价时间仍标 1-1 05:57、平台 1-2 08:43 更新约 3,577.46，非带秒快照）</strong>""",
     """黄金主口径为<strong>现货金 XAU/USD 休市最后成交价 3,577.03（+50.63／+1.44%，源端报价时间仍标 1-1 05:57、1-2 12:03 折算参考 3,577.46／+1.46%，非带秒快照）</strong>"""),
    ("""        <span className="css-pill wait"><i className="css-dot" />暗盘 <b>布油一度 94.5 · WTI 85.257 · 非结算价</b></span>""",
     """        <span className="css-pill wait"><i className="css-dot" />暗盘 <b>布油高点 95.62→90.16 · WTI 87.3→80.64 · 非结算价</b></span>"""),

    # 6. 复制要点
    ("""    /* 【复制要点·2027-01-02 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构假日收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版·元旦假期·周末）2027-01-02｜1-1—1-2 A/H/美股休市，行情为 12-31 收官定稿：官方中间价沿用 6.6988（12-31 09:15），现货金休市冻结 3,577.03（源端 1-1 05:57，非带秒快照）、DXY 12-31 收 107.47、BTC 01-02 08:19 约 47,264（−4.26%，场外连续）；A 股沪指 3,610.97（+0.76%）、恒指半日市 22,773.48（+0.22%）；美股四连跌，纳指 24,493.17（−0.96%）、标普 7,265.61（−0.90%）；10Y 约 5.21%、CME 1 月加息约 87.3%。焦点：美以空袭伊朗与伊朗导弹回击、布油暗盘一度 94.5（非结算价）、Qwen4-35B-A3B 与 Qwen Code v0.36.0、国补退场首日、1-4 全球复市。`""",
     """    /* 【复制要点·2027-01-02 周末版 12:15 可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构假日收盘数据。 */
    const text = `每日重点资讯与行情日报（周末版·WEEKEND·元旦假期·周六）2027-01-02 12:15｜1-1—1-2 A/H/美股休市，行情为 12-31 收官定稿：官方中间价沿用 6.6988（12-31 09:15），现货金休市冻结 3,577.03（+1.44%，源端 1-1 05:57，非带秒快照；12:03 折算参考 3,577.46）、DXY 12-31 收 107.47、BTC 01-02 11:08 约 47,150.16（−4.55%，场外连续）；A 股沪指 3,610.97（+0.76%）、恒指半日市 22,773.48（+0.22%）；美股四连跌，纳指 24,493.17（−0.96%）、标普 7,265.61（−0.90%）；10Y 5.2141%、CME 1 月加息约 87.3%。焦点：美以空袭动用 B-1/GBU-43 与伊朗「明确胜利」反击、布油暗盘高点 95.62 后 12:03 回落 90.16（非结算价）、50ms 具身架构之辩、微信鸿蒙版破亿、今晚 22:00 发布会、1-4 全球复市。`"""),

    # 7. 首屏版本行 meta
    ("""            {/* 【首屏版本说明·2027-01-02 晚间版】可改版本性质与行情截止时点；不虚构假日收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版 · EVENING（元旦假期·周末）</strong> · 生成日期 2027-01-02（北京时间 08:45）｜口径：1 月 1—2 日 A/H/美股与主要期货休市，人民币沿用 12-31 09:15 官方中间价，与在岸/离岸即期、DXY 带时点快照分层；A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金休市最后成交价 3,577.03（源端非带秒快照）与 12-31 收官价、RSI UTC 日收序列及 COMEX 期货分列，油价暗盘非结算价，BTC 不标收盘价。点位与日程见下方行情面板和经济日历</div>""",
     """            {/* 【首屏版本说明·2027-01-02 周末版 12:15】可改版本性质与行情截止时点；不虚构假日收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>周末版 · WEEKEND（元旦假期·周六）</strong> · 生成日期 2027-01-02（北京时间 12:15）｜口径：1 月 1—2 日 A/H/美股与主要期货休市，人民币沿用 12-31 09:15 官方中间价，与在岸/离岸即期、DXY 带时点快照分层；A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金休市最后成交价 3,577.03（源端非带秒快照）与 12:03 折算参考、12-31 收官价、RSI UTC 日收序列及 COMEX 期货分列，油价暗盘/电子盘非结算价，BTC 不标收盘价。点位与日程见下方行情面板和经济日历</div>"""),

    # 8. 口径弹窗、四板块去重说明、七姐妹与页脚
    ("""            {/* 【口径弹窗·2027-01-02 晚间版】可改当期中间价/休市时点/收盘日说明；不虚构假日收盘数据与去重红线不可删 */}""",
     """            {/* 【口径弹窗·2027-01-02 周末版 12:15】可改当期中间价/休市时点/收盘日说明；不虚构假日收盘数据与去重红线不可删 */}"""),
    ("""              晚间版（元旦假期·周末）口径：1 月 1—2 日 A/H/美股与主要期货休市，人民币沿用 <strong>12-31 09:15 央行授权 CFETS 官方中间价</strong>（MOP 采用官方 CNY/MOP 原始口径未推算，假期无新中间价不重算、1-4 恢复发布），与在岸/离岸即期及 DXY 带时点快照分层不混用；黄金主口径为 <strong>现货金 XAU/USD 休市最后成交价 3,577.03（+1.47%，源端时点仍标 1-1 05:57、平台 1-2 08:43 更新约 3,577.46，非带秒快照）</strong>，与 12-31 纽约尾盘收官价 3,577.76、COMEX 期金 3,588.9 多源分歧如实并列，并与 RSI Monitor UTC 12-30 日收盘序列 3,527.05 严格分列；美以冲突下布伦特暗盘 94.5 为场外报价、非交易所结算价；BTC 为场外连续快照，不标收盘价；美股与 A/H 均为 <strong>12-31 最近真实收盘定稿</strong>（港股半日市，1-4 复市，不虚构假日收盘）。全部点位、涨跌与时间统一以行情面板三张报价卡与 9×9 矩阵为准，不在说明文字中重复。四板块、七姐妹、特辑与数字先知以 <strong>B 机 2027-01-01 晚间版（15:30）</strong>为锚点去重，特辑 16 条与正文 60 条事件层面完全独立；四板块本期各核验到 15 条。""",
     """              周末版（元旦假期·周六·12:15）口径：1 月 1—2 日 A/H/美股与主要期货休市，人民币沿用 <strong>12-31 09:15 央行授权 CFETS 官方中间价</strong>（MOP 采用官方 CNY/MOP 原始口径未推算，假期无新中间价不重算、1-4 恢复发布），与在岸/离岸即期及 DXY 带时点快照分层不混用；黄金主口径为 <strong>现货金 XAU/USD 休市最后成交价 3,577.03（+50.63／+1.44%，源端时点仍标 1-1 05:57、1-2 12:03 折算参考 3,577.46／+1.46%，非带秒快照）</strong>，与 12-31 纽约尾盘收官价 3,577.76、COMEX 期金 3,588.9 多源分歧如实并列，并与 RSI Monitor UTC 12-30 日收盘序列 3,527.05 严格分列；美以冲突下布伦特暗盘 10:04 高点 95.62、12:03 电子盘 90.16 均为场外报价、非交易所结算价；BTC 11:08 报 47,150.16 为场外连续快照，不标收盘价；美股与 A/H 均为 <strong>12-31 最近真实收盘定稿</strong>（港股半日市，1-4 复市，不虚构假日收盘）。全部点位、涨跌与时间统一以行情面板三张报价卡与 9×9 矩阵为准，不在说明文字中重复。四板块、七姐妹、特辑与数字先知以 <strong>B 机 2027-01-02 08:45 晚间版（元旦假期·周末）</strong>为锚点去重，特辑 16 条与正文 60 条事件层面完全独立；四板块本期各核验到 15 条。"""),
    ("""          <div className="legend">以 B 机 2027-01-01 晚间版（15:30）为锚点，四板块只写其后新增或新进展；延续事件仅补新进展，同源事实只在一处主叙、其余由独立事实替代；未官宣爆料与单方口径均在正文标注。四板块本期各核验到 <strong>15 条</strong>，无凑数条目。</div>""",
     """          <div className="legend">以 B 机 2027-01-02 08:45 晚间版（元旦假期·周末）为锚点，四板块只写其后新增或新进展；延续事件仅补新进展，同源事实只在一处主叙、其余由独立事实替代；未官宣爆料与单方口径均在正文标注。四板块本期各核验到 <strong>15 条</strong>，无凑数条目。</div>"""),
    ("""                <span className="css-pill done"><i className="css-dot" />驱动主线 <b>美伊空袭与油价暗盘 · 台积电/存储涨价 · AI 安全合规 · Optimus 指标披露</b></span>""",
     """                <span className="css-pill done"><i className="css-dot" />驱动主线 <b>美伊空袭与油价暗盘冲高回落 · 台积电/存储涨价 · AI 安全合规 · Optimus 架构之辩</b></span>"""),
    ("""              {/* 【七姐妹口径·2027-01-02 晚间｜股价驱动优先】每家以收盘表现与影响股价的核心催化为主，其余重要动态一句话带过；换期只改本句口径 */}""",
     """              {/* 【七姐妹口径·2027-01-02 周末版 12:15｜股价驱动优先】每家以收盘表现与影响股价的核心催化为主，其余重要动态一句话带过；换期只改本句口径 */}"""),
    ("""            {/* 【页脚·2027-01-02 晚间】可改当期口径文字；涨绿跌红、不虚构假日收盘数据的规则不可删 */}""",
     """            {/* 【页脚·2027-01-02 周末版 12:15】可改当期口径文字；涨绿跌红、不虚构假日收盘数据的规则不可删 */}"""),
    ("""黄金休市最后成交价 3,577.03（源端非带秒快照）与 12-31 收官价、RSI UTC 日收序列及 COMEX 期货分列，油价暗盘非结算价，BTC 不标收盘价；折线颜色按区间首末涨跌自动计算（涨绿跌红）。1 月 1—2 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿（港股半日市，1-4 复市，不虚构假日收盘）；点位统一见行情面板，同源数据不在说明文字中重复。以 B 机 2027-01-01 晚间版（15:30）为锚点只写新增或新进展，四板块各 15 条、特辑 16 条与正文事件层面完全独立。""",
     """黄金休市最后成交价 3,577.03（源端非带秒快照）与 12:03 折算参考、12-31 收官价、RSI UTC 日收序列及 COMEX 期货分列，油价暗盘/电子盘非结算价，BTC 不标收盘价；折线颜色按区间首末涨跌自动计算（涨绿跌红）。1 月 1—2 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿（港股半日市，1-4 复市，不虚构假日收盘）；点位统一见行情面板，同源数据不在说明文字中重复。以 B 机 2027-01-02 08:45 晚间版（元旦假期·周末）为锚点只写新增或新进展，四板块各 15 条、特辑 16 条与正文事件层面完全独立。"""),
]

for old, new in REPS:
    assert old in s, f"App.tsx replacement target not found: {old[:80]}"
    s = s.replace(old, new, 1)
# 行情带两组等宽循环：BTC 与黄金两项在两组中均出现
s = s.replace("""<span className="tape-item"><span>现货黄金 XAU（休市）</span><b>3,577.03</b><em className="up">休市冻结 · +1.47%</em></span>""",
              """<span className="tape-item"><span>现货黄金 XAU（休市）</span><b>3,577.03</b><em className="up">休市冻结 · +1.44%</em></span>""")
s = s.replace("""<span className="tape-item"><span>比特币 BTC（快照）</span><b>47,264</b><em className="down">01-02 08:19 · −4.26%</em></span>""",
              """<span className="tape-item"><span>比特币 BTC（快照）</span><b>47,150</b><em className="down">01-02 11:08 · −4.55%</em></span>""")
assert "+1.47%" not in s and "47,264" not in s and "94.5" not in s and "08:45 版" not in s
assert "周末版 · WEEKEND（元旦假期·周六）" in s and "weekend-delta" in s
APP.write_text(s, encoding="utf-8")

# ===== index.html 标题换期 =====
h = IDX.read_text(encoding="utf-8")
old_t = "<title>每日重点资讯与行情日报 · 2027-01-02 晚间版（元旦假期·周末）</title>"
new_t = "<title>每日重点资讯与行情日报 · 2027-01-02 周末版（元旦假期·周六）</title>"
assert old_t in h
IDX.write_text(h.replace(old_t, new_t, 1), encoding="utf-8")

# ===== report.css：本期可见排版优化（周末午间增量条四列等分 + 顶部渐隐高光线） =====
c = CSS.read_text(encoding="utf-8")
anchor = "@media (max-width:480px){.theme-night .cal-status-strip.evening-status{grid-template-columns:1fr}}"
assert anchor in c
css_add = """

/* 【01-02 B机周末版 12:15 可见排版优化｜.weekend-delta 午间增量四列等分栅格】
   把三条周末门控中的「午间增量」四组进展由自然流式升级为桌面四列等分栅格，
   每枚胶囊顶部加 2px 横向渐隐高光线（done 青绿 / wait 靛蓝），标签与去重锚点各占整行；
   820px 两列 / 480px 单列；纯 CSS 横向、四周细描边、无左侧竖条/动画/WebGL，
   .theme-night 门控使 A 机早间版自动失效，下期保留结构只换文案。
   可写/可改：列数、断点与高光线色值；文案在 App.tsx 的 .weekend-delta 节点修改。 */
.theme-night .cal-status-strip.weekend-delta{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;align-items:stretch}
.theme-night .cal-status-strip.weekend-delta .css-label,
.theme-night .cal-status-strip.weekend-delta .css-note{grid-column:1/-1;margin-left:0}
.theme-night .cal-status-strip.weekend-delta .css-pill{position:relative;overflow:hidden;border-radius:14px;padding:8px 11px;line-height:1.45;flex-wrap:wrap;min-width:0}
.theme-night .cal-status-strip.weekend-delta .css-pill::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;opacity:.62;pointer-events:none}
.theme-night .cal-status-strip.weekend-delta .css-pill.done::before{background:linear-gradient(90deg,#0f766e,transparent 78%)}
.theme-night .cal-status-strip.weekend-delta .css-pill.wait::before{background:linear-gradient(90deg,var(--ui-bar),transparent 78%)}
@media (max-width:820px){.theme-night .cal-status-strip.weekend-delta{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.theme-night .cal-status-strip.weekend-delta{grid-template-columns:1fr}}
"""
c = c.replace(anchor, anchor + css_add, 1)
CSS.write_text(c, encoding="utf-8")
print("OK patched App.tsx / index.html / report.css")
