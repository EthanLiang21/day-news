# GitHub Releases 使用指南（Day News 日报项目）

<!-- 【文档用途】告诉 A/B 两台机器如何给每期日报打 Release 归档、如何下载离线版。
     可改内容：命名规范、发布节奏、说明模板；不要删掉"网页端/命令行"两套操作步骤与注意事项。 -->

## 一、这个项目用 Releases 做什么

日报本身通过 **GitHub Pages** 在线访问（https://ethanliang21.github.io/day-news/），这是"活的"最新版本。
**Releases 用来归档每一期的快照**：打一个版本标签（tag），附上一个可离线打开的压缩包。适合：
- 想回看某一期的内容，而不是永远只看最新一期；
- 把某一期完整交给另一台电脑或别人——下载 zip、解压、双击 `index.html` 即可，无需联网、无需安装；
- 双机协作时标记"这一期到此为止"的明确节点。

首次发布：**v2026.12.08**（2026-12-08 早间版，含热点特辑）。
地址：https://github.com/EthanLiang21/day-news/releases/tag/v2026.12.08

## 二、现行流程（2026-12-08 起：全自动，无需手动）

<!-- 【现行流程】每期日报由自动化任务在推送 Pages 后直接调用脚本，.manual 章节仅作备用参考。 -->

- 自动化任务（工作日 10:35）在构建、校验、推送 main 之后，自动执行：
  ```bash
  python3 scripts/auto_release.py --date YYYY-MM-DD --workspace <工作区绝对路径>
  ```
- 脚本行为：
  1. 删除所有旧 Release（**永远只保留最新一期**）；
  2. 创建当期网页版 Release（`vYYYY.MM.DD`，指向 main，说明含 Pages 链接，**不上传任何附件**）；
  3. 清理本地旧日期离线包（只留当期一份）。
- 因此**无需再手动点 Publish**，也无需手动上传离线包。
- 离线包按"仅保留最新一份"在本地维护（工作区 + 桌面各一份），不随 Release 分发。

## 三、命名约定

- Tag：`vYYYY.MM.DD`，如 `v2026.12.08`。一天多版时追加后缀 `v2026.12.08-night`（B 机晚间版）。
- Release 标题：`每日重点资讯与行情日报 YYYY-MM-DD`（晚间版加"· 晚间版"）。
- 离线包：`DayNews_YYYY-MM-DD_Offline.zip` 或 `_NightOffline.zip`。
  **文件名只用 ASCII**（中文文件名会被 GitHub 自动改写，导致下载名不可控）。

## 四、网页端操作（备用，仅当自动发布失败时手动补救）

1. 打开 https://github.com/EthanLiang21/day-news/releases
2. 点右上角 **Draft a new release**
3. **Choose a tag**：输入 `v2026.12.08`（不存在会自动创建），或先从下拉选已有 tag。
4. **Target**：选 `main` 分支——务必确认这一期的 `docs/` 产物已经 push 到 main。
5. **Release title**：填 `每日重点资讯与行情日报 2026-12-08`。
6. **Description**：写本期要点（行情基准、板块、新增功能），可直接参考已有 Release 的说明。
7. 拖入离线包：把 `DayNews_2026-12-08_Offline.zip` 拖到 **Attach binaries** 区域。
8. 点 **Publish release**。勾选 `Set as a pre-release` 表示测试版；正式版不勾。

## 五、命令行操作（备用）

```bash
# 1) 确认本地已对齐远端、且是最新版
cd day-news
git pull --rebase

# 2) 打包 dist（在 daily-report-react 目录）
cd ../daily-report-react && npm run build && cd ..
python3 .workbuddy/tmp_20261208/build_release_asset.py   # 生成离线 zip（脚本可复用）

# 3) 创建 Release 并上传附件，一步完成
gh release create v2026.12.08 \
  DayNews_2026-12-08_Offline.zip \
  --title "每日重点资讯与行情日报 2026-12-08" \
  --notes-file .workbuddy/tmp_20261208/release_body.md
```

常用后续命令：
```bash
gh release view v2026.12.08          # 查看某个 Release
gh release list                      # 列出所有 Release
gh release download v2026.12.08      # 下载该期全部附件
gh release edit v2026.12.08 --draft  # 改回草稿（发现发错时）
gh release delete v2026.12.08        # 删除 Release（tag 需另删）
```

## 六、重要注意事项（踩坑记录）

1. **离线包只放 `dist/` 内容**：压缩包内直接是 `index.html` + `assets/`，不要多套一层文件夹，否则双击打不开。
2. **先 push 再发 Release**：tag 指向的 commit 必须已包含当期 `docs/` 产物，否则 Release 与线上版本不一致。
3. **本环境 `github.com:443` 曾多次不可达**：此时 `git push` 会失败，但 `api.github.com` 与 `uploads.github.com` 正常。
   降级方案见 `.workbuddy/tmp_20261208/push_via_api.py`（提交）与 `finalize_release.py`（发 Release + 传附件）。
   这种 API 提交与本地同内容但 SHA 不同，会出现 `ahead/behind`，内容一致即可，下次 `git pull --rebase` 对齐。
4. **中文文件名会被改写**：上传时文件名建议纯 ASCII，见命名约定。
5. **删附件后不要重复 POST 同名**：用户名重复会返回 422；先 GET release 拿到 asset id 再 DELETE。

## 七、下载离线版怎么用

1. 在 Release 页下载 `DayNews_YYYY-MM-DD_Offline.zip`；
2. 解压到一个文件夹（保持 `index.html` 与 `assets/` 同级）；
3. 双击 `index.html` 用浏览器打开——完全离线、无需服务器、无需联网。
   注意：浏览器需允许本地 file:// 加载脚本；本项目构建为相对路径，已验证双击可正常渲染。

## 八、与 Pages 的关系

- **Pages**：永远展示最新一期，链接固定 https://ethanliang21.github.io/day-news/ ，每次内容更新后自动重建。
- **Releases**：每一期的不可变快照 + 离线包。
两者互不替代：日常看 Pages，归档/离线/交接看 Releases。
