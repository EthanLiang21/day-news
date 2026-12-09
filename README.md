# Day News

> **workday news** — 每个工作日自动生成、可直接双击打开的「重点资讯与行情日报」。
> 本仓库是两台电脑协作的唯一枢纽：**工作内容与规则都写在这里，另一台电脑的 agent 读本文件即可接手**。

> **给 B 机（晚间/周末机）的 agent**：仓库根目录有一份 **`HANDOFF_B机交接包.md`**，是自包含的单文件交接文档——先读它，就能对齐当前全部要求、工程状态与踩坑经验，不用翻历史对话。

> **双机同步**：A/B 共用根目录 **`双机更新同步.md`** 做双向更新日志。每期交付前在自己方向追加一条，必须含至少一项用户可见的排版/布局优化；开工前读对方最近两天条目。文件只保留今天 + 昨天，更早条目删除。

**在线日报（GitHub Pages，任何人可直接打开）**：https://ethanliang21.github.io/day-news/
> 站点源为 `main` 分支的 `/docs` 目录。每次内容更新后，必须把 `dist/` 同步到 `docs/` 并推送，`main` 一推送 Pages 自动重建（约半分钟生效）。完整步骤见 `docs/接入指南.md` 第 5 步。

---

## 一、项目目的与两台电脑的分工（最重要，先读）

这个项目按**时间窗口分片**，两台电脑各自负责一半，合起来覆盖「工作日白天 + 工作日晚上 + 周末」，避免同一时段重复生成、也避免漏掉任何时段。

| 负责方 | 负责时段 | 自动化触发 | 产出重点 |
|---|---|---|---|
| **本机 A（白天机）** | 工作日**白天** | 周一至周五 10:35（北京时间） | 当日人民币中间价、隔夜美股收盘、当日开盘前的资讯与行情 |
| **另一台电脑 B（晚间/周末机）** | 工作日**晚上** + **周末（含周日）** | 由 B 机自行设置（建议工作日 20:35、周末 10:35，北京时间） | 当日 A 股/港股收盘、欧美盘进展、周末消息面与下周展望 |

**协作规则（两台都必须遵守）：**

1. **只在自己负责的时段生成**：A 不生成晚间/周末版，B 不生成白天版。周末（周六、周日）只有 B 生成。
2. **去重按「已推送锚点」**：延续性事件只写窗口内的新增进展，不重复写同一条旧闻。A 机的历史锚点记在项目 memory（`.workbuddy/memory/`）里；B 机接手时请先读本仓库 `docs/` 下的口径说明与最近一期数据，延续事件只写增量。
3. **同一天可能被写两次**（白天版 + 晚间版）：两份都保留，文件名带时段区分，不互相覆盖。
4. **口径一致**：涨绿跌红（中国习惯）、人民币中间价以央行 09:15 发布为准、美股按真实收盘日（周末休市不虚构）、现价快照与日收盘序列分开不混用。详见 `docs/数据口径.md`。

> **给 B 机的 agent**：你的任务不是「重新发明一份日报」，而是「在同一套规则下，补上晚间与周末的时间窗」。请先读本 README → `docs/数据口径.md` → `docs/技术结构.md`，再按 `docs/接入指南.md` 启动。

---

## 二、这是什么（内容与技术一眼看懂）

打开 `dist/index.html` 即可看到成品（单文件产物，双击就能看，不需要服务器）。内容是每天一份固定结构的日报：

1. **行情面板**：8 种货币交叉汇率矩阵 + 黄金/纳指/标普现价与变化 + 3 幅走势折线图 + 跨市场传导链
2. **AI 板块**（15 条）：AI coding、具身智能
3. **科技板块**（15 条）：苹果、国产安卓、鸿蒙
4. **金融与市场**（15 条）
5. **国际地缘政治**（15 条）
6. **美股七姐妹**（7 家）
7. **美国关键经济数据日历**（15 项）

