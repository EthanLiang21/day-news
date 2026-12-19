# -*- coding: utf-8 -*-
"""2026-12-19 周六版数据生成脚本（B 机）。
去重锚点：A 机 12-18 早间版（commit 691fd72，11:05 窗口）；本版为周末窗口，只写 12-18 白天之后的新增消息面与下周（12-21~12-25）展望。
口径：周末休市——人民币沿用最近交易日 12-18 09:15 官方中间价 6.7060（升 27bp）；
A/H 与美股为最近交易日（周五 12-18）收盘，不虚构周末收盘；
黄金 12-19 06:00:00 带秒快照与 RSI Monitor UTC 日收盘序列分列；BTC 场外连续品种给 12-19 带时点快照。
金融数据双源核验：westock/neodata 结构化行情 + 新华社/财联社/东财/中新经纬/华尔街见闻公开报道。
新增文字均在 App.tsx / 本脚本注释里说明可写什么、可改什么。原文 HTML 引用结构逐字保留。
"""
import json, io, os, subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "src", "data.json")
OLD = json.load(io.open(SRC, encoding="utf-8"))

D = {}

# 【12-19 B机口径】汇率矩阵与日收盘折线序列沿用上期定稿（git HEAD 即 12-18 早间版）。
# 可写/可改：下期工作日按新官方中间价与新收盘序列整体替换本段；周末勿用快照覆盖日收盘序列。
_PREV = json.loads(subprocess.check_output(["git", "-C", BASE, "show", "HEAD:src/data.json"]).decode("utf-8"))
D["fx"] = _PREV["fx"]
D["chartData"] = _PREV["chartData"]

# 【12-19 B机增量】把最近交易日 12-18 周五收盘补进美股/黄金日收盘折线（周末休市后不再新增点）。
# 美股 12-18：纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%（westock + 中新经纬/东财双源）。
# 黄金 RSI Monitor UTC 12-18 收：采用现货金 12-18 收盘 3,657.45（东财，−0.98%）；与周末快照 3,675.10 分列。
# dates / values / changes 三数组必须等长。
for _code, _val in (("ix", 24888.18), ("sp", 7301.33), ("au", 3657.45)):
    _s = D["chartData"][_code]
    if _s["dates"][-1] != "12-18":
        _prev_val = _s["values"][-1]
        _chg = "%+.2f%%" % ((_val / _prev_val - 1) * 100)
        _s["dates"].append("12-18")
        _s["values"].append(_val)
        _s["changes"].append(_chg)

