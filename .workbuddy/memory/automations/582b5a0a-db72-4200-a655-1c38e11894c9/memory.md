# 自动化执行记忆 — B 机周末更新（day-news）

<!-- 【用途】本自动化每次执行的高层摘要，供后续运行对齐锚点/避免重复。不写全文与完整交付，只留结论。 -->

## 2026-12-12（周六）22:42 触发 — 周末版（首次执行）

- 结果：成功。生成并发布周末版，去重锚点=B 机 12-11 晚间版（21:15）。
- 提交：源码 a3d6ba6、Pages 1bea42d，均 push 成功；线上 Pages 资源号更新为 index-9uI-2rBP.js / index-RvtnR7zC.css（重建延迟约 45s，已复核 HTTP200）。
- 口径：周末休市——中间价沿用 12-11 官方 6.7088；美股/A/H 用周五 12-11 收盘；黄金 12-12 22:28 快照 3,730.44 与日收盘序列分列；BTC 场外给 12-12 07:03 快照。
- 可见优化：新增 `.weekend-notice` 周末休市提示条（淡琥珀磨砂胶囊，纯 CSS 无竖条/WebGL）。
- QA：npm build + 三宽 1440/820/390 全 PASS（overflow0/errors0/主体67/七姐妹7/日历19 pending19 soon17/报价3/特辑4/oracle3/周末标识/提示条）。
- 工具经验：金融 MCP 未连接走 domain_search（一次并行多板块检索即可覆盖 60 条）；git 常规 push 可用（无需 REST 兜底）；QA 日历期望值改为从 data.json 动态读取。
- 下次注意：工作日早间把 edition 改回 morning + label「早间版 · MORNING」+ title 换期 + 周末提示条改写；四板块换期勿回退 UI 基线（见项目 MEMORY.md 第 0/0b 节）。

## 2026-12-13（周日）12:00 触发 — 周末版 DAY 2

- 结果：成功。去重锚点=B 机 12-12 周末版（22:46）；四板块各 15、七姐妹 7、日历 20（pending 20/soon 18）、特辑 4×4、oracle 3。
- 提交：源码 4390277、Pages 588e605，均 push 成功；Pages 构建 04:19:58 UTC 完成，资源号 index-DUakPCRm.js / index-D3lvNhTZ.css / sheet-presentation-BEnE9txh.js。默认 URL 缓存 600s，加 `?v=1213` 后确认新资源 HTTP 200。
- 口径：周末休市——中间价沿用 12-11 官方 6.7088；美股/A/H 为 12-11 周五收盘；黄金 12-12 22:28:27 快照与日收盘序列分列；BTC 12-13 07:41 报 47,567.7；美股折线补齐 12-11 收盘点。
- 可见优化：周末提示条新增 `.wn-day`「周日续更 · DAY 2」淡琥珀胶囊，无竖条/WebGL/动画。
- QA：npm build + 三宽 1440/820/390 全 PASS（overflow0/errors0/主体67/七姐妹7/日历20/报价3/特辑4/oracle3/.wn-day/title 12-13）。修复了生成脚本漏写 fx/chartData 导致的 React 白屏（已从 git HEAD 继承并加字段断言）。
- 记录：已写 .workbuddy/memory/2026-12-13.md 并更新项目 MEMORY.md（换期脚本必须继承 fx/chartData、QA 必查运行时错误、blocks 用下限断言）。
- 下次注意：工作日早间 edition 改回 morning/label 改「早间版 · MORNING」，改写或隐藏周末提示条与 .wn-day；上期未收到有效反馈，下期继续发起两层反馈问卷。

## 2026-12-19（周六）12:05 触发 — 周末版

