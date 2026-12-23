# -*- coding: utf-8 -*-
"""2026-12-23 晚间版 App.tsx 当期文案补丁。
【可写/可改】下列文案中的数值、时点与焦点按当期核验稿修改；
红线：所有 .ss-focus/.settled/.closed/.q-badge/.tape em.closed/.weekend-notice 等类名与结构不动，
新增文字均加中文注释说明「可写什么/可改什么」，全站无左侧纯色竖条。
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "src" / "App.tsx"
IDX = ROOT / "index.html"
s = APP.read_text(encoding="utf-8")

PATCHES = [
    # 特辑主线速览：只换文案，数量与类名不动
    ("""        <span className="css-label">主线</span>
          <span className="css-pill done"><i className="css-dot" />A/H <b>港股反包涨2.5%</b></span>
          <span className="css-pill wait"><i className="css-dot" />关键数据 <b>今晚21:30 PCE·GDP</b></span>
          <span className="css-pill done"><i className="css-dot" />美股 <b>费半−4.57%·英伟达降级</b></span>
          <span className="css-pill wait"><i className="css-dot" />地缘与能源 <b>布油五连涨·星舰双回收</b></span>""",
     """        <span className="css-label">晚间主线</span>
          <span className="css-pill done"><i className="css-dot" />A/H <b>收盘分化·沪指−0.68% / 恒指+1.63%</b></span>
          <span className="css-pill wait"><i className="css-dot" />关键数据 <b>21:30 PCE·GDP 待公布</b></span>
          <span className="css-pill done"><i className="css-dot" />美股 <b>12-22 收盘·费半−4.57%</b></span>
          <span className="css-pill wait"><i className="css-dot" />地缘与能源 <b>布油日内−3%·海峡再报触雷</b></span>"""),

    # 行情带 8 项：A/H 收盘加 em.closed，美元/BTC 晚间快照
    ("""              <span className="tape-item"><span>上证指数</span><b>3,600.19</b><em className="down">11:00 盘中 · −0.08%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,794.10</b><em className="up">11:00 盘中 · +2.53%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,605.57</b><em className="up">11:00 · +0.17%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>24,745.98</b><em className="down closed">12-22 收 · −1.08%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.1324</b><em className="down">12-22 尾盘 · −0.05%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>逼近 50,000</b><em className="up">12-22 盘中 · +10%+</em></span>""",
     """              <span className="tape-item"><span>上证指数</span><b>3,578.63</b><em className="down closed">15:00 收 · −0.68%</em></span>
              <span className="tape-item"><span>恒生指数</span><b>22,593.49</b><em className="up closed">16:08 收 · +1.63%</em></span>
              <span className="tape-item"><span>现货黄金 XAU（快照）</span><b>3,617.00</b><em className="up">20:21 · +0.27%</em></span>
              <span className="tape-item"><span>纳斯达克 IXIC</span><b>24,745.98</b><em className="down closed">12-22 收 · −1.08%</em></span>
              <span className="tape-item"><span>美元指数 DXY</span><b>106.35</b><em className="up">20:31 · +0.18%</em></span>
              <span className="tape-item"><span>比特币 BTC（快照）</span><b>47,588</b><em className="up">20:30 · +5.82%</em></span>"""),

    # 交易日行情时点条：5 胶囊与类名不动，只换晚间口径
    ("""        <span className="ss-label">交易日 · LIVE</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>09:15</b><em>6.7081</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>11:00 快照</b><em>3,605.57 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-22 收盘</b><em>24,745.98 / 7,318.07</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>11:00 盘中</b><em>沪指 3,600.19 · 恒指 22,794.10</em></span>""",
     """        <span className="ss-label">交易日 · 晚间</span>
        <span className="ss-track">
          <span className="ss-pill"><i className="ss-dot official" />中间价<b>09:15</b><em>6.7081（晚间沿用）</em></span>
          <span className="ss-pill"><i className="ss-dot live" />黄金<b>20:21 快照</b><em>3,617.00 现货</em></span>
          <span className="ss-pill settled"><i className="ss-dot close" />美股<b>12-22 收盘</b><em>24,745.98 / 7,318.07</em></span>
          <span className="ss-pill closed"><i className="ss-dot live" />A/H<b>15:00 / 16:08 收盘</b><em>沪指 3,578.63 · 恒指 22,593.49</em></span>"""),

    # 今日时点 → 晚间时点，保留 A 机新增胶囊条结构
    ("""      <div className="cal-status-strip" role="note">
        <span className="css-label">今日时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7081</b></span>
        <span className="css-pill done"><i className="css-dot" />11:00 <b>现货金 3,605.57</b></span>
        <span className="css-pill wait"><i className="css-dot" />21:30 <b>11月PCE·Q3 GDP</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-24 <b>美股提前3小时收盘</b></span>
        <span className="css-note">圣诞缩短周 · 12-25 港美股全天休市</span>
      </div>""",
     """      {/* 【12-23 B机晚间可改区】保留 A 机「今日时点」胶囊条结构与类名，只换晚间时点文案；
          可写/可改：胶囊中的时点与数值，圣诞缩短周说明可保留。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">晚间时点</span>
        <span className="css-pill done"><i className="css-dot" />09:15 <b>中间价 6.7081</b></span>
        <span className="css-pill done"><i className="css-dot" />15:00/16:08 <b>A/H 收盘</b></span>
        <span className="css-pill done"><i className="css-dot" />20:21 <b>现货金 3,617.00</b></span>
        <span className="css-pill wait"><i className="css-dot" />21:30 <b>11月PCE·Q3 GDP 待公布</b></span>
        <span className="css-pill wait"><i className="css-dot" />12-24 <b>美股提前3小时收盘</b></span>
        <span className="css-note">圣诞缩短周 · 12-25 港美股全天休市</span>
      </div>"""),

    # 焦点三卡：晚间收盘定稿与前瞻
    ("""<div className="focus-chip"><span className="focus-tag hot">A/H 盘中</span><span className="focus-txt">沪指 <b className="down">3,600.19（−0.08%）</b>、创业板 <b className="down">−0.44%</b>；恒指 <b className="up">22,794.10（+2.53%）</b>、恒科早盘涨超 1.5%；光刻机/油气/煤炭活跃，AI 硬件承压</span></div>
<div className="focus-chip"><span className="focus-tag">黄金与利率</span><span className="focus-txt">现货金 <b className="up">3,605.57（+0.17%）</b>重回 3600、10Y 美债 <b>约 5.02%</b>；美元 <b>106.1324</b>、布油 <b className="up">93.90（+3.63%）</b>；美股 12-22 纳指 <b className="down">−1.08%</b>、费半 <b className="down">−4.57%</b>，今晚 <b>21:30 PCE/GDP</b></span></div>
<div className="focus-chip"><span className="focus-tag">AI 与具身</span><span className="focus-txt"><b>ProgramBench Pro</b> 开源立尺、<b>MiniMax M4</b> 独立完成百万门级芯片设计、<b>Hy World 3</b> 生成 8K 三维世界；发改委八部门明确民企具身项目可列国家重大项目，<b>小鹏 Robotaxi</b> 对公众开放</span></div>""",
     """<div className="focus-chip"><span className="focus-tag hot">A/H 收盘</span><span className="focus-txt">沪指 <b className="down">3,578.63（−0.68%）</b>、创业板 <b className="down">−2.52%</b>、科创50 <b className="down">−2.67%</b>；恒指 <b className="up">22,593.49（+1.63%）</b>、恒科 <b className="up">+1.32%</b>；成交 1.31 万亿、南向净卖出 19.23 亿港元，红利护盘、硬件承压</span></div>
<div className="focus-chip"><span className="focus-tag">黄金与利率</span><span className="focus-txt">现货金 <b className="up">3,617.00（+0.27%）</b>、10Y 美债 <b>约 5.02%</b>；美元 <b>106.35</b>、布油 <b className="down">88.60（−3.00%）</b>；BTC <b className="up">47,588（+5.82%）</b>；美股 12-22 纳指 <b className="down">−1.08%</b>、费半 <b className="down">−4.57%</b>，今晚 <b>21:30 PCE/GDP</b></span></div>
<div className="focus-chip"><span className="focus-tag">AI 与具身</span><span className="focus-txt"><b>Figure The Loop</b> 400 台每 5 分钟全队更新、<b>宇树 G1-D</b> Code Agent 落地汽配产线、<b>眸深 MotionBrain 1.0</b> 纯端侧统一架构；三星/博通面板级封装验证线运行，欧盟反制美芯片管制</span></div>"""),

    # 矩阵口径注释换晚间
    ("""      {/* 【矩阵口径·12-23 早间】采用当日 09:15 官方中间价，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}""",
     """      {/* 【矩阵口径·12-23 晚间】晚间沿用当日 09:15 官方中间价不重算，套算非成交价规则不可删。可改：当期官方中间价与披露来源。 */}"""),
    ("""        <span className="css-note">12-23 09:15 官方中间价（贬 21bp） · 完整 9×9 见下方矩阵</span>""",
     """        <span className="css-note">12-23 09:15 官方中间价（贬 21bp，晚间沿用不重算） · 完整 9×9 见下方矩阵</span>"""),

    # 报价口径 legend
    ("""      {/* 【报价口径·12-23 早间】黄金为现货金 11:00 带时点快照、美股为 12-22 周二最近收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向）。美股为最近交易日 <strong>12-22 周二收盘</strong>（纳指 24,745.98 −271.30/−1.08%；标普 7,318.07 −31.09/−0.42%；道指 49,781.23 −0.04%；费半 −4.57%；新华社/东财/westock 多源一致，美东 16:00＝北京 12-23 05:00，终结四连涨）；黄金为<strong>现货金 XAU/USD</strong> <strong>11:00 快照 3,605.57</strong>（+6.25/+0.17%，昨收 3,599.32 由涨跌额反推；09:25 东财报 3,600.965、09:04 金投网报 3,607.96/+0.24% 方向一致；公开源为延时行情、刷新约 1–3 分钟非逐笔秒级，与下方现货金日收盘序列口径不同不混用）。COMEX 期货价仅在金融板块作期货说明，不冒充现货。</div>""",
     """      {/* 【报价口径·12-23 晚间可改区】黄金为现货金 20:21 带时点快照、美股为 12-22 周二最近收盘；价格金色、涨跌按 q.dir 方向。可改：快照时点、收盘日与口径说明。 */}
      <div className="legend">颜色约定：<span className="up">■ 绿色＝上涨</span>　<span className="down">■ 红色＝下跌</span>（黄金现价为标的品牌金色，涨跌仍按方向）。美股为最近交易日 <strong>12-22 周二收盘</strong>（纳指 24,745.98 −271.30/−1.08%；标普 7,318.07 −31.09/−0.42%；道指 49,781.23 −0.04%；费半 −4.57%；新华社/东财/westock/金十多源一致，美东 16:00＝北京 12-23 05:00，终结四连涨；美东 22:30 开盘前不虚构 12-23 收盘）；黄金为<strong>现货金 XAU/USD</strong> <strong>20:21 快照 3,617.00</strong>（+9.70/+0.27%，新浪财经内嵌实时报价 3,617.89/+10.59/+0.29% 同向；金投网当日另一快照 3,604.77 +5.52，公开源为延时行情、刷新约 1–3 分钟非逐笔秒级，与下方 RSI Monitor UTC 日收盘序列口径不同不混用）。COMEX 期货价仅在金融板块作期货说明，不冒充现货。</div>"""),

    # OVERNIGHT 条 + 本期可见排版优化（新增三态语义速览条）
    ("""      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-23 盘中</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-22 终结四连涨</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>11:00 重回3600</b></span>
        <span className="css-note">费半 −4.57% · 标普下调英伟达至 AA- · 10Y 美债约 5.02% · 今晚 21:30 PCE/Q3 GDP 为圣诞周关键变量</span>
      </div>""",
     """      <div className="cal-status-strip" role="note">
        <span className="css-label">OVERNIGHT</span>
        <span className="css-pill done"><i className="css-dot" />A/H <b>12-23 收盘定稿</b></span>
        <span className="css-pill done"><i className="css-dot" />美股 <b>12-22 终结四连涨</b></span>
        <span className="css-pill wait"><i className="css-dot" />黄金 <b>20:21 3,617.00</b></span>
        <span className="css-note">费半 −4.57% · 布油日内 −3.00% · 美元 106.35 · 今晚 21:30 PCE/Q3 GDP 为圣诞周关键变量</span>
      </div>
      {/* 【12-23 B机本期可见排版优化｜收盘/快照/待公布三态语义速览】在报价卡前新增一行三态口径胶囊，
          读者无需在行情带、报价卡、时点条与日历间来回比对，即可一眼区分「已收盘定稿 / 带时点快照 / 待公布」
          三类数据。复用既有 .cal-status-strip/.css-pill 纯 CSS 类：999px 圆角、四周细描边（非左侧竖条）、
          语义色圆点只区分数据类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；A 机下期保留结构只换文案。
          可写/可改：三枚胶囊的时点与品种说明，以及末尾的口径提示。 */}
      <div className="cal-status-strip" role="note">
        <span className="css-label">口径三态</span>
        <span className="css-pill done"><i className="css-dot" />收盘定稿 <b>A/H 15:00·16:08 / 美股 12-22</b></span>
        <span className="css-pill wait"><i className="css-dot" />带时点快照 <b>黄金 20:21 · 美元 20:31 · BTC 20:30</b></span>
        <span className="css-pill wait"><i className="css-dot" />待公布 <b>21:30 PCE · Q3 GDP 终值</b></span>
        <span className="css-note">场外连续品种不标收盘价 · 美东 22:30 开盘前不虚构今晚美股收盘</span>
      </div>"""),

    # 折线说明
    ("""        {/* 【折线说明·12-23 早间】日收盘序列末点为 12-22（黄金 RSI Monitor UTC 12-22 收 3,612.51，与现货昨收 3,599.32 口径不同），剔除 12-23 进行中值；与上方 11:00 带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-22 收 3,612.51）；与上方 11:00 现货金现价快照 3,605.57 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />""",
     """        {/* 【折线说明·12-23 晚间】日收盘序列末点为 12-22（黄金 RSI Monitor UTC 12-22 收 3,612.51，与现货昨收口径不同），剔除 12-23 进行中值；与上方 20:21 带时点快照分列不混用。可改：序列末日与快照时点说明。 */}
        <Sparkline code="au" title="现货黄金 XAU/USD · 日收盘" desc="RSI Monitor UTC 日收盘序列（单一来源，12-22 收 3,612.51）；与上方 20:21 现货金现价快照 3,617.00 口径不同，不混用；折线颜色按区间首末涨跌自动计算。" />"""),

    # 复制要点
    ("""    /* 【复制要点·12-23 早间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（早间版）2026-12-23｜USD/CNY 12-23 官方中间价 6.7081（贬 21bp，MOP 1.2029）；A/H 11:00 盘中：沪指 3,600.19（−0.08%）、恒指 22,794.10（+2.53%）；美股 12-22 收盘：纳指 24,745.98（−1.08%）、标普 7,318.07（−0.42%）、费半 −4.57%，终结四连涨；现货黄金 3,605.57（11:00 快照 +0.17%）、美元 106.1324、布油 93.90（+3.63%）、10Y 美债约 5.02%。焦点：标普下调英伟达至 AA-、今晚 21:30 PCE/GDP、ProgramBench Pro 与 MiniMax M4 芯片设计、具身智能国家重大项目入口。`""",
     """    /* 【复制要点·12-23 晚间可改区】可改为本期想让读者一键带走的数值与焦点，保持单行短句。数值与行情带/报价卡保持一致，不虚构未收盘数据。 */
    const text = `每日重点资讯与行情日报（晚间版）2026-12-23｜USD/CNY 12-23 官方中间价 6.7081（贬 21bp，MOP 1.2029，晚间沿用）；A/H 收盘：沪指 3,578.63（−0.68%）、创业板 −2.52%、恒指 22,593.49（+1.63%）、恒科 +1.32%，南向净卖出 19.23 亿港元；美股 12-22 最近收盘：纳指 24,745.98（−1.08%）、标普 7,318.07（−0.42%）、费半 −4.57%；现货黄金 3,617.00（20:21 快照 +0.27%）、美元 106.35、布油 88.60（−3.00%）、BTC 47,588（+5.82%）、10Y 美债约 5.02%。焦点：今晚 21:30 PCE/Q3 GDP 待公布、Figure The Loop 与宇树 G1-D 具身新进展、三星/博通面板级封装、欧盟反制美芯片管制。`"""),

    # 首屏版本说明 meta
    ("""            {/* 【首屏版本说明·12-23 早间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>早间版（交易日）</strong> · 生成日期 2026-12-23（北京时间）｜行情截止：人民币为 12-23 09:15 官方中间价 6.7081（贬 21bp，MOP 官方 1.2029）；A/H 为 12-23 11:00 盘中快照（沪指 3,600.19/−0.08%、恒指 22,794.10/+2.53%，非收盘）；美股为 12-22 周二最近收盘（纳指 24,745.98/−1.08%、标普 7,318.07/−0.42%、费半 −4.57%，终结四连涨）；黄金 11:00 现货金 3,605.57、BTC 12-22 盘中逼近 50,000 为带时点快照，场外品种连续交易不算收盘价；今晚 21:30 公布 11 月 PCE 与三季度 GDP 终值</div>""",
     """            {/* 【首屏版本说明·12-23 晚间版】可改版本性质与行情截止时点；不虚构未收盘数据的规则不可删 */}
            <div className="meta">版本：<strong>晚间版（交易日）</strong> · 生成日期 2026-12-23（北京时间）｜行情截止：人民币为 12-23 09:15 官方中间价 6.7081（贬 21bp，晚间沿用不重算，MOP 官方 1.2029）；A/H 为 12-23 收盘定稿（沪指 3,578.63/−0.68%、创业板 −2.52%、恒指 22,593.49/+1.63%、恒科 +1.32%）；美股为 12-22 周二最近收盘（纳指 24,745.98/−1.08%、标普 7,318.07/−0.42%、费半 −4.57%，终结四连涨），美东 22:30 开盘前不虚构今晚收盘；现货金 20:21 快照 3,617.00、美元 20:31 报 106.35、BTC 20:30 报 47,588 均为带时点快照，场外品种连续交易不算收盘价；今晚 21:30 公布 11 月 PCE 与三季度 GDP 终值</div>"""),

    # 口径弹窗
    ("""            {/* 【口径弹窗·12-23 早间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              早间版口径：人民币为 <strong>12-23 09:15 央行授权 CFETS 官方值 6.7081</strong>（较 12-22 调贬 21 基点；新华社、中国经济网、中新网、上证报、新浪财经、财联社多源一致；MOP 为官方 1.2029 原始口径，未推算）；黄金为 <strong>现货金 XAU/USD</strong>「11:00 快照 3,605.57，+6.25/+0.17%，昨收 3,599.32 由涨跌额反推；09:25 东财报 3,600.965、09:04 金投网报 3,607.96/+0.24%」，与 RSI Monitor UTC 日收盘序列（12-22 收 3,612.51，单一来源）分开不混用，公开源为延时行情、刷新约 1–3 分钟非逐笔秒级；COMEX 期货价仅在金融板块作期货说明；美元指数 12-22 纽约尾盘报 106.1324（−0.05%）、BTC 12-22 盘中逼近 50,000（一度较日低涨超 10%）均为带时点值，场外品种不标为收盘价；A/H 为 <strong>12-23 11:00 盘中快照</strong>（沪指 3,600.19 −0.08%、恒指 22,794.10 +2.53%，非收盘）；美股为 <strong>12-22 周二最近收盘</strong>（纳指 24,745.98 −1.08%、标普 7,318.07 −0.42%、道指 49,781.23 −0.04%，费半 −4.57%，终结四连涨）。四板块以 <strong>B 机 12-22 晚间版（20:35）</strong>为锚点去重，只写其后新增进展或收盘定稿，同源数据在面板内只出现一次。
            </GlassDialogDescription>""",
     """            {/* 【口径弹窗·12-23 晚间版】可改当期中间价/快照时点/收盘日说明；不虚构未收盘数据与去重红线不可删 */}
            <GlassDialogDescription>
              晚间版口径：人民币为 <strong>12-23 09:15 央行授权 CFETS 官方值 6.7081</strong>（较 12-22 调贬 21 基点，晚间沿用不重算；新华社、中国经济网、中新网、上证报、新浪财经、财联社多源一致；MOP 为官方 1.2029 原始口径，未推算）；黄金为 <strong>现货金 XAU/USD</strong>「20:21 快照 3,617.00，+9.70/+0.27%，新浪财经内嵌实时报价 3,617.89/+0.29% 同向；金投网当日另一快照 3,604.77 +5.52」，与 RSI Monitor UTC 日收盘序列（12-22 收 3,612.51，单一来源）分开不混用，公开源为延时行情、刷新约 1–3 分钟非逐笔秒级；COMEX 期货价仅在金融板块作期货说明；美元指数 20:31 报 106.35（+0.18%）、BTC CoinCap 12-23 报 47,587.98（+5.82%，与 Odaily +4.59% 等不同平台 24h 口径有差异）均为带时点值，场外品种不标为收盘价；A/H 为 <strong>12-23 收盘定稿</strong>（沪指 3,578.63 −0.68%、深成指 −1.73%、创业板 −2.52%、科创50 −2.67%、恒指 22,593.49 +1.63%、恒科 3,592.58 +1.32%，上交所/新浪财经/财联社多源一致）；美股为 <strong>12-22 周二最近收盘</strong>（纳指 24,745.98 −1.08%、标普 7,318.07 −0.42%、道指 49,781.23 −0.04%，费半 −4.57%，终结四连涨），12-23 盘前期指仅作前瞻、美东 22:30 开盘前不虚构当日收盘；油价为 12-23 17:34 期货快照（布油 88.598 −3.00%、WTI 81.943 −2.84%）；21:30 美国 11 月 PCE 与 Q3 GDP 终值尚未公布，仅列市场预期。四板块以 <strong>A 机 12-23 早间版（11:05）</strong>为锚点去重，只写其后新增进展或收盘定稿，同源数据在面板内只出现一次。
            </GlassDialogDescription>"""),

    # 板块去重说明
    ("""                {/* 【板块去重说明·12-23 早间】锚点为 B 机 12-22 晚间版（20:35），可随期更新 */}
                <div className="legend">按 B 机 12-22 晚间版（20:35）已推送锚点去重，四板块只写晚间之后的新增进展或收盘定稿；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 AI coding/具身智能分品类，同源事件只在一处出现。</div>""",
     """                {/* 【板块去重说明·12-23 晚间】锚点为 A 机 12-23 早间版（11:05），可随期更新 */}
                <div className="legend">按 A 机 12-23 早间版（11:05）已推送锚点去重，四板块只写早间之后的新增进展或收盘定稿；延续事件仅补新进展，未官宣爆料与单方口径均已在正文标注；科技板块按苹果/国产安卓/鸿蒙与 AI coding/具身智能分品类，同源事件只在一处出现。</div>"""),

    # 七姐妹盘前风向条 + 口径
    ("""              <div className="cal-status-strip" role="note">
                <span className="css-label">隔夜风向</span>
                <span className="css-pill wait"><i className="css-dot" />费半 <b>−4.57%</b></span>
                <span className="css-pill done"><i className="css-dot" />英伟达 <b>−4.60% · AA-</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-22 收盘定稿</b></span>
                <span className="css-note">盘后期货小幅转涨（纳指期货 +0.19%）、英伟达盘后 +0.75%；各卡股价为 12-22 最近收盘</span>
              </div>
              {/* 【七姐妹口径·12-23 早间】股价为 12-22 周二最近收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-22 周二最近收盘</strong>（美东 16:00＝北京 12-23 05:00；新华社/东财/westock 多源一致），各卡「动态」只写 B 机 12-22 晚间版（20:35）之后的新增进展，延续事件不重复已推送锚点。</div>""",
     """              <div className="cal-status-strip" role="note">
                <span className="css-label">盘后风向</span>
                <span className="css-pill wait"><i className="css-dot" />费半 <b>−4.57%</b></span>
                <span className="css-pill done"><i className="css-dot" />英伟达 <b>盘后 +0.75% · AA-</b></span>
                <span className="css-pill done"><i className="css-dot" />七姐妹 <b>12-22 收盘定稿</b></span>
                <span className="css-note">盘后涨跌不一（谷歌 +0.56%、特斯拉 +0.34%、Meta −0.11%）；21:30 PCE 前不虚构 12-23 收盘，各卡股价为 12-22 最近收盘</span>
              </div>
              {/* 【七姐妹口径·12-23 晚间】股价为 12-22 周二最近收盘；可改当期消息面概述 */}
              <div className="legend">股价为 <strong>12-22 周二最近收盘</strong>（美东 16:00＝北京 12-23 05:00；新华社/东财/westock/中新经纬多源一致），各卡「动态」只写 A 机 12-23 早间版（11:05）之后的新增进展与盘后变动，延续事件不重复已推送锚点。</div>"""),

    # 日历 DATA STATUS 注释
    ("""                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机保留结构只换文案。 */}""",
     """                    语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行。B 机 12-23 晚间保留结构只换文案。 */}"""),
    ("""                <span className="css-note">圣诞缩短周：12-23 21:30 PCE/Q3 GDP 终值/初请/耐用品密集 · 23:00 新屋销售 · 周四提前收盘 · 周五休市</span>""",
     """                <span className="css-note">截至 20:35 待公布：12-23 21:30 PCE/Q3 GDP 终值/初请/耐用品密集 · 23:00 新屋销售 · 23:30 EIA 库存 · 周四提前收盘 · 周五休市</span>"""),

    # 页脚
    ("""            {/* 【页脚·12-23 早间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-23 09:15 官方中间价 6.7081（较 12-22 贬 21bp；MOP 官方 1.2029 原始口径）；黄金为现货金 XAU/USD「11:00 快照 3,605.57、+0.17%，昨收 3,599.32」，与 RSI Monitor UTC 日收盘序列（12-22 收 3,612.51，单一来源）分开不混用；美元 12-22 尾盘报 106.1324（−0.05%）、BTC 12-22 盘中逼近 50,000 为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-23 11:00 盘中快照、美股为 12-22 周二最近收盘（终结四连涨），今晚 21:30 PCE/GDP 尚未公布。所有数值源自 12-23 早间核验稿，以 B 机 12-22 晚间版（20:35）为锚点只写新增或收盘定稿，同源数据在面板内只出现一次。<br />""",
     """            {/* 【页脚·12-23 晚间】可改当期口径文字；涨绿跌红、不虚构未收盘数据的规则不可删 */}
            <strong>口径与去重说明</strong>｜人民币为 12-23 09:15 官方中间价 6.7081（较 12-22 贬 21bp，晚间沿用不重算；MOP 官方 1.2029 原始口径）；黄金为现货金 XAU/USD「20:21 快照 3,617.00、+0.27%」，与 RSI Monitor UTC 日收盘序列（12-22 收 3,612.51，单一来源）分开不混用；美元 20:31 报 106.35（+0.18%）、BTC 12-23 报 47,588（+5.82%）、布油 17:34 报 88.598（−3.00%）为带时点快照；折线颜色按区间首末涨跌自动计算（涨绿跌红）。A/H 为 12-23 收盘定稿（沪指 3,578.63 −0.68%、恒指 22,593.49 +1.63%），美股为 12-22 周二最近收盘（终结四连涨，美东 22:30 开盘前不虚构今晚收盘），今晚 21:30 PCE/GDP 尚未公布。所有数值源自 12-23 晚间核验稿，以 A 机 12-23 早间版（11:05）为锚点只写新增或收盘定稿，同源数据在面板内只出现一次。<br />"""),
]

for i, (old, new) in enumerate(PATCHES, 1):
    if old not in s:
        raise SystemExit("PATCH %d NOT FOUND:\n%s" % (i, old[:220]))
    if s.count(old) != 1:
        raise SystemExit("PATCH %d NOT UNIQUE: %d" % (i, s.count(old)))
    s = s.replace(old, new, 1)

APP.write_text(s, encoding="utf-8", newline="\n")

t = IDX.read_text(encoding="utf-8")
assert "2026-12-23 · 早间版 Liquid Glass 版" in t
t = t.replace("2026-12-23 · 早间版 Liquid Glass 版", "2026-12-23 · 晚间版 Liquid Glass 版", 1)
IDX.write_text(t, encoding="utf-8", newline="\n")
print("OK App.tsx + index.html patched for 12-23 evening; patches", len(PATCHES))