# ===== 特辑：周六四大焦点（12-18 白天之后的新增消息面 + 下周展望） =====
D["special"] = {
    "tag": "SPECIAL · 热点特辑",
    "title": "周六四大焦点特辑 · 下周展望",
    "intro": "周六全球主要市场休市，本特辑聚焦 12-18 白天之后的新增消息面与下周（12-21 至 12-25）展望四条主线：美股 V 型反转周线收涨与 1 月加息 87.3% 定价、AI coding 密集迭代与具身标准体系落地、苹果/鸿蒙终端新爆料与日本安保三文件引发的区域安全再平衡。均为周末窗口新增，不重复 12-18 早间版；所有行情为 12-18 周五收盘或周末快照，非周末成交价。",
    "cats": [
        {
            "key": "us", "label": "美国焦点", "region": "美国 · 周五收盘/下周展望", "hue": "#b45309",
            "headline": "美股 V 型反转周线收涨，纳指周涨 5.51%；1 月加息概率升至 87.3%",
            "lead": "周末休市，美股沿用 12-18 周五收盘（纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%、道指 49,574.63 +1.23%）；周三 11 月 PCE 是圣诞周唯一实质变量。",
            "items": [
                {
                    "tag": "周线收官",
                    "title": "美股三连涨完成 V 型反转：纳指周涨 5.51%、标普 +3.33%、道指 +1.19%",
                    "summary": "12-18 周五美股三大指数全线收涨（纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%、道指 49,574.63 +1.23%），为连续第三个交易日反弹。本周二纳指曾创年内新低、道指与纳指双双抹平年内涨幅，周三至周五暴力反弹重返年内正收益。全周纳指累涨 5.51%、标普 +3.33%、道指 +1.19%。Anthropic 单日涨近 13%、市值破 2 万亿美元，12-21 开盘前纳入纳斯达克 100（被动买盘约 190 亿美元）；存储股逆势大跌，美光 −6.22%。",
                    "impact": "V 型反转由空头回补与 7.6 万亿美元期权到期触发的动量逼空推动，高盛提示月末养老金买盘由 630 亿降至 320 亿美元，'12-21 比本周五更关键'；延续需新买家入场，不宜把三日反弹外推为趋势反转。",
                    "source": "<a href=\"https://www.jwview.com/jingwei/html/12-19/701238.shtml\" target=\"_blank\" rel=\"noopener\">中新经纬</a> · 12-19；<a href=\"https://stock.eastmoney.com/a/202612193959486346.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-19",
                    "time": "12-18 收盘 / 12-19 复盘"
                },
                {
                    "tag": "利率路径",
                    "title": "CME：1 月加息 25bp 概率 87.3%，威廉姆斯点名 AI 投资推高通胀",
                    "summary": "12-18 CME'美联储观察'显示，2027 年 1 月加息 25bp 概率 87.3%、维持不变 12.7%；到 3 月累计加息 50bp 概率 62.8%。纽约联储主席威廉姆斯（'美联储三把手'）周五表示，AI 投资激增造成'需求先于供给'，通胀驱动从供应冲击转向需求冲击，需要'略高一些的利率'，并把通胀回落 2% 的时间推迟至 2029 年。克利夫兰联储哈马克、芝加哥联储古尔斯比亦强调仍需进一步加息。",
                    "impact": "白宫（特朗普批美联储'高度政治化'、财长贝森特公开批评）与美联储的施压/反施压升级，资深记者 Greg Ip 提示政治施压可能反令官员更鹰派以彰显独立性；这是 1 月加息被高度定价的核心背景。",
                    "source": "<a href=\"https://www.chnfund.com/article/6b8152fe-429b-217d-9406-3a2598408ed8\" target=\"_blank\" rel=\"noopener\">中国基金报</a> · 12-18；<a href=\"https://wallstreetcn.com/articles/3788478\" target=\"_blank\" rel=\"noopener\">华尔街见闻</a> · 12-19",
                    "time": "12-18"
                },
                {
                    "tag": "宏观预测",
                    "title": "CBO 全面上调增长与利率预期：2027 年二季度联邦基金利率升至 4.5%",
                    "summary": "美东 12-18，美国国会预算办公室（CBO）发布最新经济预测：2026 年实际 GDP 增长 2.6%（2 月预测 2.2%），2027 年放缓至 2.2%；PCE 今年四季度同比 3.7%（此前 2.7%），通胀到 2029 年才降至 2.1%。预计有效联邦基金利率从今年四季度 3.9% 升至 2027 年一季度 4.2%、二季度 4.5%，四季度回落 4.4%；10 年期美债 2027 年前三季度维持 5%。",
                    "impact": "CBO 由今年 2 月预计'2026 年降息'转为'2027 年上半年继续加息'，政策路径十个月内大幅逆转；能源价格（伊朗战争）与 AI 投资是两大上行风险源，构成本周金价承压的宏观背景。",
                    "source": "<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261219071204a7301f76\" target=\"_blank\" rel=\"noopener\">财联社/CBO</a> · 12-19；<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261219094435b624696e\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-19",
                    "time": "12-18 发布"
                },
                {
                    "tag": "下周日历",
                    "title": "圣诞缩短周：周三 PCE + Q3 GDP 终值密集，周四提前收盘、周五休市",
                    "summary": "下周（12-21 至 12-25）为圣诞假期缩短周：周一无重要美国数据（中国 LPR）；周二谘商会消费者信心（11 月 103.3）；周三 08:30 ET 集中公布 11 月 PCE/核心 PCE（核心环比预期 +0.2%、同比 3.3%）、Q3 GDP 终值（预期 +4.3%）、耐用品订单（−0.5%）、个人收支（+0.3%）、新屋销售；周四初请（18.9 万）且美股 13:00、债市 14:00 提前收盘；周五圣诞节美股/欧股全线休市。12-30 美联储会议纪要是下一个重磅事件。",
                    "impact": "假期周流动性稀薄，单条数据的价格影响会被放大；年末 PCE 意外往往直接决定新一年年初短端利率定价，而非被市场快速淡化。下周三为本年度最后一个重磅数据窗口。",
                    "source": "<a href=\"https://www.newsquawk.com/headlines/newsquawk-weekly-economic-release-21st---25th-december-2026\" target=\"_blank\" rel=\"noopener\">Newsquawk</a> · 12-18；<a href=\"https://cleartape.ai/markets/economic-calendar-zh\" target=\"_blank\" rel=\"noopener\">Clear Tape 经济日历</a> · 12-18",
                    "time": "12-21 至 12-25"
                }
            ]
        },
        {
            "key": "cn", "label": "国内焦点", "region": "中国 · 周五收盘/下周", "hue": "#b91c1c",
            "headline": "A 股资金切向消费与区域主题，人民币中间价升 27bp 报 6.7060",
            "lead": "周五 A 股指数分化（沪指 3,619.74 +0.10%、创业板 2,338.39 −1.19%），资金从科技硬件切向旅游、航运、自贸港；12-18 官方中间价 6.7060（升 27bp）。",
            "items": [
                {
                    "tag": "A 股收盘",
                    "title": "12-18 A 股分化：沪指微涨守 3600、创业板跌 1.19%，资金切向消费与区域主题",
                    "summary": "12-18 周五 A 股明显分化：沪指微涨 0.10% 报 3,619.74，科创 50 涨 0.28%；深成指跌 0.84% 报 10,722.55，创业板指跌 1.19% 报 2,338.39。两市成交约 1.35 万亿元、小幅缩量，超 3700 只个股下跌。资金从前期火热的科技硬件赛道流出，转向旅游、航运、海南自贸等消费与区域主题，存量博弈特征突出。港股恒指涨 0.61% 报 22,006.64、恒科基本持平，南向资金单日净卖出 126.49 亿港元。",
                    "impact": "资金主线切换发生在周末前，科技硬件的拥挤度下降与消费/区域主题的接力能否延续，是下周 A 股节奏观察点；周末休市，以上为 12-18 收盘定稿。",
                    "source": "<a href=\"https://caifuhao.eastmoney.com/news/20261219091933590538980\" target=\"_blank\" rel=\"noopener\">东方财富财富号</a> · 12-19；<a href=\"https://bond.eastmoney.com/a/202612193959517719.html\" target=\"_blank\" rel=\"noopener\">东方财富·国际金融要情</a> · 12-19",
                    "time": "12-18 收盘"
                },
                {
                    "tag": "人民币",
                    "title": "12-18 中间价 6.7060 升 27bp，在岸 6.7027、离岸 6.7099",
                    "summary": "央行授权 CFETS 公布，12-18 09:15 人民币兑美元中间价 6.7060，较 12-17 的 6.7087 调升 27 个基点（人民币升值）；欧元 7.1905、100 日元 4.1495、港元 0.85591、英镑 8.5711、澳元 4.3204，MOP 官方 1.2041 原始口径。在岸人民币 6.7027、离岸 6.7099。周末休市，无新中间价，沿用 12-18 官方值。",
                    "impact": "中间价由贬转升与美元高位回落同步，但仍处 6.70 一线；周末无新报价，下周一中间价是验证升值持续性的第一个窗口（央行最终公告为准）。",
                    "source": "<a href=\"https://www.chinanews.com/cj/2026/12-18/10750787.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-18；<a href=\"https://www.chinamoney.com.cn/chinese/bkccpr/\" target=\"_blank\" rel=\"noopener\">中国货币网</a> · 12-18",
                    "time": "12-18 09:15 官方"
                },
                {
                    "tag": "科技自主",
                    "title": "九部门印发人形机器人标准体系建设指南：2028 年完成至少 100 项关键标准",
                    "summary": "12-18 工信部等九部门印发《国家人形机器人产业标准体系建设指南（2026 版）》：到 2028 年建成系统科学、协调配套的标准体系，完成至少 100 项关键标准制定，标准宣贯与实施推广的企事业单位超过 200 家。体系分基础共性、类脑与智算、肢体与部组件、整机与系统、应用、安全伦理六大板块，安全伦理贯穿全生命周期；不锁定具体技术路线，将与检测认证、场景准入、政府采购联动。",
                    "impact": "标准落地标志行业从'产品竞赛'进入'体系竞争'，利好检测认证与头部本体厂；待跨的四道坎为评价标尺、接口成本、数据与安全责任，标准从框架到可执行验收仍需时间。",
                    "source": "<a href=\"https://news.yunnan.cn/system/2026/12/18/034224174.shtml\" target=\"_blank\" rel=\"noopener\">央视新闻/云南网</a> · 12-18",
                    "time": "12-18"
                },
                {
                    "tag": "下周关注",
                    "title": "下周中国 LPR 料连续第 19 个月维持不变，海南自贸港封关后续落地",
                    "summary": "12-21 中国公布的 1 年期与 5 年期 LPR 预计维持 3.0%/3.5%，为纪录低位连续第 19 个月不变；市场认为中国仍有望实现 2026 年 4.5%–5% 增长目标。海南自贸港全岛封关运作已于 12-18 启动，同周摩尔线程 MUSA 大会、英伟达 AI 缺电主题峰会举行，构成下周主题催化。",
                    "impact": "LPR 不变符合预期，政策重心在结构工具而非全面降息；封关与国产算力大会偏主题催化，需分辨业绩兑现与概念炒作，避免追高。",
                    "source": "<a href=\"https://zh.tradingeconomics.com/articles/12182026183700.htm\" target=\"_blank\" rel=\"noopener\">Trading Economics</a> · 12-18；<a href=\"https://www.itiger.com/hans/news/1183607249\" target=\"_blank\" rel=\"noopener\">老虎财经·一周前瞻</a> · 12-12",
                    "time": "12-21 待公布"
                }
            ]
        },
        {
            "key": "tech", "label": "AI/科技", "region": "全球 · AI coding/具身", "hue": "#0891b2",
            "headline": "Claude Code 两日连发、GPT-Live-1.2 登陆 Codex；具身'标准+生态+新品'三线齐发",
            "lead": "12-18 AI coding 密集迭代：Claude Code v2.1.352/353、Codex 0.179.0、GPT-Live-1.2；具身侧九部门标准、北京人形天轶 3.0、地平线 HoloWorld 开源框架同期落地。",
            "items": [
                {
                    "tag": "AI Coding",
                    "title": "Claude Code 两日连发 v2.1.352/353：MCP 技能转 GA、按参数授权、earlier_results",
                    "summary": "12-18 Anthropic 连发两版 Claude Code：v2.1.352（112 项变更）新增 /code-review --stack 一次评审整条分支栈、MCP 工具按参数级 deny/ask 授权（如 create_pull_request(repo:acme*)）、/diff 按仓库分标签页；v2.1.353（20:34 UTC）将 MCP Server 提供的 Skills 转为 GA、为 claude -p --output-format json 增加 earlier_results（后台任务触发新轮次时带回上一轮答案）、新增 Linux 自托管 runner 代理公测与 --hide-token-from-sandbox，Code Review 不再报编译器可发现的错误、专注运行时 bug 并支持按 PR 导出成本 CSV。",
                    "impact": "MCP 生态从'接得通'走向'管得住'（按参数权限 + 技能 GA），跨分支评审与成本可控成为企业级 agent 高频需求；固定版本团队需重新锁定，一天多版跨度大。",
                    "source": "<a href=\"https://aicoder.com/news/news-20261219-anthropic-claude-code-2-1-353-mcp-skills-ga\" target=\"_blank\" rel=\"noopener\">AICoder</a> · 12-19；<a href=\"https://dev.classmethod.jp/en/articles/20261218-cc-updates-v2-1-352\" target=\"_blank\" rel=\"noopener\">DevelopersIO</a> · 12-18",
                    "time": "12-18"
                },
                {
                    "tag": "AI Coding",
                    "title": "OpenAI 发布 GPT-Live-1.2 全双工视频模型，成 Codex 默认语音模型",
                    "summary": "12-18 OpenAI 发布 GPT-Live-1.2，把全双工架构扩展到原生实时视频与手机屏幕共享，边听、边说、边看同步进行；成为 ChatGPT（iOS/Android）、Codex、Dots 的默认语音模型，API 经 WebRTC/WebSockets/SIP 提供，音频 0.05 美元/分钟、视频 0.07、待机 0.02。同日 Codex CLI 0.179.0 上线专注模式（Ctrl+X o）、Vim 风格对话复制、Cloud 任务置顶；OpenAI 另披露 15 万个内部窗口分析显示 Codex 做出的研究设计决策增长 16 倍，但 43% 受访者不确定智能体做了什么、判断正确率仅 45%。",
                    "impact": "模型层与工具端联动加速（两周内 Astra 进入 Copilot、成 Codex 默认）；'智能体自主性 vs 可监督性'的治理议题被官方数据坐实，部署长任务需配套人工审批闸门。",
                    "source": "<a href=\"https://aicoder.com/news/news-20261219-openai-gpt-live-1-2-full-duplex-video-api\" target=\"_blank\" rel=\"noopener\">AICoder</a> · 12-19；<a href=\"https://updateshub.net/source/openai-codex\" target=\"_blank\" rel=\"noopener\">Codex Updates Hub</a> · 12-18",
                    "time": "12-18"
                },
                {
                    "tag": "具身智能",
                    "title": "北京人形'万物·生'大会发布天轶 3.0 与 30 亿'共生计划'",
                    "summary": "12-19 北京人形机器人创新中心在亦庄举办'万物·生'全球生态伙伴大会，发布量产后级通用轮式人形机器人天轶 3.0（面向工业制造、物流仓储、电力运检、科研实验）；CTO 唐剑发布 Pelican-VL3.0、TG-WGI（曾登顶英伟达 RoboLab 榜单，公司自述）、Pelican-Unify2.0，明确'大小脑分层（VLM+VLA）'与'世界模型'双路线；CEO 熊友军发布'共生计划'，两年投入 30 亿元生态资源（千台本体学术共创、十万 GPU 小时算力扶持、千万元级场景悬赏）。现场以'我造我自己'为主题演示人形机器人装配同型号机器人。",
                    "impact": "30 亿生态投入与量产级本体发布是具身从技术验证走向规模化交付的信号；榜单排名为公司自述、未经第三方复核，'共生计划'为投入承诺而非已到位资金，需以季度出货核验。",
                    "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19；<a href=\"https://news.yunnan.cn/system/2026/12/18/034224174.shtml\" target=\"_blank\" rel=\"noopener\">央视新闻</a> · 12-18",
                    "time": "12-19"
                },
                {
                    "tag": "具身智能",
                    "title": "地平线发布 HoloWorld 开源框架，地瓜机器人芯片累计出货破 1000 万套",
                    "summary": "12-18 深圳地平线技术生态大会发布面向具身智能的 HoloWorld 开源模型框架，五大模块按'眼睛—小脑—大脑—协作'四层组织：LoFT 视觉基座、HoloMotion-2 全身运控、HoloBrain-0.5 通用操作、HWM-0 具身世界基座、HoloAgent-1 通用 Agent 框架。余凯判断'具身智能终局是端侧模型'。旗下地瓜机器人芯片累计出货突破 1000 万套、覆盖 100 多个品类、25 万开发者；车规芯片累计出货破 1700 万套，并发布 L4 超算平台征程 7P（2027 年推向市场）。",
                    "impact": "开源框架 + 千万级芯片出货构成'端侧模型'路线的落地支撑，利好机器人与车规芯片生态；出货与榜单为公司自述口径，开发者数量与实际活跃度需区分。",
                    "source": "<a href=\"https://www.ithome.com/list/2026-12-18.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-18 要闻</a> · 12-18",
                    "time": "12-18"
                }
            ]
        },
        {
            "key": "world", "label": "世界焦点", "region": "全球 · 地缘", "hue": "#be123c",
            "headline": "霍尔木兹油轮再触雷、八国外长呼吁降温；日本安保三文件引多方反应",
            "lead": "12-18 晚伊朗称霍尔木兹海峡以东又一艘油轮触雷，八国外长柏林联合声明呼吁降温；日本通过新版安保三文件（5 年防卫费增 54%）引发中韩朝强烈反应。",
            "items": [
                {
                    "tag": "中东",
                    "title": "霍尔木兹当晚第二艘油轮触雷，八国外长柏林联合声明呼吁防止升级",
                    "summary": "12-18 晚伊朗海军称，一艘油轮在霍尔木兹海峡以东海域关闭识别设备、无视警告触雷起火并停航，为当晚第二艘触雷起火油轮。伊朗外长阿拉格齐 17 日称'诉求得到满足前不会重开海峡'，革命卫队指挥官称水雷数量'可能与海峡里的鱼一样多'（首次公开展示水雷）。同日埃及、巴基斯坦、沙特、土耳其、法德意英八国外长在柏林发表联合声明，对美以伊冲突现状表示关切，强调依国际法保障霍尔木兹与曼德海峡航行自由。IMF PortWatch 数据显示海峡日均通行从战前 40.4 艘骤降至 0.4 艘。",
                    "impact": "美方称主要航道已清雷、伊方称水雷密布，双方说法对立、误判风险高；布油 12-18 收 90.02 美元（周涨 6.19%），海峡低通航是油价地缘溢价的核心引信。",
                    "source": "<a href=\"https://www.stcn.com/article/detail/4388078.html\" target=\"_blank\" rel=\"noopener\">证券时报</a> · 12-19；<a href=\"https://sputniknews.cn/20261218/1074710285.html\" target=\"_blank\" rel=\"noopener\">卫星通讯社</a> · 12-18",
                    "time": "12-18"
                },
                {
                    "tag": "俄乌",
                    "title": "俄乌互炸战略大桥进入'炸桥阶段'，节日停火三次各两天已敲定",
                    "summary": "12-18 凌晨克里米亚大桥再遭乌军袭击（指向仅存的铁路拱桥段，疑似'海王星'导弹多次命中），俄方称车辆通行一度暂停；18 日夜至 19 日凌晨俄军炸毁扎波罗热跨第聂伯河斜拉桥与第聂伯市梅列法—赫尔松铁路桥（乌军重要后勤线）。俄国防部已宣布节日停火三次、每次两天：12-24 至 12-26、12-31 至 2027-01-02、2027-01-06 至 01-08（普京与特朗普通话敲定）。和谈时间地点仍分歧，泽连斯基拒绝赴莫斯科、提议中立地点。",
                    "impact": "节日期限停火是低烈度窗口而非战事终止；互炸桥梁显示双方在停火前争夺谈判筹码，停火能否转化为'持久休战'（马克龙表态）仍存疑。",
                    "source": "<a href=\"https://mil.ifeng.com/c/8yy5eTuXFuO\" target=\"_blank\" rel=\"noopener\">凤凰网军事</a> · 12-19；<a href=\"https://military.china.com/news/13004177/20261218/50059714.html\" target=\"_blank\" rel=\"noopener\">中华网军事</a> · 12-18",
                    "time": "12-18 至 12-19"
                },
                {
                    "tag": "亚太安全",
                    "title": "日本通过新版安保三文件：5 年防卫费增 54%，首提研究核动力潜艇",
                    "summary": "12-18 日本内阁会议通过新版《国家安全保障战略》《国家防卫战略》《防卫力整备计划》：未来 5 年防卫预算增 54%（43 万亿→66.3 万亿日元）、2031 财年防务经费占 GDP 约 3%，强化反击能力与远程打击，首次写入'研究引进核动力潜艇'（2027 财年得出结论），继续将中国定位为'最大战略挑战'并首度写入中国'通过实战性演习提升行动熟练度'。中国外交部 18 日晚表示'强烈不满、坚决反对'、已提严正交涉；韩国就独岛主张强烈抗议并召见日方官员；朝中社称日本正成为'军事国家'。",
                    "impact": "数字与措辞锚定东北亚水下力量平衡与'再军事化'争议，是区域安全的中期变量；'研究'非'建造'、无核三原则表述松动留政策空间，后续以预算与装备实测核验。",
                    "source": "<a href=\"https://big5.china.com.cn/gate/big5/news.china.com.cn/2026-12/19/content_118820426.shtml\" target=\"_blank\" rel=\"noopener\">中国网/新华社</a> · 12-19；<a href=\"https://www.hunantoday.cn/news/xhn/202612/34556988.html\" target=\"_blank\" rel=\"noopener\">新湖南</a> · 12-18",
                    "time": "12-18"
                },
                {
                    "tag": "朝鲜半岛",
                    "title": "李在明与特朗普海湖庄园会谈：战权移交与驻韩美军费用分歧公开",
                    "summary": "12-18 韩国总统李在明在佛州海湖庄园与特朗普会谈，围绕战时作战指挥权移交与驻韩美军费用交换意见。李在明强调尽早移交战权、韩方已提升防卫费至 GDP 3.5% 目标；特朗普以对韩贸易逆差 900 亿美元为由扬言可能撤走驻韩美军，并多次把实际 2.85 万驻韩美军误称为 4.5 万。双方同意以明年上半年公布战权转换目标年度继续讨论。特朗普另称明年或与金正恩会面。",
                    "impact": "同盟议题公开分歧增加朝鲜半岛政策不确定性，战权移交时间表与驻韩美军规模是区域安全的观察点；特朗普表述多次失准，具体政策以官方后续声明为准。",
                    "source": "<a href=\"https://news.qq.com/rain/a/20261219A088WQ00\" target=\"_blank\" rel=\"noopener\">腾讯新闻/韩联社</a> · 12-19",
                    "time": "12-18"
                }
            ]
        }
    ]
}
print("special ok")