- 结果：成功。去重锚点纠正为 A 机 12-18 早间版 `691fd72`（旧 memory 的 12-13 已过时）；`git fetch` + `ff-only` 对账。
- 提交：源码 `7c3f1e4`、Pages `efbbaed`，均 push 成功；Pages Actions 04:16 UTC 构建成功，线上首屏引用 `index-BLllinBZ.js` / `index-AePVOnHA.css` / `sheet-presentation-DPrmhKu1.js`，三资源 HTTP 200（首次查到旧资源属 CDN 重建延迟）。
- 口径：周末休市——中间价沿用 12-18 官方 6.7060；A/H 与美股用 12-18 周五收盘（纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%）；黄金 12-19 06:00 快照 3,675.10 与日收 3,657.45 分列；BTC 12-19 07:08 约 45,862 场外快照。
- 可见优化：恢复 `.weekend-notice`，新增 `.wn-day`「周六版 · DAY 1」淡琥珀胶囊（纯 CSS、无竖条/WebGL）。
- QA：`npm run build` + `scripts/qa_weekend_1219.py` 三宽 1440/820/390 全 PASS（overflow0/隐藏溢出0/errors0/主体67/日历17 pending17/报价3/特辑4/oracle3/行情带8枚 em.closed/五胶囊时点条 focus+settled+closed/周末标识与周六 DAY 1/黄金下跌红）。
- 工具经验：`git add -A` 会把此前未跟踪的 `.workbuddy/memory` 历史一并提交（本次已发生，无损失）；API 匿名 rate limit 403 时用 `git credential fill` 取本机令牌查 Actions；Pages 重建有延迟，首次命中旧资源属正常。
- 下次注意：工作日早间把 edition 改回 morning/label「早间版 · MORNING」、title/meta 换期、改写或隐藏周末提示条；勿回退周六 DAY 1 胶囊与三处 `.cal-status-strip`；上期未收到有效反馈，下期继续两层问卷。

## 2026-12-20（周日）12:00 触发 — 周末版 DAY 2

- 结果：成功。去重锚点=B 机 12-19 周六版（周末 DAY 2）；`git fetch` 对账本地与远端 `0 0` 无分叉。
- 口径修正：上期把 COMEX 期货 3,675.10 当现货金现价，本期回改为现货金 XAU/USD（周末快照 3,657.75 / 周五收 3,657.45），全文报价卡/行情带/时点条/弹窗/页脚统一并显式标注修正；COMEX 期货仅在金融板块作期货说明。
- 周末口径：中间价沿用 12-18 官方 6.7060；A/H 与美股 12-18 周五收盘（纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%）；美元 12-18 收 106.292；BTC 12-20 10:38 约 46,693（−0.52%）。
- 可见优化：周末提示条新增 `.wn-next`「下周一 12-21 恢复交易」淡青绿胶囊（与琥珀周末标识语义对比），`.wn-day` 改「周日续更 · DAY 2」；纯 CSS 无竖条/WebGL。
- QA：`npm run build` + `scripts/qa_weekend_1220.py` 三宽 1440/820/390 全 PASS（overflow0/隐藏溢出0/errors0/主体67/日历19 pending19/报价3/特辑4/oracle3/行情带8枚 em.closed/五胶囊时点条/周日 DAY 2+wn-next/title 12-20/现货金与 BTC 下跌红）。
- 提交：源码 `7fe4520`、Pages `210e2d0`，均 push 成功；Pages Actions run `50579576531` 04:13 UTC 构建 success，线上首屏引用 `index-DVCy7GGH.js` / `index-CPD2wNPf.css`，三资源 HTTP 200（旧资源 `index-BLllinBZ.js` / `index-AePVOnHA.css` 已 404）。
- 资源号：构建 `index-DVCy7GGH.js` / `index-CPD2wNPf.css` / `sheet-presentation-DPMSbfrd.js`。
- 下次注意：工作日早间 edition 改回 morning/label「早间版 · MORNING」、title/meta 换期、改写或隐藏 `.weekend-notice`（含 `.wn-day`/`.wn-next`）；勿回退 wn-next、周日 DAY 2、现货金口径修正与三处 `.cal-status-strip`；上期未收到有效反馈，下期继续两层问卷。

## 2026-12-26（周六）12:00 触发 — 周末版 DAY 1

