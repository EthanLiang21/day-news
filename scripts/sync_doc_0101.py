# -*- coding: utf-8 -*-
"""更新双机更新同步.md：追加 B→A 2027-01-01 晚间版条目，清理超过今天+昨天保留期的过期条目。"""
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "双机更新同步.md"
s = P.read_text(encoding="utf-8")

a_start = s.index("## A → B")
b_start = s.index("## B → A")
header = s[:a_start]
a_section = s[a_start:b_start]
# A→B 保留 12-31（昨天）条目；12-30 已在上次清理删除
assert "### 2026-12-31（周四）· 早间版" in a_section

b_entry = """## B → A

### 2027-01-01（周五·元旦假期）· 晚间版 · 15:30 窗口

<!-- 【本条说明】B 机 2027-01-01 元旦假期晚间版：以 A 机 12-31 早间版（10:35，33d5fca）为去重锚点，只写其后新增或收官定稿；1 月 1 日 A/H/美股休市，行情统一为 12-31 最近真实收盘定稿，人民币沿用 12-31 09:15 官方中间价；fx 9×9 与 chartData 继承上期定稿不重建；A 机 12-31 无门控 .focus-chip::before、A 机 12-30 主轴优先四列 .reopen-grid、B 机 12-30 .evening-status 顶部状态高光线与 A 机 12-29 五项修订全部保护；按本期明确指令执行 npm run build 与三宽 QA。 -->

- **改动文件**：`src/data.json`（四板块各 15、七姐妹 7、日历 20 含 5 已公布/15 待公布、特辑 4×4 与正文事件层面完全独立、oracle 3×4 层概率各 100%、edition night/晚间版（元旦假期）标识、quotes 现货金 12-31 纽约尾盘收官价＋纳指/标普 12-31 收盘定稿；fx 9×9 与 chartData 继承上期）、`src/App.tsx`（行情带 8 项改 12-31 收官定稿与 01-01 场外快照、时点条 5 胶囊、`.evening-status` 四态条换假期文案、焦点三卡、特辑今日主线、矩阵/报价/折线口径、隔夜风向四指标保留、复制要点、meta 版本行、口径弹窗、板块去重/七姐妹/日历/页脚当期文案；周末三条与晚间四态 edition 门控结构完整保留）、`src/report.css`（新增 `.theme-night .session-strip .ss-pill.settled/.closed::before` 顶部 2px 横向渐隐状态高光线，含中文注释）、`index.html`（title 2027-01-01 晚间版（元旦假期））、`scripts/gen_evening_0101.py`、`scripts/patch_app_0101.py`、`scripts/make_qa_0101.py`、`scripts/qa_evening_0101.py`、`dist/`、`docs/`。
- **可见小更新（每期必带至少一项）｜时点条收盘定稿胶囊顶部状态高光线**：在 `.session-strip` 两枚收盘定稿胶囊（`.settled` 美股／`.closed` A/H）顶部各加一条 2px 横向渐隐细线（settled 靛蓝、closed 青绿），与 A 机 12-31 无门控焦点卡顶部高光线、B 机 12-30 晚间四态条顶部状态高光线形成统一视觉语言，读者扫视时点条即可先辨认「已收盘定稿」与「官方发布／收官价」；纯 CSS 横向（非左侧竖条）、无动画、无 WebGL、早间版由 `.theme-night` 门控自动隐藏，五胶囊结构、999px 圆角、静态对勾徽记与窄屏换行断点均不动。**完整保留**：A 机 12-31 `.focus-chip::before` 无门控写法、A 机 12-30「隔夜风向主轴优先四列」`.reopen-grid`（`1.22fr 1fr 1fr 1fr`）、A 机 12-29 五项修订（6 分块全量、统一 `.legend` 只渲染 1 次、报价去重与 `.oracle-tbl fixed`、特辑 16 条与正文独立且不恢复 4 组已删条带、七姐妹股价驱动优先与 2 胶囊风向条）、B 机 12-30 `.evening-status` 顶部状态高光线与四列等分栅格、周末三条 edition 门控、A 机「速览·双值」、`.session-strip` 五胶囊（含 `.ss-focus`/`.settled`/`.closed`）、OVERNIGHT、B 机「本周关键」、wn-day/wn-next、`.q-badge.settled`/`.live`、`.tape-item em.closed`、β.26 阅读进度线/返回顶部/⌘K/ErrorBoundary/safeRichHtml/meta-favicon、hover 禁 scale、焦点条不对称栅格、条数胶囊彩虹分色、矩阵浅色磨砂、特辑 Rich 来源、全站无左侧竖条、`.oracle-box` 窄屏防溢出、官方组件 40 文件。**A 机请保留本条时点条顶部状态高光线（回早间由 `.theme-night` 自动隐藏）与上述全部基线**。
- **数据口径**：1 月 1 日元旦 A/H、美股、日韩均休市（A 股 1-1 至 1-3 休市、1-4 开市；港股 12-31 下午与 1-1 休市；美股 1-1 休市、1-4 复市），无新中间价与新收盘，人民币沿用 **12-31 09:15 央行授权 CFETS 官方中间价 6.6988**（调升 10bp、2022-07 以来首次升破 6.70；MOP 官方 1.2067 原始口径未推算），1-1 在岸夜盘 6.6650／离岸 6.6691 与中间价分层；A 股 **12-31 收盘定稿**（沪指 3,610.97 +0.76%、深成 10,497.77 +1.68%、创业板 2,227.20 +1.45%，成交约 1.32 万亿、4759 股上涨；全年 −9.02%/−22.38%/−30.47%），港股 **12-31 半日市收盘定稿**（恒指 22,773.48 +0.22%、恒科 3,528.55 +0.09%、国企 7,753.47 +0.28%；全年恒指 −11.15%）；美股 **12-31 周四真实收盘定稿**（道指 49,520.78 −0.88%、标普 7,265.61 −0.90%、纳指 24,493.17 −0.96%，四连跌，全年分别 +3.03%/+6.14%/+5.38%）；黄金为 **现货金 XAU/USD 12-31 纽约尾盘收官价 3,577.76（+1.49%，前收由收盘价与涨幅反推，源端非带秒快照）**，FXBus 3,577.03／中新经纬 3,577.17／GoldSpotPrice 1-1 09:53 休市最后成交价 3,576.45 与 COMEX 期金 3,588.9—3,596.7 分歧如实并列，与 RSI Monitor UTC 12-30 日收 3,527.05 严格分列；DXY 12-31 尾盘 107.468/+0.44%（FXBus 107.47/+0.46%），10Y 约 5.21%（1999 年来最高年终）；WTI 2 月 80.87/+5.91%、布伦特 3 月 90.33/+7.13%；BTC 01-01 10:40 场外连续快照约 49,270（−3.17%，不标收盘价）；12-31 21:30 初请 18.8 万（预期 19.0 万）、23:30 EIA 天然气 −790 Bcf、12-30 贝克休斯 614 部均已公布。涨绿跌红（黄金、A/H、油、铜涨绿，美股、BTC 跌红）。
- **去重锚点**：以 A 机 12-31 早间版（10:35）为锚点，四板块各 15 条只写其后新增或收官定稿：AI 15（重点 AI coding 与具身：Grok 5 Beta 发布/工程基准/智能体演示/成本评测分述、Qwen Code v0.35.1、Taskling、OpenAI git diff 争议与 Anthropic 集体诉讼、CLI 使用结构与 15 框架横评、River-1-Base、Optimus Gen 3、宇树 G1-D 欧洲试产、Figure 400 台数据飞轮、长隆具身乐园、腾讯新年全员信、Meta AI 官致歉与英伟达封装厂投资）；科技 15（重点苹果/国产安卓/鸿蒙：苹果接受三星 DRAM 涨价 30%、MacBook Pro 停修、Vision Pro 演唱会、微信鸿蒙版破亿、华为新年致辞万亿营收与鸿蒙超 1 亿台、HarmonyOS 7 SDK 升级提示、QQ 鸿蒙 9.3.3、Mate XT SP6、Droidmony、国补退出与华为/OPPO/小米降价、深圳 500 元地补、nova 17 超能版 12100mAh、Galaxy S27 涨价与 High-NA EUV、荣耀阔折叠与速腾 SC1）；金融 15（美股四连跌、A/H 收官、初请 18.8 万、EIA 天然气与贝克休斯、油价、黄金收官与年跌、铜关税与 COMEX 铜、DXY 与在岸/离岸、10Y 5.21%、BTC、三部金融法律与先行赔付、国常会与两会时间、恒大破产与碧桂园暂停偿付、韩国半导体出口与央行上调）；地缘 15（出口管制法生效、特朗普对伊朗表态与伊朗强硬回应、霍尔木兹 262 起事件、加拿大汽车关税 35%、禁止中国汽车法案与中美安排延期、古巴年终讲话、俄乌 1400 人换俘与 420 次违规、IAEA 扎波罗热、民主党掌控国会与弹劾、2027 国际五大看点、FCC 批准 Starcloud、新年贺词、弗吉尼亚网络紧急状态与航空安全法案、中美 1-10 节点、全球风险底图）；七姐妹 7 按「股价驱动优先」只写 12-31 收盘与核心催化；日历 20 行（5 已公布/15 待公布）；特辑 4×4 与正文事件层面完全独立；oracle 三报告同步刷新 layers/watch/subs/probRows 且概率各 100%。跨板块同源事实只在一处主叙。
- **验证结论**（本轮明确要求执行）：`npm run build` 通过（6 分块：`index-BAKQ3Or7.js` / `report-data-LDbGbmRR.js` / `index-CjT05oLO.css` / `glass-engine-CcWJM3kF.js` / `react-vendor-D8aMURDG.js` / `rolldown-runtime-BLXQ4ufn.js`）；Chrome headless `--dump-dom` 三宽 1440/820/390 全 PASS（overflow=0、隐藏溢出=0、脚本错误=0、主体 67、七姐妹 7、日历 20 含 15 待公布、报价 3、特辑 4、oracle 3、6 条状态胶囊条含 19 枚胶囊、行情带 16 项含 8 枚 `em.closed`、时点条 5 胶囊含 focus/settled/closed、theme-night、晚间徽章与 meta「晚间版 · EVENING（元旦假期）」、title 2027-01-01 晚间版、`.evening-status` 4/2/1 列及顶部状态高光线、本期时点条 settled/closed 顶部高光线、A 机 `.reopen-grid` 1440 四列/窄屏单列、A 机统一 legend=1、`.oracle-tbl` fixed、黄金涨绿、无单侧竖条）；数据脚本硬断言与 AST 预检全通过（四板块各 15、七姐妹 7、日历 20、特辑 4×4、oracle 3×4 层概率各 100%、fx 9×9 与 chartData 继承、来源全 https 无占位串、无早间版本标识残留）。
- **A 机需注意**：①下期早间请把 edition 改回 morning + label「早间版 · MORNING」、title/meta 版本行改回早间，焦点卡高光线、时点条收盘高光线与 `.evening-status` 顶部状态高光线均由 `.theme-night` 门控自动隐藏、勿删结构；②**勿回退** A 机 12-31 无门控 `.focus-chip::before`、A 机 12-30「隔夜风向主轴优先四列」、A 机 12-29 五项修订、B 机 12-30 `.evening-status` 顶部高光线与本期时点条顶部高光线及全部既有 UI 基线；③行情带 4 项 8 枚 `em.closed` 为 A/H 与美股 12-31 收官定稿，黄金 12-31 尾盘收官价（非带秒快照）、DXY 12-31 尾盘、BTC 01-01 10:40 为带时点快照；④1 月 1 日休市无新中间价与新收盘，沿用 12-31 官方中间价 6.6988 并如实标注，1-4 复市；⑤现货金收官价、RSI UTC 12-30 日收 3,527.05、COMEX 期货严格分列勿混；⑥**oracle 结构铁律**：reports[].layers[] 必须含 `name`/`desc`/`rows`[{sig,data,meaning}]，换期须同步刷新 layers/watch 否则残留上期快照，probRows/subs/watch 须为四/三/四元组且概率合计 100%；⑦依赖基线 `@ui-sdk 0.1.0-beta.26` 勿降回 beta.13；⑧同步只留今天+昨天（2027-01-01 + 2026-12-31），过期条目已清理；⑨同源变更原地更新不另开版本；⑩本期按明确指令执行了 build 与三宽 QA，下期是否执行以当期指令为准。

---

<!-- 【2027-01-01 清理】A→B 12-30 与 B→A 12-30 过期条目已删除；B 机 12-30 晚间版见 git 历史 bd012f5 / 0890dae。 -->
"""

P.write_text(header + a_section + b_entry, encoding="utf-8")
print("OK: 双机更新同步.md updated")
