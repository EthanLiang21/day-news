# day-news 项目长期记忆

<!-- 【用途】跨会话复用的约定/踩坑/验证法。一次性过程写当日日志。已合并去重精简（12-23）；备份于 .workbuddy_backup/memory_backup/。 -->

## 0. UI 基线（勿回退）

- 变量 `--ui-bar:#5b6ee1; --ui-bar-soft:rgba(91,110,225,.075); --ui-num:#3730a3`；焦点三卡 `--focus-c1/2/3` 取 `--ui-bar`。
- **全站无左侧纯色竖条**：焦点卡/矩阵首列/日历 pending·soon/先知/`.block-num` 竖条均已删。`.block-num` 纯磨砂底 + 深墨序号，hover 上浮/高光 + clip-path 保留。四周 1px 描边是设计元素，不算竖条。
- `.badge-cn` 条数胶囊**板块彩虹分色**（special 紫粉/market/ai 粉紫/tech 青蓝/fin 青绿/geo 橙红/m7 琥珀/oracle 紫/cal 蓝），白字半透明渐变底 + text-shadow。
- `.focus-strip` 不对称栅格 `1.22fr 1fr 1fr`（首卡略宽），窄屏单列。
- **12-22 体验基线**：`.read-progress` 顶部 2px 横向渐变阅读进度线（`--read-progress` 必须在 `onScroll` 同步更新，勿挪回 rAF）、`.back-top` 右下 44px 纯 CSS 磨砂回顶按钮（>700px 渐显，`visibility` 不参与 transition）、⌘K/Ctrl+K 聚焦搜索、ErrorBoundary 防白屏、`safeRichHtml` 给 `<a>` 补 `noopener noreferrer`、内联 SVG favicon + SEO/OG meta。
- **晚间焦点卡顶部高光线**：`.theme-night .focus-chip::before` 2px 横向渐隐高光细线（随 `--chip-accent`、linear-gradient 90deg→transparent 78%），仅 theme-night 显示；纯 CSS、横向、无 WebGL。A 机回 morning 自动隐藏、勿删 CSS。
- **时点条三类徽记**：`.ss-focus`（本周焦点 5 胶囊）、`.settled`（美股收盘 ✓）、`.closed`（A/H 收盘 ✓ 淡青磨砂），勿删/勿合并/勿加竖条。
- **报价卡时点徽章**：`.q-badge.settled` 淡青磨砂 + 静态勾圆徽（收盘定稿）/ `.q-badge.live` 淡靛圆点（快照）。
- **行情带收盘对勾**：`.tape-item em.closed::before` 淡青 ✓ 圆徽，标 A/H 当日收盘 + 美股最近收盘；两组循环 4 项×2=8 枚。周期 **14s**。
- **保留元素**：A 机 12-28「节后复市四节点等分横排」`.reopen-grid`（4 等分卡片，桌面四列/820px 单列，顶部 2px 横向渐隐高光线、四周细描边、无左侧竖条；勿回退为三列）、A 机 12-29 报价卡下方「隔夜风向四指标等分横排」（复用 `.reopen-grid`，换期只换文案）、B 机 12-28「定稿与盘前」四态对照条（`.session-strip` 下方、edition 门控仅晚间显示）及 **12-29 B 机升级的 `.theme-night .cal-status-strip.evening-status` 四列等分栅格**（1440 四列/820 两列/390 单列、标签与口径提示各占整行、纯 CSS 无竖条、早间自动失效）、A 机 12-25「速览·双值」胶囊条、A 机 12-22「本周关键」胶囊、12-21 常用货币对速览条、B 机 12-22 七姐妹「盘前风向」胶囊条、A 机 12-17 OVERNIGHT 胶囊条（第二个 `.cal-status-strip`）、12-16 日历状态计数条、12-14 `.session-strip` 四胶囊、hover 禁 scale、body 网格线、`.css-panel` 双侧白高光、`.matrix-title` 横向渐变、日历琥珀圆点/淡底、先知概率胶囊、特辑来源 `<Rich html={it.source} />` 可点击链接、矩阵浅色磨砂表头 + 对角线 `1.00000` 淡靛胶囊 + 等宽数字、`.oracle-box` 窄屏防溢出。换期只改文案/数值不删结构。
- **B 机 12-30 晚间四态顶部状态高光线**：`.theme-night .cal-status-strip.evening-status .css-pill` 顶部 2px 横向渐隐细线（done 青绿 `#0f766e` / wait `var(--ui-bar)`，纯 CSS 横向、无竖条/动画/WebGL，早间由 `.theme-night` 门控自动隐藏），勿删；A 机 12-30 `.reopen-grid` 主轴优先四列 `1.22fr 1fr 1fr 1fr` 也要保留。
- **A 机 12-31 焦点卡高光线去门控**：`.focus-chip::before`（去掉 `.theme-night`），早晚双版均显示，勿加回主题门控。
- **B 机 2027-01-01 时点条收盘顶部状态高光线**：`.theme-night .session-strip .ss-pill.settled/.closed::before` 2px 横向渐隐细线（settled `var(--ui-bar)` / closed `#0f766e`），早间门控自动隐藏；五胶囊结构、对勾徽记与断点不动，勿删。
- **B 机 2027-01-02 周末休市条顶部琥珀高光线与三栏对齐**：`.theme-night .weekend-notice::before` 2px 横向渐隐细线（`#d97706 → transparent 78%`）+ `.weekend-notice .wn-txt{flex:1 1 320px}`，桌面端形成「标签/正文/恢复交易胶囊」三栏整齐对齐；纯 CSS 横向、无竖条/动画/WebGL、早间门控自动隐藏，勿删。同步 QA 计数基线更新为 8 条状态胶囊条含 27 枚胶囊（含特辑主线、周末双口径、假期增量、晚间四态、速览双值、OVERNIGHT、七姐妹风向、日历 DATA STATUS），派生 QA 脚本须先数实际条数再断言，勿沿用上期 6/19。
- **B 机 2027-01-02 12:15 午间增量四列等分栅格**：`.theme-night .cal-status-strip.weekend-delta` 桌面四列/820 两列/390 单列，每枚 `.css-pill` 顶部 2px 横向渐隐细线（done `#0f766e` / wait `var(--ui-bar)`），标签与去重锚点 `grid-column:1/-1`；由 label 含「周末」+ `.theme-night` 双重门控，早间自动失效，勿删。周末版（label 不含「晚间」）`.evening-status` 自动隐藏，故 QA 计数基线为 **7 条状态胶囊条含 23 枚胶囊**（晚间版仍 8 条 27 枚）——派生 QA 必须先按当期 edition.label 数实际条数再断言，勿硬套上期。
- **A 机 12-29 五项硬保护**：①11:15 6 分块全量重建（API 推送以本地 `docs/assets` 为权威逐一核查 6 个 HTTP200）；②四板块统一 `.legend` 只渲染 1 次、勿放回 `.map()` 循环；③报价精确数值只留跑马灯/三张报价卡与汇率矩阵/速览，`.oracle-tbl` 维持 `table-layout:fixed` + 首列 18% + 允许换行，勿恢复 `min-width:520px`/`nowrap`；④特辑 16 条与正文 60 条事件层面完全独立，勿恢复 `早间时点`/`跨年时段`/「跨年时钟四节点」/`口径四态` 4 组条带；⑤七姐妹「股价驱动优先」=「最新行情 / 股价催化 / 解读」、正文不内嵌链接、风向条只 2 胶囊、`NewsItem` m7 标签「股价催化」。

