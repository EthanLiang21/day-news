# -*- coding: utf-8 -*-
"""2027-01-02 晚间版（元旦假期·周末）App.tsx / index.html / report.css 当期文案与可见优化补丁。
所有新增文字均带中文注释说明「可写什么/可改什么」；只替换当期文案，不动组件结构与玻璃引擎。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "src" / "App.tsx"
CSS = ROOT / "src" / "report.css"
IDX = ROOT / "index.html"

s = APP.read_text(encoding="utf-8")
reps = [
    # 0. 特辑主线速览（沿用 A 机结构，换本期 4×4 文案）
    ("""        {/* 【12-31 早间主线速览】复用 .cal-status-strip/.css-pill 纯 CSS，把早间锚点之后新增的四条主线前置。
            语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行；下期保留结构只换文案。
            可写/可改：四条胶囊文案按当期新增主线改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">今日主线</span>
          <span className="css-pill done"><i className="css-dot" />国内 <b>反间谍条例 · 中小企业基金 · 育儿补贴</b></span>
          <span className="css-pill done"><i className="css-dot" />美国 <b>门把手调查 · Snap 和解 · 麻疹疫情</b></span>
          <span className="css-pill done"><i className="css-dot" />亚太 <b>韩国签证 · 日本涨价 · 澳洲火险</b></span>
          <span className="css-pill wait"><i className="css-dot" />世界 <b>埃博拉 · 勒沃库森 · LVMH 和解</b></span>
          <span className="css-note">四分类各 4 条独立纵深，与正文 60 条事件层面不重复</span>
        </div>""",
     """        {/* 【特辑·当期主线速览（2027-01-02 保留结构换文案）】复用 .cal-status-strip/.css-pill 纯 CSS，
            把本期特辑四组独立纵深前置；语义色圆点只区分信息类型不表示涨跌；无左侧竖条、无动画、无 WebGL、窄屏自动换行。
            可写/可改：四条胶囊文案按当期特辑四组主题改，数量与类名不动。 */}
        <div className="cal-status-strip" role="note">
          <span className="css-label">今日主线</span>
          <span className="css-pill done"><i className="css-dot" />国内 <b>军人家属证 · 三门核电 6 号 · 家电十年包修</b></span>
          <span className="css-pill done"><i className="css-dot" />美国 <b>CISA 补洞 · 第 120 届国会 · 加州新规 · Plaud 入侵</b></span>
          <span className="css-pill done"><i className="css-dot" />亚太 <b>埃及外长访伊 · 越南商场机器人 · 挪威任欧安组织主席</b></span>
          <span className="css-pill wait"><i className="css-dot" />世界 <b>中瑞贺电 · 汇丰增速预测 · 欧盟呼吁克制</b></span>
          <span className="css-note">四分类各 4 条独立纵深，与正文 60 条事件层面不重复</span>
        </div>"""),
    # 1. 行情带注释与 8 项数值
    ("""          {/* 【行情带·8 项】按双机契约保留 8 项布局与无缝循环，只替换数值与时点；涨绿跌红按方向标注。
              两组等宽且各带末尾补白，配合 CSS -50% 位移实现无缝循环，消除接缝跳动。
              【2027-01-01 元旦假期晚间可改区】1 月 1 日 A/H/美股休市，无新中间价与新收盘：
              中间价沿用 12-31 09:15 官方值 6.6988（调升 10bp，2022-07 以来首次升破 6.70）；
              A 股与港股为 12-31 真实收盘定稿（em.closed，沪指 +0.76%、恒指半日市 +0.22%）；
              美股为 12-31 美东真实收盘定稿（em.closed，纳指 −0.96%/标普 −0.90%，四连跌）；
              黄金为 12-31 纽约尾盘收官价 3,577.76（+1.49%，涨绿；非带秒快照）、美元为 12-31 尾盘 107.47（+0.46%）；
              第 7 项为 BTC 01-01 10:40 场外连续交易快照 49,270（−3.17%，跌红，不标收盘价）；数值可改、8 项结构与循环不动。 */}""",
     """          {/* 【行情带·8 项】按双机契约保留 8 项布局与无缝循环，只替换数值与时点；涨绿跌红按方向标注。
              两组等宽且各带末尾补白，配合 CSS -50% 位移实现无缝循环，消除接缝跳动。
              【2027-01-02 元旦假期·周末晚间可改区】1 月 1—2 日 A/H/美股与主要期货休市，无新中间价与新收盘：
              中间价沿用 12-31 09:15 官方值 6.6988（1-4 恢复发布）；
              A 股与港股为 12-31 真实收盘定稿（em.closed，沪指 +0.76%、恒指半日市 +0.22%）；
              美股为 12-31 美东真实收盘定稿（em.closed，纳指 −0.96%/标普 −0.90%，四连跌）；
              黄金为休市最后成交价 3,577.03（+1.47%，涨绿；源端时点仍标 1-1 05:57，非带秒快照）、美元为 12-31 收盘 107.47（+0.46%）；
              第 7 项为 BTC 01-02 08:19 场外连续交易快照 47,264（−4.26%，跌红，不标收盘价）；数值可改、8 项结构与循环不动。 */}"""),
    ("""              <span className="tape-item"><span>现货黄金 XAU（收官）</span><b>3,577.76</b><em className="up">12-31 尾盘 · +1.49%</em></span>""",
     """              <span className="tape-item"><span>现货黄金 XAU（休市）</span><b>3,577.03</b><em className="up">休市冻结 · +1.47%</em></span>"""),
    ("""              <span className="tape-item"><span>美元指数 DXY</span><b>107.47</b><em className="up">12-31 尾盘 · +0.46%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>49,270</b><em className="down">01-01 10:40 · −3.17%</em></span>""",
     """              <span className="tape-item"><span>美元指数 DXY</span><b>107.47</b><em className="up">12-31 收 · +0.46%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>47,264</b><em className="down">01-02 08:19 · −4.26%</em></span>"""),
    # 2. 周末休市提示条
    ("""          wn-day chip 改回「周日续更 · DAY 2」淡琥珀磨砂胶囊，与周六版一眼区分；纯 CSS、无竖条/无 WebGL。""",
     """          wn-day chip 本期为「周六续更 · DAY 1」淡琥珀磨砂胶囊，与周日版一眼区分；纯 CSS、无竖条/无 WebGL。"""),
    ("""        <span className="wn-day">周日续更 · DAY 2</span>
        <span className="wn-txt">周日全球主要市场休市，无新中间价与美股收盘：人民币沿用 12-25 官方中间价 <span className="wn-chip">6.7004</span>，A 股 12-25 收盘、港股与美股为 12-24 最近真实收盘（12-25 圣诞节与 12-26/27 周末休市，不虚构新收盘），黄金为现货金带秒停盘快照，BTC 为场外连续交易品种。周日续更消息面与下周展望见下方四板块。</span>""",
     """        <span className="wn-day">周六续更 · DAY 1</span>
        <span className="wn-txt">元旦假期第二天，A/H、美股与主要期货休市，无新中间价与新收盘：人民币沿用 12-31 09:15 官方中间价 <span className="wn-chip">6.6988</span>，A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金为休市最后成交价 3,577.03（源端时点 1-1 05:57，非带秒快照），BTC 为场外连续交易品种。美以空袭伊朗与油价暗盘、AI 编码与鸿蒙新进展见下方四板块。</span>"""),
    ("""        <span className="wn-next">下周一 12-28 恢复交易 →</span>""",
     """        <span className="wn-next">下周一 1-4 恢复交易 →</span>"""),
    # 3. 周末双口径对照条
    ("""          可写/可改：四枚胶囊的时点与数值，以及末尾口径提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">双口径对照</span>
        <span className="css-pill done"><i className="css-dot" />现货金快照 <b>00:44:39 UTC · 3,636.99</b></span>
        <span className="css-pill wait"><i className="css-dot" />日收盘序列 <b>RSI 12-24 · 3,642.24</b></span>
        <span className="css-pill done"><i className="css-dot" />官方中间价 <b>12-25 09:15 · 6.7004</b></span>
        <span className="css-pill wait"><i className="css-dot" />场外连续 <b>BTC 11:44:05 · 49,280</b></span>
        <span className="css-note">带秒时间戳仅指源端停盘快照而非实时撮合 · 快照与日收盘序列、中间价与即期均严格分列不混用</span>
      </div>}""",
     """          可写/可改：四枚胶囊的时点与数值，以及末尾口径提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">双口径对照</span>
        <span className="css-pill done"><i className="css-dot" />现货金休市价 <b>源端 1-1 05:57 · 3,577.03</b></span>
        <span className="css-pill wait"><i className="css-dot" />日收盘序列 <b>RSI UTC 12-30 · 3,527.05</b></span>
        <span className="css-pill done"><i className="css-dot" />官方中间价 <b>12-31 09:15 · 6.6988</b></span>
        <span className="css-pill wait"><i className="css-dot" />场外连续 <b>BTC 1-2 08:19 · 47,264</b></span>
        <span className="css-note">假日现货金不伪装带秒快照 · 休市冻结价／12-31 收官价 3,577.76／COMEX 3,588.9 与日收盘序列严格分列不混用</span>
      </div>}"""),
    # 4. 第三条周末门控条（周日增量 → 假期增量）
    ("""      {/* 【12-27 B机本期可见排版优化｜周日增量三组进展】在双口径对照条下方再前置一行「窗口增量」纯 CSS 胶囊条，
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
      </div>}""",
     """      {/* 【12-27 B机可见排版优化｜假期增量四组进展（2027-01-02 保留结构换文案）】在双口径对照条下方前置一行「窗口增量」纯 CSS 胶囊条，
          把 1-1 晚间之后新增的 AI 编码/具身、终端/鸿蒙、油价/市场与美伊升级四条增量一眼可见地分组呈现，
          避免读者在 67 条正文里逐条比对去重锚点；复用既有 .cal-status-strip/.css-pill/.css-note 纯 CSS 类：
          999px 圆角、四周细描边（非左侧竖条）、等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；
          edition 门控仅周末显示，下期保留结构只换文案。
          可写/可改：四枚胶囊的分组标签与增量摘要，以及末尾去重锚点提示。 */}
      {String(D.edition?.label || "").includes("周末") && <div className="cal-status-strip" role="note">
        <span className="css-label">假期增量</span>
        <span className="css-pill done"><i className="css-dot" />AI 编码与具身 <b>Qwen4-35B-A3B · webProgramBench 0/40</b></span>
        <span className="css-pill done"><i className="css-dot" />终端与鸿蒙 <b>国补退场首日 · 荣耀 X90 Pro Max 1-4 发布</b></span>
        <span className="css-pill wait"><i className="css-dot" />油价与市场 <b>布油暗盘 94.5 · BTC 47,264</b></span>
        <span className="css-pill wait"><i className="css-dot" />地缘升级 <b>美以「真正同盟」空袭 · 伊朗导弹回击</b></span>
        <span className="css-note">以 B 机 2027-01-01 晚间版（15:30）为去重锚点 · 只写其后新增或新进展，同源事件不在四板块重复计入</span>
      </div>}"""),
    # 5. 时点条
    ("""      {/* 【早间行情时点条·12-31 结构沿用｜2027-01-01 晚间换文案】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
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
      </div>""",
     """      {/* 【早间行情时点条·12-31 结构沿用｜2027-01-02 晚间换文案】五种口径前置 + A 机「本周焦点」胶囊完整保留（5 枚，不回退）：
          官方中间价 / 黄金休市冻结价 / 美股 12-31 收盘（settled）/ A/H 12-31 收盘（closed）/ 本周焦点。
          【2027-01-02 晚间可改区】文案随时点改，5 胶囊结构与 .ss-focus/.settled/.closed/.ss-dot 类名不动。
          颜色只表示数据类型、不表示涨跌；纯 CSS、零新增 WebGL、无左侧竖条；窄屏自动换行。 */}
      <div className="session-strip" role="note">
        <span className="ss-label">假期 · 定稿</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>12-31 09:15</b><em>官方发布 · 假日沿用</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>休市冻结</b><em>3,577.03 · 非带秒快照</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-31 收盘</b><em>真实定稿 · 见报价卡</em></span>
          <span className="ss-pill closed"><i className="ss-dot close" />A/H<b>12-31 收盘</b><em>港股半日市 · 1-4 复市</em></span>
          <span className="ss-pill ss-focus"><i className="ss-dot focus" />本周焦点<b>美伊升级</b><em>美以空袭 · 布油暗盘 94.5 · 1-4 复市</em></span>
        </span>
      </div>"""),
    # 6. 晚间四态条
    ("""          【2027-01-01 晚间可改区】四枚胶囊的状态标签与当期口径、末尾说明（早间由 .theme-night 门控隐藏）。 */}
      {String(D.edition?.label || "").includes("晚间") && <div className="cal-status-strip evening-status" role="note">
        <span className="css-label">定稿与假期</span>
        <span className="css-pill done"><i className="css-dot" />A/H 收盘定稿 <b>12-31 沪指 +0.76% · 恒指半日市 +0.22%（元旦休市）</b></span>
        <span className="css-pill done"><i className="css-dot" />黄金收官 <b>12-31 纽约尾盘 · 与 RSI 日收序列分列</b></span>
        <span className="css-pill done"><i className="css-dot" />美股定稿 <b>12-31 四连跌收官 · 全年仍涨 3%—6%</b></span>
        <span className="css-pill wait"><i className="css-dot" />假期变量 <b>1-1 出口管制与铜关税生效 · 1-4 复市 · 1-8 非农</b></span>
        <span className="css-note">1 月 1 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿；现货金收官价、RSI UTC 日收盘序列与 COMEX 期货严格分列，BTC 场外连续不标收盘价</span>
      </div>}""",
     """          【2027-01-02 晚间可改区】四枚胶囊的状态标签与当期口径、末尾说明（早间由 .theme-night 门控隐藏）。 */}
      {String(D.edition?.label || "").includes("晚间") && <div className="cal-status-strip evening-status" role="note">
        <span className="css-label">定稿与复市</span>
        <span className="css-pill done"><i className="css-dot" />A/H 收盘定稿 <b>12-31 沪指 +0.76% · 恒指半日市 +0.22%（1-4 复市）</b></span>
        <span className="css-pill done"><i className="css-dot" />黄金口径 <b>休市冻结 3,577.03 与 12-31 收官 3,577.76 分列</b></span>
        <span className="css-pill done"><i className="css-dot" />美股定稿 <b>12-31 四连跌收官 · 全年仍涨 3%—6%</b></span>
        <span className="css-pill wait"><i className="css-dot" />复市变量 <b>美以空袭伊朗 · 布油暗盘 94.5 · 1-4 复市 · 1-8 非农</b></span>
        <span className="css-note">1 月 1—2 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿；现货金休市冻结价、12-31 收官价、RSI UTC 日收盘序列与 COMEX 期货严格分列，油价暗盘非结算价，BTC 场外连续不标收盘价</span>
      </div>}"""),
    # 7. 今日焦点三卡
    ("""      {/* 【今日焦点·2027-01-01 晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦美股四连跌与油价跳升、初请低位与 10Y 逼近 5.2%、出口管制生效与 AI/具身跨年突破。按报价去重铁律只写口径/方向不重复点位。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">跨年美股</span><span className="focus-txt"><b>12-31 四连跌收官</b>、三大指数全年仍涨 <b>3.03%—6.14%</b>（近四年最小）；WTI <b className="up">+5.91%</b>、布油 <b className="up">+7.13%</b> 与 10Y 逼近 <b>5.2%</b> 共振压制估值；1 月 1 日休市、1 月 4 日复市</span></div>
<div className="focus-chip"><span className="focus-tag">利率与汇率</span><span className="focus-txt"><b>12-31 21:30 初请 18.8 万</b>低于预期 19.0 万、10Y 创 1999 年来最高年终水平；DXY 尾盘 <b>107.47</b> 逼近 2025-02 以来高位，CME 1 月加息概率约 <b>87.3%</b></span></div>
<div className="focus-chip"><span className="focus-tag">假期主线</span><span className="focus-txt"><b>1 月 1 日出口管制现代化法案与精炼铜 15% 关税生效</b>、中美安排延至 1-10；Grok 5 Beta 与 Optimus Gen 3 同夜落地，微信鸿蒙版安装量破亿</span></div>
      </div>""",
     """      {/* 【今日焦点·2027-01-02 晚间可改区】保留三卡结构与不对称栅格，只替换文案；
          本期聚焦美以空袭伊朗与油价暗盘、休市分层口径与 BTC 回落、1-4 复市与 AI/终端新进展。按报价去重铁律只写口径/方向不重复点位。
          可写/可改：三张卡的 tag 与文案按当期消息面改，涨跌方向按涨绿跌红标注。 */}
      <div className="focus-strip">