技术栈：**React 19 + Vite 8 + Tailwind v4 + TypeScript**，玻璃效果来自官方 [liquid-glass](https://github.com/bilalgursen/liquid-glass) 的 **WebGL2 组件库**（`src/components/liquid-glass/` 逐字复制，含引擎与着色器，勿改）。详见 `docs/技术结构.md`。

---

## 二·补充：开源技术致谢（Open Source Credits）

<!-- 【本节说明】列出本项目实际用到的、有对应官网或 GitHub 开源项目的 skill 与技术，方便溯源与致谢。若后续新增依赖，在本表补一行即可；链接取自各依赖包 package.json 的 homepage / repository 字段与 liquid-glass 官方文档。 -->

| 技术 / 开源项目 | 本项目中的用途 | 官网 | GitHub / 来源 |
|---|---|---|---|
| **Liquid Glass UI**（liquid-glass skill，WebGL2 真实折射玻璃组件） | 全站玻璃按钮、卡片、标签、搜索、切换条等；`src/components/liquid-glass/` 逐字复制 | https://liquidglass.onemorethink.dev | [bilalgursen/liquid-glass](https://github.com/bilalgursen/liquid-glass) |
| **UI SDK**（`@ui-sdk/core` / `@ui-sdk/react`） | 玻璃组件依赖的底层 SDK | https://ui-sdk.dev | [vercel-labs/ui](https://github.com/vercel-labs/ui) |
| **React** | UI 框架（19.x） | https://react.dev | [react/react](https://github.com/react/react) |
| **Vite** | 构建工具，产出 `base='./'` 单文件产物（双击可开） | https://vite.dev | [vitejs/vite](https://github.com/vitejs/vite) |
| **Tailwind CSS** | 样式工具链（v4） | https://tailwindcss.com | [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) |
| **TypeScript** | 类型系统 | https://www.typescriptlang.org | [microsoft/TypeScript](https://github.com/microsoft/TypeScript) |
| **@vitejs/plugin-react** | Vite 的 React 插件 | — | [vitejs/vite-plugin-react](https://github.com/vitejs/vite-plugin-react) |
| **@tailwindcss/vite** | Tailwind CSS 的 Vite 集成 | https://tailwindcss.com | [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) |
| **cn** | className 合并工具 | — | [shadcn-ui/cn](https://github.com/shadcn-ui/cn) |
| **Digital Oracle**（digital-oracle skill） | 「数字先知」板块：用 13 个金融数据源的交易数据做宏观概率估计；探针脚本 `scripts/oracle_probe.py` | — | [komako-workshop/digital-oracle](https://github.com/komako-workshop/digital-oracle) |

> 说明：玻璃组件及其引擎、着色器版权归原作者所有，本项目按官方「复制文件即归你所有」的规矩逐字引入，未改动引擎与着色器；其余依赖均遵循各自开源许可证。Digital Oracle 为 MIT 许可，安装在 ~/.workbuddy/skills/digital-oracle，方法论见 `docs/数字先知方法论.md`。

---

## 三、快速开始

```bash
# 1. 克隆（B 机首次）
git clone https://github.com/EthanLiang21/day-news.git
cd day-news/daily-report-react   # 若仓库把工程放在根目录，则 cd day-news

# 2. 安装依赖
npm install

# 3. 本地开发预览
npm run dev

# 4. 构建（产物在 dist/，双击 dist/index.html 即可打开，无需服务器）
npm run build
```

> 本仓库当前把工程放在根目录（`package.json` 在仓库根）。若你看到的目录是 `daily-report-react/`，按上面的说明进入该子目录即可。

---

## 四、目录说明

```
.
├── README.md              # 本文件：分工、目的、快速开始（先读）
├── docs/
│   ├── 数据口径.md         # 涨绿跌红、中间价、收盘日、去重等硬规则
│   ├── 技术结构.md         # React 工程结构、玻璃组件、性能三档、优化原理
│   └── 接入指南.md         # B 机如何配置自动化、更新数据、构建验证
├── src/
│   ├── App.tsx             # 页面骨架（顶部导航 / 控制台 / 板块 / 卡片）
│   ├── report.css          # 视觉层（玻璃、光斑、圆角、信息层级）
│   ├── data.json           # 当期全部内容数据（原文 HTML 零改动）
│   ├── main.tsx            # React 入口
│   ├── lib/perf.ts         # 性能自适应三档检测与决策
│   ├── styles.css          # Tailwind 入口
│   └── components/liquid-glass/   # 官方 WebGL2 玻璃组件（逐字复制，勿改）
├── scripts/
│   ├── extract_data.py     # 从单文件 HTML 抽取数据到 src/data.json
│   ├── extract_chart.cjs   # 抽取图表序列
│   └── verify_*.py         # 三宽浏览器验证脚本
├── dist/index.html         # 构建产物（可直接双击打开）
└── package.json
```

---

## 五、规则红线

- **玻璃组件逐字复制，不改引擎与着色器**：外观通过 props / className 调整，改引擎会破坏效果。
- **内容数据零改动**：`data.json` 的原文 HTML 逐字保留，扩写只能基于已核验事实，不新增未经核实的数据。
- **涨绿跌红**：颜色语义按中国习惯，不要改成美股习惯。
- **周末不生成美股收盘**：周末休市，不虚构收盘价。
- **每一次修改都要记录**：改了什么、为什么、如何验证，写入 `.workbuddy/memory/YYYY-MM-DD.md`（append-only），可复用的经验提炼进 `MEMORY.md`。

---

维护者：本机 A（工作日白天） · 协作方：另一台电脑 B（工作日晚上 + 周末）