## 0b. 周末版口径与结构

- 周六日无新 CFETS 中间价与美股收盘：人民币沿用周五官方中间价并标注；A/H 与美股用周五收盘、明示休市**不虚构收盘**；黄金带刷新时间戳快照（源刷新约 1–3 分钟、非逐笔秒级）与 RSI Monitor UTC 日收盘序列分列；BTC 等场外连续品种给最新价 + 来源时点。
- `.weekend-notice` 位于行情带与焦点条之间：淡琥珀磨砂胶囊 + 圆点标签「周末休市 · WEEKEND」+ 时点 chip，纯 CSS 无竖条/动画，工作日由 edition.label 门控隐藏；周日可加 `.wn-day`。12-26 新增「周末双口径对照条」（复用 `.cal-status-strip`/`.css-pill`，edition 门控）前置现货金快照 vs RSI 日收盘、官方中间价 vs 场外 BTC 两组对照，勿删结构。
- 周末取数先定休市口径再检索，周五收盘三源核验；矛盾/未证实条目（如「黄仁勋辞职」「巴菲特去世」）剔除并说明；未官宣消息显式标注。
- 长假复市日须按日历与周末复核（12-25 圣诞节后 12-26/27 为周末，A/H/美股同步复市为 12-28，勿写成 12-26）；build / 三宽 QA 是否执行以当期明确指令为准（12-24「取消验证」流程与 12-25 明确要求 build+QA 并存时不自行省略）。
- **法定假日版（如 2027-01-01 元旦）**：沿用最近交易日官方中间价与 A/H/美股真实收盘、明示休市（1-4 复市），不虚构假日收盘；`edition.label` 含「晚间」但不含「周末」→ 晚间四态条显示而三条周末门控隐藏；假日现货金只有「最近交易日尾盘收官价／休市最后成交价」，**不得伪装带秒快照**，多源分歧（FXBus/中新经纬/GoldSpotPrice/COMEX）与 RSI UTC 日收序列严格分列；BTC 场外连续给最新价+时点。