# ===== 四板块各 15 条：均为 12-18 白天之后的新增 / 周末消息面 / 下周展望 =====
D["sections"] = {}
D["sections"]["ai"] = [
    {"idx": "01", "tag": "AI Coding", "title": "Claude Code v2.1.353：MCP 技能 GA、earlier_results 与成本 CSV 导出",
     "summary": "12-18 20:34 UTC Anthropic 发布 Claude Code v2.1.353：MCP Server 提供的 Skills 从 beta 转正式 GA，Mods $.mcp.call 新增 asApp 参数调用仅 App 可见工具；headless 模式 claude -p --output-format json 新增 earlier_results，后台任务触发新轮次时带回上一轮答案；新增 Linux 自托管 runner 代理公测与 --hide-token-from-sandbox；Code Review 不再报编译器/类型检查器可发现的错误、专注运行时 bug，支持按 PR 导出成本 CSV。AWS Bedrock 上 Claude Opus 4.1 将于 2027-01-08 退役。",
     "why": "MCP 技能 GA 与 headless 可靠性直接影响企业级 agent 的规模化部署与 CI 流水线集成。",
     "impact": "团队升级前需核对 Bedrock 模型退役计划与自托管代理公测稳定性；成本 CSV 有利于精细化 token 预算。",
     "source": "<a href=\"https://aicoder.com/news/news-20261219-anthropic-claude-code-2-1-353-mcp-skills-ga\" target=\"_blank\" rel=\"noopener\">AICoder</a> · 12-19；<a href=\"https://claude-news.today/en/briefings/briefing-2026-12-19\" target=\"_blank\" rel=\"noopener\">Claude Daily Briefing</a> · 12-19",
     "time": "12-18 20:34 UTC"},
    {"idx": "02", "tag": "AI Coding", "title": "Claude Code v2.1.352：代码评审整栈与 MCP 按参数级授权",
     "summary": "12-18 发布的 v2.1.352 含 112 项变更（13 新功能/10 改进/6 安全/73 修复/10 破坏性变更）。新增 /code-review --stack 一次评审整条堆叠分支栈并按分支分组、--comment 可把发现发到对应分支 PR；/diff 按仓库分标签页；MCP 工具的 deny/ask 规则可精确到单个参数（如 create_pull_request(repo:acme*)）；新增 sandbox.network.allowLocalPorts；修复 macOS 粘贴文本导致会话终止、Linux/WSL 删除 worktree 误删挂载盘文件等。",
     "why": "跨分支评审与细粒度 MCP 权限是企业 agent 高频需求，参数级授权把安全边界从整工具细化到单参数。",
     "impact": "采用代理/自托管 runner 的团队需先读破坏性变更清单再升级；worktree 挂载盘修复对多仓库开发者是数据安全关键项。",
     "source": "<a href=\"https://dev.classmethod.jp/en/articles/20261218-cc-updates-v2-1-352\" target=\"_blank\" rel=\"noopener\">DevelopersIO</a> · 12-18",
     "time": "12-18"},
    {"idx": "03", "tag": "AI Coding", "title": "OpenAI Codex CLI 0.179.0 发布：专注模式、Vim 动作与 Cloud 任务置顶",
     "summary": "12-18 OpenAI Codex CLI 0.179.0（官方标注 12-17 UTC）上线：Ctrl+X o 同时隐藏两侧栏进入专注模式且不丢草稿；Vim 风格动作复制对话记录、选择模式回车打开链接；agents 概览可置顶 Cloud 任务；TUI 侧栏可在 macOS/Linux 用桌面文件管理器打开文件；/mcp login 支持服务器名自动补全。同期 0.180.0-alpha 系列持续发布。0.178.0 已把新对话默认模型切为 GPT-6.3 Astra、/status 显示月度花费并在 70%/85% 限额告警。",
     "why": "编码 agent 高频小步迭代叠加跨端同步，竞争焦点从模型转向编排层与开发体验。",
     "impact": "固定版本的团队需重新锁定（一天多版）；花费告警与专注模式有利于长任务成本与体验管理。",
     "source": "<a href=\"https://updateshub.net/source/openai-codex\" target=\"_blank\" rel=\"noopener\">Codex Updates Hub</a> · 12-18",
     "time": "12-18"},
    {"idx": "04", "tag": "AI Coding", "title": "OpenAI 发布 GPT-Live-1.2：原生全双工视频+屏幕共享，成 Codex 默认语音模型",
     "summary": "12-18 OpenAI 发布 GPT-Live-1.2（gpt-live-1.2），把全双工架构扩展到原生实时视频与手机屏幕共享，可同时听、说、看；成为 ChatGPT（iOS/Android）、Codex、Dots 默认语音模型，Plus/Pro/Business/Enterprise 用户可用，API 经 WebRTC/WebSockets/SIP 提供，新增 speech_eagerness 参数。定价：活跃音频 0.05 美元/分钟、含视频 0.07、待机 0.02。OpenAI 评测中 5 项视频基准与 5 项语音基准各 4 项第一或并列第一。",
     "why": "全双工音视频把 agent 从文本/语音扩展到看屏幕操作，是 computer-use 与实时助手的关键能力升级。",
     "impact": "厂商自评基准需第三方复核；按分钟计费叠加视频对长会话成本敏感，部署前需测算用量。",
     "source": "<a href=\"https://aicoder.com/news/news-20261219-openai-gpt-live-1-2-full-duplex-video-api\" target=\"_blank\" rel=\"noopener\">AICoder</a> · 12-19",
     "time": "12-18"},
    {"idx": "05", "tag": "AI Coding", "title": "GitHub Copilot 在 Xcode 正式 GA，用量指标 API 新增应用版本字段",
     "summary": "12-17 GitHub Copilot 作为内置编码助手在 Xcode 27.3 正式 GA，提供 agentic coding 能力；12-18 Copilot 用量指标 API 新增每个用户最后已知应用版本字段、修正 VS Code agent 计数。此前 Copilot app 已支持 interactive MCP Apps 公测，GPT-6.3 Astra 于 12-12 在 Copilot GA，云端会话支持 computer use 与 dotfiles 同步。12-18 另变更：MAI-Code-1.1-Flash 退役（指向 MAI Code 2 Flash）。",
     "why": "Copilot 覆盖 Xcode 补上苹果原生开发场景，IDE 全覆盖 + 用量可观测是企业采购的必要条件。",
     "impact": "苹果生态开发者获得官方 agentic 助手；模型退役与用量 API 变更需同步调整自动化脚本与成本看板。",
     "source": "<a href=\"https://releases.fru.dev/products/github-copilot\" target=\"_blank\" rel=\"noopener\">GitHub Copilot Release Notes</a> · 12-18",
     "time": "12-17 至 12-18"},
    {"idx": "06", "tag": "AI 研究", "title": "Anthropic 公布 Rattle：可验证到编译后 x86 可执行文件的依赖类型语言",
     "summary": "12-18 至 19 Anthropic 公布 Rattle——类 Rust 的依赖类型语言，默认内存安全，用 AnTT 证明助手为函数写前置/后置条件，编译器后端把 MIR 降级为 x86 可执行文件时会同步生成对应证明，可把通用程序的功能正确性一路验证到实际运行的二进制。属编程语言与形式化验证研究方向，非 Claude Code 功能。",
     "why": "对安全关键系统（仅信任源码类型检查器不够、需信任编译器与二进制）是衡量 AI 生成代码可信度边界的前沿探索。",
     "impact": "目前为研究项目、无生产工具链，短期无商业变现含义；可关注其对高可靠代码生成的长期影响。",
     "source": "<a href=\"https://claude-news.today/en/briefings/briefing-2026-12-19\" target=\"_blank\" rel=\"noopener\">Claude Daily Briefing</a> · 12-19",
     "time": "12-18 至 12-19"},
    {"idx": "07", "tag": "AI 治理", "title": "OpenAI 披露 Codex 研究设计决策增长 16 倍，可监督性成治理焦点",
     "summary": "12-18 OpenAI 发布博文：对 4 月 1 日至 11 月 30 日 15 万个内部上下文窗口分析显示，Codex 做出的研究设计决策增长 16 倍（同期流量增 8 倍），20% 的研究人员对话含至少一项智能体主导的设计决策；43% 受访者表示不确定智能体做了什么，相关判断正确率仅 45%，约 6% 的决策被研究人员事后提出异议。",
     "why": "官方数据量化了智能体自主性与可监督性的张力，是 agent 部署治理与审计的直接依据。",
     "impact": "部署长程 agent 需配套可解释日志与人工复核闸门；45% 判断正确率提示信任但验证不可省。",
     "source": "<a href=\"https://aicoder.com/news/news-20261219-openai-gpt-live-1-2-full-duplex-video-api\" target=\"_blank\" rel=\"noopener\">AICoder</a> · 12-19",
     "time": "12-18"},
    {"idx": "08", "tag": "AI 工具", "title": "Meta Muse Realtime Voice 向开发者开放，Claude quick write 支持跨应用听写",
     "summary": "12-18 两条工具进展：Meta 把驱动 Muse 助手的语音模型 Muse Realtime Voice 作为 API 向开发者开放，可置于任意 agent 前端；Claude 新增 quick write——几乎可在电脑上任何应用中听写/代写，并能在手机端实时翻译对话。另有 ChatGPT Sheets（ChatGPT Space 内共享电子表格协作）、企业 Frontier Safeguards（Claude 应用可向客户提供零数据保留 ZDR）。",
     "why": "语音入口与跨应用写作代理降低交互门槛，ZDR 与协作表格面向企业合规与团队场景。",
     "impact": "API 定价与可用性需实测；ZDR 能力对受监管行业采用 Claude 构建应用是正向信号。",
     "source": "<a href=\"https://ai-tldr.dev/releases/openai-dynamic-weird-machine-programming\" target=\"_blank\" rel=\"noopener\">AI/TLDR</a> · 12-18",
     "time": "12-18"},
    {"idx": "09", "tag": "具身智能", "title": "九部门印发人形机器人标准体系建设指南：2028 年完成至少 100 项关键标准",
     "summary": "12-18 工信部等九部门印发《国家人形机器人产业标准体系建设指南（2026 版）》：到 2028 年建成标准体系、完成至少 100 项关键标准制定，宣贯推广单位超 200 家。体系分基础共性、类脑与智算、肢体与部组件、整机与系统、应用、安全伦理六大板块，安全伦理贯穿设计—制造—部署—退役全生命周期；定位为准入、安全和互联互通的底线，不锁定技术路线，将与检测认证、场景准入、政府采购联动，TC8 将在养老家庭、电力特种、工业物流三大场景搭建测试床。",
     "why": "标准是规模化采购与产线验收的前提，直接决定具身智能能否从演示走入工厂订单。",
     "impact": "利好检测认证与头部本体厂；从产品竞赛到体系竞争，接口成本与安全责任仍待明确。",
     "source": "<a href=\"https://news.yunnan.cn/system/2026/12/18/034224174.shtml\" target=\"_blank\" rel=\"noopener\">央视新闻/云南网</a> · 12-18",
     "time": "12-18"},
    {"idx": "10", "tag": "具身智能", "title": "北京人形发布天轶 3.0 与 30 亿共生计划，演示机器人造机器人",
     "summary": "12-19 北京人形机器人创新中心万物·生大会发布量产级通用轮式人形机器人天轶 3.0（面向工业制造、物流仓储、电力运检、科研实验），CTO 唐剑发布 Pelican-VL3.0（百 B 级 VLM）、TG-WGI（登顶英伟达 RoboLab 榜单，公司自述）、Pelican-Unify2.0 世界模型；CEO 熊友军发布共生计划——两年投入 30 亿元生态资源，含千台本体学术共创、十万 GPU 小时算力扶持、千万元级场景悬赏。现场演示人形机器人装配同型号机器人。",
     "why": "量产级本体与 30 亿生态投入是具身从技术验证到规模化交付的标志性信号。",
     "impact": "榜单为公司自述、未经第三方复核；生态投入为承诺非已到位资金，需以季度出货与开发者活跃度核验。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "11", "tag": "具身智能", "title": "地平线发布 HoloWorld 开源框架，地瓜机器人芯片累计出货破 1000 万套",
     "summary": "12-18 地平线技术生态大会发布 HoloWorld 开源模型框架，五大模块按眼睛—小脑—大脑—协作四层组织：LoFT 视觉基座、HoloMotion-2 全身运控、HoloBrain-0.5 通用操作、HWM-0 世界基座、HoloAgent-1 通用 Agent。余凯判断具身智能终局是端侧模型。地瓜机器人芯片累计出货破 1000 万套、覆盖 100 多品类、25 万开发者/42 国；车规芯片累计破 1700 万套，发布 L4 超算平台征程 7P（2027 上市）。",
     "why": "开源框架 + 千万级芯片出货构成端侧模型路线的落地支撑，利好机器人与车规芯片生态。",
     "impact": "出货与开发者数为公司自述口径；开发者数量与实际活跃度需区分，端侧模型性能待第三方评测。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-18.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-18</a> · 12-18",
     "time": "12-18"},
    {"idx": "12", "tag": "具身智能", "title": "Physical Intelligence 发布 π1 基础模型：连续任务时长达上一代 10.6 倍",
     "summary": "12-16 至 18 传播，Physical Intelligence 发布 π1 机器人基础模型：80 亿参数，把机器人动作与语言、图像、视频一起纳入多模态预训练，官方自测连续完成任务时长达上一代 10.6 倍，具备跨机械臂零样本泛化能力，开放 API 早期测试申请（仅向部分合作伙伴）。同期亚马逊 Fauna Robotics 的 Sprout 已向英伟达、迪士尼、佐治亚理工、普林斯顿交付数百台（售价 5 万美元、仍需远程协助），赛力斯 AIROB 发布首款消费级四足机器人 Brio。",
     "why": "多模态预训练与跨本体泛化是具身通用大脑的关键指标，10.6 倍时长若可复现将显著降低人工介入。",
     "impact": "自测数据未经第三方复现；API 仅部分合作伙伴开放，商业化节奏与家庭落地仍需数年（CEO 自述）。",
     "source": "<a href=\"https://ai-tldr.dev/releases/openai-dynamic-weird-machine-programming\" target=\"_blank\" rel=\"noopener\">AI/TLDR</a> · 12-18",
     "time": "12-16 至 12-18"},
    {"idx": "13", "tag": "具身智能", "title": "特斯拉 Optimus 在加州做数据训练，招聘 22 个数据采集岗",
     "summary": "12-18 曝出特斯拉 Optimus 正在加州托伦斯服务中心做数据训练，招聘网站挂出 22 个数据采集岗（时薪 25.25–48 美元，操作员每日步行超 7 小时、携最重约 13.6 公斤设备）。马斯克回复认同 Optimus 或于 2027 年底为 Cybercab 清理并充电。此前年度股东大会口径：弗里蒙特已投产、目标年产能 100 万台、2027 年 Q4 前后规模化生产。周五特斯拉股价涨超 4% 部分受此催化。",
     "why": "数据采集岗规模是具身从演示走向真实场景训练的可量化信号，直接关联 2027 量产目标的可信度。",
     "impact": "招聘与产能目标为公司自述；2027 年底为展望时点，需以季度产线数据与实测任务成功率核验。",
     "source": "<a href=\"https://stock.eastmoney.com/a/202612193959486346.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-19",
     "time": "12-18"},
    {"idx": "14", "tag": "AI 生态", "title": "GCP 因条款怀疑暂停初创项目，AI 供应链地缘风险升温",
     "summary": "12-17 至 18 多条 AI 生态消息：谷歌因怀疑某初创违反 Gemini 条款暂停其整个 GCP 项目（未披露细节）；Meta 移除 Muse Spark Contributor 折扣模型 ID（调用成本大幅上升）；LangGraph 1.3.4 弃用 invoke/stream 的 step_timeout 参数，同步发布 checkpoint 4.4.1；TensorRT-LLM 发布 NVFP4 MLA 统一 4 位 KV 缓存与注意力方案。周末持续消化。",
     "why": "云平台的条款执行、模型迁移与 SDK 弃用直接影响开发者成本与部署稳定性。",
     "impact": "依赖折扣模型或旧参数的代码需尽快迁移；平台条款不确定性提示关键业务应保留多云冗余。",
     "source": "<a href=\"https://waper.ai/w/ai-developer-updates-3svx26/2026-12-17\" target=\"_blank\" rel=\"noopener\">Waper·AI 开发者更新</a> · 12-17",
     "time": "12-17 至 12-18"},
    {"idx": "15", "tag": "AI 科研", "title": "MIT 数学家借 Claude Code 验证 41 项猜想，1458 万行 Lean 代码全通过",
     "summary": "12-18 至 19 消息，MIT 数学家借助 Claude Code 独立验证 Alpöge 的 41 项猜想证明，生成 1458 万行 Lean 代码全部通过编译验证；同批 Anthropic 的 Claude Conjectures 公开数百条生物学猜想并设最高 1 亿美元验证资助。AI 对数学研究的影响被《科学》杂志评为 2026 年度头号突破。",
     "why": "形式化验证（Lean 编译通过）提供可机器核验的正确性，是 AI 参与严肃数学研究的可信证据。",
     "impact": "1458 万行代码全通过属可核验结果，但数学意义需同行评议；资助计划为激励措施、非已产生成果。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-18 至 12-19"}
]
print("ai ok")