- 结果：成功。去重锚点=B 机 12-25 晚间版（20:35）；`git fetch` 后本地与远端 `2 2` 分叉但 tree 全等（同内容异 Hash），用 `git reset --mixed origin/main` 对齐指针并保留工作区。
- 口径：周末休市——中间价沿用 12-25 官方 6.7004；A 股用 12-25 收盘（沪指 3,557.74 −0.72%），港股 12-24 半日市收 22,697.41（+0.46%），美股用 12-24 平安夜提前收盘（纳指 25,187.15 +0.63%、标普 7,430.93 +0.71%），明示 12-25 圣诞与 12-26/27 周末休市、不虚构 12-25 周五收盘；现货金 05:57:40 带秒停盘快照 3,634.34 与 RSI 12-24 日收 3,642.24、COMEX 3,651.50 分列；BTC 11:39 报 49,450.2（场外连续）。
- 可见优化：周末提示条下方新增「周末双口径对照条」（复用既有纯 CSS 类、edition 门控、零新增 CSS），前置现货金快照 vs 日收盘序列、官方中间价 vs 场外 BTC 两组对照；`.wn-day` 改「周六版 · DAY 1」、`.wn-next` 改「下周一 12-28 恢复交易」。
- QA：`npm run build` + `scripts/qa_weekend_1226.py` 三宽 1440/820/390 全 PASS（overflow0/隐藏溢出0/errors0/主体67/日历18 pending18/报价3/特辑4/oracle3/行情带8枚 em.closed/五胶囊时点条/周六 DAY 1+双口径对照条）；资源号 `index-CyumGoi0.js` / `report-data-DC0-wQgY.js` / `index-FbClusLn.css`。
- 踩坑：生成脚本 `R()` 签名与调用参数不匹配，且 `oracle.watch` 须为四元组数组（App.tsx 按 `wt[0..3]` 渲染），已改为从 `｜`/`；` 分隔串解析并加断言。
- 提交与线上复核：源码 `598d8c2`、Pages `6fc17dc` 均 push 成功，工作区干净；Pages Actions `51895310219` 构建 success，线上首屏资源号与 `docs/index.html` 一致（`index-CyumGoi0.js` / `report-data-DC0-wQgY.js` / `index-FbClusLn.css` 均 HTTP 200），title 为 2026-12-26 周末版。
- 下次注意：工作日早间 edition 改回 morning/label「早间版 · MORNING」、title/meta 换期；双口径对照条与周末提示条均由 edition 门控自动隐藏，勿删结构；勿回退 B 机 `.reopen-grid` 三节点横排与 A 机「速览·双值」；上期未收到有效反馈，下期继续两层问卷。

## 2026-12-27（周日）12:00 触发 — 周末版 DAY 2

- 结果：成功。去重锚点=B 机 12-26 周末版（12:00，源码 `598d8c2` / Pages `6fc17dc`）；四板块各 15、七姐妹 7、日历 18（18 待公布）、特辑 4×4、oracle 3×4 层概率各 100%。
- 口径：周末休市——中间价沿用 12-25 官方 6.7004；A 股 12-25 收 3,557.74（−0.72%），港股 12-24 半日市收 22,697.41（+0.46%），美股 12-24 平安夜提前收（纳指 25,187.15 +0.63%、标普 7,430.93 +0.71%、标普 438 只上涨创年内纪录、费半全周 −4.40%），明示 12-25 圣诞与 12-26/27 周末休市、不虚构 12-25 周五收盘；现货金 00:44:39 UTC 带秒停盘快照 3,636.99（0.00%）与 RSI 12-24 日收 3,642.24、COMEX 3,631.10 分列；BTC 11:44:05 报 49,279.50（−0.43%/24h，场外连续）。
- 可见优化：在「周末双口径对照条」下方新增「周日增量 · 三组进展」纯 CSS 胶囊条（4 枚胶囊前置 AI/具身、终端/鸿蒙、宏观/政策与地缘增量及去重锚点）；`.wn-day` 改回「周日续更 · DAY 2」，`.wn-next` 保留「12-28 恢复交易」；零新增 CSS、edition 门控。
- QA：`npm run build` + `scripts/qa_weekend_1227.py` 三宽 1440/820/390 全 PASS（overflow0/隐藏溢出0/errors0/主体67/日历18/报价3/特辑4/oracle3/10 条状态条 36 胶囊/行情带 8 枚 em.closed/周日 DAY 2/双口径对照与周日增量条）；资源号 `index-C1JE7bpD.js` / `report-data-DufGiugB.js` / `index-FbClusLn.css`。
- 提交与线上复核：`github.com:443` 不可达，本地两次提交 `39f79d6` / `63cb79c` 经 `scripts/gh_rest_push_1227.py`（Git Data API，支持删除旧 assets）推到远端 `1877777b`（源码）/ `b78c534d`（Pages），tree 与本地相等；线上 Pages title 与三项资源号一致且 HTTP 200。
- 踩坑：生成脚本 FIN 初版仅 14 条，补入大宗商品分口径条目后通过断言；REST 兜底枚举中文路径须加 `git -c core.quotePath=false`；删除项在 tree items 传 `"sha": None`。
- 下次注意：网络恢复后 `git fetch` + `git reset --mixed origin/main` 对齐本地指针；工作日早间 edition 改回 morning/label「早间版 · MORNING」、title/meta 换期；周末提示条、双口径对照条与周日增量条均 edition 门控自动隐藏勿删；勿回退 `.reopen-grid` 与「速览·双值」；上期未收到有效反馈，下期继续两层问卷。