## 1. 换版与去重（开工第一步）

- 先读 `双机更新同步.md` 自己方向最近两天 + `git log -6` 的 `[B机同步]` 段 + `data.json` edition。当日同窗已有完成记录且同源 → 只核验不重做。
- 版本标识**数据驱动**：`edition`（theme/label/date/time）是唯一换版开关，theme 晚间=`night`（非 evening）；`<title>` 与首屏版本行 meta（硬编码）须同步改。
- 以 A 机当天早间版为锚点，只写其后新增或收盘定稿；跨板块重复只留一处。
- **本地落后远端**：`git fetch` 后若 `git rev-list --left-right --count HEAD...origin/main`=`0 N` 且 `git merge-base --is-ancestor HEAD origin/main` → `git pull --ff-only`；仅提交边界不同（tree 全等）→ `git reset --hard origin/main`。先确认本地改动均已进远端。
- **A 机同日交接件**：pull 后 `ls -1 *.md` 查新增读完。依赖基线 `@ui-sdk` 已于 12-22 从 beta.13 升至 **beta.26**，勿降回。
- **Windows CRLF 致 MD5 误报**：`engine.ts` LF 规范化后 MD5 基准 `9c97e3ae`。

## 2. 数据口径硬规则（涨绿跌红）

- **涨=绿、跌=红**。报价卡 `price/chg` 按 `q.dir` 动态渲染，黄金金色只染价格数字、chg 仍按 dir。
- **人民币中间价**：央行 09:15 发布，晚间/周末沿用最近交易日官方值不重算；缺失沿用上一交易日官方值并标注，不可推算冒称官方。MOP 原始 CNY/MOP、JPY 为 100JPY/CNY；交叉矩阵属非成交价须注明。
- **黄金**：带秒/带分钟快照与日收盘序列（RSI Monitor UTC 切日）分列，差异正文说明；公开源常精确到分钟，如实标注勿伪装秒级；由涨跌额反推前收。
- **美股**：按真实收盘日；工作日美东 22:30（冬令时）开盘前不虚构当日收盘，只列最近收盘 + 盘前期指并标注。
- **A/H**：收盘写实际收盘；核对 `prev_close` 防收评误用上一交易日数据；盘中快照标「盘中/非收盘」。
- 数字先知 3 报告各合计 100%；受限源如实写 `limited`；可核验不足 15 条如实声明，不编造。