# 【科技板块】重点苹果 / 国产安卓 / 鸿蒙，均为 12-18 白天之后新增；新增文字可按当期事实替换。
D["sections"]["tech"] = [
    {"idx": "01", "tag": "鸿蒙", "title": "HarmonyOS 7.0.0 设备量占比突破 90%，鸿蒙生态进入规模主导期",
     "summary": "12-19 IT之家鸿蒙之家报道，华为鸿蒙 HarmonyOS 7.0.0（API 26.0.0/1）设备量占比突破 90%，标志着鸿蒙新版本在存量设备中的渗透进入主导阶段。此前官方数据（截至 12-02）：搭载 HarmonyOS 5/6/7 的手机、平板、电脑终端突破 1.03 亿台，生态物联网设备超 14.8 亿台，注册开发者超 1200 万，应用与元服务超 46 万，为全球第三大移动操作系统。",
     "why": "版本占比跨过 90% 是生态从可用到常用的临界点，决定开发者投入与商业化节奏。",
     "impact": "规模门槛已过，下一阶段看应用活跃度与跨设备体验；占比数据来自第三方统计口径，需与官方活跃设备数区分。",
     "source": "<a href=\"https://hmos.ithome.com/\" target=\"_blank\" rel=\"noopener\">IT之家·鸿蒙之家</a> · 12-19；<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "02", "tag": "苹果", "title": "iPhone 18 机模曝光取消药丸状相机台，18e 改灵动岛+6.3 寸屏",
     "summary": "12-17 至 18 爆料者 Vadim Yuryev（Max Tech）放出 iPhone 18/18e/Air 2 机模：iPhone 18 取消药丸状 3D 玻璃相机台、改为两颗独立镜头+平面玻璃背板，为数年来相机凸起最薄；18e 弃刘海改灵动岛、屏幕从 6.1 寸增至 6.3 寸、增相机控制键，且与 18 共享机身/屏幕/背板/主板/A20 芯片/电池/Face ID，仅多一颗摄像头与 reposition 麦克风闪光灯。Air 2 则为双摄、机身更厚。9to5Mac、AppleInsider、PhoneArena 多源转载。",
     "why": "机模变化直接关系果链排产与换机预期，灵动岛下放与共享设计是判断苹果产品策略的关键信号。",
     "impact": "机模为供应链示意、三个版本互相矛盾（另有 Sonny Dickson 版本保留凸起），未官宣，需等彭博 Gurman 等二次确认，勿据此调整采购。",
     "source": "<a href=\"https://9to5mac.com/2026/12/18/iphone-18-iphone-air-2-dummy-leaks/\" target=\"_blank\" rel=\"noopener\">9to5Mac</a> · 12-18；<a href=\"https://appleinsider.com/articles/26/12/18/iphone-18e-will-gain-a-dynamic-island-because-it-shares-the-iphone-18s-design\" target=\"_blank\" rel=\"noopener\">AppleInsider</a> · 12-18",
     "time": "12-17 至 12-18（未官宣）"},
    {"idx": "03", "tag": "苹果", "title": "苹果中国区收紧账户换区：需绑定 +86 手机号、新增 90 天等待期",
     "summary": "12-19 IT之家报道，苹果收紧 Apple 账户限制：中国大陆账户需绑定 +86 手机号，并新增 90 天换区等待期（2027-01-21 生效）。同批苹果宣布 iPhone 6s Plus 与 iPhone XS Max 列入停产名单、不再提供任何官方硬件维修；Apple Savings 储蓄账户年利率随美联储加息上调 25bp 至 3.75%（与高盛合作、FDIC 保障）。",
     "why": "账户换区规则直接影响跨境数字服务与 App Store 区域策略，是观察苹果中国区合规与服务业务调整的信号。",
     "impact": "对中国区用户与开发者有实际影响，跨区购买/订阅需提前规划；规则为官方公告，具体执行以苹果条款为准。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19；<a href=\"https://iphone.ithome.com/\" target=\"_blank\" rel=\"noopener\">IT之家·iPhone</a> · 12-18",
     "time": "12-18 至 12-19"},
    {"idx": "04", "tag": "国产安卓", "title": "2027 年 TOP6 全员上阔直板：双层 OLED、原生背屏、万级大电池在列",
     "summary": "12-19 IT之家爆料，2027 年 TOP6 安卓厂商将全员推出阔直板机型，有望带来双层 OLED、原生背屏、万级大电池等配置。此前 12-17 消息称华为 nova 阔直板手机 1 月初登场（工程机黑白红配色、沿用 Pura X View 模板）；华为 Pura X View 阔直板上市百天破 200 万台，大小阔折叠累计约 360 万台。",
     "why": "阔直板成为安卓阵营集体方向，是形态创新与差异化竞争的新焦点，直接关系 2027 上半年新机排产。",
     "impact": "全员上阔直板为爆料预测、未官宣；双层 OLED/万级电池等配置落地节奏与成本需以发布会为准。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19；<a href=\"https://hmos.ithome.com/\" target=\"_blank\" rel=\"noopener\">IT之家·鸿蒙之家</a> · 12-17",
     "time": "12-17 至 12-19（爆料）"},
    {"idx": "05", "tag": "鸿蒙", "title": "HUAWEI 标回归：中国电信天翼麦芒 50 开售，麒麟 8020+8800mAh 电池 2599 元起",
     "summary": "12-19 IT之家报道，时隔五年 HUAWEI 标回归，中国电信天翼终端麦芒 50 开售，搭载麒麟 8020 芯片与 8800mAh 大电池，2599 元起。同批华为 Mate80 Pro Max 风驰版 16+512G 京东 5501 元（定价 8499 元，支持国补）；余承东现身鸿蒙智行智界品牌之夜揭秘 60+ 项创新技术。",
     "why": "HUAWEI 标回归与运营商渠道合作是华为终端生态扩展与新增长点的信号。",
     "impact": "大电池+麒麟芯片下探至 2599 元档，利好中端市场覆盖；实际销量需以首销数据核验。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "06", "tag": "苹果", "title": "iPhone 版 Skydive AI 智能体 Poki 登场：动嘴就能刷小红书",
     "summary": "12-19 IT之家报道，iPhone 版 Skydive AI 智能体 Poki 登场，用户动嘴即可完成刷小红书等操作，被评价为比 Siri 更好用。此前 12-17 至 18 已有消息称微信 iOS 版液态玻璃将开启灰度、REDMI K90 刷入 iOS 26 可 120 帧运行，App Store 上架安卓虚拟机应用，移动生态出现双向互通的实验性松动。",
     "why": "第三方智能体在 iOS 上实现跨 App 操作，是 agent 落地消费端与 Siri 能力差距的观察点。",
     "impact": "第三方智能体依赖 iOS 辅助功能与审核政策边界，存在稳定性与合规风险；Siri 的应对值得跟踪。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "07", "tag": "国产科技", "title": "法拉第未来正式退出整车制造：12 年烧 40 亿美元",
     "summary": "12-19 IT之家报道，贾跃亭造车梦碎——法拉第未来（FF）12 年烧掉 40 亿美元后正式宣布退出整车制造。同批比亚迪第三代秦 PLUS EV 上市（限时 9.69 万–10.69 万元，被称为史上最强）、《黑神话：悟空》制作人冯骥评价 GPT-6.3 Astra 慘绝人寰。",
     "why": "FF 退出是新能源车洗牌与造车新势力资本退潮的标志性事件，与比亚迪平价车型放量形成对照。",
     "impact": "造车门槛与资金消耗再次被验证，尾部新势力出清加速；比亚迪低价策略利好份额但压缩行业毛利。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "08", "tag": "苹果", "title": "谷歌发布 Gemini Helium 模型：比 Hydrogen 更快更省，xhigh 编程速度最快达 2 倍",
     "summary": "12-19 01:07 IT之家报道，谷歌发布 Gemini Helium 模型，官方称比 Hydrogen 更快更省，xhigh 档编程速度最快达 2 倍。这是谷歌在编程与推理效率维度对前沿模型的最新迭代，周末持续发酵。",
     "why": "编程速度与推理成本是 agent 大规模部署的核心约束，效率提升直接影响模型选型。",
     "impact": "厂商自测速度数据需第三方基准复核；模型迭代加速意味着固定版本团队需更频繁评估迁移收益。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19 01:07"},
    {"idx": "09", "tag": "国产科技", "title": "苹果 iPhone 20 周年新品阵容曝光：史上最大规模",
     "summary": "12-19 IT之家报道，古尔曼曝光苹果 iPhone 20 周年（2027 年）新品阵容，被称为史上最大规模；此前消息称苹果 2027 年初优先更新平价产品线（iPhone 18、MacBook Air、MacBook Neo 在列），iPhone 18/18e/Air 2 预计 2027 年春季。",
     "why": "20 周年产品线与平价机回归节奏是判断苹果 2027 出货结构与销量曲线的关键变量。",
     "impact": "曝光阵容未官宣、型号标识符为间接信号，可信度有限；需以秋季发布会官宣为准。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19（爆料）"},
    {"idx": "10", "tag": "国产科技", "title": "徐直军：明后年华为终端可能遇到暂时困难",
     "summary": "12-19 IT之家报道，华为轮值董事长徐直军表示明后年华为终端可能遇到暂时困难。此前 12-13 徐直军称今年经营规模有望突破万亿创历史新高、2026 年昇腾发货超百万片，未来五年有望 10 倍增长。两番表态形成'当下高增长、明后年承压'的对照。",
     "why": "作为华为终端高层的公开预判，是对供应约束与增长可持续性的罕见直白表述。",
     "impact": "暂时困难指向供应与成本压力（存储涨价），需以季度出货与财报核验；不掩盖当前增长势头，也不宜忽视风险提示。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "11", "tag": "国产安卓", "title": "DeepSeek V4.1 Flash-1214 发布：Agent 能力全面提升，强化长程复杂任务",
     "summary": "12-19 IT之家报道，DeepSeek 发布 V4.1 Flash-1214 版本，Agent 能力全面提升，强化长程复杂任务执行能力。这是 DeepSeek 在编码与智能体方向的最新迭代，与 OpenAI/Anthropic 的 agent 竞争形成对标。",
     "why": "国产模型在 agent 与长程任务维度的迭代，是判断国产 AI coding 竞争力的重要进展。",
     "impact": "发布信息与能力提升为官方口径，需以第三方 benchmark 与实际代码库盲测验证；长程任务的可靠性待实测。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "12", "tag": "苹果", "title": "微软 Win11 原生应用团队灵魂人物离职，成立不到 9 个月",
     "summary": "12-19 IT之家报道，微软 Windows 11 原生应用团队成立不到 9 个月，灵魂人物宣布离职。同期消息：微软警告部分 Win11 更新失败需重装系统修复、提前后量子时代安全升级时间表。",
     "why": "核心人物变动与更新故障反映 Win11 生态建设的组织波动，关系 Windows 平台体验与开发者信心。",
     "impact": "人事变动为单一事件、不宜过度解读；Win11 更新故障对普通用户有实际影响，建议关注官方修复进展。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-19.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-19",
     "time": "12-19"},
    {"idx": "13", "tag": "国产科技", "title": "微软后量子安全升级提前，苹果 iOS 27.4 Beta 支持图像搜索",
     "summary": "12-18 至 19 系统侧更新：微软宣布提前后量子时代安全升级时间表（CNBC）；苹果 iOS/iPadOS 27.4 开发者预览版 Beta 发布（内部版本 24D5036h），Safari 地址栏新增图像搜索、修复 TLS 证书相关问题、iPhone Duo 壁纸配动态选项；苹果 SF Symbols 图标库新增语义/视觉搜索与命令行支持。",
     "why": "后量子安全与系统搜索能力是操作系统层的长期方向，关系安全合规与用户体验升级。",
     "impact": "Beta 版功能可能变动，正式版以苹果发布为准；后量子升级对企业安全规划有前瞻意义。",
     "source": "<a href=\"https://iphone.ithome.com/\" target=\"_blank\" rel=\"noopener\">IT之家·iPhone</a> · 12-16 至 18",
     "time": "12-16 至 12-19"},
    {"idx": "14", "tag": "国产安卓", "title": "苹果 iPhone 18 摄像头隐私漏洞细节披露：已于 10 月修复",
     "summary": "12-18 IT之家报道，安全研究员 Mustafa Calap 于 12-15 公开研究，披露苹果已于 2026 年 10 月修复的 iPhone 摄像头隐私漏洞细节——绿灯不亮时照样可能录像。同批研究指出 iOS 27.3 改动曾触发旧漏洞导致 iCloud 私有中继暴露 IP 地址（@mysk_co 12-15 披露）。",
     "why": "摄像头指示灯与私有中继是用户隐私的物理/逻辑保障，漏洞细节披露提醒及时更新系统。",
     "impact": "漏洞已于 10 月修复，用户保持系统更新即可；iOS 27.3 的 iCloud 中继问题需关注后续补丁。",
     "source": "<a href=\"https://iphone.ithome.com/\" target=\"_blank\" rel=\"noopener\">IT之家·iPhone</a> · 12-18",
     "time": "12-15 披露 / 12-18 报道"},
    {"idx": "15", "tag": "鸿蒙", "title": "鸿蒙也有安卓模拟器：Ohdroid 登陆华为应用市场，microG 与 Magisk 开箱即用",
     "summary": "12-17 鸿蒙之家报道，名为 Ohdroid 的应用登陆华为应用市场，可在鸿蒙设备上运行安卓应用，microG 与 Magisk 开箱即用（类比 11 月上架 App Store 的 Andarium）。此外 HarmonyOS 2026 年度先锋榜于 12-08 发布，展示 1 亿用户的生态新变化。",
     "why": "安卓兼容层在鸿蒙与 iOS 双端出现，是移动生态壁垒实验性松动的信号，关系应用迁移与开发者适配。",
     "impact": "第三方兼容工具存在稳定性与合规风险，非官方能力；对开发者而言需关注平台政策是否实质放宽。",
     "source": "<a href=\"https://hmos.ithome.com/\" target=\"_blank\" rel=\"noopener\">IT之家·鸿蒙之家</a> · 12-17",
     "time": "12-17"}
]
print("tech ok")