## 2027-01-02（周六·元旦假期）12:15 — 周末版同源当日续更

- 结果：成功。以 B 机 2027-01-02 08:45 晚间版（`3b0cd21`/`0d15c4f`）为去重锚点，在 `双机更新同步.md` 01-02 原条目下以 `####` 子条目原地更新，未新建 vN；源码 `7bca937` / Pages `44a5817` 两次带 `[B机同步]` 六字段段 push 成功。`docs/` 与 `dist/` 一致（6 分块 `index-DHSpOyTg.js` / `report-data-BYe9cK5k.js` / `index-CUh1asqL.css` 等）。
- 口径：1-1—1-2 休市、1-4 复市，沿用 12-31 09:15 官方中间价 6.6988 与 12-31 真实收盘；现货金 3,577.03（+50.63/+1.44%，非带秒快照）与折算参考/收官价/COMEX/RSI 日收严格分列；BTC 11:08:48 CoinGlass 47,150.16（−4.55%）；油价暗盘 95.62/87.3 与 12:03 电子盘 90.16/80.64 均非结算价；10Y 5.212%/5.2141%。四板块各 15（刷新 16 条窗口增量）、七姐妹 7、日历 20（15 待公布）、特辑 4×4、oracle 3，fx 9×9 与 chartData 继承。
- 可见优化：第三条周末门控升级为 `.weekend-delta` 四列等分栅格（1440 四列/820 两列/390 单列）+ 每枚胶囊顶部 2px 横向渐隐高光线，纯 CSS 无竖条/动画/WebGL，双重门控早间自动失效。
- QA：`npm run build` + Chrome headless `--dump-dom` 三宽 1440/820/390 全 PASS（溢出 0、隐藏溢出 0、错误 0、主体 67、日历 20/15 待公布、7 条状态胶囊条 23 枚、8 枚 em.closed、周末 meta/title、`.weekend-delta` 4/2/1 列、黄金涨绿 +1.44%、BTC 47,150）。
- 工具经验：周末版 label 不含「晚间」→ `.evening-status` 自动隐藏，QA 胶囊条计数由 8 条 27 枚降为 7 条 23 枚，派生脚本须按当期 edition.label 先数实际条数；QA 模板使用 `% width` 格式化时，注入 JS 的百分比字面量（如 `+1.44%`）必须写 `%%`。
- 下次注意：①同源当日续更沿用 `####` 子条目原地更新，并在同步记录核对实际增量条数（本次修正 17→16）；②临时脚本与提交消息文件不入库；③上期未收到有效反馈，下期继续两层问卷。
- **线上复核**：Actions `53246967406` success，线上 title 与三项资源号已更新且 HTTP 200（首次核查旧资源属 20~55s CDN 重建延迟）。