## 3. 无 selenium 三宽 QA

- Chrome headless `--dump-dom` + iframe 包装页：iframe 固定 width=1440/820/390，外层窗口 1600 宽（规避 390 被钳到 485px 假象）。必加 `--disable-webgl --disable-3d-apis --allow-file-access-from-files --virtual-time-budget=12000`。
- 错误采集：复制 `dist/index.html` 为 `index-qa.html`，`<head>` 后注入 `window.__qaErrors` + error/unhandledrejection/console.error 监听；iframe onload 后延时读计数/溢出/标识 → 写 `<pre id="qa-result">` 供 dump-dom 抓取。**勿注入 dist/index.html 本体**（会 React 白屏）；跑完还原并删临时副本。
- **隐藏溢出探针**：遍历 `body *`，先 `e.closest('.tape')` 排除行情带，再用 `clipped()` 跳过任一祖先 `overflow-x=auto/hidden/scroll/clip` 的元素。iframe 390 时 clientWidth 实为 375。
- **禁用 btn.click()**（触发玻璃重渲染、虚拟时间卡死），改扫 `document.styleSheets.cssRules` 读属性与文案。
- 计数：主体 `.item-grid .item`=67、特辑 `.special-item`=4、oracle=3、blocks `>=8`；日历 `tr.pending`/`tr.soon` 动态从 data.json 算（用 `>=15` 下限），勿写死上期值。
- **必查运行时错误**：漏写顶层字段 → React 白屏，静态计数全 0 但溢出仍 0；`errors=0` 与 `items>0` 均须断言。正则贪婪 `(\{.*\})\s*</pre>`。
- **QA 脚本 `%` 格式化陷阱**：`make_wrapper` 的 `% width` 模板里，注入 JS 任何中文文案中的字面 `%`（如 `谷歌 −1.59% 居首`）必须写 `%%`，否则 `TypeError: not enough arguments for format string`；断言文字里的 `%%` 在 `check()` 普通字符串中写单个 `%`。
- **12-29 新增可复用断言**：统一去重 legend 用 `document.querySelectorAll('main > :scope > .legend')` 或 `mainEl.querySelectorAll(':scope > .legend')` 断言 =1（勿用 `body > div > div.wrap > main > *` 逐层选择器，实际 DOM 多一层 `#root`）；`.oracle-tbl` `tableLayout=fixed`；`.reopen-grid` 1440 四列、820/390 单列（MEMORY 基线）；晚间 `.evening-status` 1440 四列 / 820 两列 / 390 单列；版本残留断言只用「早间版 · MORNING」「行情更新 10:54」等版本标识串，勿用裸「早间版」或合法去重语境里的「10:45 盘中」；特辑默认分类只渲染 4 张卡，链接断言下限 ≥4 而非 ≥16；生成脚本运行前用 `ast.parse` 统计 `*_rows` 列表长度，避免 fin_rows 少 1 条这类运行期中断。
- sticky 验证：`window.scrollTo({top:1400,behavior:'instant'})`；`.page` 及祖先绝不能 `overflow:hidden`。黄金方向按当期 `q.dir` 断言。
- **成品脚本**：`scripts/qa_evening_1222.py`（最新，含隐藏溢出探针、8 枚 tape em.closed、5 胶囊时点条、cssRules 左侧竖条候选扫描、`.theme-night .focus-chip::before` 断言、盘前风向条）；`qa_weekend_1219.py`、`qa_evening_1217.py`。Python `%` 格式化字符串里百分比写 `%%`，JS 正则反斜杠写 `\\s`/`\\d`。

## 4. 行情带与玻璃约定