# 【金融板块】周末消息面 + 下周展望，均为 12-18 白天之后新增；新增文字可按当期事实替换。
D["sections"]["fin"] = [
    {"idx": "01", "tag": "美股", "title": "美股三连涨完成 V 型反转：纳指周涨 5.51%、标普 +3.33%、道指 +1.19%",
     "summary": "12-18 周五美股三大指数全线收涨（道指 49,574.63 +1.23%、标普 7,301.33 +1.46%、纳指 24,888.18 +1.92%），连续第三日反弹。本周二纳指创年内新低、道指纳指抹平年内涨幅，周三至周五暴力反弹重返正收益。全周纳指累涨 5.51%、标普 +3.33%、道指 +1.19%。Anthropic 单日涨近 13%、市值破 2 万亿美元（12-21 开盘前纳入纳斯达克 100，被动买盘约 190 亿美元）；存储股逆势大跌，美光 −6.22%、闪迪 −4.38%。周末休市，不虚构收盘。",
     "why": "V 型反转由空头回补与 7.6 万亿美元期权到期触发的动量逼空推动，是判断反弹持续性的关键背景。",
     "impact": "高盛提示月末养老金买盘由 630 亿降至 320 亿美元，12-21 比本周五更关键；延续需新买家入场，不宜外推为趋势反转。",
     "source": "<a href=\"https://www.jwview.com/jingwei/html/12-19/701238.shtml\" target=\"_blank\" rel=\"noopener\">中新经纬</a> · 12-19；<a href=\"https://stock.eastmoney.com/a/202612193959486346.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-19",
     "time": "12-18 收盘 / 12-19 复盘"},
    {"idx": "02", "tag": "美联储", "title": "CME：1 月加息 25bp 概率 87.3%，威廉姆斯点名 AI 投资推高通胀",
     "summary": "12-18 CME 美联储观察显示，2027 年 1 月加息 25bp 概率 87.3%、维持不变 12.7%；到 3 月累计加息 50bp 概率 62.8%、25bp 33.6%、按兵不动 3.6%。纽约联储主席威廉姆斯周五表示，AI 投资激增造成需求先于供给，通胀驱动从供应冲击转向需求冲击，需要略高一些的利率，并把通胀回落 2% 时间推迟至 2029 年。克利夫兰联储哈马克、芝加哥联储古尔斯比亦强调仍需加息。",
     "why": "加息概率与联储官员表态是短端利率与风险资产定价的核心锚。",
     "impact": "白宫施压（特朗普批美联储高度政治化、贝森特公开批评）与联储反施压升级，Greg Ip 提示政治施压或反令官员更鹰派以彰显独立性。",
     "source": "<a href=\"https://www.chnfund.com/article/6b8152fe-429b-217d-9406-3a2598408ed8\" target=\"_blank\" rel=\"noopener\">中国基金报</a> · 12-18；<a href=\"https://wallstreetcn.com/articles/3788478\" target=\"_blank\" rel=\"noopener\">华尔街见闻</a> · 12-19",
     "time": "12-18"},
    {"idx": "03", "tag": "宏观预测", "title": "CBO 全面上调增长与利率预期：2027 年二季度联邦基金利率升至 4.5%",
     "summary": "美东 12-18，美国国会预算办公室（CBO）发布最新经济预测：2026 年实际 GDP 增长 2.6%（2 月预测 2.2%），2027 年放缓至 2.2%；PCE 今年四季度同比 3.7%（此前 2.7%），通胀到 2029 年才降至 2.1%。预计有效联邦基金利率从今年四季度 3.9% 升至 2027 年一季度 4.2%、二季度 4.5%，四季度回落 4.4%；10 年期美债 2027 年前三季度维持 5%。失业率 2026 年底 4.0% 升至 2029 年底 4.1%。",
     "why": "CBO 由 2 月预计 2026 年降息转为 2027 年上半年继续加息，政策路径十个月内大幅逆转。",
     "impact": "能源价格（伊朗战争）与 AI 投资是两大上行风险源，构成本周金价承压的宏观背景；长端 5% 压制高估值资产。",
     "source": "<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261219071204a7301f76\" target=\"_blank\" rel=\"noopener\">财联社/CBO</a> · 12-19",
     "time": "12-18 发布"},
    {"idx": "04", "tag": "黄金", "title": "现货金周五跌 0.98% 连跌两周，周末快照 3,675.10 与日收盘序列分列",
     "summary": "12-18 周五现货黄金收跌（伦敦金现 −0.98% 报 3,657.45，COMEX 黄金期货 −1.59% 报 3,675.10，本周累跌约 1.83%–2%），连续第二周录得周线跌幅。周末快照：neodata 伦敦金现 12-19 06:00:00 报 3,675.10（−1.59%，昨结 3,734.60）；金投网 05:59:57 报 3,657.33（−1.00%）；金十 12:02 报 3,657.92（−0.99%）。各源差异源于抓价时点与结算基准不同。与 RSI Monitor UTC 日收盘序列（12-18 收 3,657.45）分列不混用。",
     "why": "美元走强（连涨八周逼近 21 个月高位）+ 美债收益率上行（10Y 约 4.99%）+ 联储鹰派是金银走弱三条直接因素。",
     "impact": "公开源刷新约 1–3 分钟、非逐笔秒级；周末快照与日收盘口径不同，技术推演箱体 3,641–3,854 非投资建议。",
     "source": "<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN202612190324289769c76b\" target=\"_blank\" rel=\"noopener\">格隆汇</a> · 12-19；<a href=\"https://qihuo.jin10.com/topic/internal_external_price_converter.html\" target=\"_blank\" rel=\"noopener\">金十数据</a> · 12-19 12:02",
     "time": "12-18 收盘 / 12-19 06:00 快照"},
    {"idx": "05", "tag": "美元", "title": "美元指数 12-19 报 106.44 涨 0.34%，两年内首次连涨八周",
     "summary": "周末快照：美元指数（DINIW）12-19 05:58:01 报 106.44（+0.36/+0.34%，今开 106.11、昨收 106.08、高 106.47/低 105.81），年初至今 +8.31%、52 周高 106.65；新浪 06:18 报 106.4397。纽约汇市尾市口径 12-18 收 106.292（+0.23%）。美元两年内首次连涨八周，逼近 21 个月高位，对贵金属与新兴市场资金形成压制。",
     "why": "美元连涨周数与高度是判断黄金、新兴市场与人民币汇率压力的核心变量。",
     "impact": "机构预测 2027 年美元贸易加权跌约 3%（高盛）、美元指数目标 105（大摩）或 97（ING，二季度重启跌势）；当前强势与机构看空形成分歧。",
     "source": "<a href=\"https://finance.sina.com.cn/money/forex/hq/DINIW.shtml\" target=\"_blank\" rel=\"noopener\">新浪财经</a> · 12-19 06:18；<a href=\"https://bond.eastmoney.com/a/202612193959517719.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-19",
     "time": "12-19 05:58 快照"},
    {"idx": "06", "tag": "加密", "title": "比特币 12-19 报约 45,862 美元涨超 2.4%，场外连续交易周末照常波动",
     "summary": "12-18 BTC 日线收 45,702.8 美元（+2.08%，CoinGlass 口径，盘中低 43,817.8/高 46,154.2）；12-19 进行中 46,791.2（+2.35%）。财联社 12-19 07:08 报 45,862（涨超 2.4%），21 财经 07:15 报 45,706.6（+0.47%）。以太坊涨超 6% 报 1,525。过去 24 小时全市场超 8.7 万人爆仓。BTC 为 7×24 场外连续品种，无交易所收盘价，各源因截取时点不同存在数百美元差异。",
     "why": "加密资产周末照常交易，是观察全球风险偏好与流动性的实时窗口。",
     "impact": "比特币年内累计跌约 50%（21 财经口径 −49.73%），本轮为反弹而非趋势反转；技术枢轴与阻力位推演非投资建议。",
     "source": "<a href=\"https://www.coinglass.com/zh-TW/currencies/BTC/historical-data/2026\" target=\"_blank\" rel=\"noopener\">CoinGlass</a> · 12-19；<a href=\"https://www.sfccn.com/2026/12-19/zNMDE1MjBfMjM0MzgzNQ.html\" target=\"_blank\" rel=\"noopener\">南方财经</a> · 12-19",
     "time": "12-19 07:08"},
    {"idx": "07", "tag": "原油", "title": "布油收 90.02 美元周涨 6.19%，霍尔木兹低通航支撑油价",
     "summary": "12-18 国际油价收盘涨跌不一：WTI 1 月合约 −0.32% 收 81.25 美元/桶（周涨 5.25%），布伦特 2 月合约 +0.4% 收 90.02 美元/桶（周涨 6.19%），创近两个月最大周涨幅。核心驱动是霍尔木兹海峡通航骤降——周末仅 5 艘货船通过、周日无记录（前一周末 31 艘）；伊朗外长称诉求满足前不重开海峡。高盛预计 2027 年底布油降至 77–79 美元、但上半年存净上行风险。",
     "why": "油价是地缘风险溢价最直接的传导器，也通过通胀预期影响加息路径与金银走势。",
     "impact": "美国商业原油库存高企（此前意外累库约 1742 万桶）制约单边上涨；若海峡低通航持续，保险与运费抬升将传导至现货与成品油。",
     "source": "<a href=\"https://www.sfccn.com/2026/12-19/zNMDE1MjBfMjM0MzgzNQ.html\" target=\"_blank\" rel=\"noopener\">南方财经/21 财经</a> · 12-19",
     "time": "12-18 收盘 / 12-19 暗盘"},
    {"idx": "08", "tag": "美债", "title": "10Y 美债收益率升至 4.989% 逼近 5%，全曲线单日上行 6–11bp",
     "summary": "12-18 美债收益率集体上涨：2 年期 4.812%（+11.04bp）、5 年期 4.825%、10 年期 4.989%（+8.83bp）逼近 5% 关口、30 年期 5.372%（+6.39bp）。CBO 预计 10 年期美债 2027 年前三季度维持 5%、四季度 4.9%。同时美债期权市场出现 2007 年有记录以来最大单日期权未平仓增幅，押注 10 年期收益率 1 月议息会议前跌破 4%——对冲加息过度或 AI 泡沫破裂的尾部风险。",
     "why": "长端利率是估值锚，5% 关口与创纪录的看跌期权异动暴露市场对政策路径的巨大分歧。",
     "impact": "若 10Y 持续高于 5%，压制高估值成长股；期权异动提示尾部风险定价升温，不宜单边押注。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612183958373452.html\" target=\"_blank\" rel=\"noopener\">东方财富·隔夜欧美</a> · 12-18；<a href=\"https://wallstreetcn.com/articles/3788478\" target=\"_blank\" rel=\"noopener\">华尔街见闻</a> · 12-19",
     "time": "12-18 收盘"},
    {"idx": "09", "tag": "美国数据", "title": "密歇根消费者信心终值升至 56.4 创 10 个月高点，通胀预期降温",
     "summary": "12-18 周五密歇根大学公布：12 月消费者信心指数终值上升近 5 点至 56.4，高于经济学家预期中值，为 10 个月最高，连续第二个月回升。消费者预计未来一年物价上涨 3.5%（2 月以来最低），未来 5–10 年年均涨幅 3.2%。同周美国初请失业金人数降至 18.1 万创逾 57 年新低，但多州网络攻击令数据失真、需审慎看待。",
     "why": "消费者信心与通胀预期是消费韧性与通胀路径的软指标，直接影响加息叙事。",
     "impact": "信心回升与通胀预期降温有利于软着陆叙事，但初请数据受网络攻击干扰，单一数据不宜过度解读。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612193959486346.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-19；<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261219070840b62445f7\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-19",
     "time": "12-18"},
    {"idx": "10", "tag": "下周日历", "title": "圣诞缩短周：周三 PCE + Q3 GDP 终值密集，周四提前收盘、周五休市",
     "summary": "下周（12-21 至 12-25）为圣诞假期缩短周：周一无重要美国数据（中国 LPR）；周二谘商会消费者信心（11 月 103.3）；周三 08:30 ET 集中公布 11 月 PCE/核心 PCE（核心环比预期 +0.2%、同比 3.3%）、Q3 GDP 终值（预期 +4.3%）、耐用品订单（−0.5%）、个人收支（+0.3%）、新屋销售（约 −6%）；周四初请（18.9 万）且美股 13:00、债市 14:00 提前收盘；周五圣诞节美股/欧股全线休市。12-30 美联储会议纪要是下一个重磅事件。",
     "why": "周三 PCE 是美联储最看重的通胀指标、也是本年度最后一个重磅数据。",
     "impact": "假期周流动性稀薄，单条数据影响被放大；核心 PCE 超 3.3% 强化 1 月加息、低于预期或触发加息过度重定价。",
     "source": "<a href=\"https://www.newsquawk.com/headlines/newsquawk-weekly-economic-release-21st---25th-december-2026\" target=\"_blank\" rel=\"noopener\">Newsquawk</a> · 12-18；<a href=\"https://cleartape.ai/markets/economic-calendar-zh\" target=\"_blank\" rel=\"noopener\">Clear Tape</a> · 12-18",
     "time": "12-21 至 12-25"},
    {"idx": "11", "tag": "A 股", "title": "12-18 A 股分化：沪指 +0.10% 守 3600、创业板 −1.19%，资金切向消费与区域主题",
     "summary": "12-18 周五 A 股分化：沪指微涨 0.10% 报 3,619.74，科创 50 涨 0.28%；深成指跌 0.84% 报 10,722.55，创业板指跌 1.19% 报 2,338.39。两市成交约 1.35 万亿元、缩量，超 3700 只个股下跌。资金从科技硬件切向旅游、航运、海南自贸等主题。港股恒指涨 0.61% 报 22,006.64、国企 +0.56%、恒科 −0.03%，南向单日净卖出 126.49 亿港元。周末休市，以上为 12-18 收盘定稿。",
     "why": "指数分化与资金主线切换是判断市场风格与拥挤度的直接证据。",
     "impact": "科技硬件拥挤度下降与消费/区域接力能否延续是下周节奏观察点；南向净卖出与地量成交显示观望情绪。",
     "source": "<a href=\"https://caifuhao.eastmoney.com/news/20261219091933590538980\" target=\"_blank\" rel=\"noopener\">东方财富财富号</a> · 12-19",
     "time": "12-18 收盘"},
    {"idx": "12", "tag": "全球央行", "title": "全球紧缩同步但节奏分化：美联储 4.00–4.25%、日央行 1.5%、欧央行存款 2.75%",
     "summary": "本周主要央行动作汇总：美联储 12-09 加息 25bp 至 4.00%–4.25%（年内第二次）；日本央行 12 月第三次加息 25bp 至 1.5%（31 年高位）；欧洲央行 12-17 年内第三次加息 25bp 至存款利率 2.75%；英国央行以 5:4 维持 4%（暗示 2 月或加息）；墨西哥央行 4:1 维持 6.25%；印度央行意外加息 50bp 至 6.0%；加拿大央行 12-09 加息至 2.75%。",
     "why": "全球央行同步紧缩但节奏分化，是汇率利差与资金流向的核心驱动。",
     "impact": "日本央行加息至 31 年高位叠加明年继续加息预期，日元套息交易再定价可能比英欧决议更快传导至科技股与加密资产。",
     "source": "<a href=\"https://bond.eastmoney.com/a/202612193959517719.html\" target=\"_blank\" rel=\"noopener\">东方财富·国际金融要情</a> · 12-19",
     "time": "12-18 汇总"},
    {"idx": "13", "tag": "2027 展望", "title": "高盛/大摩标普目标 8700 点，AI 资本开支可持续性成牛市唯一关键变量",
     "summary": "临近年末，高盛、摩根士丹利、瑞银、摩根大通、贝莱德密集发布 2027 展望：标普 500 目标落在 8000–8700 点（高盛/大摩 8700、瑞银 8200、摩根大通资管 8000）。一致判断是盈利增速从 2026 高基数回落（高盛 36%→11%、大摩 37%→13%），牛市延续关键在于 AI 资本开支可持续性——大摩预计超大规模云厂商 2027 资本开支约 1.703 万亿美元。高盛提示 AI 对 2026 标普盈利增长贡献达 62%，放缓冲击可能大于实体经济。",
     "why": "机构目标位与盈利增速判断是对 2027 年市场空间的系统性预期。",
     "impact": "席勒 CAPE 39.3 倍处 97% 历史分位、贝莱德与瑞银将全球股票调至中性；AI 兑现能力是最大分歧点，目标位非承诺。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202611203936127311.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-19 复盘；<a href=\"https://caifuhao.eastmoney.com/news/20261117052535223114470\" target=\"_blank\" rel=\"noopener\">东方财富·大摩</a> · 12-17",
     "time": "12-19 复盘（展望发布于 11 月）"},
    {"idx": "14", "tag": "2027 展望", "title": "外资看中国现分歧：高盛上调 H 股至超配、大摩偏好 A 股",
     "summary": "高盛 2027 中国市场策略将 H 股由中性上调至区域超配、A 股下调至平配，预计 MSCI 中国到 2027 年底约 +23% 空间、沪深 300 目标 4500 点（盈利 +15%、远期 PE 约 9.8 倍）。摩根士丹利相反偏好 A 股：恒指 26000、国企 8700、沪深 300 目标 4550、MSCI 中国 76 点；超配材料、工业、IT、金融，医疗上调至超配、互联网下调至低配。共同关注点：美联储加息、全球债券收益率高企、IPO 限售股解禁。",
     "why": "外资对中国资产的方向分歧是判断 2027 年北向/南向资金与板块配置的重要参考。",
     "impact": "目标位为机构预测、非承诺；年初全球债券收益率与解禁是短期扰动项，配置调整需结合自身风险偏好（不构成投资建议）。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261120A0B63Z00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-19 复盘",
     "time": "12-19 复盘（展望发布于 11 月）"},
    {"idx": "15", "tag": "人民币", "title": "12-18 中间价 6.7060 升 27bp，周末沿用官方值不重算",
     "summary": "央行授权 CFETS 公布，12-18 09:15 人民币兑美元中间价 6.7060，较 12-17 的 6.7087 调升 27bp；欧元 7.1905、100 日元 4.1495、港元 0.85591、英镑 8.5711、澳元 4.3204，MOP 官方 1.2041 原始口径（人民币 1 元对 1.2041 澳门元，未推算）。在岸 6.7027、离岸 6.7099。周末休市无新中间价，沿用 12-18 官方值，以央行最终公告为准。",
     "why": "中间价由贬转升与美元高位回落同步，是观察人民币汇率预期的基准。",
     "impact": "周末不重算，下周一中间价是验证升值持续性的第一窗口；MOP 采用官方原始口径、交叉矩阵为数学套算非成交价。",
     "source": "<a href=\"https://www.chinanews.com/cj/2026/12-18/10750787.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-18；<a href=\"https://www.chinamoney.com.cn/chinese/bkccpr/\" target=\"_blank\" rel=\"noopener\">中国货币网</a> · 12-18",
     "time": "12-18 09:15 官方"}
]
print("fin ok")