<div className="focus-chip"><span className="focus-tag hot">美伊升级</span><span className="focus-txt"><b>特朗普证实美以对伊朗发动「真正同盟」空袭</b>、伊朗导弹回击并关闭领空；布油暗盘一度涨超 <b className="up">5%</b> 报 <b>94.5</b> 美元（暗盘非结算价），知情人士称行动或持续 <b>3—7 天</b>（美官方未证实）</span></div>
<div className="focus-chip"><span className="focus-tag">休市口径</span><span className="focus-txt"><b>A/H/美股 1-1—1-2 无新收盘</b>，沿用 12-31 定稿与官方中间价 <b>6.6988</b>；现货金休市冻结 <b>3,577.03</b> 非带秒快照，BTC 场外连续 <b className="down">47,264（−4.26%）</b></span></div>
<div className="focus-chip"><span className="focus-tag">复市前瞻</span><span className="focus-txt"><b>1 月 4 日全球主要市场同步复市</b>；上游 Qwen4-35B-A3B 与 Qwen Code v0.36.0 落地、webProgramBench <b>0/40</b> 揭示编码天花板，国补退场首日苹果与安卓价格分化</span></div>
      </div>"""),
    # 8. 矩阵口径与速览注释
    ("""      {/* 【矩阵口径·2027-01-01 晚间】元旦无新中间价，沿用 12-31 09:15 央行授权 CFETS 官方中间价；套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>（<strong>12-31 09:15</strong> 发布，USD/CNY 较前值调升 10 基点、2022-07 以来首次升破 6.70；1 月 1 日元旦休市无新中间价，沿用该官方值不重算）。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「CNY/MOP」原始口径、未推算冒用；在岸/离岸即期与 DXY 带时点快照均与中间价分层不混用。具体点位见下方矩阵与速览。</div>""",
     """      {/* 【矩阵口径·2027-01-02 晚间】元旦假期 1-1—1-3 无新中间价，沿用 12-31 09:15 央行授权 CFETS 官方中间价；套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}
      <div className="legend">报价口径：中国人民银行授权中国外汇交易中心公布的<strong>人民币汇率中间价</strong>（<strong>12-31 09:15</strong> 发布，USD/CNY 较前值调升 10 基点、2022-07 以来首次升破 6.70；1 月 1—3 日元旦假期休市无新中间价，沿用该官方值不重算，1 月 4 日恢复发布）。矩阵按同日中间价数学套算、<strong>非成交价</strong>；MOP 采用官方「CNY/MOP」原始口径、未推算冒用；在岸/离岸即期与 DXY 带时点快照均与中间价分层不混用。具体点位见下方矩阵与速览。</div>"""),
    ("""        <span className="css-note">12-31 09:15 官方中间价 · 元旦假期沿用 · 完整 9×9 见下方矩阵</span>""",
     """        <span className="css-note">12-31 09:15 官方中间价 · 元旦假期沿用至 1-4 恢复发布 · 完整 9×9 见下方矩阵</span>"""),
    # 9. 报价口径与 OVERNIGHT
    ("""      {/* 【报价口径·2027-01-01 晚间可改区】元旦休市，黄金为 12-31 纽约尾盘收官价（源端非带秒快照）、美股为 12-31 真实收盘；价格金色、涨跌按 q.dir 方向。可改：收官时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向着色）。美股为 <strong>12-31 周四真实收盘定稿</strong>（1 月 1 日元旦休市、1 月 4 日复市，不虚构假日收盘）；黄金为<strong>现货金 XAU/USD 12-31 纽约尾盘收官价 3,577.76（+1.49%，前收由收盘价与涨幅反推，源端非带秒快照）</strong>，FXBus 3,577.03／中新经纬 3,577.17／GoldSpotPrice 1-1 09:53 休市最后成交价 3,576.45 与 COMEX 期金 3,588.9—3,596.7 多源分歧如实并列，并与 RSI Monitor UTC 12-30 日收盘序列 3,527.05 严格分列不混用；BTC 为场外连续交易快照不标收盘价。点位、涨跌与时间见下方三张报价卡。</div>""",
     """      {/* 【报价口径·2027-01-02 晚间可改区】元旦假期休市，黄金为休市最后成交价（源端非带秒快照）、美股为 12-31 真实收盘；价格金色、涨跌按 q.dir 方向。可改：休市时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向着色）。美股为 <strong>12-31 周四真实收盘定稿</strong>（1 月 1—3 日休市、1 月 4 日复市，不虚构假日收盘）；黄金主口径为<strong>现货金 XAU/USD 休市最后成交价 3,577.03（+1.47%，源端报价时间仍标 1-1 05:57、平台 1-2 08:43 更新约 3,577.46，非带秒快照）</strong>，与 12-31 纽约尾盘收官价 3,577.76（+1.49%）及 COMEX 期金 12-31 17:00 结算 3,588.9（+1.56%）多源分歧如实并列，并与 RSI Monitor UTC 12-30 日收盘序列 3,527.05 严格分列不混用；BTC 为场外连续交易快照不标收盘价。点位、涨跌与时间见下方三张报价卡。</div>"""),
    ("""      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-31 四连跌收官 · 全年仍涨 3%—6%</b></span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-31 收官普涨 · 元旦休市至 1-3</b></span>
        <span className="css-pill wait"><i className="css-dot" />假期 <b>DXY 107.47 · 10Y 约 5.21% · 1 月加息约 87.3%</b></span>
        <span className="css-note">收官价、日收盘序列与场外连续快照的时点见报价卡与版本说明，不混用</span>
      </div>""",
     """      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-31 四连跌收官 · 全年仍涨 3%—6%</b></span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-31 收官普涨 · 元旦休市至 1-3</b></span>
        <span className="css-pill wait"><i className="css-dot" />暗盘 <b>布油一度 94.5 · WTI 85.257 · 非结算价</b></span>
        <span className="css-note">收官价、休市冻结价、日收盘序列、暗盘与场外连续快照的时点见报价卡与版本说明，不混用</span>
      </div>"""),
    # 10. 复制要点
    ("""    /* 【复制要点·2027-01-01 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构假日收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版·元旦假期）2027-01-01｜1-1 A/H/美股休市，行情为 12-31 收官定稿：官方中间价沿用 6.6988（12-31 09:15、调升 10bp），现货金 12-31 纽约尾盘 3,577.76（+1.49%）、DXY 107.47（+0.46%）、BTC 01-01 10:40 约 49,270（−3.17%，场外连续）；A 股沪指 3,610.97（+0.76%）、恒指半日市 22,773.48（+0.22%）；美股四连跌，纳指 24,493.17（−0.96%）、标普 7,265.61（−0.90%）；初请 18.8 万低于预期、10Y 约 5.21%、CME 1 月加息约 87.3%。焦点：出口管制与铜关税 1-1 生效、油价大涨、Grok 5 与 Optimus Gen 3 跨年亮相、1-4 复市。`""",
     """    /* 【复制要点·2027-01-02 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构假日收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版·元旦假期·周末）2027-01-02｜1-1—1-2 A/H/美股休市，行情为 12-31 收官定稿：官方中间价沿用 6.6988（12-31 09:15），现货金休市冻结 3,577.03（源端 1-1 05:57，非带秒快照）、DXY 12-31 收 107.47、BTC 01-02 08:19 约 47,264（−4.26%，场外连续）；A 股沪指 3,610.97（+0.76%）、恒指半日市 22,773.48（+0.22%）；美股四连跌，纳指 24,493.17（−0.96%）、标普 7,265.61（−0.90%）；10Y 约 5.21%、CME 1 月加息约 87.3%。焦点：美以空袭伊朗与伊朗导弹回击、布油暗盘一度 94.5（非结算价）、Qwen4-35B-A3B 与 Qwen Code v0.36.0、国补退场首日、1-4 全球复市。`"""),
    # 11. 首屏 meta
    ("""            {/* 【首屏版本说明·2027-01-01 晚间版】可改版本性质与行情截止时点；不虚构假日收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版 · EVENING（元旦假期）</strong> · 生成日期 2027-01-01（北京时间 15:30）｜口径：1 月 1 日 A/H/美股休市，人民币沿用 12-31 09:15 官方中间价，与在岸/离岸即期、DXY 带时点快照分层；A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金 12-31 纽约尾盘收官价（源端非带秒快照）与 RSI UTC 日收序列及 COMEX 期货分列，BTC 不标收盘价。点位与日程见下方行情面板和经济日历</div>""",
     """            {/* 【首屏版本说明·2027-01-02 晚间版】可改版本性质与行情截止时点；不虚构假日收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版 · EVENING（元旦假期·周末）</strong> · 生成日期 2027-01-02（北京时间 08:45）｜口径：1 月 1—2 日 A/H/美股与主要期货休市，人民币沿用 12-31 09:15 官方中间价，与在岸/离岸即期、DXY 带时点快照分层；A/H 与美股均为 12-31 最近真实收盘定稿（港股半日市，不虚构假日收盘）；现货金休市最后成交价 3,577.03（源端非带秒快照）与 12-31 收官价、RSI UTC 日收序列及 COMEX 期货分列，油价暗盘非结算价，BTC 不标收盘价。点位与日程见下方行情面板和经济日历</div>"""),
    # 12. 口径弹窗
    ("""            {/* 【口径弹窗·2027-01-01 晚间版】可改当期中间价/收官时点/收盘日说明；不虚构假日收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              晚间版（元旦假期）口径：1 月 1 日 A/H/美股休市，人民币沿用 <strong>12-31 09:15 央行授权 CFETS 官方中间价</strong>（MOP 采用官方 CNY/MOP 原始口径未推算，1-1 无新中间价不重算），与在岸/离岸即期及 DXY 带时点快照分层不混用；黄金为 <strong>现货金 XAU/USD 12-31 纽约尾盘收官价</strong>（格隆汇 3,577.76/+1.49% 为主口径，前收由收盘价与涨幅反推、源端非带秒快照；FXBus、中新经纬、GoldSpotPrice 及 COMEX 期金多源分歧如实并列），与 RSI Monitor UTC 12-30 日收盘序列严格分列；BTC 为场外连续快照，不标收盘价；美股与 A/H 均为 <strong>12-31 最近真实收盘定稿</strong>（港股半日市，1-4 复市，不虚构假日收盘）。全部点位、涨跌与时间统一以行情面板三张报价卡与 9×9 矩阵为准，不在说明文字中重复。四板块、七姐妹、特辑与数字先知以 <strong>A 机 12-31 早间版（10:35）</strong>为锚点去重，特辑 16 条与正文 60 条事件层面完全独立；四板块本期各核验到 15 条。
            </GlassDialogDescription>""",
     """            {/* 【口径弹窗·2027-01-02 晚间版】可改当期中间价/休市时点/收盘日说明；不虚构假日收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              晚间版（元旦假期·周末）口径：1 月 1—2 日 A/H/美股与主要期货休市，人民币沿用 <strong>12-31 09:15 央行授权 CFETS 官方中间价</strong>（MOP 采用官方 CNY/MOP 原始口径未推算，假期无新中间价不重算、1-4 恢复发布），与在岸/离岸即期及 DXY 带时点快照分层不混用；黄金主口径为 <strong>现货金 XAU/USD 休市最后成交价 3,577.03（+1.47%，源端时点仍标 1-1 05:57、平台 1-2 08:43 更新约 3,577.46，非带秒快照）</strong>，与 12-31 纽约尾盘收官价 3,577.76、COMEX 期金 3,588.9 多源分歧如实并列，并与 RSI Monitor UTC 12-30 日收盘序列 3,527.05 严格分列；美以冲突下布伦特暗盘 94.5 为场外报价、非交易所结算价；BTC 为场外连续快照，不标收盘价；美股与 A/H 均为 <strong>12-31 最近真实收盘定稿</strong>（港股半日市，1-4 复市，不虚构假日收盘）。全部点位、涨跌与时间统一以行情面板三张报价卡与 9×9 矩阵为准，不在说明文字中重复。四板块、七姐妹、特辑与数字先知以 <strong>B 机 2027-01-01 晚间版（15:30）</strong>为锚点去重，特辑 16 条与正文 60 条事件层面完全独立；四板块本期各核验到 15 条。
            </GlassDialogDescription>"""),
    # 13. 四板块统一 legend
    ("""          <div className="legend">以 A 机 12-31 早间版（10:35）为锚点，四板块只写其后新增或收官定稿；延续事件仅补新进展，同源事实只在一处主叙、其余由独立事实替代；未官宣爆料与单方口径均在正文标注。四板块本期各核验到 <strong>15 条</strong>，无凑数条目。</div>""",
     """          <div className="legend">以 B 机 2027-01-01 晚间版（15:30）为锚点，四板块只写其后新增或新进展；延续事件仅补新进展，同源事实只在一处主叙、其余由独立事实替代；未官宣爆料与单方口径均在正文标注。四板块本期各核验到 <strong>15 条</strong>，无凑数条目。</div>"""),
    # 14. 七姐妹风向条与口径
    ("""                <span className="css-pill done"><i className="css-dot" />驱动主线 <b>Optimus Gen 3 演示 · 出口管制法案生效 · 10Y 5.21% 与存储涨价</b></span>
              </div>
              {/* 【七姐妹口径·2027-01-01 晚间｜股价驱动优先】每家以收盘表现与影响股价的核心催化为主，其余重要动态一句话带过；换期只改本句口径 */}
              <div className="legend">股价为 <strong>12-31 美东周四真实收盘定稿</strong>（1 月 1 日元旦休市、1 月 4 日复市）；每家聚焦影响股价的核心催化，其余重要动态仅一句带过，与正文同源事件以交叉引用代替复述。</div>""",
     """                <span className="css-pill done"><i className="css-dot" />驱动主线 <b>美伊空袭与油价暗盘 · 台积电/存储涨价 · AI 安全合规 · Optimus 指标披露</b></span>
              </div>
              {/* 【七姐妹口径·2027-01-02 晚间｜股价驱动优先】每家以收盘表现与影响股价的核心催化为主，其余重要动态一句话带过；换期只改本句口径 */}
              <div className="legend">股价为 <strong>12-31 美东周四真实收盘定稿</strong>（1 月 1—2 日休市、1 月 4 日复市，无 1-1/1-2 新收盘）；每家聚焦 1-1 晚间之后影响股价的新增催化，其余重要动态仅一句带过，与正文同源事件以交叉引用代替复述。</div>"""),
    # 15. 日历本周关键与计数口径
    ("""                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>1-4 复市 · 1-8 非农 · 1-10 中美安排到期 · 1-13 CPI</b></span>
                <span className="css-note">12-31 03:00 FOMC 纪要、21:30 初请 18.8 万、23:30 EIA 天然气 −790 Bcf 与 12-30 贝克休斯 614 部已公布；1-5 ISM 制造业/JOLTS、1-6 ADP、1-7 ISM 服务业/贸易收支、1-8 非农与消费信贷、1-13 CPI、1-14 PPI、1-15 零售销售；12 月 PCE 与耐用品订单待 BEA／商务部公告具体日</span>""",
     """                <span className="css-pill wait"><i className="css-dot" />本周关键 <b>1-4 全球复市 · 1-5 ISM/JOLTS · 1-8 非农 · 1-13 CPI · 1-14 PPI</b></span>
                <span className="css-note">12-31 03:00 FOMC 纪要、21:30 初请 18.8 万、23:30 EIA 天然气 −790 Bcf、12-30 贝克休斯 614 部与 12-31 A/H 收官已公布；1-4 建筑支出/Markit 制造业终值、1-5 ISM 制造业/JOLTS、1-6 ADP/EIA 原油、1-7 初请/贸易收支/ISM 服务业/工厂订单、1-8 非农与密歇根信心初值、1-13 CPI、1-14 PPI；12 月 PCE 与耐用品订单待 BEA／商务部公告具体日</span>"""),
    # 16. 页脚
    ("""            {/* 【页脚·2027-01-01 晚间】可改当期口径文字；涨绿跌红、不虚构假日收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为央行授权 CFETS 官方中间价（12-31 09:15 发布、1-1 元旦沿用；MOP 为官方原始口径未推算），与在岸/离岸即期、DXY 带时点快照分层；黄金 12-31 纽约尾盘收官价（非带秒快照）与 RSI UTC 日收序列及 COMEX 期货分列，BTC 不标收盘价；折线颜色按区间首末涨跌自动计算（涨绿跌红）。1 月 1 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿（港股半日市，1-4 复市，不虚构假日收盘）；点位统一见行情面板，同源数据不在说明文字中重复。以 A 机 12-31 早间版（10:35）为锚点只写新增或定稿，四板块各 15 条、特辑 16 条与正文事件层面完全独立。<br />""",
     """            {/* 【页脚·2027-01-02 晚间】可改当期口径文字；涨绿跌红、不虚构假日收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为央行授权 CFETS 官方中间价（12-31 09:15 发布、1-1—1-3 元旦假期沿用、1-4 恢复发布；MOP 为官方原始口径未推算），与在岸/离岸即期、DXY 带时点快照分层；黄金休市最后成交价 3,577.03（源端非带秒快照）与 12-31 收官价、RSI UTC 日收序列及 COMEX 期货分列，油价暗盘非结算价，BTC 不标收盘价；折线颜色按区间首末涨跌自动计算（涨绿跌红）。1 月 1—2 日 A/H/美股休市，行情为 12-31 最近真实收盘定稿（港股半日市，1-4 复市，不虚构假日收盘）；点位统一见行情面板，同源数据不在说明文字中重复。以 B 机 2027-01-01 晚间版（15:30）为锚点只写新增或新进展，四板块各 15 条、特辑 16 条与正文事件层面完全独立。<br />"""),
]
for i, (old, new) in enumerate(reps, 1):
    c = s.count(old)
    assert c == 1, "App replacement #%d count=%d: %s" % (i, c, old[:90])
    s = s.replace(old, new, 1)

# 陈旧值断言（只用版本标识串，不用正文合法对照数值）
for bad in ("晚间版 · EVENING（元旦假期）</strong> · 生成日期 2027-01-01",
            "行情更新 15:30 · 北京时间",
            "周日续更 · DAY 2", "下周一 12-28 恢复交易",
            "比特币 BTC（快照）</span><b>49,270", "现货黄金 XAU（收官）</span><b>3,577.76",
            "以 A 机 12-31 早间版（10:35）为锚点", "每日重点资讯与行情日报（晚间版·元旦假期）2027-01-01"):
    assert bad not in s, "App residue: " + bad
APP.write_text(s, encoding="utf-8")

# index.html title
t = IDX.read_text(encoding="utf-8")
old_title = "每日重点资讯与行情日报 · 2027-01-01 晚间版（元旦假期）"
new_title = "每日重点资讯与行情日报 · 2027-01-02 晚间版（元旦假期·周末）"
assert t.count(old_title) == 1
IDX.write_text(t.replace(old_title, new_title, 1), encoding="utf-8")

# 本期可见排版优化：周末休市条顶部 2px 横向渐隐状态高光线 + 正文弹性对齐
c = CSS.read_text(encoding="utf-8")
anchor = "@media(max-width:820px){.weekend-notice{padding:8px 11px;gap:6px 10px}.weekend-notice .wn-txt{font-size:11px}.weekend-notice .wn-day{font-size:10px;padding:2px 8px}.weekend-notice .wn-next{font-size:10px;padding:2px 8px}}"
assert c.count(anchor) == 1
addition = """/* 【2027-01-02 B机本期可见排版优化｜周末休市条顶部状态高光线与三栏弹性对齐】
   在晚间主题的周末休市提示条顶部加一条 2px 横向渐隐琥珀高光线，与焦点卡、晚间四态条、
   时点条收盘胶囊的顶部高光线形成统一视觉语言，读者扫视首屏即可先辨认「休市 / 最近收盘」口径；
   同时让 .wn-txt 占满剩余宽度（flex:1 1 320px），桌面端左侧「周末休市」标签、中间正文、
   右侧「1-4 恢复交易」胶囊形成整齐三栏对齐，窄屏仍自然换行。
   纯 CSS 横向（非左侧竖条）、无动画、无 WebGL，早间版由 .theme-night 门控自动隐藏。
   可写/可改：渐变颜色、透明度与 flex 基准宽度；勿改回左侧竖条。 */
.theme-night .weekend-notice{position:relative;overflow:hidden}
.theme-night .weekend-notice::before{content:"";position:absolute;left:0;right:0;top:0;height:2px;
  background:linear-gradient(90deg,#d97706,rgba(217,119,6,0) 78%);opacity:.72;pointer-events:none}
.weekend-notice .wn-txt{flex:1 1 320px}
"""
c = c.replace(anchor, addition + anchor, 1)
CSS.write_text(c, encoding="utf-8")
print("OK App.tsx / index.html / report.css patched")