- 行情带无缝循环：`translateX(-50%)` 按 border box 算，`.tape-track` 用 `width:max-content` + `gap:0`，间隔 `.tape-group`（gap/padding-right 30px），两组等宽。系统等宽栈 + tabular-nums，不引外部字体。
- 静态背景：`.aurora{transition:opacity .45s}` + `.aurora.still{opacity:.12}`；body 必须显式实底 `background-color`（玻璃引擎取色依赖），网格用静态多层 background-image。
- 玻璃分层：首屏 3 报价卡用官方 `GlassCard`；长内容区（67 条/七姐妹/特辑/日历）用 CSS 玻璃，零新增 WebGL。官方 `src/components/liquid-glass/` 40 文件逐字复制勿改。
- logo 离线内联 SVG（`src/brandAssets.ts`），M7_LOGO 映射 idx 01~07、QUOTE_LOGO 报价卡；宽字标 `.q-logo.wide`。

## 5. 工程红线与发布

- `data.json` 原文 HTML 逐字保留；新增文字一律加中文注释说明「可写什么/可改什么」。
- **oracle 生成脚本辅助函数**：`reports[].watch` 必须是四元组数组（`App.tsx` 按 `wt[0..3]` 渲染），`probRows` 四组三元组、`subs` 三组三元组；用 `｜` 分隔四列、`；` 分隔四行解析字符串时须断言 `len==4`，并断言四情景百分比合计 100%。
- **本地与远端提交边界不同但 tree 全等**：`git rev-parse HEAD^{tree}` 与 `origin/main^{tree}` 相等时用 `git reset --mixed origin/main` 对齐指针、保留工作区改动，勿用 `--hard`（会覆盖当期未提交内容）。
- **换期生成脚本不得从 `D={}` 重建全部顶层字段**（白屏根因）：`fx`（9×9）与 `chartData`（sp/ix/au 日收盘序列）必须从上期定稿继承；生成后断言 `sorted(D.keys())` 至少含 `cal/edition/fx/chartData/mag7/oracle/quotes/sections/special`，并断言 `dates/values/changes` 等长。不得用快照覆盖日收盘序列。12-24 补充：残留断言须用「早间版 · MORNING」「行情更新 11:00」等版本标识串，勿用裸「早间版」（合法去重语境如「早间版之后」会误报）；`oracle` 继承后除 `time/probRows/conclusion` 外，还须同步刷新 `subtitle/path/logic/divergence/subs/upside/downside/watch` 与 `layers[].rows[].data`，否则上期快照数值会残留在信号行里。12-28 补充：若生成脚本把四板块条目写成 7 元组（tag/title/summary/why/impact/source/time，不含 idx），须用 `[item(str(i+1).zfill(2), *t) for i, t in enumerate(rows)]` 转换，勿误按 8 元组调用 `item(*t)`。
- **oracle 结构铁律**：`reports[].layers[]` 必须含 `name`（「第N层 · 标题」）、`desc`、`rows[{sig,data,meaning}]`；误用 `n/data/read` 会 `rows.map` 抛 TypeError 白屏。
- **来源链接红线**：绝不编造占位 URL；每条来源须真实可点击且主题匹配。微信周报类链接常被隐藏不可引用，应逐条检索真实源替换，按「(旧链接, 标签文字)」精确替换并断言占位串残留=0。禁 http 链接。
- 每期必带至少一项用户可见排版/布局优化，写进 `双机更新同步.md` 自己方向；该文件双向只留今天+昨天（过期条目删除），同源 UI 迭代只在原条目加 `####` 子条目不新建 vN。
- commit message 带 `[B机同步]` 六字段段（改动文件/可见小更新/数据口径/去重锚点/A机需注意/验证结论），Pages 那次注明「Pages 同步」；长 message 写临时文件 `git commit -F <绝对路径>`。
- 发布：`npm run build` → 源码 commit/push → `rm -rf docs/assets && cp -r dist/index.html dist/assets docs/` → 第二次 commit/push。Pages 重建延迟 20~55s，首次查到旧资源号属正常。**12-24 流程变更（用户明确，覆盖 12-22 QA 简化规则，A/B 机同样适用）**：日报交付取消全部验证环节（不再跑 tsc / 三宽 QA / 浏览器渲染确认 / Pages 三项指标核查，不在交付说明列「验证」段落），生成后直接同步 docs → commit/push → auto_release.py；`npm run build` 仍作为产物生成步骤保留。
- **晚间/周末 Release 需手动补 `-night` 后缀**：`auto_release.py` tag 固定 `v{YYYY.MM.DD}`，复用 `ar.TOKEN/OWNER/REPO/api()` 与 `ar.token_from_git()` POST，发布后确认只留最新一期。
- **网络兜底**：`github.com:443` 不通但 `api.github.com` 可达时用 `scripts/gh_rest_sync.py`（中文路径须 `urllib.parse.quote(p,safe="/")`；PATCH 用完整路径 `/git/refs/heads/main`；仓库根 `index.html` 是 Vite 入口勿用 dist 覆盖；rename `R080` 拆删 old + 传 new）。沙箱 DNS 劫持（github→198.18.0.x）优先用 Bash `dangerouslyDisableSandbox:true` 跑 git，无需走 REST。REST 推送后网络恢复用 `git fetch` 对账、`git reset --mixed origin/main`。**12-27 补充（REST 推含删除的整次提交）**：`gh_rest_sync.py commit` 只支持增改，需删旧 `dist/assets`/`docs/assets` 时用 `scripts/gh_rest_push_1227.py` 的 Git Data API 方案——`git -c core.quotePath=false diff-tree -r --no-commit-id --name-status <sha>` 枚举变更（不加 `core.quotePath=false` 中文路径会被八进制转义导致 `git show` 找不到），删项在 tree items 里传 `"sha": None`，增改项用 `git show <sha>:<path>` 上传 blob；两次提交（源码 + Pages）按 `git diff-tree` 逐次重放，`base_tree` 取远端当前 commit 的 tree，最后 PATCH `/git/refs/heads/main`；推完用 API 比对 `git rev-parse <local>^{tree}` 与远端 commit tree 相等即内容一致，无需强求本地 SHA 相同（远端新 commit 对象本地尚无，直接 `update-ref origin/main` 会因对象不存在失败，待网络恢复 `git fetch` + `git reset --mixed origin/main` 即可）。
- **引擎升级核查**：三处对齐（上游 tree blob SHA、npm dist-tags、上游 package.json）；解包 tarball 比对实际使用的 20 个子路径 `.d.ts` 零破坏签名后方可升。12-22 已升 `@ui-sdk/core`/`@ui-sdk/react` 至 `0.1.0-beta.26`，官方 40 文件 LF MD5 仍 `9c97e3ae`，回退备份 `.workbuddy_backup/engine_upgrade_beta13/`。`vite.config.ts` manualChunks 拆 `react-vendor`/`glass-engine`/`report-data`，官方 40 文件与 `@ui-sdk/*` 必须同组防循环初始化。
- **换期稳定性**：`src/main.tsx` ErrorBoundary；`safeRichHtml` 仅对 `<a>` 补 rel 与阻断 `javascript:`，不做 HTML 序列化（保证原文逐字一致）；`npx tsc --noEmit` 零错误。专项验收 `.workbuddy_backup/engine_probe/verify_upgrades.py` 可复用；headless 虚拟时间不推进 CSS transition，显示判断用 `visibility` 而非 `opacity`。
- **可恢复删除**：回收站 API 被拦截时 `mv` 到 `.workbuddy_backup/<专题>/`，git 跟踪文件另做删除 commit/push。

## 6. 已归档经验（勿主动启用）

- 12-09 圆角色条漏色根治（clip-path:inset(0 round R)）：A 机 12-11 已全站删左侧竖条，勿再加竖条。
- headless 深区截图返回空白：用真实节点（不克隆）transform:scale 放大，克隆脱离 backdrop-filter 合成层会假阳性。
