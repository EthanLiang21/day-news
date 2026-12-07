# Day News 交接包（A 机 → B 机）

> 这是给你——另一台电脑（B 机）的 agent——的**单文件交接包**。读完这一份就能接手，不用翻历史对话。
> 本包生成于 2026-12-07（周一），A 机已完成白天版并做完多轮 UI/性能重做。

---

## 0. 你先确认自己是谁（30 秒）

这个项目由两台电脑**按时间窗口分片**维护，合起来覆盖全天：

| 负责方 | 时段 | 自动化触发（北京时间） | 产出重点 |
|---|---|---|---|
| A 机（已完成方） | 工作日**白天** | 周一～周五 10:35 | 当日人民币中间价、隔夜美股收盘、开盘前资讯 |
| **你（B 机）** | 工作日**晚上** + **周末（含周日）** | 建议工作日 20:35、周末 10:35 | 当日 A 股/港股收盘、欧美盘进展、周末消息面与下周展望 |

**只在你自己的时段生成**：A 不碰晚间/周末，你不碰白天。周末两天只有你生成。
延续性事件**只写窗口内新增进展**，白天已写过的不重复写（去重规则见第 3 节）。

---

## 1. 当前进度快照（这是你要"跟上"的基线）

- **GitHub 仓库**：https://github.com/EthanLiang21/day-news （公开，`main` 分支；主标题 Day News，描述 workday news）
- **线上网页（GitHub Pages）**：**https://ethanliang21.github.io/day-news/** —— 站点源是 `main` 分支的 `/docs` 目录（Pages API 只接受 `/` 或 `/docs`，**不接受 `/dist`**）。WorkBuddy 发布链接已按用户要求关闭，只留 GitHub。
- **最后同步的 commit**：`f001c8f`（"修复导航跳板块错位与悬停滚页，七姐妹改 4 列消孤卡"）
- **当前数据日期**：2026-12-07，**早间版（工作日白天）**。你生成晚间/周末版时，必须把版本标识改成对应时段（见第 5 节）。
- **技术栈**：React 19.2.8 + Vite 8 + Tailwind v4 + TypeScript；玻璃效果来自官方 [liquid-glass](https://github.com/bilalgursen/liquid-glass) 的 **WebGL2 组件库**（`src/components/liquid-glass/` 37 个文件逐字复制，**勿改**）。

### 当前 UI 已达成的状态（不要推倒重做，只在此基础上增量）
- **设计基调**：苹果原生玻璃 + 长卷玻璃卡片流 + 玻璃卡片网格 + 明显反馈；浅色底 + 5 个缓慢漂移彩色光斑 `.aurora`（玻璃读不到 filter/伪元素，必须用真实 DOM 圆）；深色纽交所风格纯黑数据带 `#050505` 作质感锚点。
- **顶部导航**：板块聚焦条 `GlassTabs`（液态玻璃滑片，切换即折射形变）+ tinted 白玻璃搜索入口；默认只露当前板块、两侧非当前项 `opacity:.38` 淡出；PC 悬停展开全部 7 板块（**只改透明度、不扩张宽度**，否则页面会跳动）；移动端可横向滑动。导航随滚动同步高亮当前板块。
- **搜索**：单层 `GlassSearch`（**只用 1 个 layer**，否则冒"水滴"拖慢输入），占位符短文案"搜索资讯"，圆角裁切。
- **行情面板**：8×8 交叉汇率矩阵（圆角玻璃数据面板）+ 黄金/纳指/标普现价 + 3 折线图；首项"行情面板"稳定居中不被遮。
- **七姐妹**：宽屏 4 列（4+3 两行均衡，避免特斯拉孤卡空一大片）。
- **三档密度**：`dr-density` localStorage，紧凑/标准/宽松，normal 为推荐默认。

---

## 2. 工程结构与数据管线

```
day-news/
├── README.md / CLAUDE.md       # 分工总览 + 给 agent 的短指令
├── HANDOFF_B机交接包.md         # 本文件（单文件交接包）
├── docs/
│   ├── 数据口径.md / 技术结构.md / 接入指南.md
│   ├── index.html + assets/    # GitHub Pages 站点文件（= dist 的副本）
├── src/
│   ├── App.tsx                 # 页面骨架（导航/搜索/hero/板块/卡片）
│   ├── report.css              # 视觉层（玻璃/光斑/圆角/层级）
│   ├── data.json               # 当期全部内容数据（原文 HTML 零改动）
│   ├── main.tsx / styles.css   # React 入口 + Tailwind
│   ├── lib/perf.ts             # 性能三档检测与决策
│   └── components/liquid-glass/  # 官方 WebGL2 玻璃组件（逐字复制，勿改）
├── scripts/
│   ├── extract_data.py / extract_chart.cjs   # 从单文件 HTML 抽取数据
│   └── verify_*.py / diag_*.py / shot_*.py    # 三宽验证与截图脚本
└── dist/index.html             # 构建产物（base='./'，file:// 双击可开）
```

`data.json` 结构（字段含义详见 `docs/技术结构.md`）：
```json
{
  "sections": {"ai":[...15], "tech":[...15], "fin":[...15], "geo":[...15]},
  "quotes": [...], "fx": [...], "chartData": {"au":{...},"ix":{...},"sp":{...}},
  "mag7": [...7], "cal": [...15]
}
```
每条资讯字段：`idx`（序号）、`title`、`summary`（事件摘要）、`why`（关注原因）、`impact`（潜在影响）、`source`（来源与时间）、`tag`（可选）。**原文 HTML 逐字保留**。

---

## 3. 硬规则（违反会出数据错误或破坏效果）

### 数据口径
- **涨绿跌红**（中国习惯），不要改成美股习惯。折线颜色按区间首末涨跌自动算、不硬编码。
- **人民币中间价**：央行 09:15 发布；发布前触发先标候选、定稿前重查。官方页滞后时可用金十+财联社两源交叉印证并明示"以央行最终公告为准"，缺失值沿用上一交易日官方值并标注，**不可推算冒称官方值**。MOP 原始口径 CNY/MOP，JPY 为 100JPY/CNY。
- **黄金**：现价快照（精确到秒、由涨跌额反推前收）与日收盘归档序列**分开**，差异正文说明，不混用；日线坚持单一来源切日口径（RSI Monitor UTC 00:00）。
- **美股**：按真实收盘日；**周末休市不虚构收盘**，周一不得把周六/日当交易日；盘中快照须标"盘中/非收盘"。
- **可核验不足 15 条如实声明**，不编造；爆料/未证实消息显式标注。
- **去重**：以本地 md 锚点为主，延续事件只写增量。你接手先读仓库 `docs/` 与 `dist` 当前内容作锚点。

### 工程红线
- **玻璃组件逐字复制**，不改 `src/components/liquid-glass/` 的引擎与着色器；只通过 props / className / `--glass-tint` 定制。
- **内容零改动**：`data.json` 的原文 HTML 逐字保留；扩写只能基于已核验事实，不新增未经核实的数据。
- **新增文字必须加中文注释**，说明"这里能写什么、可改成什么"（项目一贯要求）。
- **修改即记录**：每次改动追加到当日 `.workbuddy/memory/YYYY-MM-DD.md`（append-only），可复用经验提炼进 `MEMORY.md`；同源变更原地更新，不另开版本。
- **双向同步 + 每期必带优化**：每期交付前在根目录 `双机更新同步.md` 的「B → A」段追加一条，必须写至少一项用户可见的排版/布局优化（不只换数据）；A 机写「A → B」段。开工前读对方方向最近两天条目，保留其结构与 CSS。
- **同步只留两天**：`双机更新同步.md` 只保留今天 + 昨天两个自然日，更早条目每次追加时删除。旧文件名 `B机更新同步.md` 已 git mv 为该文件，勿再引用。
- **每次交付后主动问用户**：本次布局"哪里好、哪里可优化"，下期应用反馈。

---

## 4. 已踩过的坑（最有价值，别重蹈覆辙）

1. **玻璃性能架构**：长页面曾堆 104 个 WebGL 画布导致快滑花屏/卡顿。**真实折射玻璃只留首屏/固定锚点**（hero + 导航 + 3 报价卡 ≈ 22 host）；长内容区（67 条目/7 板块/图表/矩阵/页脚）统一 `.css-panel` CSS 玻璃（半透明白 + `backdrop-filter` + 描边柔阴影），零 WebGL、滚动不重采样。引擎自带优化（单 context、离屏不画、静止停 RAF、120ms 节流、1/4 采样、DPR≤2）已享受，别重复造轮子。性能三档只调光斑流动，画面三档一致。
2. **取色变黑**：引擎 `surfaceColorOf` 沿祖先找第一个 painted background，纯渐变 body 是透明会漏判 → 暗色宿主下玻璃变深灰蒙层。已用 `:root{color-scheme:light}` + body 显式 `background-color` 修复；CSS 玻璃卡不依赖引擎取色，不会再犯。
3. **sticky 导航**：`.page` 等祖先**绝不能** `overflow:hidden`（会让内部 sticky 全部失效、导航滚走）。光斑溢出交给 `.aurora` 自己裁。修 sticky 后若横向溢出，检查 topnav 负 margin 是否等于 wrap padding。**不要**用 `100vw` 负 margin 造全宽（滚动条导致 8px 溢出，overflow-x:clip 也消不掉）。
4. **搜索水滴**：官方 GlassSearch 在 `layers.length>1` 时空置 2s 冒水滴，窄屏挤成圆点、裁占位符且持续渲染拖慢输入。**根治＝只用 1 个 layer**（items 收录全部条目、description 标注来源板块）。搜索宿主加 `border-radius:999px` 裁掉官方画布灰色直角。
5. **移动端跟手**：只保留 topnav 一层 sticky，dock 在移动端改 `position:relative`；`html{scroll-behavior:smooth}` 让触摸滑动有阻尼感，移动端设 `auto`（板块跳转的 JS smooth 单独触发不受影响）。
6. **导航聚焦条居中三坑**：①居中算法用**双 requestAnimationFrame** 后取 `[role=radio][aria-checked=true]` 的 `getBoundingClientRect()` 与容器差值（offsetLeft 相对页面会算偏、tab 变化后选中态下一帧才落 DOM）；②左右留白加在 **`.nav-tabs` 容器**上（`padding-left/right:112px`），加到 GlassTabs host 内层会让官方 GlassLens 算错画布宽度导致滑片裁字，加到伪元素不撑 scrollWidth 导致首项不居中；③topnav 底色需 `.96` 不透明 + 搜索用 tinted 白玻璃，否则光斑透色 + clear glass 灰画布造成白灰交错色块。
7. **导航随滚动同步五铁律**：①所有板块 **id 必须挂在 `.block` section** 上（带 `scroll-margin-top:158`），别挂内部卡片 div；②**不能用固定时长锁 spy**——长距离平滑滚动数秒，锁到期仍在途中会高亮途经板块。用 `jumpLock=MAX_SAFE_INTEGER` 上锁、scroll 事件持续把解锁推后 120ms，滚动真正停止才解锁；③`jump()` 不用 `scrollIntoView`（受 sticky 影响停偏 80px），自己算 `el.getBoundingClientRect().top + scrollY - 158` 再 `window.scrollTo({behavior:'smooth'})`；④hover 导航项**别改容器宽度**（flex-basis 动画会让浏览器把悬停项滚入视图，页面跳 700px），只改透明度；⑤验证滚动定位必须等 `scrollY` 连续不变或用 `behavior:'instant'`，平滑动画中间态会误判。
8. **中文裁字**：官方 GlassActionButton / GlassBadge 按字符测宽对中文算错、裁掉后半截（"复制要点"→"复制"、"15 条"→"条 · 15 条"）。中文反馈按钮用 `GlassButton` + 自管理 state；中文数量徽章用普通 span `.badge-cn`。GlassToaster 的 `labels` 是 `{less,clear}`；GlassTabs 无 `role=tab`（是 radio/button）。
9. **七姐妹布局**：宽屏 4 列（4+3 两行均衡）；3 列会让最后一行只剩特斯拉孤卡、右侧大片空白。
10. **数据带**：纽交所纯黑 `#050505` + inset 白描边；暂停按钮用普通 button 浅底深字（官方 GlassButton 半透明白在深色带上不可读）；涨绿跌红保持。
11. **验证脚本**：Bash 内联 `python -c` 里 Windows 反斜杠会被 shell 吃掉导致语法错，验证脚本一律**写成文件**执行；Selenium `get_log('browser')` 在此 Edge 版本会崩，别用。

---

## 5. 每期作业 SOP（照做即可）

```bash
# 1) 拉取最新（先 pull，A 机可能刚更新过）
git clone https://github.com/EthanLiang21/day-news.git   # 首次
cd day-news
git pull                                                  # 之后每次

# 2) 依赖（首次）
npm install

# 3) 生成你这一期的数据 → 更新 src/data.json 与当期文案（见下）

# 4) 构建
npm run build                 # 产物 dist/index.html，双击可开

# 5) 验证（三宽零溢出、零错误、67 条齐全）
python scripts/verify_visual.py
python scripts/verify_nav_search.py

# 6) 提交
git add -A
git commit -m "晚间版/周末版 YYYY-MM-DD：新增收盘数据与消息面"
git push

# 7) 同步线上 GitHub Pages（关键！不做线上还是旧内容）
rm -rf docs/assets
cp -r dist/index.html dist/assets docs/    # 必须先删旧 assets：资源文件名每次构建都变
git add -A
git commit -m "同步 YYYY-MM-DD 晚间版/周末版 到 GitHub Pages"
git push
# 推送后 Pages 约半分钟自动重建；curl -I https://ethanliang21.github.io/day-news/ 应回 200

# 8) 留锚点：把已推送事件写进 .workbuddy/memory/YYYY-MM-DD.md（append-only），供下次去重
```

> **注意**：仓库 `docs/接入指南.md` 第 5 步的同步命令漏了 `rm -rf docs/assets`，按本节的写（先删旧 assets），否则线上会新旧资源文件混合。

### 你这一期要改的"当期文案"（都在 `src/App.tsx`，带中文注释标了可改）
- **首屏版本标识带**（约 372–382 行）——B 机最关键的一处：
  - 把 `早间版 · MORNING` 改成 `晚间版 · EVENING`（周末版改成 `周末版 · WEEKEND`）；
  - `2026年12月7日 · 星期一` 改成当日日期与星期；
  - `行情更新 09:20 · 北京时间` 改成你的实际更新时间；
  - 下一行 `版本：早间版（工作日白天）…` 同步改为晚间/周末版本与对应行情截止时间。
- **MARKET SNAPSHOT 数据带**（约 128–133 行）：换成你这一期的最新数值与时间。
- **复制要点的文本**（约 306 行）：里面的日期与行情数值同步更新。
- 口径说明弹窗、页脚的中间价/收盘说明：按你的时段更新（周末版明确"美股周末休市"）。

### 晚间版 / 周末版的产出重点
- **晚间版**：当天 A 股/港股收盘、欧美盘进展、白天版之后的新消息。
- **周末版**：周末消息面、下周展望，明确标注美股周末休市、不列收盘价。

---

## 6. 验收清单（每次改动后逐项确认）

- `npm run build` 通过。
- 无头 Edge **1440 / 820 / 390 三宽**：零横向溢出、零 console 错误、67 条目齐全（15×4 + mag7 7 + cal 15）。
- 顶部导航：滚动时高亮跟随当前板块、点击切换即时更新、悬停不跳页；搜索无圆点无裁字。
- 行情面板：首项居中清晰、背景无白灰色块；七姐妹 4 列无孤卡。
- 玻璃画布像素非空（按需渲染静止会清帧，读像素前先 hover）。
- 线上 Pages 链接已是新版本（检查页面引用的新 JS 文件名）。
- 安全扫描（可选）：`python <skill>/delivery_checker.py --scan-secrets src` 无密钥。

---

## 7. 常见问题

- **玻璃组件报错** → 先确认没改 `src/components/liquid-glass/` 里的文件（官方组件逐字保留）。
- **玻璃变深灰蒙层** → 检查 `:root{color-scheme:light}` 与 body 的 `background-color` 是否还在（坑 2）。
- **导航滚走 / 不吸顶** → 检查 `.page` 等祖先是否被加了 `overflow:hidden`（坑 3）。
- **搜索冒圆点/变卡** → 检查 GlassSearch 是否被拆成多个 layer（坑 4）。
- **数据口径拿不准** → 读 `docs/数据口径.md`，**宁可如实标注缺失，也不虚构**。
- **推送失败（Empty reply from server）** → 网络抖动，先 `git push` 重试；仍失败则 `git config http.postBuffer 524288000` 后再推。

---

## 8. 一句话交接

> 你不是重做一份日报，而是**在同一套已打磨好的规则与工程上，补上晚间与周末的时间窗**。守住数据口径与工程红线，沿用第 4 节的踩坑经验，按第 5 节 SOP 逐期产出，交付前跑第 6 节验收。有疑问随时对照本包与仓库 `docs/`。