# 【地缘板块】周末消息面 + 下周展望，均为 12-18 白天之后新增；新增文字可按当期事实替换。
D["sections"]["geo"] = [
    {"idx": "01", "tag": "中东", "title": "霍尔木兹当晚第二艘油轮触雷，八国外长柏林联合声明呼吁防止升级",
     "summary": "12-18 晚伊朗海军称，一艘油轮在霍尔木兹海峡以东海域关闭识别设备、无视警告触雷起火并停航，为当晚第二艘触雷起火油轮。伊朗外长阿拉格齐 17 日称诉求满足前不会重开海峡，革命卫队指挥官称水雷数量可能与海峡里的鱼一样多（首次公开展示水雷）。同日埃及、巴基斯坦、沙特、土耳其、法德意英八国外长在柏林发表联合声明，对美以伊冲突现状表示关切，强调依国际法保障霍尔木兹与曼德海峡航行自由。IMF PortWatch 数据显示海峡日均通行从战前 40.4 艘骤降至 0.4 艘。",
     "why": "美方称主要航道已清雷、伊方称水雷密布，双方说法对立、误判风险高。",
     "impact": "布油 12-18 收 90.02 美元（周涨 6.19%），海峡低通航是油价地缘溢价的核心引信；油轮触雷说法为伊朗单方公布、未经独立核查。",
     "source": "<a href=\"https://www.stcn.com/article/detail/4388078.html\" target=\"_blank\" rel=\"noopener\">证券时报</a> · 12-19；<a href=\"https://sputniknews.cn/20261218/1074710285.html\" target=\"_blank\" rel=\"noopener\">卫星通讯社</a> · 12-18",
     "time": "12-18"},
    {"idx": "02", "tag": "中东", "title": "伊朗称启动打破海上封锁行动，警告或对美军舰船先发制人打击",
     "summary": "12-18 新华社报道，伊朗最高国家安全委员会秘书雷扎伊称伊朗已启动打破美国海上封锁的行动、已向武装力量下达第一道命令；伊朗陆军战略研究中心主任普尔达斯坦 16 日警告，若美方继续封锁，不排除近期对执行封锁的美军舰船采取先发制人打击。美军中央司令部 14 日称海峡主要航道已清雷保持畅通；自 7 月恢复封锁以来已迫使 170 艘商船改变航向。伊朗货币里亚尔大幅贬值、生活必需品涨价。",
     "why": "美伊对海峡控制权的较量持续近 10 个月，先发制人警告是冲突升级的潜在风险点。",
     "impact": "美方清雷与伊方管控说法明显对立；双方仍处于不战不和状态，任何误判都可能快速推高油价与避险需求。",
     "source": "<a href=\"https://news.china.com.cn/2026-12/18/content_118819809.shtml\" target=\"_blank\" rel=\"noopener\">中国网/新华社</a> · 12-18",
     "time": "12-18"},
    {"idx": "03", "tag": "俄乌", "title": "俄乌互炸战略大桥进入炸桥阶段，节日停火三次各两天已敲定",
     "summary": "12-18 凌晨克里米亚大桥再遭乌军袭击（指向仅存铁路拱桥段，疑似海王星导弹多次命中），俄方称车辆通行一度暂停；18 日夜至 19 日凌晨俄军炸毁扎波罗热跨第聂伯河斜拉桥与第聂伯市梅列法—赫尔松铁路桥（乌军重要后勤线）。俄国防部宣布节日停火三次、每次两天：12-24 至 12-26、12-31 至 2027-01-02、2027-01-06 至 01-08（普京与特朗普通话敲定）。19 日俄国防部称在 149 个区域打击乌军，乌方称打击俄斯塔夫罗波尔 3 座油库。",
     "why": "节日期限停火是低烈度窗口而非战事终止，互炸桥梁显示双方在停火前争夺谈判筹码。",
     "impact": "若乌方破坏停火俄将对等回应；停火能否转化为马克龙所说的持久休战仍存疑，核心领土分歧未解。",
     "source": "<a href=\"https://mil.ifeng.com/c/8yy5eTuXFuO\" target=\"_blank\" rel=\"noopener\">凤凰网军事</a> · 12-19；<a href=\"https://static.nfnews.com/content/202607/20/c12641716.html\" target=\"_blank\" rel=\"noopener\">南方+/央视</a> · 12-19",
     "time": "12-18 至 12-19"},
    {"idx": "04", "tag": "俄乌", "title": "泽连斯基拒绝赴莫斯科谈判，提议中立地点会晤；和谈时间仍分歧",
     "summary": "12-16 泽连斯基接受法国采访时拒绝普京赴莫斯科谈判邀请，称俄、乌、白俄均不适合作为会晤地点，建议瑞士、沙特、阿联酋、卡塔尔、土耳其或法美作为地点，并呼吁三方会晤邀请欧洲参与。俄副外长加卢津称愿继续三方谈判但谈具体时间地点为时过早。彭博 16 日报道普京有信心在 2027 年 6 月前控制顿巴斯剩余领土后谈判（知情人士口径、需审慎看待），仍反对乌加入北约。",
     "why": "和谈时间地点与形式分歧明显，是判断冲突能否走向实质谈判的关键。",
     "impact": "领土与安全保障核心分歧未解，不宜把 4–9 天低烈度停火窗口外推为持久和平；普京意图报道为匿名信源。",
     "source": "<a href=\"https://military.china.com/news/13004177/20261218/50059714.html\" target=\"_blank\" rel=\"noopener\">中华网军事</a> · 12-18",
     "time": "12-16 至 12-18"},
    {"idx": "05", "tag": "欧盟", "title": "欧盟正式通过第 22 轮对俄制裁，俄方称不可接受将同等回应",
     "summary": "12-17 欧盟正式通过对俄第 22 轮制裁方案，涉及金融、加密货币、能源和海运等领域，将限制与 64 家俄罗斯金融机构交易、把 74 艘船舶列入影子船队制裁名单，并对参与对乌作战的俄军人实施签证和入境限制。俄外交部发言人扎哈罗娃 18 日称欧盟制裁不可接受、俄方将同等且及时回应，并批评欧盟一边输送武器（拟向乌移交 8 架 F-16）一边谋求参与谈判。同日欧盟领导人同意推进乌克兰入盟进程、全面开启入盟谈判。",
     "why": "制裁升级与入盟进程并行，是俄乌冲突外交维度的最新进展。",
     "impact": "制裁对俄金融与影子船队的实际效果待观察；俄方回应与武器输送争议可能进一步降低谈判可能性。",
     "source": "<a href=\"http://www.shhjyg.com/shaqjyg/shaqjyg/xwdt/u1ai2504.html\" target=\"_blank\" rel=\"noopener\">国安新闻速递/新华社</a> · 12-18",
     "time": "12-17 至 12-18"},
    {"idx": "06", "tag": "亚太安全", "title": "日本通过新版安保三文件：5 年防卫费增 54%，首提研究核动力潜艇",
     "summary": "12-18 日本内阁会议通过新版《国家安全保障战略》《国家防卫战略》《防卫力整备计划》：未来 5 年防卫预算增 54%（43 万亿→66.3 万亿日元）、2031 财年防务经费占 GDP 约 3%，强化反击能力与远程打击，首次写入研究引进核动力潜艇（2027 财年得出结论），继续将中国定位为最大战略挑战并首度写入中国通过实战性演习提升行动熟练度。中国外交部 18 日晚表示强烈不满、坚决反对、已提严正交涉，指其严重背离专守防卫原则、严重挑战战后国际秩序。",
     "why": "防卫费增幅为战后最高、核动力潜艇表述为首次，是日本安保政策转向的标志性事件。",
     "impact": "无核三原则表述松动留政策空间；研究非建造，后续以预算与装备实测核验；区域安全再平衡是中长期变量。",
     "source": "<a href=\"https://big5.china.com.cn/gate/big5/news.china.com.cn/2026-12/19/content_118820426.shtml\" target=\"_blank\" rel=\"noopener\">中国网/新华社</a> · 12-19",
     "time": "12-18"},
    {"idx": "07", "tag": "亚太安全", "title": "韩朝对日本安保文件强烈反应：韩国抗议独岛主张，朝中社称日本成军事国家",
     "summary": "12-18 韩国外交部强烈抗议日本新版安保文件再次声称对独岛（日称竹岛）拥有主权、召见日本驻韩使馆总括公使，国防部同日发声明并召见日本驻韩武官。朝中社 18 日发表评论称日本正成为军事国家，指控其谋求先发制人打击能力与可发射远程导弹的核动力潜艇，警告日本部署的先发制人手段越多、其境内被列为打击目标的地区就越多。日本驻华使馆回应称对中国对外姿态与军事动向深感关切。",
     "why": "中韩朝对同一文件的连锁反应显示东北亚安全困境的循环强化。",
     "impact": "朝方把日本装备升级转化为自身发展导弹的理由，安全博弈持续；独岛主权争议是日韩关系的长期摩擦点。",
     "source": "<a href=\"https://www.hunantoday.cn/news/xhn/202612/34556988.html\" target=\"_blank\" rel=\"noopener\">新湖南</a> · 12-18；<a href=\"https://news.qq.com/rain/a/20261218A0H3MU00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-18",
     "time": "12-18"},
    {"idx": "08", "tag": "朝鲜半岛", "title": "李在明与特朗普海湖庄园会谈：战权移交与驻韩美军费用分歧公开",
     "summary": "12-18 韩国总统李在明在佛州海湖庄园与特朗普会谈，围绕战时作战指挥权移交与驻韩美军费用交换意见。李在明强调尽早移交战权、韩方已提升防卫费至 GDP 3.5% 目标；特朗普以对韩贸易逆差 900 亿美元为由扬言可能撤走驻韩美军，并多次把实际 2.85 万驻韩美军误称为 4.5 万。双方同意以明年上半年公布战权转换目标年度继续讨论。特朗普另称明年或与金正恩会面、希望李在明与金正恩对话。",
     "why": "同盟议题公开分歧增加朝鲜半岛政策不确定性，战权移交与驻韩美军规模是区域安全观察点。",
     "impact": "特朗普表述多次失准，具体政策以官方后续声明为准；韩方自主防卫诉求与美方费用诉求的博弈将持续。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261219A088WQ00\" target=\"_blank\" rel=\"noopener\">腾讯新闻/韩联社</a> · 12-19",
     "time": "12-18"},
    {"idx": "09", "tag": "中东", "title": "以政府计划给哈马斯四个月解除武装期限，否则不排除重占加沙城",
     "summary": "12-18 据《以色列时报》、新华社报道，以总理艾森科特领导的政府计划给哈马斯四个月时间解除武装，否则以军将发起大规模军事行动、可能包括重新占领加沙城；计划一个月内开始施压缴械，若哈马斯拒绝将强行收缴。艾森科特称以军将在可预见未来继续在加沙保持最强有力部署、这种情况不会很快结束；数百名加沙巴勒斯坦人正按美国提出的和平计划在埃及接受警察培训。哈马斯目前仅同意储存武器库。",
     "why": "解除武装期限是加沙停火后安排能否推进的关键节点，直接关系地区稳定。",
     "impact": "四个月期限与强行收缴表态为以方计划、尚未执行；哈马斯立场与约 5000 名滞留学员问题使前景复杂。",
     "source": "<a href=\"https://www.chinanews.com/gj/2026/12-19/10751504.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-19；<a href=\"https://app.xinhuanet.com/news/article.html?articleId=202612191ffac996f66240b79e90e48198a61735\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-19",
     "time": "12-18"},
    {"idx": "10", "tag": "中东", "title": "美国务卿鲁比奥会见黎巴嫩总统，讨论三方框架与解除真主党武装",
     "summary": "当地时间 12-19 美国国务卿鲁比奥在华盛顿会见黎巴嫩总统奥恩，讨论美黎以三方框架协议落实情况。美国国务院声明说，双方讨论了解除黎巴嫩真主党武装、摧毁其恐怖主义基础设施、在黎实现和平等事宜，鲁比奥重申美国支持落实三方框架协议。",
     "why": "黎巴嫩方向的框架协议落实是中东多点局势中的外交进展之一。",
     "impact": "解除真主党武装涉及黎国内政治与安全格局，落地难度大；与加沙、伊朗方向形成联动观察。",
     "source": "<a href=\"https://static.nfnews.com/content/202607/20/c12641716.html\" target=\"_blank\" rel=\"noopener\">央视新闻/南方+</a> · 12-19",
     "time": "12-19"},
    {"idx": "11", "tag": "东南亚", "title": "菲律宾副总统莎拉·杜特尔特被弹劾定罪，终身不得担任公职",
     "summary": "12-17 菲律宾参议院弹劾法庭以 15 票支持、4 票反对、1 票弃权判定副总统莎拉·杜特尔特有罪（达到 14 票定罪门槛）。根据菲宪法，莎拉被免职、不得继续担任公职，并失去 2028 年总统选举资格。莎拉是前总统罗德里戈·杜特尔特长女，今年 2 月宣布参选 2028 总统，被指控任期内拥有来源不明财富等。",
     "why": "菲律宾副总统被定罪免职是该国政局的重大变化，影响 2028 大选格局与对华政策 continuidad。",
     "impact": "菲防长特奥多罗此前称中国在黄岩岛周边行动增加，而总统府、外交部倾向缓和，菲内部对华政策分歧公开。",
     "source": "<a href=\"http://www.shhjyg.com/shaqjyg/shaqjyg/xwdt/u1ai2504.html\" target=\"_blank\" rel=\"noopener\">国安新闻速递/新华网</a> · 12-18",
     "time": "12-17"},
    {"idx": "12", "tag": "南海", "title": "三亚海事局发布航行警告：12-23 至 12-31 南海部分海域军事训练禁入",
     "summary": "据中国海事局网站消息，三亚海事局发布航行警告，12 月 23 日至 12 月 31 日南海部分海域进行军事训练、禁止驶入。菲律宾军方 12-16 称中国今年在西菲律宾海的活动范围扩大、部署从重数量转向重能力，预算 2027 年延续；菲方持续与日菲相互准入协定、菲越后勤支援备忘录等理念相近国家加强伙伴关系。",
     "why": "军事训练禁航与周边国家表态是南海态势的高频观察点。",
     "impact": "航行警告为常规军事训练安排；区域安全博弈持续，菲方表态为其单方口径、需交叉核验。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261218A05AYL00\" target=\"_blank\" rel=\"noopener\">央视军事/腾讯新闻</a> · 12-18；<a href=\"https://www.cna.com.tw/news/aopl/202612160293.aspx\" target=\"_blank\" rel=\"noopener\">中央社</a> · 12-16",
     "time": "12-16 至 12-18"},
    {"idx": "13", "tag": "俄罗斯", "title": "普京称 2026 年控制超 8000 平方公里，俄军总长指北约强化北极军事存在",
     "summary": "12-17 普京在俄国防部部务扩大会议称，2026 年俄军已控制超过 8000 平方公里土地，首批萨尔马特洲际导弹已投入战斗值班，将按期推进三位一体核力量现代化。俄总参谋长格拉西莫夫 18 日称北约每年向北极派出战略侦察/巡逻机约 300 架次、举行多达 20 场大型演习，并称新削减战略武器条约已到期、新军控谈判前景不乐观；另称西方对乌综合援助超 6000 亿美元。",
     "why": "核力量现代化与北极军事存在是战略平衡与军控体系变化的重要信号。",
     "impact": "新削减战略武器条约到期后缺乏管控机制，军控谈判前景渺茫；北极军事化趋势需持续跟踪。",
     "source": "<a href=\"https://news.yunnan.cn/system/2026/12/19/034225157.shtml\" target=\"_blank\" rel=\"noopener\">新华网/云南网</a> · 12-19",
     "time": "12-17 至 12-18"},
    {"idx": "14", "tag": "欧洲", "title": "法国与丹麦签署意向书研究紫菀导弹组装维修线，千岛群岛发生 7.0 级地震",
     "summary": "12-18 法国与丹麦签署意向书，研究在丹麦设立紫菀（ASTER）导弹组装和维修生产线的可行性。同日 20:54 千岛群岛发生 7.0 级地震（震源深度 80 千米），中国驻札幌总领馆提醒领区公民防范余震。西班牙瓜达拉哈拉省山火过火面积达 1.6 万公顷、约 800 人转移；秘鲁丘帕卡市以南 5.1 级地震已致 5 人死亡。",
     "why": "欧洲防务产能合作与自然灾害是区域安全与人道动态的补充观察。",
     "impact": "防务生产线合作反映欧洲补产能需求；地震与山火信息供在相关地区的公民参考，以官方通报为准。",
     "source": "<a href=\"https://static.nfnews.com/content/202607/20/c12641716.html\" target=\"_blank\" rel=\"noopener\">央视新闻/南方+</a> · 12-19",
     "time": "12-18"},
    {"idx": "15", "tag": "拉美", "title": "伊拉克总理：不再允许民兵武装派别独立存在，全员纳入人民动员组织",
     "summary": "12-18 伊拉克总理媒体办公室声明，总理兼武装部队总司令扎伊迪说，今后将不再允许民兵武装派别独立存在，所有民兵武装派别相关人员都将纳入人民动员组织、服从伊武装部队总司令命令。此外委内瑞拉马杜罗此前在纽约出庭主张司法豁免权、要求美方撤销起诉（延续事件）。",
     "why": "伊拉克整合民兵武装是其国内安全与主权治理的重要举措，关系地区力量格局。",
     "impact": "整合命令的执行效果取决于各派别配合程度；中东多线局势下伊拉克的稳定具有外溢影响。",
     "source": "<a href=\"https://m.voc.com.cn/xhn/news/202612/34556393.html\" target=\"_blank\" rel=\"noopener\">新湖南/央视</a> · 12-19",
     "time": "12-18"}
]
print("geo ok")

