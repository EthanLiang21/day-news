# -*- coding: utf-8 -*-
"""更新双机更新同步.md：新增 B→A 12-26 周末版条目，并清理 12-24 过期条目（只留今天+昨天）。"""
from pathlib import Path

P = Path(__file__).resolve().parent.parent / '双机更新同步.md'
s = P.read_text(encoding='utf-8')

ENTRY = '''### 2026-12-26（周六）· 周末版 · 12:00 窗口

<!-- 【本条说明】B 机 12-26 周末版（周六 DAY 1）：以 B 机 12-25 晚间版（20:35，源码 d5dc3dc / Pages e7ed231）为去重锚点，只写周末窗口新增与下周展望；fx 9×9（6.7004 官方中间价套算）与 chartData（au/ix/sp 日收盘序列）继承上期定稿不重建；oracle reports[].layers[] 保留 name/desc/rows[{sig,data,meaning}] 并同步刷新 watch/probRows/subs；按本期明确指令执行 npm run build 与三宽 QA。 -->

- **改动文件**：`src/data.json`（四板块各 15、七姐妹 7、日历 18 含 18 待公布、特辑 4×4、oracle 3、edition night/周末版标识、quotes 黄金 05:57:40 带秒快照与 12-24 美股收盘定稿；fx 9×9 与 chartData 继承上期）、`src/App.tsx`（行情带 8 项改周末口径、周末提示条改「周六版 · DAY 1」与「下周一 12-28 恢复交易」、**新增「周末双口径对照条」**、时点条 5 胶囊、时点/周末时段/节后复市三节点、焦点三卡、特辑主线、矩阵/报价/折线口径、复制要点、meta 版本行、口径弹窗、板块去重/七姐妹/日历/页脚当期文案）、`src/report.css`（**无改动**，本期可见优化复用既有 `.cal-status-strip`/`.css-pill` 纯 CSS 类）、`index.html`（title 12-26 周末版）、`scripts/gen_weekend_1226.py`、`scripts/patch_app_weekend_1226.py`、`scripts/qa_weekend_1226.py`、`dist/`、Pages 同步后的 `docs/`。
- **可见小更新（每期必带至少一项）｜周末提示条下方新增「周末双口径对照条」**：紧邻 `.weekend-notice` 新增一行 4 枚胶囊，把周末最容易混淆的两组口径前置并列对照：「现货金快照 05:57:40 · 3,634.34」vs「日收盘序列 RSI 12-24 · 3,642.24」、「官方中间价 12-25 09:15 · 6.7004」vs「场外连续 BTC 11:39 · 49,450」，并在末尾明示带秒时间戳仅指源端停盘快照而非实时撮合、快照与日收盘序列及中间价与即期严格分列不混用。复用既有 `.cal-status-strip`/`.css-pill`/`.css-note` 纯 CSS 类、**零新增 CSS 规则**、999px 圆角、四周细描边（非左侧竖条）、tabular-nums 等宽数字、语义色圆点只区分信息类型不表示涨跌、无动画、无 WebGL、窄屏自动换行；工作日由 edition 门控自动隐藏。**完整保留**：B 机 12-25「节后复市三节点横排」`.reopen-grid` 与 CSS、A 机 12-25「速览·双值」、B 机「口径四态」、A 机「晚间时点」（改「周末时点」）、A 机「假期时段」（改「周末时段」）、B 机「本周关键」、七姐妹风向胶囊、OVERNIGHT/CLOSE 语义、晚间焦点卡顶部高光线、周末提示条 edition 门控、wn-day/wn-next、`.q-badge.settled`/`.live`、`.tape-item em.closed`、`.ss-focus`/`.settled`/`.closed`、β.26 阅读进度线/返回顶部/⌘K/ErrorBoundary/safeRichHtml/meta-favicon、hover 禁 scale、焦点条 `1.22fr 1fr 1fr` 不对称栅格、条数胶囊彩虹分色、矩阵浅色磨砂、特辑来源 Rich 渲染、全站无左侧竖条、`.oracle-box` 窄屏防溢出、官方组件 40 文件。**A 机请保留本条「周末双口径对照条」edition 门控结构与 B 机 `.reopen-grid` 三节点横排（回早间只换当期文案，周末门控条自动隐藏）**。
- **数据口径**：周末休市——人民币沿用 12-25 09:15 央行授权 CFETS 官方中间价 **6.7004**（较 12-24 升 36bp，12-26 周六无新中间价、沿用不重算；MOP 官方 1.2054 原始口径未推算；CFETS 市场价约 6.68090、离岸即期属不同口径，与中间价分层；「离岸 7.1485」冲突源已剔除）；A 股 **12-25 收盘定稿**（沪指 3,557.74 −0.72%、深成指 −1.60%、创业板 −2.18%、科创50 −2.25%、成交约 1.23 万亿、734 涨/4786 跌/90 跌停），港股 12-25/26 休市、最近收盘为 12-24 半日市恒指 22,697.41/+0.46%；美股为 **12-24 周四平安夜提前收盘定稿**（纳指 25,187.15 +0.63%、标普 7,430.93 +0.71%、道指 50,539.15 +0.86%、费半 9,743.25 −0.90%，成交 104.2 亿股；**12-25 圣诞节与 12-26/27 周末全天休市，不虚构 12-25 周五收盘**）；美元指数 12-24 纽约尾盘 106.11（−0.20%）、10Y 美债 5.032% 均为 12-24 尾盘值；黄金为 **现货金 XAU/USD 12-26 05:57:40 带秒停盘快照 3,634.34**（0.00%，金投网/趣期货；11:39:13 金价查询网 3,636.76、11:59 Jin10 3,636.96 为不同停盘基准；带秒时间戳仅指源端停盘时刻而非实时撮合；「12-26 纽约时段现货金 4,531.1」严重冲突源已剔除），与 RSI Monitor UTC 12-24 日收盘 3,642.24 及 COMEX 12-24 13:45 结算期货价 3,651.50 严格分列；BTC CoinGlass 12-26 11:39 报 **49,450.2（+0.32%/24h，7d +5.11%）** 为场外连续交易快照（Coinbase 约 8,000 万美元失窃致自 50,259 回落），不标收盘价；12-28 三地同步复市，12-31 03:00 FOMC 纪要、12-31 21:30 初请。涨绿跌红（纳指/标普/BTC 涨绿、A 股跌红、黄金 0.00% 周末停滞）。
- **去重锚点**：以 B 机 12-25 晚间版（20:35）为锚点，四板块各 15 条只写周末窗口新增与下周展望，已在锚点推送的圣诞休市与 12-25 收盘数据不重复计入：AI 15（Ling-Harness、英伟达 nano-code2video/nano-skill、vLLM v0.36.0、GLM-5.4、《Goodhart mirage》基准审计、Garry Tan 165→24、JFrog Qwen4 投毒、Boris Cherny 12 条建议、Copilot JetBrains 排程、OpenCut MCP、Firecrawl v2、Phai-E1、Versal、具身标准与推背感、优必选/宇树/Figure RSI）；科技 15（Calif AirDrop 残余风险、CISA 48 小时窗、Meta 荷兰智能眼镜禁令、HarmonyOS 7.0.0.130SP6 不限量与 API 26、MatePad 11.5 2026、HDD 重庆 3DGS/API 26、华为路由星闪电竞、Android 17 QPR2 Beta 6.1、Googlebook、Quick Share↔AirDrop、ColorOS 17、荣耀 MagicOS、澎湃 OS 4 争议、OPPO Pad 6 F、Rust Aether）；金融 15（12-26 休市、现货金带秒快照、黄金周评、Coinbase 失窃与 BTC 回落、A 股周度、恒指/元旦休市、美股周度、东京核心通胀、核心 PCE/10Y、FOMC 12:0、高盛/Burry/瑞穗、央行/财政、中国 AI 云、跨年周报）；地缘 15（圣诞停火破裂、泽连斯基 60 天停火公投、英法德/俄方/特朗普表态、霍尔木兹油轮触雷、伊朗与阿曼临时安全航道、AI 数据中心威胁、红海/也门、委内瑞拉封锁、日本防卫预算、普京征兵、商务部出口管制答问、SOCRadar AI 网攻、美国网络战略、海外数据中心 2-17 审批、DeepMind Security Oversight Agent）；七姐妹 7（沿用 12-24 收盘报价，只写周末新增动态）；日历 18 行（18 项待公布）；特辑 4×4；oracle 三报告同步刷新 4 层与 probRows/subs/watch，各四情景概率合计 100%。延续事件仅补新进展，单方/未证实口径显式标注，同源事件注明不重复计入。
- **验证结论**（本轮明确要求执行）：`npm run build` 通过（`index-CyumGoi0.js` / `report-data-DC0-wQgY.js` / `index-FbClusLn.css`）；Chrome headless `--dump-dom` 三宽 1440/820/390 全 PASS（overflow=0、隐藏溢出=0、脚本错误=0、主体 67、七姐妹 7、日历 18 含 18 待公布、报价 3、特辑 4、oracle 3、9 条状态胶囊条含 32 枚胶囊、行情带 16 项含 8 枚 `em.closed`、时点条 5 胶囊含 focus/settled/closed、theme-night、周末徽章与 meta「周末版 · WEEKEND」、周末提示条与「周六版 · DAY 1」/「12-28 恢复交易」、本期新增「周末双口径对照条」、现货金 3,634.34 与 BTC 49,450、无单侧竖条）；数据/补丁脚本硬断言全通过（顶层必备字段、fx 9×9 与 chartData 继承上期、oracle layers name/desc/rows 结构与概率各 100%、来源均 https 无占位、无跨板块重复标题）。
- **A 机需注意**：①下期工作日早间请把 edition 改回 morning + label「早间版 · MORNING」、title/meta 版本行改回早间，焦点卡高光线由 `.theme-night` 门控自动隐藏；周末提示条与「周末双口径对照条」均由 edition 门控自动隐藏、勿删结构；②**勿回退** 本期「周末双口径对照条」edition 门控结构、B 机 12-25 `.reopen-grid` 三节点横排与 CSS、A 机「速览·双值」、B 机「口径四态」、A 机「周末时点」（改回早间时点）、A 机「周末时段」、B 机「本周关键」、七姐妹风向胶囊、OVERNIGHT/CLOSE 语义、晚间焦点卡顶部高光线、wn-day/wn-next、`.q-badge.settled`/`.live`、`.tape-item em.closed`、`.ss-focus`/`.settled`/`.closed`、β.26 阅读进度线/返回顶部/⌘K/ErrorBoundary/safeRichHtml/meta-favicon、hover 禁 scale、特辑 Rich 来源、全站无左侧竖条；③12-28 才是 A/H/美股同步复市日，12-26/27 为周末休市、12-25 为圣诞休市，切勿虚构 12-25 周五美股收盘；④行情带上证 12-25 收、恒指/纳指/标普 12-24 收共 4 项 8 枚 `em.closed`，现货金 05:57:40 带秒快照、BTC 11:39、美元 12-24 尾盘为带时点快照；⑤现货金带秒快照、COMEX 12-24 结算期货价、RSI Monitor UTC 日收盘三口径严格分列勿混；⑥**oracle 结构铁律**：reports[].layers[] 必须含 `name`、`desc`、`rows`[{sig,data,meaning}]，换期须同步刷新 layers/watch 否则残留上期快照，probRows/subs/watch 须为四/三/四元组且概率合计 100%；⑦依赖基线 `@ui-sdk 0.1.0-beta.26` 勿降回 beta.13；⑧同步只留今明两天（12-26 + 12-25），过期条目已清理；⑨同源变更原地更新不另开版本；⑩本期按明确指令执行了 build 与三宽 QA，下期是否执行以当期指令为准。

'''

# 1) 在 B → A 标题后插入本期条目
anchor = '## B → A\n\n'
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + ENTRY, 1)

# 2) 删除 A → B 的 12-24 过期条目
a_start = s.index('### 2026-12-24（周四）· 早间版 · 11:00 窗口')
a_end = s.index('\n---\n\n## B → A', a_start)
s = s[:a_start] + s[a_end + 1:]

# 3) 删除 B → A 的 12-24 过期条目（文件末尾）
b_start = s.index('### 2026-12-24（周四）· 晚间版 · 20:40 窗口')
s = s[:b_start].rstrip() + '\n'

assert s.count('### 2026-12-26') == 1
assert s.count('### 2026-12-25') == 2
assert '### 2026-12-24' not in s
P.write_text(s, encoding='utf-8')
print('OK sync updated: 12-26 + 12-25 only')
