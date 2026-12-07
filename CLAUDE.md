# CLAUDE.md — 给接手 agent 的短指令

本仓库是 **Day News（workday news）** 日报工程，两台电脑协作维护。

## 你服务的对象

- **本机 A**：工作日**白天**版（周一至周五 10:35）。
- **另一台电脑 B**：工作日**晚上** + **周末（含周日）**版。
- 读到本文件的 agent，先确认自己是哪一台，只在自己的时段生成，不要越界。

## 必读顺序

<!-- 【双向同步】A 机开工前读 B机更新同步.md 最近两条，避免覆盖 B 机的增量；B 机交付前必写。 -->

0. **`HANDOFF_B机交接包.md` — B 机 agent 请最先读这一份（自包含，含当前进度/硬规则/踩坑/SOP/验收）**
1. **`B机更新同步.md` — A 机开工前必读最近两条；B 机交付前必写本次小更新（双向同步，见第七铁律）**
2. `README.md` — 分工与技术一眼看懂
3. `docs/数据口径.md` — 涨绿跌红等硬规则
4. `docs/技术结构.md` — React 工程、玻璃组件、性能三档、已知坑
5. `docs/接入指南.md` — 如何生成数据、构建、提交、留锚点

## 五条铁律

1. **玻璃组件逐字复制**，不改 `src/components/liquid-glass/` 的引擎与着色器。
2. **内容零改动**：`src/data.json` 的原文 HTML 逐字保留，不新增未核实数据。
3. **涨绿跌红**（中国习惯），周末不虚构美股收盘。
4. **每次修改都记录**到 `.workbuddy/memory/YYYY-MM-DD.md`，可复用经验进 `MEMORY.md`。
5. **交付前验证**：`npm run build` + 三宽浏览器脚本，零溢出零错误。
6. **更新线上链接**：每次内容更新后把 `dist/index.html` 与 `dist/assets/` 复制到 `docs/`，提交推送到 `main`，GitHub Pages（https://ethanliang21.github.io/day-news/）自动重建。详见 `docs/接入指南.md` 第 5 步。
7. **双向同步**：B 机每次做完可见的小更新（排版/布局/口径），都必须追加到 `B机更新同步.md` 并随源码 push，让 A 机拉取后知道改了什么；A 机开工前先读最近两条，只替换数据与当期文案，保留 B 机新增的结构与 CSS。<!-- 【可改：同步粒度与条数按实际协作调整，但同步动作不可省】 -->

## 常用命令

```bash
npm install
npm run dev          # 本地预览
npm run build        # 产物 dist/index.html，双击可开
python scripts/verify_visual.py
python scripts/verify_tiers.py
python scripts/verify_v3.py
```
