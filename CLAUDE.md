# CLAUDE.md — 给接手 agent 的短指令

本仓库是 **Day News（workday news）** 日报工程，两台电脑协作维护。

## 你服务的对象

- **本机 A**：工作日**白天**版（周一至周五 10:35）。
- **另一台电脑 B**：工作日**晚上** + **周末（含周日）**版。
- 读到本文件的 agent，先确认自己是哪一台，只在自己的时段生成，不要越界。

## 必读顺序

<!-- 【双向同步】A 机开工前用 git log 读 B 机最近提交信息里的同步段，避免覆盖 B 机增量；B 机提交时必写该段。 -->

0. **`git log -6 --format='%h %ad %s%n%b' --date=short`** — A 机开工前必读，找 `[B机同步]` 段；B 机每次提交的同步信息都随 push 进入 GitHub，无需额外通道。
1. **`HANDOFF_B机交接包.md` — B 机 agent 请最先读这一份（自包含，含当前进度/硬规则/踩坑/SOP/验收）**
2. `README.md` — 分工与技术一眼看懂
3. `docs/数据口径.md` — 涨绿跌红等硬规则
4. `docs/技术结构.md` — React 工程、玻璃组件、性能三档、已知坑
5. `docs/接入指南.md` — 如何生成数据、构建、提交、留锚点
6. `B机更新同步.md` — 可选的人读存档；权威同步以 git log 的 `[B机同步]` 段为准。

## 五条铁律

1. **玻璃组件逐字复制**，不改 `src/components/liquid-glass/` 的引擎与着色器。
2. **内容零改动**：`src/data.json` 的原文 HTML 逐字保留，不新增未核实数据。
3. **涨绿跌红**（中国习惯），周末不虚构美股收盘。
4. **每次修改都记录**到 `.workbuddy/memory/YYYY-MM-DD.md`，可复用经验进 `MEMORY.md`。
5. **交付前验证**：`npm run build` + 三宽浏览器脚本，零溢出零错误。
6. **更新线上链接**：每次内容更新后把 `dist/index.html` 与 `dist/assets/` 复制到 `docs/`，提交推送到 `main`，GitHub Pages（https://ethanliang21.github.io/day-news/）自动重建。详见 `docs/接入指南.md` 第 5 步。
7. **双向同步（GitHub 原生）**：B 机每次提交的信息里必须带一段结构化同步信息，随 `git push` 直接进入 GitHub；A 机开工前 `git log` 读最近 `[B机同步]` 段，只替换数据与当期文案，保留 B 机新增的结构与 CSS。格式见下方「同步契约」。<!-- 【可改：同步粒度按实际协作调整，但同步动作不可省】 -->

## 同步契约（B 机提交信息格式）

<!-- 【同步契约】这里定义 B 机每次提交必须写的同步段；A 机照此读取。可改字段顺序，但 `[B机同步]` 标记与六项字段不可省。 -->

```
<B机工作日晚间/周末版 YYYY-MM-DD：一句话标题>

[B机同步]
改动文件：src/App.tsx, src/report.css, src/data.json
可见小更新：<排版/布局优化；A 机需保留的结构或 CSS>
数据口径：<中间价、黄金快照、A/H 收盘、美股收盘日是否变化>
去重锚点：<相对早间版新增/替换了什么>
A机需注意：<下期早间版改哪里、不要动哪里>
验证结论：<构建、三宽 QA、线上资源号>
```

## 常用命令

```bash
npm install
npm run dev          # 本地预览
npm run build        # 产物 dist/index.html，双击可开
python scripts/verify_visual.py
python scripts/verify_tiers.py
python scripts/verify_v3.py
```