# ===== 报价卡：周末口径——黄金 12-19 06:00 带秒快照（跌红），纳指/标普为 12-18 周五收盘（涨绿） =====
# q-badge 语义：黄金为 live 快照（淡靛圆点），美股为 settled 收盘定稿（淡青对勾）；随 name 渲染，类名勿删。
D["quotes"] = [
    {"name": "现货黄金 XAU/USD（美元/盎司，现价）<span class=\"q-badge live\">06:00 快照</span>",
     "price": "3,675.10", "chg": "−59.50　−1.59%", "note": "", "dir": "down"},
    {"name": "纳斯达克 IXIC（12-18 收盘）<span class=\"q-badge settled\">收盘定稿</span>",
     "price": "24,888.18", "chg": "+468.00　+1.92%", "note": "", "dir": "up"},
    {"name": "标普500 SPX（12-18 收盘）<span class=\"q-badge settled\">收盘定稿</span>",
     "price": "7,301.33", "chg": "+104.73　+1.46%", "note": "", "dir": "up"}
]

# ===== 七姐妹：沿用报价结构，股价为 12-18 周五收盘，news/read/source 改周末窗口新增 =====
D["mag7"] = [
    {"idx": "1", "title": "苹果 AAPL", "quote": "周五收盘涨 2.75%（12-18）；Apple 账户中国区收紧换区（+86 手机号 + 90 天等待期，2027-01-21 生效）",
     "news": "12-18 苹果随美股大涨 2.75%；iPhone 18/18e/Air 2 机模曝光（18 取消药丸状相机台、18e 改灵动岛 6.3 寸屏，未官宣），中国区账户收紧换区、iPhone 6s Plus/XS Max 列入停产不再提供硬件维修；Apple Savings 年利率上调至 3.75%。",
     "read": "股价受大盘反弹提振，但机模为爆料、账户政策收紧为官方，产品信号与监管调整并存。",
     "source": "IT之家 12-19、9to5Mac/AppleInsider 12-18、东方财富 12-19"},
    {"idx": "2", "title": "微软 MSFT", "quote": "周五收盘涨 2.95%（12-18）；量子安全升级提前、Win11 原生应用团队灵魂人物离职",
     "news": "12-18 微软随大盘涨 2.95%；宣布提前后量子时代安全升级时间表（CNBC），同时警告部分 Win11 更新失败需重装修复；Win11 原生应用团队成立不到 9 个月灵魂人物离职。Copilot 在 Xcode 27.3 正式 GA、用量指标 API 新增应用版本字段。",
     "read": "安全升级提前体现前瞻布局，但更新故障与核心人事变动是短期扰动。",
     "source": "IT之家 12-19、CNBC 12-18、GitHub Copilot Release Notes 12-18"},
    {"idx": "3", "title": "谷歌 GOOGL", "quote": "周五收盘涨 0.92%（12-18）；发布 Gemini Helium 模型，xhigh 编程速度最快达 2 倍",
     "news": "12-19 谷歌发布 Gemini Helium 模型，官方称比 Hydrogen 更快更省、xhigh 档编程速度最快达 2 倍；12-18 因怀疑某初创违反 Gemini 条款暂停其整个 GCP 项目（未披露细节）。周五股价涨 0.92%。",
     "read": "模型效率迭代利好 agent 部署成本，但平台条款执行的不确定性提示多云冗余必要性。",
     "source": "IT之家 12-19、Waper·AI 开发者更新 12-17、东方财富 12-19"},
    {"idx": "4", "title": "亚马逊 AMZN", "quote": "周五收盘涨 1.91%（12-18）；Fauna Robotics 的 Sprout 机器人已交付数百台",
     "news": "12-18 亚马逊随大盘涨 1.91%；旗下 Fauna Robotics 的 Sprout 机器人已向英伟达、迪士尼、佐治亚理工、普林斯顿交付数百台、计划扩至数千台（售价 5 万美元、仍需远程协助、CEO 承认进家庭需数年）。",
     "read": "具身布局稳步推进但仍处早期，短期股价更多受大盘与 AWS 预期驱动。",
     "source": "东方财富 12-19、AI/TLDR 12-18"},
    {"idx": "5", "title": "英伟达 NVDA", "quote": "周五收盘涨超 2%（12-18）；参议院要求 1 月就芯片走私公开作证",
     "news": "12-18 英伟达随半导体板块涨超 2%（周四曾 +11.75%）；美国参议院要求英伟达董事会明年 1 月就芯片走私公开作证、拒绝则发传票；外交电报揭露经台湾走私 12 亿美元 Blackwell Ultra 芯片（延续事件）。地平线称具身智能终局是端侧模型，与英伟达端侧布局形成呼应。",
     "read": "股价受 AI 交易回暖与空头回补提振，但芯片走私调查是合规与出口管制的持续风险。",
     "source": "东方财富 12-19、IT之家 12-18、腾讯新闻 12-18"},
    {"idx": "6", "title": "Meta META", "quote": "周五收盘涨 1.23%（12-18）；Muse Realtime Voice 语音模型向开发者开放",
     "news": "12-18 Meta 随大盘涨 1.23%；把驱动 Muse 助手的语音模型 Muse Realtime Voice 作为 API 向开发者开放；另移除 Muse Spark Contributor 折扣模型 ID（调用成本大幅上升）。扎克伯格迎来首个儿子（马斯克评论）。",
     "read": "语音模型开放扩展生态，但折扣模型移除抬高开发者成本，需评估迁移。",
     "source": "AI/TLDR 12-18、Waper 12-17、IT之家 12-19"},
    {"idx": "7", "title": "特斯拉 TSLA", "quote": "周五收盘涨超 4%（12-18）；Optimus 加州做数据训练、招聘 22 个采集岗",
     "news": "12-18 特斯拉涨超 4%，为七姐妹中涨幅最大；Optimus 正在加州托伦斯服务中心做数据训练、招聘 22 个数据采集岗（时薪 25.25–48 美元）；马斯克认同 Optimus 或于 2027 年底为 Cybercab 清理充电，此前股东大会口径为 2027 Q4 前后规模化生产。",
     "read": "Optimus 数据训练招聘是量产目标的可量化信号，股价受此与大盘反弹双重催化。",
     "source": "东方财富 12-19、IT之家 12-18"}
]

# ===== 美国经济日历：周末版写下周（12-21 至 12-25）+ 跨年关键窗口，≥15 项，pending 按待公布计 =====
CAL_SRC = "美国劳工统计局(BLS)/经济分析局(BEA)/人口普查局/Clear Tape 经济日历/Newsquawk"
D["cal"] = [
    {"name": "中国 12 月 LPR", "time": "12-21 09:00（北京）", "prev": "1Y 3.0% / 5Y 3.5%", "expect": "料连续第 19 个月维持不变", "actual": "待公布", "note": "纪录低位不变，政策重心在结构工具", "impact": "影响人民币汇率与国内流动性预期", "source": "中国人民银行/Trading Economics", "pending": True},
    {"name": "芝加哥联储全国活动指数（11月）", "time": "12-21 08:30 ET", "prev": "见美联储", "expect": "关注经济动能", "actual": "待公布", "note": "周一无其他重要美国数据", "impact": "对市场影响有限，补充区域活动信号", "source": CAL_SRC, "pending": True},
    {"name": "谘商会消费者信心指数（12月）", "time": "12-22 10:00 ET＝23:00 北京", "prev": "103.3（2025-01 来最高）", "expect": "关注是否延续高位", "actual": "待公布", "note": "与密歇根信心终值（56.4 创 10 月高）互为印证", "impact": "信心走强支撑消费与软着陆叙事", "source": CAL_SRC, "pending": True},
    {"name": "ADP 就业四周均值（截至 12-05 周）", "time": "12-22 08:15 ET", "prev": "见 ADP", "expect": "关注就业动能", "actual": "待公布", "note": "初请 18.1 万受网络攻击失真，ADP 提供交叉验证", "impact": "就业边际变化影响加息定价", "source": CAL_SRC, "pending": True},
    {"name": "11 月 PCE 物价指数 / 核心 PCE", "time": "12-23 08:30 ET＝21:30 北京", "prev": "10 月 PCE 环比 +0.3%", "expect": "核心环比 +0.2%、同比 3.3%", "actual": "待公布", "note": "美联储最看重的通胀指标，本年度最后重磅数据", "impact": "超 3.3% 强化 1 月加息（当前 87.3%）；低于预期或触发加息过度重定价", "source": "美国经济分析局(BEA)/Clear Tape", "pending": True},
    {"name": "Q3 实际 GDP 终值（第三次估计）", "time": "12-23 08:30 ET＝21:30 北京", "prev": "二读年化 +4.3%", "expect": "确认 +4.3%", "actual": "待公布", "note": "与 PCE 同场公布", "impact": "增长韧性验证，影响软着陆与加息平衡判断", "source": "美国经济分析局(BEA)", "pending": True},
    {"name": "11 月个人收入 / 支出", "time": "12-23 08:30 ET", "prev": "见 BEA", "expect": "均 +0.3%", "actual": "待公布", "note": "与 PCE 同源", "impact": "消费韧性验证，影响四季度增长预期", "source": "美国经济分析局(BEA)", "pending": True},
    {"name": "11 月耐用品订单（初值）", "time": "12-23 08:30 ET", "prev": "见人口普查局", "expect": "−0.5%", "actual": "待公布", "note": "资本品订单受 AI 投资拉动", "impact": "企业投资意愿风向标，影响制造业与科技硬件", "source": "美国人口普查局/Clear Tape", "pending": True},
    {"name": "11 月新屋销售", "time": "12-23 10:00 ET＝23:00 北京", "prev": "10 月 +14.2%", "expect": "环比约 −6% 至 −8.7%", "actual": "待公布", "note": "住房为 2027 增长主要拖累（大摩口径）", "impact": "走弱强化降息预期、压制建材与地产链", "source": "美国人口普查局/Clear Tape", "pending": True},
    {"name": "达拉斯联储截尾均值 PCE（11月）", "time": "12-23 11:00 ET", "prev": "见达拉斯联储", "expect": "关注通胀广度", "actual": "待公布", "note": "另类通胀指标，交叉验证核心 PCE", "impact": "若同步走高强化通胀黏性叙事", "source": "达拉斯联储/Newsquawk", "pending": True},
    {"name": "首次申领失业金（12-19 当周）", "time": "12-24 08:30 ET＝21:30 北京", "prev": "前周上修 +8000", "expect": "18.9 万人", "actual": "待公布", "note": "周四美股 13:00、债市 14:00 提前收盘", "impact": "假期周流动性薄、单条数据影响放大", "source": "美国劳工部/Clear Tape", "pending": True},
    {"name": "日本 11 月失业率", "time": "12-24 07:30 北京", "prev": "2.4%", "expect": "维持 2.4%", "actual": "待公布", "note": "与东京 CPI 同日", "impact": "为日央行 1.5% 利率路径提供就业依据", "source": "日本总务省/Newsquawk", "pending": True},
    {"name": "日本 12 月东京 CPI（核心）", "time": "12-24 07:30 北京", "prev": "核心见总务省", "expect": "核心同比 3.2%", "actual": "待公布", "note": "全国 CPI 的领先指标", "impact": "强化日央行继续加息预期、日元套息平仓风险", "source": "日本总务省/Trading Economics", "pending": True},
    {"name": "圣诞节休市", "time": "12-25（周五）", "prev": "—", "expect": "美股、欧股、英股全线休市", "actual": "休市", "note": "日本有数据、欧美休市；Newsquawk  desk 关闭至 1-03", "impact": "流动性极薄，节前仓位调整放大波动", "source": "Newsquawk/Clear Tape", "pending": True},
    {"name": "美联储 12 月会议纪要", "time": "12-30 14:00 ET", "prev": "12-09 加息 25bp", "expect": "关注内部分歧与 2027 路径", "actual": "待公布", "note": "欧美市场休市、流动性极薄", "impact": "鹰派分歧或延续加息叙事，是跨年首个重磅事件", "source": "美联储/clearTape", "pending": True},
    {"name": "美国初请失业金（12-26 当周）", "time": "12-31 08:30 ET", "prev": "见 BLS", "expect": "关注年初就业", "actual": "待公布", "note": "跨年窗口", "impact": "为 1 月 FOMC 前的就业面提供最后参考", "source": "美国劳工部/Clear Tape", "pending": True},
    {"name": "美联储 FOMC 利率决议", "time": "2027-01-27 至 01-28", "prev": "4.00%–4.25%", "expect": "CME 1 月加息 25bp 概率 87.3%", "actual": "待公布（下下月）", "note": "列此供前瞻、不计入下周待公布", "impact": "决定 2027 上半年加息路径起点", "source": "美联储/CME FedWatch（公开报道口径）", "pending": True}
]

# ===== 数字先知：沿用 OLD 三报告结构与概率，仅更新 intro/limited/subtitle/time/source 时点至周末 =====
D["oracle"] = OLD["oracle"]
D["oracle"]["intro"] = ("digital-oracle 方法论（五铁律）：只用可核验交易数据、显式推理、3+ 信号交叉、标注时间窗、结构化输出。"
    "本期为 12-19 周六版，周末休市：信号采用最近交易日 12-18 周五收盘（纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%、道指 49,574.63 +1.23%、"
    "10Y 美债 4.989%、DXY 106.44、WTI 81.25/布油 90.02）与周末快照（现货金 12-19 06:00 报 3,675.10、BTC 12-19 07:08 报 45,862）；"
    "下周展望以 12-23 PCE + Q3 GDP 终值、12-30 会议纪要、2027-01-27/28 FOMC 为主要触发点。所有概率为情景判断非预测承诺，三报告各合计 100%，时间窗见各报告。")
D["oracle"]["limited"] = ("本环境受限源（如实声明，不编造）：Polymarket / Kalshi / Deribit / CoinGecko / BIS / CFTC 端点不可达；"
    "CME FedWatchProvider 被 CME 403 拦截（1 月加息概率 87.3% 为公开报道口径，12-18 多源一致）；Yahoo 期权链 429 限流；Stooq 反爬。"
    "本期可用：westock/neodata 结构化行情（美股 12-18 收盘、DXY 12-19 05:58、伦敦金 12-19 06:00）、CoinGlass BTC（12-19）、"
    "公开财经媒体（新华社/财联社/东方财富/中新经纬/华尔街见闻，双源核验一致）。周末休市无周末成交价；黄金快照与 RSI Monitor UTC 日收盘序列分列不混用；"
    "BTC 为场外连续交易品种、周末照常波动。")
for r in D["oracle"]["reports"]:
    r["subtitle"] = r.get("subtitle", "").replace("12-18 早间更新", "12-19 周末更新").replace("时间窗 12-18 至 12-23", "时间窗 12-19 至 12-30")
    r["time"] = "12-19 至 12-30"
    suffix = "；12-19 周末版：美股 V 型反转周线收涨（纳指周 +5.51%）、1 月加息 87.3%、12-23 PCE 为本年度最后重磅数据、12-30 会议纪要。"
    if suffix not in r["source"]:
        r["source"] = r["source"] + suffix

# ===== 版本标识：周末版 · WEEKEND（数据驱动，App.tsx 版本组件无需改） =====
D["edition"] = {
    "theme": "night",
    "label": "周末版 · WEEKEND",
    "date": "2026年12月19日 · 星期六",
    "time": "行情更新 12:05 · 北京时间"
}

# 写出：原文 HTML 引用逐字保留，只替换当期数据与文案
with io.open(SRC, "w", encoding="utf-8") as f:
    json.dump(D, f, ensure_ascii=False, indent=2)

# 自检：条目数 / 概率合计 / 无畸形链接 / 顶层字段齐全（防白屏）
assert all(len(D["sections"][k]) == 15 for k in ("ai", "tech", "fin", "geo")), "板块条目数不足 15"
assert len(D["mag7"]) == 7, "七姐妹不足 7"
assert len(D["cal"]) >= 15, "日历不足 15"
assert len(D["special"]["cats"]) == 4 and all(len(c["items"]) == 4 for c in D["special"]["cats"]), "特辑结构错误"
assert len(D["oracle"]["reports"]) == 3, "oracle 报告数错误"
assert len(D["fx"]) == 9 and all(len(r["cells"]) == 9 for r in D["fx"]), "汇率矩阵结构错误"
assert all(len(v["dates"]) == len(v["values"]) == len(v["changes"]) for v in D["chartData"].values()), "折线数组长度不一致"
assert sorted(D.keys()) >= ["cal", "chartData", "edition", "fx", "mag7", "oracle", "quotes", "sections", "special"], "顶层字段缺失"
for r in D["oracle"]["reports"]:
    s = sum(float(row[1].replace("%", "")) for row in r["probRows"])
    assert abs(s - 100) < 0.01, "oracle 概率合计非 100: %s" % s
print("data.json written OK: sections 15x4, mag7 7, cal %d, special 4x4, oracle 3, chartData %s" % (len(D["cal"]), {k: len(v["dates"]) for k, v in D["chartData"].items()}))
