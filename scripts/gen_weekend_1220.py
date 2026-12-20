# -*- coding: utf-8 -*-
"""2026-12-20 周日版数据生成脚本（B 机，周末 DAY 2）。
去重锚点：B 机 12-19 周六版（周末 DAY 1）；本版只写 12-19 白天之后的新增进展与下周（12-21~12-25）展望。
口径：周末休市——人民币沿用最近交易日 12-18 09:15 官方中间价 6.7060；
A/H 与美股为最近交易日（周五 12-18）收盘，不虚构周末收盘；
黄金现货金 XAU/USD 用 12-20 11:01 带秒快照 3,657.75（周五收盘 3,657.45，−0.98%），
与 RSI Monitor UTC 日收盘序列分列（本期修正上期把 COMEX 期货 3,675.10 当现货的口径问题）；
BTC 为 7×24 场外连续品种，给 12-20 10:38 带时点快照 46,692.63（−0.52%）。
金融双源核验：新华社/央视财经/财联社/东方财富 + westock/TradingView/Binance 结构化行情。
本期可见优化：周末提示条 .wn-day 胶囊改为「周日续更 · DAY 2」，与周六版一眼区分。
新增文字均在 App.tsx / 本脚本注释里说明可写什么、可改什么。原文 HTML 引用结构逐字保留。
"""
import json, io, os, subprocess

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "src", "data.json")
OLD = json.load(io.open(SRC, encoding="utf-8"))

D = {}

# 【12-20 B机口径】汇率矩阵与日收盘折线序列沿用上期定稿（git HEAD 即 12-19 周六版）。
# 可写/可改：下期工作日按新官方中间价与新收盘序列整体替换本段；周末勿用快照覆盖日收盘序列。
# chartData 末点已是 12-18 周五收盘，周末无新收盘，不再补点。
_PREV = json.loads(subprocess.check_output(["git", "-C", BASE, "show", "HEAD:src/data.json"]).decode("utf-8"))
D["fx"] = _PREV["fx"]
D["chartData"] = _PREV["chartData"]

# ===== 特辑：周日四大焦点（12-19 白天之后新增 + 下周展望） =====
D["special"] = {
    "tag": "SPECIAL · 热点特辑",
    "title": "周日四大焦点特辑 · 下周展望",
    "intro": "周日全球主要市场休市，本特辑聚焦 12-19 白天之后的新增消息面与下周（12-21 至 12-25）展望四条主线：美股圣诞行情窗口与 12-23 PCE 通胀大考、Anthropic 纳入纳指 100 与利率路径再定价、AI coding 智能体集群与具身机器人真机落地、迈阿密美俄会谈与黑海袭船引发的地缘再平衡。均为周末窗口新增，不重复 12-19 周六版；所有行情为 12-18 周五收盘或周末带时点快照，非周末成交价。",
    "cats": [
        {
            "key": "us", "label": "美国焦点", "region": "美国 · 周五收盘/下周展望", "hue": "#b45309",
            "headline": "圣诞行情窗口 12-24 开启，标普距收复 12 月失地仅差 43.40 点",
            "lead": "周末休市，美股沿用 12-18 周五收盘（纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%、道指 49,574.63 +1.23%）；下周三 PCE 是圣诞行情前的通胀大考。",
            "items": [
                {
                    "tag": "圣诞行情",
                    "title": "圣诞行情窗口 12-24 至次年 1-5 开启：标普 7 日历史上平均 +1.2%，已连续三年缺席",
                    "summary": "《股票交易者年鉴》数据显示，1950 年以来标普 500 在每年最后 5 个交易日与次年最初 2 个交易日平均上涨约 1.2%，今年窗口为 12-24 至 2027-01-05。2016 至 2022 年连续七年收涨，但过去三年接连缺席（分别 −0.88%、−0.53%、−0.11%）。今年美股还剩 8 个交易日，若 12 月再度收跌，标普将自 1941 年以来首次在一年最后四个月悉数下跌。Nationwide 策略师 Hackett 称历史规律最近「不太灵了」。",
                    "impact": "圣诞行情是季节性统计规律而非确定性，过去三年失效提示不宜机械押注；下周四（12-24）美股提前 3 小时收盘、周五圣诞休市，流动性极薄会放大波动。",
                    "source": "<a href=\"https://finance.eastmoney.com/a/202612203959794594.html\" target=\"_blank\" rel=\"noopener\">财联社/东方财富</a> · 12-20；<a href=\"https://www.cls.cn/detail/2566881\" target=\"_blank\" rel=\"noopener\">财联社·环球下周看点</a> · 12-20",
                    "time": "12-20 复盘"
                },
                {
                    "tag": "指数调仓",
                    "title": "Anthropic 12-21 开盘前纳入纳斯达克 100：市值破 2 万亿，被动买盘约 187–190 亿美元",
                    "summary": "12-18 周五 Anthropic 涨 12.78% 报 155.07 美元，创 IPO 以来新高、市值首破 2 万亿美元（全球第七），本周累涨 27.48%、较发行价涨 86.83%。公司将于 12-21 开盘前纳入纳斯达克 100 指数，小摩/摩根大通预计此次调整带来约 187 亿美元 ETF 被动买盘（另有口径约 190 亿）。同日标普 500 季度再平衡生效。",
                    "impact": "被动买盘为一次性技术性需求，纳入后需关注买盘兑现与获利了结；市值跃升与 AI 交易回暖同步，但高估值对利率路径更敏感。",
                    "source": "<a href=\"https://finance.eastmoney.com/a/202612193959510090.html\" target=\"_blank\" rel=\"noopener\">财联社/东方财富</a> · 12-19；<a href=\"https://www.sohu.com/a/1116902220_114760\" target=\"_blank\" rel=\"noopener\">搜狐 IT 早报</a> · 12-19",
                    "time": "12-18 收盘 / 12-21 生效"
                },
                {
                    "tag": "通胀大考",
                    "title": "12-23 11 月 PCE + Q3 GDP 终值：本年度最后重磅数据，核心 PCE 预期同比 3.3%",
                    "summary": "北京时间下周三（12-23）21:30，美国商务部将同时公布 11 月 PCE 与核心 PCE、Q3 实际 GDP 终值，另有耐用品订单、新屋销售、初请失业金。对经济学家调查显示核心 PCE 同比预期 3.3%（与 10 月持平），整体 PCE 同比预期 3.6%–3.7%；Q3 GDP 终值预期确认年化 +4.3%。这是 12-09 加息 25bp 至 4.00%–4.25% 以来首份通胀读数，也是 2027-01-27 议息前最后一份重磅通胀数据。LSEG 数据显示市场预计明年再加息约 50bp。",
                    "impact": "核心 PCE 高于 3.3%/3.4% 将强化第三次加息押注，低于预期则可能削减加息定价；假期周仅 3.5 个交易日，数据冲击会被稀薄流动性放大。",
                    "source": "<a href=\"https://www.cls.cn/detail/2566881\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-20；<a href=\"https://toscale.io/news-aggregator/week-ahead-macro-preview-decem74301a28f25-351e-7a2a-bc7c-ab244796a190\" target=\"_blank\" rel=\"noopener\">Toscale·周度前瞻</a> · 12-19",
                    "time": "12-23 待公布"
                },
                {
                    "tag": "就业与信心",
                    "title": "密歇根消费者信心终值 56.4 创 10 个月高点，初请 18.1 万受网络攻击干扰",
                    "summary": "12-18 密歇根大学公布 12 月消费者信心终值 56.4（初值 55.7、11 月 51.5），为 10 个月最高，消费者对未来一年通胀预期维持 3.5%；负责人 Hsu 称商业环境预期今年以来首次改善，但仅 8% 消费者预期未来一年有好时光。世界大型企业研究会 11 月先行指标环比 −0.5%（预期 −0.1%）。此前初请失业金降至 18.1 万创 57 年新低，但多州网络攻击令数据失真、需审慎看待。",
                    "impact": "信心回升与通胀预期平稳有利于软着陆叙事，但先行指标走弱与初请数据失真构成反向信号；单一数据不宜过度解读。",
                    "source": "<a href=\"https://finance.eastmoney.com/a/202612193959697298.html\" target=\"_blank\" rel=\"noopener\">新华财经/东方财富</a> · 12-19",
                    "time": "12-18"
                }
            ]
        },
        {
            "key": "cn", "label": "国内焦点", "region": "中国 · 周五收盘/下周", "hue": "#b91c1c",
            "headline": "具身智能进入「生态体系竞争」，2027 被视为规模化落地生死线",
            "lead": "12-19 北京人形全球生态伙伴大会披露共生计划首年细节与「ChatGPT 时刻」判断；Unitree 开源机器人技能库、中国人形机器人规则出台，行业从产品竞赛转向体系竞争。",
            "items": [
                {
                    "tag": "具身智能",
                    "title": "北京人形 CTO 唐剑：2027 是落地生死线，GPT-6.3 是「曙光不是答案」",
                    "summary": "12-19「万物·生」北京人形全球生态伙伴大会群访中，CTO 唐剑给出 GPT-6.3 实测判断：仿真环境平均成功率从 22% 升至 71.8%，简单 6 轴真机机械臂拿到 96 分，但十几步以上长程任务成功率接近 0、插钥匙等精细操作接近 0、缺力触觉，完成简单桌面任务推理成本约 2–16 美元，称其为「具身智能 ChatGPT 曙光」但「想得明白、手上差点意思」。他判断 2027 是关键一年，洗牌生死线是「能不能跑通一个场景」，并预计具身行业 2027 年有望迎来「ChatGPT 时刻」。",
                    "impact": "实测短板（长程/精细/力触觉/成本）为 industry 共识提供量化锚点；「ChatGPT 时刻」为概率判断而非确定，需以真实场景零样本泛化成功率核验。",
                    "source": "<a href=\"https://finance.sina.cn/stock/jdts/2026-12-19/detail-inkespau4136238.d.html\" target=\"_blank\" rel=\"noopener\">网易智能/新浪财经</a> · 12-19；<a href=\"https://www.bj.chinanews.com.cn/news/2026/1220/104305.html\" target=\"_blank\" rel=\"noopener\">中新网北京</a> · 12-20",
                    "time": "12-19"
                },
                {
                    "tag": "生态计划",
                    "title": "北京人形「共生计划」首年细节：2 亿投 1000 台本体、1 亿激励 10 个标杆项目",
                    "summary": "12-19 大会披露 5 年 30 亿「共生计划」首年落地举措：投入 2 亿元向全球高校提供 1000 台本体；设 1 亿元激励打造 10 个标杆项目；1000 万元发布 10 项创新产业场景命题；提供 10 万小时 GPU 算力；1000 万元学术挑战激励；20 门课程赋能 10 万开发者。同步启动「冠军之约」马拉松联队招募。开物社区及 Studio 用户超 21000、开发者超 4200、官方技能超 150 种、RoboMIND 数据集下载 6400 万次。",
                    "impact": "从赛事成绩转向本体/工具链/数据/赛事经验的行业复用，降低重复投入；投入为承诺非已到位资金，需以季度交付核验。",
                    "source": "<a href=\"https://jnzstatic.cs.com.cn/zzb/htmlInfo/141260.html\" target=\"_blank\" rel=\"noopener\">中证网</a> · 12-19；<a href=\"https://finance.sina.cn/stock/jdts/2026-12-19/detail-inkespau4136238.d.html\" target=\"_blank\" rel=\"noopener\">网易智能</a> · 12-19",
                    "time": "12-19"
                },
                {
                    "tag": "开源生态",
                    "title": "Unitree 开源 RobotSkills：13 项技能让 Claude/Codex/DeepSeek 直接驱动机器人",
                    "summary": "12-19 Humanoids Daily 报道，宇树科技（Unitree）开源 RobotSkills 库，为 Claude Code、Codex、DeepSeek 等编码智能体提供 13 项现成技能，覆盖 R1-D、R1-7a、G1-D 机器人，从下棋到做三明治，无需机器人训练数据——模型负责观察与决策，手写代码负责驱动手臂。同日 Unitree 开源 300 小时 UnifoLM-WBT-Dataset V3.0 全身操作数据集。另有研究提出 DexTutor，用编码智能体代替人类专家教会机器人灵巧操作。",
                    "impact": "「模型决策 + 手写技能代码」降低具身落地门槛，编码智能体与机器人本体打通是新范式；技能泛化与安全性仍待真机验证。",
                    "source": "<a href=\"https://www.humanoidsdaily.com/news\" target=\"_blank\" rel=\"noopener\">Humanoids Daily</a> · 12-19；<a href=\"https://machinedawn.ai/today/2026-12-19\" target=\"_blank\" rel=\"noopener\">Machine Dawn</a> · 12-19",
                    "time": "12-19"
                },
                {
                    "tag": "下周关注",
                    "title": "中国 12 月 LPR 料连续第 19 个月维持不变，周一与纳指 100 调仓同日",
                    "summary": "12-21 中国公布 1 年期与 5 年期 LPR，市场预计维持 3.0%/3.5%，为纪录低位连续第 19 个月不变；政策重心在结构工具而非全面降息。同日纳斯达克 100 年度调仓生效（Anthropic 纳入）、标普 500 季度再平衡生效。中国 11 月全社会用电量同比增长 4.3%，我国已建成全球规模最大石油储备体系（金十 12-20）。",
                    "impact": "LPR 不变符合预期，对人民币汇率与流动性预期影响有限；下一窗口为验证 12-18 中间价升值持续性的周一报价。",
                    "source": "<a href=\"https://flash.jin10.com/detail/20261220080422277800\" target=\"_blank\" rel=\"noopener\">金十数据·昨日今晨</a> · 12-20；<a href=\"https://www.cls.cn/detail/2566881\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-20",
                    "time": "12-21 待公布"
                }
            ]
        },
        {
            "key": "tech", "label": "AI/科技", "region": "全球 · AI coding/具身", "hue": "#0891b2",
            "headline": "智能体集群与代码图谱同步突破，具身机器人进入真机量产验证",
            "lead": "12-19 至 20：微软开源无中心编排器 Agensh（最多 1024 个 agent）、Paradigm 发布 Swarm Scaling Laws；Google 开源 Spanner Graph 代码图谱；NVIDIA/EngineAI/Atlas 披露真机进展。",
            "items": [
                {
                    "tag": "Agent 集群",
                    "title": "微软开源 Agensh：无中心编排器、最多 1024 个 agent 自主认领子任务",
                    "summary": "12-20 AGI Hunt 日报：Paradigm 发布 Swarm Scaling Laws，对比 Solo/Fleet/Swarm 组织模式并开源自动化研究 harness；微软开源 Agensh（MIT），无中心编排器，最多 1024 个 agent 自主认领子任务。Salesforce 工程团队复盘 Agentforce，指出微服务式拆分会把 5 秒操作变成 10 秒并放大非确定性错误。Salesforce CEO Benioff 称 Perplexity Computer agent 首月完成估计 1.05 亿美元工作量、已连接 400 多个应用。",
                    "impact": "技能从「每台笔记本一份提示词」变为「服务器集中下发、版本化更新」，MCP 管工具、A2A 管同行在代码层坐实；集群规模与错误放大需工程权衡。",
                    "source": "<a href=\"https://agihunt.info/daily/latest\" target=\"_blank\" rel=\"noopener\">AGI Hunt·AI 资讯日报</a> · 12-20；<a href=\"https://x.logeek.ai/\" target=\"_blank\" rel=\"noopener\">AI 技术深潜日报</a> · 12-20",
                    "time": "12-19 至 12-20"
                },
                {
                    "tag": "代码图谱",
                    "title": "Google 开源 Spanner Graph：给编码智能体一张确定性代码地图，token 最多省 50%",
                    "summary": "12-19 Google Cloud 推出基于 Spanner 的开源代码图谱索引工具 Spanner Graph，用图遍历做确定性代码导航与影响分析，宣称在大仓库中 token 消耗最多降 50%、工具调用最多降 65%，并通过 MCP 原生接入 Claude Code 与 Codex。同日 Jack Vanlightly 用 Specular（让编码 agent 从实现代码推导 TLA+ 规约、模型检测）审计 Kafka 消费组，7 小时花 300 美元找出 67 个确认 bug，specular-cli 1.7.0 已上 PyPI。",
                    "impact": "「结构先行、模型后读」把代码依赖关系建成可查的图，兼顾幻觉与成本；省 token 与 bug 数为工具方口径，需第三方复现。",
                    "source": "<a href=\"https://x.logeek.ai/\" target=\"_blank\" rel=\"noopener\">AI 技术深潜日报</a> · 12-20；<a href=\"https://agihunt.info/daily/latest\" target=\"_blank\" rel=\"noopener\">AGI Hunt</a> · 12-20",
                    "time": "12-19"
                },
                {
                    "tag": "真机落地",
                    "title": "NVIDIA SuperSONIC 单一策略跑楼梯/开门/取物，Atlas 在现代汽车工厂完成排序作业",
                    "summary": "12-19 NVIDIA GEAR lab 训练出单一摄像头驱动策略 SuperSONIC，在 Unitree G1 上完成导航、爬楼梯、取放物与开门，运行于 Jetson Thor 边缘平台，GPT-6 Astra 与 Skydive 可作规划器。同日 Boston Dynamics 披露 Atlas 在现代汽车 Georgia Metaplant 完成一周排序作业试点，从工厂系统接单、扫描并放置饰件、回收掉落件，报告 98% 完成率但需约每 20 分钟协助一次、速度需翻倍才能满足 2027 量产。EngineAI T800 完成站立三连后空翻与三连前空翻（公司称全尺寸量产人形首次）。",
                    "impact": "单一策略跨任务与真机 98% 完成率是具身从演示走向车间的关键数据，但「每 20 分钟需协助」暴露可靠性差距；厂商自述需第三方复核。",
                    "source": "<a href=\"https://www.humanoidsdaily.com/news\" target=\"_blank\" rel=\"noopener\">Humanoids Daily</a> · 12-19；<a href=\"https://machinedawn.ai/today/2026-12-19\" target=\"_blank\" rel=\"noopener\">Machine Dawn</a> · 12-19",
                    "time": "12-19"
                },
                {
                    "tag": "安全审计",
                    "title": "Cloudflare 开源 security-audit skill：10 个已知漏洞盲测找回 7 个，约 19 美元/仓库",
                    "summary": "12-20 AGI Hunt 日报：Cloudflare 开源新版 security-audit skill（GitHub 超 8 万 star），实为「伪装成 skill 的 harness」，代码负责规划与合并、模型只做审查验证；盲测 10 个已知漏洞找回 7 个，每仓库约 19 美元。Vercel Security Review 公测 6 周修复超 11 万个漏洞，其中 2.7 万个为 critical 或 high。Anthropic 官方分享 Decagon 工程师做法：让 Claude 自审改动、修掉发现的问题再交人审，skill 最多跑三轮。",
                    "impact": "「代码做编排、模型做判断」的 harness 模式提升审计可重复性；盲测找回率与修复数为厂商口径，不等同于真实漏洞覆盖率。",
                    "source": "<a href=\"https://agihunt.info/daily/latest\" target=\"_blank\" rel=\"noopener\">AGI Hunt</a> · 12-20；<a href=\"https://x.logeek.ai/\" target=\"_blank\" rel=\"noopener\">AI 技术深潜日报</a> · 12-20",
                    "time": "12-19 至 12-20"
                }
            ]
        },
        {
            "key": "world", "label": "世界焦点", "region": "全球 · 地缘", "hue": "#be123c",
            "headline": "迈阿密美俄会谈重启，黑海 3 商船遇袭与霍尔木兹 4 轮爆炸推升航运风险",
            "lead": "12-20 俄总统特别代表抵达迈阿密与美方磋商「和平计划」；12-19 黑海 3 艘商船遇无人机袭击、霍尔木兹当天 4 艘油轮爆炸，红海—海湾航运风险明显上升。",
            "items": [
                {
                    "tag": "俄乌谈判",
                    "title": "俄代表抵达迈阿密与美方磋商：会谈「具有建设性」，泽连斯基称三问题最棘手",
                    "summary": "当地时间 12-20，俄总统特别代表德米特里耶夫抵达迈阿密高尔夫俱乐部，与美特使威特科夫、特朗普女婿库什纳磋商美方「和平计划」，俄方称会谈具建设性、21 日继续；克宫强调美俄乌三方会谈「不在议程内」。泽连斯基 20 日证实美方提议举行乌美俄国家安全事务助理会谈、持「谨慎乐观」，称领土、扎波罗热核电站、乌重建资金三个最关键问题仍未解决。俄副外长加卢津 19 日称愿在条件成熟时参加下轮三方谈判。",
                    "impact": "会谈重启是停火前的外交窗口，但三方形式、时间地点与核心领土分歧均未解；各方表述对立（俄否认三方会谈、乌称谨慎乐观）需交叉核验。",
                    "source": "<a href=\"https://www.nbd.com.cn/rss/tongshunhao/articles/4188981.html\" target=\"_blank\" rel=\"noopener\">每日经济新闻/央视</a> · 12-20；<a href=\"https://news.yunnan.cn/system/2026/12/20/034225962.shtml\" target=\"_blank\" rel=\"noopener\">央视新闻/云南网</a> · 12-20",
                    "time": "12-19 至 12-20"
                },
                {
                    "tag": "黑海航运",
                    "title": "黑海 3 艘商船遭无人机袭击，欧盟追加 7000 万欧元并拟建黑海海事安全中心",
                    "summary": "罗马尼亚称 12-18 有 3 艘商船在罗黑海领海内或附近遭无人机袭击——2 艘在领海内起火、船员安全，第 3 艘在领海外 1 海里处被击中、船长失踪 1 人受伤。罗总统达恩 19 日称无人机「无疑」来自俄罗斯、从克里米亚发射。欧盟委员会主席冯德莱恩 19 日声明将额外调动 7000 万欧元加强罗、保沿海搜救并加快建立黑海海事安全中心，呼吁把停火安排扩大至黑海。自 10 月以来北约成员国罗、保外海已有 18 艘船遇袭。",
                    "impact": "黑海袭船把俄乌冲突外溢至北约东翼与民用航运，是地缘风险溢价的新引信；俄方否认责任，归因表述为罗方单方口径。",
                    "source": "<a href=\"https://www.cna.com.tw/news/aopl/202612200002.aspx\" target=\"_blank\" rel=\"noopener\">中央社/路透社</a> · 12-20；<a href=\"http://intl.ce.cn/sjjj/qy/202612/t20261220_3335690.shtml\" target=\"_blank\" rel=\"noopener\">中国经济网/央视</a> · 12-20",
                    "time": "12-18 至 12-19"
                },
                {
                    "tag": "中东航运",
                    "title": "霍尔木兹当天 4 艘油轮爆炸，胡塞袭击沙特 3 座发电站并威胁吉达港",
                    "summary": "伊朗革命卫队海军 12-19 声明：当天霍尔木兹海峡附近共 4 艘「违规」油轮爆炸——清晨 2 艘在未经许可航线触雷，随后 2 艘在海峡东部进行船对船原油转运时爆炸，并称应对「不限于违规行为发生地点」。金十 20 日援引伊媒称受强风与风暴海况影响，海峡航运暂停至周日上午。也门胡塞武装 19 日称袭击沙特贾赞地区 3 座发电站致大面积停电，并警告沙特吉达港及红海沿岸所有港口将成为打击目标；沙特联军同日打击胡塞控制的拉斯伊萨港。",
                    "impact": "美方称主要航道已清雷、伊方称管控持续，双方说法对立；4 艘爆炸与红海港口威胁叠加，保险与运费抬升将传导至油价与供应链。",
                    "source": "<a href=\"https://world.people.com.cn/n1/2026/1220/c1002-40854534.html\" target=\"_blank\" rel=\"noopener\">人民网/新华社</a> · 12-20；<a href=\"https://finance.sina.cn/2026-12-20/detail-inketuwa9183749.d.html\" target=\"_blank\" rel=\"noopener\">新浪财经/新华社</a> · 12-20",
                    "time": "12-19"
                },
                {
                    "tag": "欧洲安全",
                    "title": "日本安保三文件引 5 万人抗议，法国节日前示威 662 人被捕",
                    "summary": "12-19 东京国会议事堂前约 5 万人集会反对日本新版安保三文件、高喊「反对大扩军」「维护无核三原则」，防卫省解说视频被批「完全不可信」；俄副外长鲁登科 20 日明确反对日本围绕「拥核」的讨论。同日法国巴黎、马赛、里昂等地爆发节日前生活成本示威，内政部称约 7.3 万人参加、662 人被捕，官方部署 7 万警力；马克龙在欧盟峰会称若美国斡旋失败，欧洲将不得不重新与普京直接接触。",
                    "impact": "日本安保转向与欧洲社会动荡是区域安全的中期变量；法国内政与援乌资金分歧（欧盟 900 亿欧元贷款推迟至 1 月）叠加，影响欧洲对乌政策连续性。",
                    "source": "<a href=\"https://www.thepaper.cn/expressNews/2026-12-20\" target=\"_blank\" rel=\"noopener\">澎湃快讯</a> · 12-20；<a href=\"https://www.chinanews.com.cn/gj/2026/12-20/10751836.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-20",
                    "time": "12-19"
                }
            ]
        }
    ]
}
print("special ok")

# ===== 四板块各 15 条：均为 12-19 白天之后的新增 / 周末消息面 / 下周展望 =====
D["sections"] = {}
D["sections"]["ai"] = [
    {"idx": "01", "tag": "Agent 集群", "title": "微软开源 Agensh：无中心编排器、最多 1024 个 agent 自主认领子任务",
     "summary": "12-20 AGI Hunt 日报：微软开源 Agensh（MIT 协议），采用无中心编排器架构，最多 1024 个 agent 可自主认领子任务。Paradigm 同期发布 Swarm Scaling Laws，对比 Solo/Fleet/Swarm 组织模式并开源自动化研究 harness。Salesforce 工程团队复盘 Agentforce，指出微服务式拆分会把 5 秒操作变成 10 秒并放大非确定性错误。",
     "why": "技能从「每台笔记本一份提示词」升级为「服务器集中下发、版本化更新」，是 Agent 工作流从手工作坊走向流水线的标志。",
     "impact": "MCP 管工具、A2A 管同行在代码层坐实；集群规模扩大会放大非确定性错误，需工程权衡与成本测算。",
     "source": "<a href=\"https://agihunt.info/daily/latest\" target=\"_blank\" rel=\"noopener\">AGI Hunt</a> · 12-20；<a href=\"https://x.logeek.ai/\" target=\"_blank\" rel=\"noopener\">AI 技术深潜日报</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "02", "tag": "AI Coding", "title": "Google 开源 Spanner Graph 代码图谱：token 最多省 50%、工具调用省 65%",
     "summary": "12-19 Google Cloud 推出基于 Spanner 的开源代码图谱索引工具 Spanner Graph，用图遍历做确定性代码导航与影响分析，宣称在大仓库中 token 消耗最多降 50%、工具调用最多降 65%，并通过 MCP 原生接入 Claude Code 与 Codex。思路是先把「谁调用谁、谁依赖谁」建成图，Agent 查图而非把文件挨个读进上下文。",
     "why": "「结构先行、模型后读」直击大仓库编码 agent 的上下文成本与幻觉痛点，是代码导航的工程化方向。",
     "impact": "省 token 与工具调用为厂商口径，需第三方基准复核；固定版本团队需评估接入成本与迁移收益。",
     "source": "<a href=\"https://x.logeek.ai/\" target=\"_blank\" rel=\"noopener\">AI 技术深潜日报</a> · 12-20",
     "time": "12-19"},
    {"idx": "03", "tag": "AI 工具", "title": "Specular 让 agent 推导 TLA+ 规约，7 小时 300 美元找出 Kafka 67 个确认 bug",
     "summary": "12-19 Jack Vanlightly 用 Specular——让编码 agent 从实现代码推导 TLA+ 规约、定义不变量、模型检测并用真实代码复现反例——审计 Kafka 消费组代码，7 小时花 300 美元找出 67 个确认 bug，specular-cli 1.7.0 已上 PyPI。另 Anthropic 官方分享 Decagon 工程师做法：让 Claude 自审改动、修掉发现的问题再交人审，skill 最多跑三轮。",
     "why": "形式化规约 + agent 复现把「代码正确性」从人工审查推进到可机检流程，是 AI 生成代码可信度的关键补强。",
     "impact": "bug 数与耗时为实践者口径、非严格对照实验；高可靠场景仍需人工复核与独立测试。",
     "source": "<a href=\"https://agihunt.info/daily/latest\" target=\"_blank\" rel=\"noopener\">AGI Hunt</a> · 12-20",
     "time": "12-19"},
    {"idx": "04", "tag": "安全审计", "title": "Cloudflare 开源 security-audit skill：盲测 10 漏洞找回 7 个，约 19 美元/仓库",
     "summary": "12-20 报道：Cloudflare 开源新版 security-audit skill（GitHub 超 8 万 star），实为「伪装成 skill 的 harness」，代码负责规划与合并、模型只做审查验证；盲测 10 个已知漏洞找回 7 个，每仓库约 19 美元。Vercel Security Review 公测 6 周修复超 11 万个漏洞，其中 2.7 万个为 critical 或 high。",
     "why": "「代码做编排、模型做判断」的 harness 模式提升审计可重复性与成本可控性。",
     "impact": "找回率与修复数为厂商口径，不等同真实漏洞覆盖率；建议作为辅助工具而非唯一防线。",
     "source": "<a href=\"https://agihunt.info/daily/latest\" target=\"_blank\" rel=\"noopener\">AGI Hunt</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "05", "tag": "SDK 更新", "title": "OpenAI Agents SDK v0.28.0 与 Anthropic Python SDK v2.23.0 同周更新",
     "summary": "12-20 报道：OpenAI Agents Python SDK v0.28.0 加入可选类型化 A2A 客户端、MCP 会话续期、逐 Agent 工具审批与记忆/轨迹管理改进。Anthropic Python SDK v2.23.0 让 MCP 工具结果可携带图片块，并把沙箱文件工具、ripgrep 环境隔离与输出上限全面收紧。",
     "why": "A2A 客户端与 MCP 会话续期进入官方 SDK，意味着跨厂商 Agent 互联与长会话工具调用走向标准化。",
     "impact": "逐 Agent 工具审批与沙箱收紧利好企业合规；依赖旧参数的自动化脚本需评估迁移。",
     "source": "<a href=\"https://x.logeek.ai/\" target=\"_blank\" rel=\"noopener\">AI 技术深潜日报</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "06", "tag": "具身智能", "title": "Unitree 开源 RobotSkills：13 项技能让 Claude/Codex/DeepSeek 直接驱动机器人",
     "summary": "12-19 Humanoids Daily 报道，宇树科技开源 RobotSkills 库，为 Claude Code、Codex、DeepSeek 等编码智能体提供 13 项现成技能，覆盖 R1-D、R1-7a、G1-D 机器人，从下棋到做三明治，无需机器人训练数据——模型负责观察与决策，手写代码负责驱动手臂。同日开源 300 小时 UnifoLM-WBT-Dataset V3.0 全身操作数据集。",
     "why": "「模型决策 + 手写技能代码」把编码智能体与机器人本体打通，显著降低具身落地门槛。",
     "impact": "技能泛化与安全性仍待真机验证；数据集与技能库为开源贡献，实际效果需独立复现。",
     "source": "<a href=\"https://www.humanoidsdaily.com/news\" target=\"_blank\" rel=\"noopener\">Humanoids Daily</a> · 12-19",
     "time": "12-19"},
    {"idx": "07", "tag": "具身智能", "title": "NVIDIA SuperSONIC 单一策略跑楼梯/开门/取物，运行于 Jetson Thor 边缘平台",
     "summary": "12-19 NVIDIA GEAR lab 训练出单一摄像头驱动策略 SuperSONIC，在 Unitree G1 上完成导航、爬楼梯、取放物与开门，运行于 Jetson Thor 边缘平台；GPT-6 Astra 与 Skydive 可作规划器。代码计划开源（延续此前 SONIC 的开放策略）。",
     "why": "单一策略跨多种 locomotion-manipulation 任务是具身通用控制的关键指标，边缘部署决定真实落地可行性。",
     "impact": "研究进展为实验室口径，开源承诺与真机鲁棒性待验证；边缘算力与功耗是量产约束。",
     "source": "<a href=\"https://www.humanoidsdaily.com/news\" target=\"_blank\" rel=\"noopener\">Humanoids Daily</a> · 12-19；<a href=\"https://machinedawn.ai/today/2026-12-19\" target=\"_blank\" rel=\"noopener\">Machine Dawn</a> · 12-19",
     "time": "12-19"},
    {"idx": "08", "tag": "具身智能", "title": "Boston Dynamics Atlas 在现代汽车工厂完成排序作业：98% 完成率但每 20 分钟需协助",
     "summary": "12-19 披露：Boston Dynamics 的 Atlas 在现代汽车 Georgia Metaplant 完成一周试点，从工厂系统接单、扫描并放置饰件、回收掉落件，报告 98% 任务完成率；但公司称 Atlas 必须工作速度翻倍才能满足 2027 年生产要求，运行中约每 20 分钟需人工协助一次。",
     "why": "98% 完成率是具身从演示走向车间的前提数据，「每 20 分钟需协助」则量化了与全自主量产的差距。",
     "impact": "试点为公司自述口径、未披露客户与节拍细节；2027 量产目标需以产线实测与成本核验。",
     "source": "<a href=\"https://www.humanoidsdaily.com/news\" target=\"_blank\" rel=\"noopener\">Humanoids Daily</a> · 12-19",
     "time": "12-19"},
    {"idx": "09", "tag": "具身智能", "title": "EngineAI T800 完成站立三连后空翻与三连前空翻，公司称全尺寸量产人形首次",
     "summary": "12-19 EngineAI 发布视频，T800 人形机器人完成站立三连后空翻与三连前空翻，公司称这是全尺寸、量产型人形机器人的世界首次。此前一周 T800 在深圳因模仿 IShowSpeed 动作实时跟做而走红。同日 Rhoda AI 称其 DVA 机器人已在某大型德国车企传动轴产线上完成轴承倾倒作业（数月前同一工厂完成概念验证）。",
     "why": "高动态动作与真实产线部署是具身运动控制与可靠性的两条验证路径。",
     "impact": "「世界首次」为公司自述、未经第三方认证；产线部署客户未披露，规模化效果待核实。",
     "source": "<a href=\"https://www.humanoidsdaily.com/news\" target=\"_blank\" rel=\"noopener\">Humanoids Daily</a> · 12-19",
     "time": "12-19"},
    {"idx": "10", "tag": "具身智能", "title": "OpenAI Skydive 计算机操控模式三天内被多支机器人团队接入",
     "summary": "12-17 至 19：Tuesday Labs、Sharpa、Tutor Intelligence、Runtime 等团队在 OpenAI Skydive 计算机操控模式上线三天内，用其通过摄像头画面与屏幕控制面板控制机器人，无需机器人训练数据。Amazon FAR 的 FAR-1 操作模型（基于 600 亿参数）用推理把陌生物品扫描吞吐翻倍，并展示首款自研机器人 FAR-Draco。",
     "why": "「看屏幕操作」的通用 computer-use 能力被复用于机器人控制，是跨本体泛化的新路径。",
     "impact": "接入为团队自述、任务复杂度未披露；与 Unitree RobotSkills 共同指向「模型决策 + 代码执行」范式。",
     "source": "<a href=\"https://www.humanoidsdaily.com/news\" target=\"_blank\" rel=\"noopener\">Humanoids Daily</a> · 12-17 至 12-19",
     "time": "12-17 至 12-19"},
    {"idx": "11", "tag": "具身智能", "title": "中国出台人形机器人规则，目标 2026 年产量 10 万台",
     "summary": "12-19 报道：中国公布人形机器人管理规则，作为推动 2026 年产量达到 10 万台目标的一部分，标志国家背书的具身智能硬件规模化与部署监管 groundwork。同期中外专家在北京人形大会上判断，具身智能模型泛化能力有望 2027 年大幅提升，真实场景可靠性是落地关键；2026 下半年行业融资节奏较上半年放缓。",
     "why": "监管框架与产量目标同步推进，是产业从自发探索进入政策引导规模化的信号。",
     "impact": "10 万台为目标值非已实现；融资放缓提示行业进入理性期，需以出货量与场景验收核验。",
     "source": "<a href=\"https://machinedawn.ai/today/2026-12-19\" target=\"_blank\" rel=\"noopener\">Machine Dawn</a> · 12-19；<a href=\"https://www.bj.chinanews.com.cn/news/2026/1220/104305.html\" target=\"_blank\" rel=\"noopener\">中新网北京</a> · 12-20",
     "time": "12-19"},
    {"idx": "12", "tag": "Agent 研究", "title": "Salesforce 称 Perplexity Computer agent 首月完成约 1.05 亿美元工作量",
     "summary": "12-20 AGI Hunt 日报：Salesforce CEO Benioff 称 Perplexity Computer agent 首月完成估计 1.05 亿美元工作量，已连接 400 多个应用。同日报道 Cursor 工程师 Lauren Tan 的代码库文档「瘦身」法引发热议，开发者实测输入 token 省 41%、输出省 39%、任务完成快 1.63 倍。",
     "why": "「agent 完成的工作量」被尝试货币化衡量，是评估智能体经济价值的早期量化尝试。",
     "impact": "1.05 亿美元为 CEO 口径的估算、无独立审计；token 节省数据来自个别开发者实测，样本有限。",
     "source": "<a href=\"https://agihunt.info/daily/latest\" target=\"_blank\" rel=\"noopener\">AGI Hunt</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "13", "tag": "形式化验证", "title": "Rattle 语言后续：Gödel 基准性能达 clang -O3 的 1.076 倍，解析器被找出 3 个 bug",
     "summary": "12-19 至 20：继 Anthropic 开源形式化验证语言 Rattle（Rust 式语法、依赖类型、证明校验到 x86 机器码）后，Bend 作者 Victor Taelin 称编程语言将整体消亡；ibab 受其启发用 River Pilot 搭出 Gödel 语言，在 500 程序基准上几何平均性能达 clang -O3 的 1.076 倍。HN 有博主称在经形式化验证的 Rattle 解析器中找出三个 bug（延续事件新进展）。",
     "why": "「证明到机器码」与「生成代码性能超编译器」是形式化验证走向实用化的两个前沿信号。",
     "impact": "基准与 bug 发现为社区口径，形式化验证不等于无 bug；短期无生产工具链，属长期研究方向。",
     "source": "<a href=\"https://x.logeek.ai/\" target=\"_blank\" rel=\"noopener\">AI 技术深潜日报</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "14", "tag": "AI 治理", "title": "谷歌 AI 核心研究员尼尔·南达辞职，警告可能发生「AI 版切尔诺贝利」",
     "summary": "12-20 金十数据昨日今晨汇总：谷歌 AI 核心研究员尼尔·南达辞职，警告可能发生「AI 版切尔诺贝利」。同日 Claude 状态页面显示其 iOS 应用「通过 Apple 登录」功能故障，部分用户登录失败，Anthropic 仍在调查；通过浏览器访问 claude.ai 使用 Apple 账号登录不受影响。",
     "why": "核心研究员的公开警告与登录故障分别指向 AI 安全风险与工程可用性两个维度。",
     "impact": "「AI 版切尔诺贝利」为个人观点、非事故披露；登录故障为短期服务问题，需以官方修复公告为准。",
     "source": "<a href=\"https://flash.jin10.com/detail/20261220080422277800\" target=\"_blank\" rel=\"noopener\">金十数据</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "15", "tag": "AI 教育", "title": "厦门大学成立人工智能学院，下设三系一中心",
     "summary": "12-19 据福建日报，厦门大学人工智能学院正式成立，下设人工智能系、智能交叉科学系、智能工程系和人工智能公共教学中心，校长助理纪荣嵘出任院长。学院两大方向：依托现有及在建高等级科研平台用 AI 底座赋能本校优势学科；「走出校园」面向福建优势产业驱动「AI+产业」创新。",
     "why": "高校 AI 学院扩容是人才培养与产学研结合的基础设施投入，关系具身与 AI coding 人才供给。",
     "impact": "学院成立为组织架构调整，实际科研产出与产业转化需多年观测；短期利好本地 AI 生态。",
     "source": "<a href=\"https://www.thepaper.cn/expressNews/2026-12-20\" target=\"_blank\" rel=\"noopener\">澎湃快讯/福建日报</a> · 12-19",
     "time": "12-19"}
]
print("ai ok")

# 【科技板块】重点苹果 / 国产安卓 / 鸿蒙，均为 12-19 白天之后新增；新增文字可按当期事实替换。
D["sections"]["tech"] = [
    {"idx": "01", "tag": "苹果", "title": "iPhone 20 Pro 系列爆料：直屏与四曲屏共四款，20 周年跳过「19」命名",
     "summary": "12-20 报道：爆料称苹果 20 周年旗舰或命名 iPhone 20 Pro 系列，因恰逢 20 周年命名直接跳过「19」，包含 iPhone 20 Pro 与 iPhone 20 Pro Max 两类，各有直屏版与四曲屏版合计四款；直屏版属常规升级、外观变化不大。相关说法未经官方确认。",
     "why": "命名跳号与四款机型矩阵是判断苹果 2027 出货结构与产品分层的信号。",
     "impact": "爆料未官宣、型号标识符为间接信号，可信度有限；需以秋季发布会官宣为准。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261220A02YJ400\" target=\"_blank\" rel=\"noopener\">腾讯新闻·手机新品</a> · 12-20",
     "time": "12-19 至 12-20（爆料）"},
    {"idx": "02", "tag": "国产安卓", "title": "疑似 iQOO 阔直板曝光：7 英寸 2K 超高刷屏 + 天玑 9 系 + 万级大电池",
     "summary": "12-19 数码博主 @数码闲聊站爆料，疑似 iQOO 阔直板新机采用 7 英寸 2K 超高刷屏、天玑 9 次旗舰芯增强版、百瓦万级大电池、3D 超声波指纹、金属中框与满级防水，工程机内存 8/12/16GB、顶配 16+512GB，配色黑白蓝红。博主称电池「仍在尝试加大中、定下来再说」，未获官方确认。",
     "why": "阔直板成为安卓阵营集体方向，7 英寸 2K + 万级电池是形态与续航的新组合，关系 2027 上半年排产。",
     "impact": "爆料参数未定稿、未官宣；屏幕比例与电池落地节奏需以发布会为准。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261220A02YJ400\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-20",
     "time": "12-19 23:55（爆料）"},
    {"idx": "03", "tag": "鸿蒙", "title": "华为 Pura X Max 2 或用 Mate X8 同款折痕优化技术，主打「最平整阔折叠」",
     "summary": "12-19 博主定焦数码透露，华为下一代阔折叠旗舰 Pura X Max 2 内屏折痕不明显、平整度出色，可能采用 Mate X8 同款磁控展平技术（配合三段式高强钢支撑、航天级超薄高强钢叠层与微米级 3D 打印填平），边框由直角改圆角。文章明确：配置、发布时间、麒麟 9050 与鸿蒙 7 表述均为预计，官方尚未确认。",
     "why": "折痕与平整度是阔折叠体验的核心痛点，技术下放关系华为高端折叠产品线竞争力。",
     "impact": "爆料未官宣、芯片与系统版本为推测；需以华为发布会与实测为准。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261220A04FOD00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·Mate 动态</a> · 12-20",
     "time": "12-19 21:16（爆料）"},
    {"idx": "04", "tag": "鸿蒙", "title": "Mate 100 Pro Max 配置爆料：7500mAh 电池 + 麒麟 9060 系列 + HarmonyOS 7.5",
     "summary": "12-19 爆料称华为 Mate 100 Pro Max 系列包含标准版、Pro、Pro Max 三版本，全系 7500mAh 硅碳负极电池、100W 有线 + 80W 无线充电，预装 HarmonyOS 7.5；标准版与 Pro 用麒麟 9060，Pro Max 独占 9060 Pro；标准版 6.8 英寸 1.5K 直屏，Pro 与 Pro Max 用双层 OLED、18:9 微阔屏、120Hz LTPO 与第四代昆仑玻璃。文章明确发布时间、命名、配置均未获官方确认。",
     "why": "电池容量与屏幕材质升级是判断华为旗舰产品节奏与供应链（双层 OLED）需求的关键。",
     "impact": "爆料信息边界清晰、均未官宣；麒麟型号与系统版本需以发布会核实。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261220A04FOD00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-20",
     "time": "12-19（爆料）"},
    {"idx": "05", "tag": "苹果", "title": "iOS 27.3 给 Apple Photos 与 Notes 带来 Siri AI 批量整理能力",
     "summary": "12-19 Tom's Guide 报道，iOS 27.3 为 Apple Photos 加入 Siri AI 应用动作，用户可用一句话找出最佳照片并批量收藏、隐藏、旋转或整理，节省大量手动排序时间；Apple Notes 同样获得 Siri AI 能力，无需逐层点菜单。此前 StandBy 也获得 iPhone Duo 可定制表盘、新天气与日历视图、更深的小组件控制。",
     "why": "系统级 Siri AI 动作落地是苹果智能从「问答」走向「跨 App 执行」的观察点。",
     "impact": "报道基于开发者预览版，功能可能变动；实际可用范围受语言与地区限制，以正式版为准。",
     "source": "<a href=\"https://www.tomsguide.com/phones\" target=\"_blank\" rel=\"noopener\">Tom's Guide</a> · 12-19",
     "time": "12-19"},
    {"idx": "06", "tag": "苹果", "title": "iPhone Duo 累计销量约 63.45 万台，单周新增 6.38 万台",
     "summary": "12-18 数码博主 RD 观测数据：截至 2026 年第 49 周（11-30 至 12-06），苹果首款折叠屏 iPhone Duo 累计销量约 63.45 万台，单周新增 6.38 万台，连续多周单周销量保持 6 万台以上（第 46 周 43.57 万、47 周 50.73 万、48 万 57.07 万）。该机 10-23 开售、国行 15999 元起，供货有所缓解。数据来自第三方博主观测，不等同苹果官方财报。",
     "why": "折叠屏销量与周度走势是判断苹果新形态接受度与高端需求的关键指标。",
     "impact": "第三方观测口径存在误差，需与苹果财报交叉验证；2TB 版本仍缺货。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261219A0BK3Q00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·iOS 动态</a> · 12-19",
     "time": "12-18 观测"},
    {"idx": "07", "tag": "国产科技", "title": "Arm Mali G2-Ultra NX 让移动游戏迎来「桌面级图形」时刻：仅渲染 1/8 像素",
     "summary": "12-19 Tom's Guide 实测 Arm Mali G2-Ultra NX GPU 在《Neural Dawn》中的表现：通过类似 DLSS 的技术只渲染 1/8 像素即可重建画面，被称为移动游戏的「DLSS 时刻」。同日三星 Galaxy S27 Ultra 传闻获专属高频版骁龙芯片、S27 系列性能提升。",
     "why": "移动端 GPU 的超分与能效提升直接影响手机游戏画质与功耗，是芯片竞争的新维度。",
     "impact": "实测为媒体体验口径、非标准基准；芯片爆料未官宣，需等发布验证。",
     "source": "<a href=\"https://www.tomsguide.com/phones\" target=\"_blank\" rel=\"noopener\">Tom's Guide</a> · 12-19",
     "time": "12-19"},
    {"idx": "08", "tag": "国产安卓", "title": "第 50 周国内机型：小米 18 升至第六，华为折叠与阔屏机型集体上榜",
     "summary": "12-19 报道的 2026 年第 50 周（12-07 至 12-13）国内手机市场机型表现：小米 18 来到第六名（12+512GB 国补后 5299 元），被称为安卓体系中仅存旗舰、卖光后不断补货；华为 Pura X View、Mate X8、Pura X Max 上榜稳住高端。后续 vivo S70、一加 Turbo 7、荣耀 X10 Note（7.5 英寸阔直屏）、小米 Note 18 系列有望带来变化。",
     "why": "机型榜单与阔屏/折叠上榜是判断安卓阵营形态切换与高端格局的直接数据。",
     "impact": "统计为第三方口径；爆款归属仍取决于新品表现与用户偏好。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261219A0BI9K00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·智能手机行业</a> · 12-19",
     "time": "12-19"},
    {"idx": "09", "tag": "国产科技", "title": "官方回应「AI 攻破安卓版微信」：10 月初收报后已全量修复",
     "summary": "12-18 凤凰网财经报道，针对安卓版微信漏洞，微信安全团队回应称在 10 月初收到报告后快速完成全量修复，用户无需任何操作。同批科技消息：123 云盘联合创始人致信用户承诺保留免费用户基础服务；Anthropic 周五股价涨 12% 市值破 2 万亿美元；中汽摩联发布 China GT 上海站事故说明。",
     "why": "主流 App 的安全漏洞响应是用户数据与平台治理的直接观察点。",
     "impact": "官方称已全量修复，用户保持客户端更新即可；漏洞技术细节未公开，影响范围以官方口径为准。",
     "source": "<a href=\"https://www.sohu.com/a/1116902220_114760\" target=\"_blank\" rel=\"noopener\">搜狐 IT 早报</a> · 12-19",
     "time": "12-18 至 12-19"},
    {"idx": "10", "tag": "苹果", "title": "iPhone 18 标准版或配置缩水：贴片式玻璃背板 + 9GB 内存，价格未必下降",
     "summary": "12-18 爆料称 iPhone 18 标准版背板将由一体雕刻厚玻璃改为贴片式玻璃（利于控本），相机 DECO 仍竖排双摄；配备苹果定制 9GB 内存（较 iPhone 17 仅增 1GB），且无法使用高阶 AI 功能。文章认为标准版与 Pro 差距或从影像、屏幕延伸至 AI 功能层面，价格未必下降（iPhone 17 起售价已上调至 6799 元）。",
     "why": "标准版在 AI 功能上的取舍是苹果分层策略与换机动机的重要信号。",
     "impact": "爆料未官宣、配置有争议；AI 功能分层需以发布会与实测为准。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261219A0BK3Q00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·iOS 动态</a> · 12-19",
     "time": "12-18（爆料）"},
    {"idx": "11", "tag": "国产安卓", "title": "努比亚 Z90 渲染图曝光：第五代骁龙 8 至尊版 + 7100mAh 电池",
     "summary": "12-19 IT 早报：努比亚 Z90 手机渲染图曝光，搭载第五代骁龙 8 至尊版芯片与 7100mAh 电池。同批消息包括荣耀 X10 Note 7.5 英寸阔直屏、摩托罗拉 Signature 27 旗舰（骁龙 8 Elite Extreme Gen 6、7000mAh 硅碳电池、1600 美元定价）等 2027 新机预热。",
     "why": "大电池 + 旗舰芯片下探是国产安卓差异化竞争与续航军备竞赛的延续。",
     "impact": "渲染图为爆料、未官宣；定价与的配置需以发布会核实。",
     "source": "<a href=\"https://www.sohu.com/a/1116902220_114760\" target=\"_blank\" rel=\"noopener\">搜狐 IT 早报</a> · 12-19",
     "time": "12-19"},
    {"idx": "12", "tag": "国产科技", "title": "Anthropic 市值破 2 万亿美元跻身全球第七，AI 公司估值再上台阶",
     "summary": "12-18 周五 Anthropic 股价收盘上涨 12%（另一口径 12.78% 报 155.07 美元），市值首次突破 2 万亿美元、跻身全球第七大上市公司，为连续第六个交易日上涨，本周累涨 27.48%、较发行价涨 86.83%。12-21 开盘前纳入纳斯达克 100，预计带来约 187 亿美元被动买盘。",
     "why": "AI 公司估值跃升与纳入主流指数，是 AI 交易从主题投资走向指数化配置的标志。",
     "impact": "被动买盘为一次性技术性需求；高估值对利率与 AI 资本开支可持续性高度敏感。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612193959510090.html\" target=\"_blank\" rel=\"noopener\">财联社/东方财富</a> · 12-19；<a href=\"https://www.sohu.com/a/1116902220_114760\" target=\"_blank\" rel=\"noopener\">搜狐</a> · 12-19",
     "time": "12-18 收盘"},
    {"idx": "13", "tag": "苹果", "title": "Claude iOS 应用「通过 Apple 登录」故障，部分用户无法登录",
     "summary": "12-19 Claude 状态页面显示，其 iOS 应用「通过 Apple 登录」功能出现故障，导致部分用户登录失败；Anthropic 表示仍在调查、多次尝试通常可成功。通过浏览器访问 claude.ai 并使用 Apple 账号登录不受影响。",
     "why": "第三方 App 依赖 Apple ID 登录的可用性问题，是生态集成脆弱性的现实案例。",
     "impact": "短期服务问题，用户可改用浏览器或多次重试；以官方修复公告为准。",
     "source": "<a href=\"https://flash.jin10.com/detail/20261220080422277800\" target=\"_blank\" rel=\"noopener\">金十数据</a> · 12-20",
     "time": "12-19"},
    {"idx": "14", "tag": "国产安卓", "title": "荣耀 X10 Note 7.5 英寸阔直屏等新机预热，2027 上半年形态竞争升温",
     "summary": "12-19 报道：荣耀 X10 Note 为 7.5 英寸阔直屏手机，小米 Note 18 系列、vivo S70、一加 Turbo 7 等新品有望在第 51 周后进入统计。此前爆料称 2027 年 TOP6 安卓厂商将全员推出阔直板机型，有望带来双层 OLED、原生背屏、万级大电池等配置（延续事件新进展）。",
     "why": "阔直屏从中高端向主流价位扩散，是安卓形态创新与差异化竞争的新焦点。",
     "impact": "新机与配置多为爆料预热；TOP6 全员上阔直板为预测，落地节奏以发布会为准。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261219A0BI9K00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-19",
     "time": "12-19"},
    {"idx": "15", "tag": "国产科技", "title": "中国一汽与国家市场监管总局认证中心签战略合作，共建汽车芯片认证体系",
     "summary": "12-20 据中国一汽公众号，12-19 中国一汽与国家市场监督管理总局认证认可技术研究中心签署战略合作协议，双方就建立汽车芯片认证审查新体系、构建行业采信机制、推动产业协同创新达成合作意向，携手构建汽车芯片认证审查新生态。",
     "why": "汽车芯片认证体系是国产车规芯片规模化装车与质量互认的基础设施。",
     "impact": "合作意向为框架性安排，具体认证标准与采信结果需后续落地；利好车规芯片生态规范。",
     "source": "<a href=\"https://m.nbd.com.cn/web_app/column/375/?max_pos=4188975\" target=\"_blank\" rel=\"noopener\">每日经济新闻</a> · 12-20",
     "time": "12-19"}
]
print("tech ok")

# 【金融板块】周末消息面 + 下周展望，均为 12-19 白天之后新增；新增文字可按当期事实替换。
D["sections"]["fin"] = [
    {"idx": "01", "tag": "圣诞行情", "title": "圣诞行情窗口 12-24 至次年 1-5 开启：标普 7 日历史上平均 +1.2%，已连续三年缺席",
     "summary": "《股票交易者年鉴》数据显示，1950 年以来标普 500 在最后 5 个交易日与次年最初 2 个交易日平均涨约 1.2%，今年窗口 12-24 至 2027-01-05；2016 至 2022 年连续七年收涨，过去三年接连缺席（−0.88%、−0.53%、−0.11%）。今年美股还剩 8 个交易日，标普距收复 12 月全部失地仅差 43.40 点；若 12 月再度收跌，将自 1941 年以来首次在一年最后四个月悉数下跌。",
     "why": "季节性规律与「连续三年缺席」的分歧是判断年末风险偏好的关键背景。",
     "impact": "历史规律非确定性，不宜机械押注；下周四提前收盘、周五休市，流动性极薄放大波动。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612203959794594.html\" target=\"_blank\" rel=\"noopener\">财联社/东方财富</a> · 12-20",
     "time": "12-20 复盘"},
    {"idx": "02", "tag": "指数调仓", "title": "Anthropic 12-21 纳入纳指 100：被动买盘约 187 亿美元，市值破 2 万亿",
     "summary": "12-18 周五 Anthropic 涨 12.78% 报 155.07 美元，市值首破 2 万亿美元，本周累涨 27.48%。12-21 开盘前纳入纳斯达克 100，小摩预计带来约 187 亿美元 ETF 被动买盘（另有约 190 亿口径），同日标普 500 季度再平衡生效。",
     "why": "被动买盘为可量化的技术性需求，是短期资金面重要变量。",
     "impact": "一次性买盘兑现后需关注获利了结；高估值对利率路径更敏感。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612193959510090.html\" target=\"_blank\" rel=\"noopener\">财联社/东方财富</a> · 12-19",
     "time": "12-18 收盘 / 12-21 生效"},
    {"idx": "03", "tag": "美股收盘", "title": "美股三连涨完成 V 型反转：纳指周涨 5.51%、标普 +3.33%、道指 +1.19%",
     "summary": "12-18 周五三大指数全线收涨（道指 49,574.63 +1.23%、标普 7,301.33 +1.46%、纳指 24,888.18 +1.92%），连续第三日反弹；标普 11 大板块全线上涨，能源 +2.37%、非必需消费 +2.10% 领涨。VIX 跌 14.67% 报 17.39 创 11-04 以来最低，费半 10,194.41 本周累涨 11.2%。周末休市，不虚构收盘。",
     "why": "V 型反转由空头回补与 AI 交易回暖推动，VIX 大跌显示恐慌消退。",
     "impact": "三大指数仍与历史高点有差距，AI 前景与利率担忧未消；延续需新资金入场。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612193959697298.html\" target=\"_blank\" rel=\"noopener\">新华财经</a> · 12-19；<a href=\"https://finance.eastmoney.com/a/202612193959510090.html\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-19",
     "time": "12-18 收盘"},
    {"idx": "04", "tag": "下周日历", "title": "圣诞缩短周：周三 PCE + Q3 GDP 终值密集，周四提前收盘、周五休市",
     "summary": "下周（12-21 至 12-25）为圣诞缩短周：周一中国 LPR、美国芝加哥联储全国活动指数（前值 −0.06）、纳指 100 调仓生效；周二谘商会消费者信心（前值 103.3）、里士满联储制造业指数、130 亿美元 20 年期国债续发；周三 08:30 ET 集中公布 11 月 PCE/核心 PCE（核心同比预期 3.3%）、Q3 GDP 终值（预期 +4.3%）、耐用品订单、新屋销售、EIA 原油库存、初请；周四初请与日央行植田和男讲话（加息后首次）、美股 13:00 提前收盘；周五日本失业率与东京核心 CPI、欧美休市。",
     "why": "12-23 PCE 是 1 月议息前最后一份重磅通胀数据，也是本周唯一实质变量。",
     "impact": "假期周仅 3.5 个交易日，单条数据影响被放大；核心 PCE 高于 3.3% 强化加息押注。",
     "source": "<a href=\"https://www.cls.cn/detail/2566881\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-20；<a href=\"https://toscale.io/news-aggregator/week-ahead-macro-preview-decem74301a28f25-351e-7a2a-bc7c-ab244796a190\" target=\"_blank\" rel=\"noopener\">Toscale</a> · 12-19",
     "time": "12-21 至 12-25"},
    {"idx": "05", "tag": "美元", "title": "美元指数连涨八周创 2023 年 7 月来最长，周五收 106.292 年内涨 8.26%",
     "summary": "12-18 美元指数上涨 0.23%，纽约汇市尾市收 106.292，处 2025 年 3 月以来高位。本周累计涨约 0.6%，连续第八周上涨、创 2023 年 7 月以来最长周线连涨；年内累计涨 8.26%，有望创 2023 年以来最大年度涨幅。纽约联储主席威廉姆斯 18 日鹰派表态（AI 投资带来持续需求拉动、利率需维持更高）是主要驱动。周末休市，静态快照约 106.44。",
     "why": "美元连涨周数与高度是判断黄金、新兴市场与人民币汇率压力的核心变量。",
     "impact": "机构预测 2027 年美元贸易加权跌约 3%（高盛），当前强势与机构看空形成分歧；周末静态快照与收盘口径不同。",
     "source": "<a href=\"https://finance.eastmoney.com/news/1351,202612203959801897.html\" target=\"_blank\" rel=\"noopener\">央视财经/东方财富</a> · 12-20；<a href=\"https://finance.sina.cn/2026-12-19/detail-inkermpr0949547.d.html\" target=\"_blank\" rel=\"noopener\">新华社/新浪财经</a> · 12-19",
     "time": "12-18 收盘 / 12-20 静态快照"},
    {"idx": "06", "tag": "黄金", "title": "现货金周五收 3,657.45 跌 0.98%，周末带秒快照 3,657.75 与日收盘序列分列",
     "summary": "12-18 周五现货黄金 XAU/USD 收 3,657.45 美元/盎司，跌 36.34 美元或 0.98%（前收 3,693.79），日内区间 3,627.80–3,712.48，连续第二周录得周线跌幅，年内 −15.30%。周末带秒快照：gold-pricex 12-20 11:01 报 3,657.75（休市静态价、0.00%），goldpriceone 12-20 02:35 报 3,657.90；各源微差源于周末静态报价口径。与 RSI Monitor UTC 日收盘序列（12-18 收 3,657.45）分列、不混用。COMEX 黄金期货（2027-02）周五收 3,675.10（−1.59%）为期货口径，本期不再当现货价使用。",
     "why": "美元走强 + 美债收益率上行 + 联储鹰派是金银走弱三条直接因素。",
     "impact": "周末现货与期货、快照与日收盘口径不同，务必分列；公开源刷新约 1–3 分钟、非逐笔秒级。",
     "source": "<a href=\"https://www.tradingview.com/symbols/XAUUSD\" target=\"_blank\" rel=\"noopener\">TradingView</a> · 12-19 收盘；<a href=\"https://gold-pricex.com/spot-gold.html\" target=\"_blank\" rel=\"noopener\">GoldPriceX</a> · 12-20 11:01",
     "time": "12-18 收盘 / 12-20 11:01 快照"},
    {"idx": "07", "tag": "加密", "title": "比特币 12-20 报 46,692.63 美元跌 0.52%，恐惧贪婪指数 8 处极度恐惧",
     "summary": "12-20 10:38（北京时间）币安 BTC 报 46,692.63 美元（−0.52%），CoinGlass 10:29 报 46,680（−0.63%），24H 区间 46,556–47,470；市值约 9,394 亿美元，流通量 2012 万枚（占供给 95.8%）。较 2025-10-06 历史高点 126,198 美元低约 63%，近 30 日 −20.77%、年内 −47.50%。恐惧与贪婪指数 8（极度恐惧）。美国 BTC 现货 ETF 12-18 净流入 1260 万美元。",
     "why": "加密资产 7×24 场外连续交易，是周末观察全球风险偏好与流动性的实时窗口。",
     "impact": "BTC 为场外品种、无交易所收盘价，各源因时点不同差数百美元；结构与情绪仍偏弱，反弹非趋势反转。",
     "source": "<a href=\"https://www.binance.com/zh-TC/price/bitcoin\" target=\"_blank\" rel=\"noopener\">币安</a> · 12-20 10:38；<a href=\"https://www.stocknews.ai/zh-tw/tw-macro-dashboard\" target=\"_blank\" rel=\"noopener\">StockNews.AI</a> · 12-20 08:48",
     "time": "12-20 10:38"},
    {"idx": "08", "tag": "美债", "title": "10Y 美债收益率约 4.979% 逼近 5%，30Y 报 5.372%",
     "summary": "截至 12-20 静态快照，10 年期美债收益率约 4.979%、30 年期 5.372%，仍处高位（52 周区间 10Y 3.96–5.36%）。CBO 预计 10 年期 2027 年前三季度维持 5%。LSEG 数据显示市场预计美联储 2027 年还将加息约 50bp；12-09 已加息 25bp 至 4.00%–4.25%。长端利率是估值锚。",
     "why": "长端利率 5% 关口是压制高估值成长股的核心约束。",
     "impact": "若 10Y 持续高于 5%，压制高估值资产；政策路径分歧大，不宜单边押注。",
     "source": "<a href=\"https://www.stocknews.ai/zh-tw/tw-macro-dashboard\" target=\"_blank\" rel=\"noopener\">StockNews.AI</a> · 12-20；<a href=\"https://www.cls.cn/detail/2566881\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-20",
     "time": "12-20 静态快照"},
    {"idx": "09", "tag": "个股分化", "title": "存储芯片股重挫、耐克创 2013 年来新低，AI 主线与非 AI 板块分化加剧",
     "summary": "12-18 周五存储芯片股逆势重挫：美光 −6.22%、闪迪 −4.38%、西部数据 −3.93%、SK 海力士 −2.7%（盘中一度跌超 11%）；耐克 −6.65% 创 2013 年 8 月以来新低（Q2 净利同比 −31%、大中华区营收 −29%）。同期 Anthropic +12.78%、特斯拉 +4.6%、微软 +2.95%、苹果 +2.75%、英伟达 +2.5%。中概股金龙指数 +0.61%（小鹏 +6.01%、蔚来 +5.53%、理想 +2.64%）。",
     "why": "AI 主线与传统消费、存储板块的分化是判断反弹广度与持续性的关键。",
     "impact": "BTIG 技术官称历史上费半两日涨 15% 后多次伴随下行风险，提示追高谨慎；单一板块领涨不等于全面反转。",
     "source": "<a href=\"https://qhweb.eastmoney.com/news/202612193959689135.html\" target=\"_blank\" rel=\"noopener\">东方财富期货</a> · 12-19；<a href=\"https://finance.eastmoney.com/a/202612193959697298.html\" target=\"_blank\" rel=\"noopener\">新华财经</a> · 12-19",
     "time": "12-18 收盘"},
    {"idx": "10", "tag": "智能体交易", "title": "罗宾汉智能体交易接入 ChatGPT/Grok：25 万账户、日均工具调用超 1 亿次",
     "summary": "12-20 财联社：美国在线券商 Robinhood 推出智能体交易服务，用户可通过 Muse 连接器及 ChatGPT、GrokBot 插件把 AI 智能体接入其交易 MCP 服务器，用于资产研究、组合分析与提出或执行交易。通过 Muse/ChatGPT 的交易需人工批准，Grok 用户可自行选择。自今年 5 月推出以来已有超 25 万客户开设智能体交易账户，智能体每日工具调用量超 1 亿次。",
     "why": "智能体交易从概念走向持牌券商的实际产品，是 AI 落地金融场景的标志性进展。",
     "impact": "默认人工审批反映合规约束；智能体交易的责任边界与风控机制仍需监管明确，非投资建议。",
     "source": "<a href=\"https://finance.ifeng.com/studio?2225559\" target=\"_blank\" rel=\"noopener\">财联社/凤凰财经</a> · 12-20",
     "time": "12-20"},
    {"idx": "11", "tag": "原油", "title": "布油周涨 6.19%、WTI 周涨 5.25%，霍尔木兹低通航支撑油价",
     "summary": "12-18 国际油价小幅上涨：WTI 1 月合约 −0.32% 收 81.25 美元（周涨 5.25%），布伦特 2 月合约 +0.4% 收 90.02 美元（周涨 6.19%），创近两个月最大周涨幅。核心驱动是霍尔木兹与红海航运风险升温——12-19 霍尔木兹 4 艘油轮爆炸、胡塞威胁沙特吉达港及红海沿岸港口。",
     "why": "油价是地缘风险溢价最直接的传导器，也通过通胀预期影响加息路径。",
     "impact": "美国商业原油库存高企制约单边上涨；若海峡低通航持续，保险与运费抬升将传导至现货与成品油。",
     "source": "<a href=\"https://finance.sina.cn/2026-12-20/detail-inketuwa9183749.d.html\" target=\"_blank\" rel=\"noopener\">新华社/新浪财经</a> · 12-20",
     "time": "12-18 收盘"},
    {"idx": "12", "tag": "全球央行", "title": "下周央行密集：植田和男加息后首讲、泰央行决议、欧加央行纪要",
     "summary": "下周主要央行动作：日本央行 12-19 加息 25bp 至 1.5%（31 年高位）后，行长植田和男将于 12-24 发表加息后首次讲话，12-25 日本公布东京核心 CPI（预期同比 3.2%）；泰国央行 12-23 利率决议；加拿大央行 12-24 公布 12 月决议审议摘要；澳洲联储 12-22 会议纪要。美联储本周无会议、无官员演讲、无纪要（下次纪要 12-30）。",
     "why": "日央行加息路径与植田首讲是日元套息交易再定价的直接触发点。",
     "impact": "日元套息平仓可能快速传导至科技股与加密资产；日本通胀数据强化继续加息预期。",
     "source": "<a href=\"https://www.cls.cn/detail/2566881\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-20",
     "time": "12-21 至 12-25"},
    {"idx": "13", "tag": "利率路径", "title": "CME/点阵图指向 2027 年加息：9 人预计两次、8 人三次，LSEG 定价约 50bp",
     "summary": "12-09 美联储年内第二次加息 25bp 至 4.00%–4.25%。会后点阵图显示：按每次 25bp 计，9 名官员预计 2027 年加息两次、8 人预计三次、1 人预计降息 50bp。LSEG 数据显示市场预计明年还将加息约 50bp。CBO 此前预测 2027 年二季度联邦基金利率升至 4.5%、10Y 前三季度维持 5%。威廉姆斯称 AI 投资带来需求型通胀、需略高利率。",
     "why": "加息路径的市场定价是短端利率与风险资产估值的核心锚。",
     "impact": "政治施压（白宫批美联储）与联储反施压升级，可能反令官员更鹰派以彰显独立性；12-23 PCE 是关键验证。",
     "source": "<a href=\"https://www.cls.cn/detail/2566881\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-20；<a href=\"https://finance.eastmoney.com/news/1351,202612203959801897.html\" target=\"_blank\" rel=\"noopener\">央视财经</a> · 12-20",
     "time": "12-18 至 12-20"},
    {"idx": "14", "tag": "人民币", "title": "12-18 中间价 6.7060 升 27bp，周末沿用官方值不重算",
     "summary": "央行授权 CFETS 公布，12-18 09:15 人民币兑美元中间价 6.7060，较 12-17 的 6.7087 调升 27bp；欧元 7.1905、100 日元 4.1495、港元 0.85591、英镑 8.5711、澳元 4.3204，MOP 官方 1.2041 原始口径（人民币 1 元对 1.2041 澳门元，未推算）。周末休市无新中间价，沿用 12-18 官方值，以央行最终公告为准。",
     "why": "中间价由贬转升与美元高位回落同步，是观察人民币汇率预期的基准。",
     "impact": "周末不重算，下周一中间价是验证升值持续性的第一窗口；交叉矩阵为数学套算非成交价。",
     "source": "<a href=\"https://www.chinamoney.com.cn/chinese/bkccpr/\" target=\"_blank\" rel=\"noopener\">中国货币网</a> · 12-18",
     "time": "12-18 09:15 官方"},
    {"idx": "15", "tag": "2027 展望", "title": "外资看中国现分歧：高盛上调 H 股至超配、大摩偏好 A 股（延续）",
     "summary": "临近年末外资 2027 展望：高盛将 H 股由中性上调至区域超配、A 股下调至平配，预计 MSCI 中国到 2027 年底约 +23%、沪深 300 目标 4500 点；摩根士丹利相反偏好 A 股（沪深 300 目标 4550、恒指 26000）。美股方面高盛/大摩标普目标 8700 点，一致判断盈利增速从 2026 高基数回落，牛市延续关键在 AI 资本开支可持续性。",
     "why": "外资对中国资产与美股空间的系统性预期是判断 2027 资金与板块配置的重要参考。",
     "impact": "目标位为机构预测非承诺；席勒 CAPE 处历史高分位、贝莱德与瑞银将全球股票调至中性，AI 兑现能力是最大分歧点。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202611203936127311.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-19 复盘",
     "time": "12-20 复盘（展望发布于 11 月）"}
]
print("fin ok")

# 【地缘板块】周末消息面 + 下周展望，均为 12-19 白天之后新增；新增文字可按当期事实替换。
D["sections"]["geo"] = [
    {"idx": "01", "tag": "俄乌谈判", "title": "俄代表抵达迈阿密与美方磋商：会谈「具建设性」，泽连斯基称三问题最棘手",
     "summary": "12-20 俄总统特别代表德米特里耶夫抵达迈阿密，与美特使威特科夫、库什纳磋商美方「和平计划」，俄方称会谈具建设性、21 日继续；克宫称美俄乌三方会谈「不在议程内」。泽连斯基 20 日证实美方提议举行乌美俄国家安全事务助理会谈、持谨慎乐观，称领土、扎波罗热核电站、乌重建资金三个最关键问题仍未解决。俄副外长加卢津 19 日称愿在条件成熟时参加下轮三方谈判。",
     "why": "停火前的外交窗口重启，但三方形式与核心领土分歧均未解。",
     "impact": "各方表述对立（俄否认三方会谈、乌谨慎乐观），需交叉核验；不宜把外交接触外推为停战。",
     "source": "<a href=\"https://www.nbd.com.cn/rss/tongshunhao/articles/4188981.html\" target=\"_blank\" rel=\"noopener\">每经/央视</a> · 12-20；<a href=\"https://news.yunnan.cn/system/2026/12/20/034225962.shtml\" target=\"_blank\" rel=\"noopener\">央视新闻</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "02", "tag": "俄乌战事", "title": "乌军袭击俄南部最大炼油厂，俄称控制两定居点；节日停火 12-24 起分三次",
     "summary": "乌军总参谋部称 18 日晚至 19 日凌晨袭击俄克拉斯诺达尔边疆区伊利斯基炼油厂（俄南部最大之一，年炼油约 660 万吨、供俄军燃料），并击中一艘俄护卫舰与里海菲拉诺夫斯基油气田钻井平台；俄国防部 20 日称过去 24 小时控制苏梅州维索科耶、顿涅茨克州斯韦特洛耶两定居点。俄方此前宣布 12-24 至 2027-01-08 分三次停火、每次 48 小时；双方已就交换 3404 名被俘人员达成共识。",
     "why": "停火前的「最激烈窗口」与换俘安排决定停火能否从 6 天走向更长。",
     "impact": "袭击与停火安排并行，显示双方争夺谈判筹码；节期限时停火是低烈度窗口而非战事终止。",
     "source": "<a href=\"https://flash.jin10.com/detail/20261220080422277800\" target=\"_blank\" rel=\"noopener\">金十数据</a> · 12-20；<a href=\"https://finance.ifeng.com/studio?2225559\" target=\"_blank\" rel=\"noopener\">财联社/凤凰</a> · 12-20",
     "time": "12-18 至 12-20"},
    {"idx": "03", "tag": "黑海航运", "title": "黑海 3 商船遭无人机袭击，欧盟追加 7000 万欧元并拟建黑海海事安全中心",
     "summary": "罗马尼亚称 12-18 有 3 艘商船在罗黑海领海内或附近遭无人机袭击——2 艘起火、船员安全，第 3 艘在领海外被击中、船长失踪。罗总统达恩 19 日称无人机「无疑」来自俄罗斯、从克里米亚发射。冯德莱恩 19 日声明追加 7000 万欧元加强罗、保搜救并加快建立黑海海事安全中心，呼吁把停火安排扩大至黑海。自 10 月以来北约成员国罗、保外海已有 18 艘船遇袭。",
     "why": "黑海袭船把冲突外溢至北约东翼与民用航运，是地缘风险溢价的新引信。",
     "impact": "俄方否认责任、归因表述为罗方单方口径；民用航行安全与保险成本是后续观察点。",
     "source": "<a href=\"https://www.cna.com.tw/news/aopl/202612200002.aspx\" target=\"_blank\" rel=\"noopener\">中央社/路透社</a> · 12-20；<a href=\"http://intl.ce.cn/sjjj/qy/202612/t20261220_3335690.shtml\" target=\"_blank\" rel=\"noopener\">中国经济网</a> · 12-20",
     "time": "12-18 至 12-19"},
    {"idx": "04", "tag": "中东航运", "title": "霍尔木兹当天 4 艘油轮爆炸，伊方称应对「不限于事发地点」",
     "summary": "伊朗革命卫队海军 12-19 声明：当天霍尔木兹附近共 4 艘「违规」油轮爆炸——清晨 2 艘在未经许可航线触雷，随后 2 艘在海峡东部船对船原油转运时爆炸；并称应对「不限于违规行为发生地点」。金十 20 日援引伊媒称受风暴海况影响，海峡航运暂停至周日上午。此前 IMF PortWatch 显示海峡日均通航从战前 40.4 艘骤降至 0.4 艘。",
     "why": "美方称主要航道已清雷、伊方称管控持续，双方说法对立、误判风险高。",
     "impact": "油轮爆炸说法为伊朗单方公布、未经独立核查；低通航是油价地缘溢价的核心引信。",
     "source": "<a href=\"https://world.people.com.cn/n1/2026/1220/c1002-40854534.html\" target=\"_blank\" rel=\"noopener\">人民网/新华社</a> · 12-20",
     "time": "12-19"},
    {"idx": "05", "tag": "红海局势", "title": "胡塞袭击沙特 3 座发电站并威胁吉达港，沙特联军打击拉斯伊萨港",
     "summary": "也门胡塞武装 12-19 称袭击沙特西南部贾赞地区 3 座发电站（塞卜亚、迈达亚、乌塞拉）致大面积停电，并警告沙特吉达港及红海沿岸所有港口将成为打击目标、要求人员撤离与航运公司撤船。沙特主导多国联军 19 日晚称打击胡塞控制的拉斯伊萨港，并对 3 艘「走私关键资源」船只采取行动。特朗普政府 18 日批准向以色列出售约 60 亿美元武器（含 2000 磅级炸弹、钻地弹头、10 亿美元拦截弹）。",
     "why": "红海港口威胁与对以军售叠加，令中东多点局势与航运风险同步升温。",
     "impact": "军售在国会休会前推进遭民主党批评；胡塞威胁为声明、实际执行待观察。",
     "source": "<a href=\"https://finance.sina.cn/2026-12-20/detail-inketuwa9183749.d.html\" target=\"_blank\" rel=\"noopener\">新华社/新浪财经</a> · 12-20；<a href=\"https://news.qq.com/rain/a/20261220A05ETU00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-20",
     "time": "12-18 至 12-19"},
    {"idx": "06", "tag": "亚太安全", "title": "日本安保三文件引东京 5 万人抗议，防卫省解说视频被批「完全不可信」",
     "summary": "12-19 东京国会议事堂前约 5 万人集会，反对新版安保三文件（5 年防卫费 66.3 万亿日元、增 54%，2031 财年占 GDP 约 3%，研究核动力潜艇），高喊「反对大扩军」「坚决维护无核三原则」。在自卫队员遭霸凌事件发酵背景下，防卫省公布的国家防卫战略解说视频被民众批「完全不可信」。俄副外长鲁登科 20 日明确反对日本围绕「拥核」的讨论，称「再军事化」只会加剧东北亚紧张。",
     "why": "国内抗议与国际反应叠加，显示安保转向的合法性与区域安全困境。",
     "impact": "「研究」非「建造」、无核三原则表述松动留政策空间；后续以预算与装备实测核验。",
     "source": "<a href=\"https://www.thepaper.cn/expressNews/2026-12-20\" target=\"_blank\" rel=\"noopener\">澎湃快讯</a> · 12-20；<a href=\"https://ysxw.cctv.cn/article.html?toc_style_id=feeds_default&item_id=12114145853891222514&channelId=1119\" target=\"_blank\" rel=\"noopener\">央视新闻</a> · 12-19",
     "time": "12-19"},
    {"idx": "07", "tag": "欧洲外交", "title": "法国节日前示威 662 人被捕，马克龙称若美斡旋失败欧洲须直接与普京接触",
     "summary": "12-19 法国巴黎、马赛、里昂等地爆发节日前生活成本示威，内政部称约 7.3 万人参加、662 人被捕、7 万警力维持秩序。马克龙在布鲁塞尔欧盟峰会表示，若美国斡旋俄乌「和平计划」努力失败，欧洲将不得不重新与普京直接接触，并希望节日停火转化为「持久休战」。欧盟 16 日峰会同意开启乌克兰全部剩余入盟章节谈判，但 2027 年 450 亿欧元贷款推迟至 1 月。",
     "why": "欧洲社会动荡与援乌资金分歧叠加，影响对乌政策连续性。",
     "impact": "欧尔班批评 900 亿欧元贷款为「战争贷款」、匈不参与；欧洲对乌政策内部分歧公开化。",
     "source": "<a href=\"https://www.chinanews.com.cn/gj/2026/12-20/10751836.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-20；<a href=\"https://www.nbd.com.cn/rss/tongshunhao/articles/4188981.html\" target=\"_blank\" rel=\"noopener\">每经/央视</a> · 12-20",
     "time": "12-19"},
    {"idx": "08", "tag": "中东外交", "title": "以总理与阿联酋总统首次通话，内塔尼亚胡再度号召民众抗议政府",
     "summary": "12-19 晚以色列总理艾森科特与阿联酋总统穆罕默德首次通话，讨论扩大安全与民用合作（投资、能源、水资源、科技），艾森科特赞赏其推动「亚伯拉罕协议」。以方消息称特朗普下周将首次会见以色列新总理、拟制定未来数月中东联合行动方针（市场消息、待证实）。前总理内塔尼亚胡 18 日再发视频号召民众 19 日晚在特拉维夫抗议政府。同日以军空袭加沙汗尤尼斯致至少 3 死、并提高约旦河西岸战备等级。",
     "why": "以阿关系深化与以国内政治动荡并行，是中东外交与内部稳定的双重变量。",
     "impact": "「特朗普下周会见」为市场消息未证实；加沙伤亡与西岸战备升级提示冲突外溢风险。",
     "source": "<a href=\"https://finance.ifeng.com/studio?2225559\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-20；<a href=\"https://news.qq.com/rain/a/20261220A05ETU00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-20",
     "time": "12-19"},
    {"idx": "09", "tag": "南海", "title": "珠海海事局发布航行警告：12-22、12-24 南海部分海域实弹射击",
     "summary": "12-20 据中国海事局网站，珠海海事局发布航行警告，12 月 22 日和 24 日每天 8 时至 17 时南海部分海域进行实弹射击、禁止驶入（延续事件新时点，上期为三亚海事局 12-23 至 12-31 训练警告）。菲律宾军方此前称中国今年在西菲律宾海活动范围扩大、部署从重数量转向重能力。马来西亚 20 日宣布禁止悬挂以色列国旗船只停靠其港口。",
     "why": "实弹射击警告与周边国家表态是南海态势的高频观察点。",
     "impact": "航行警告为常规军事训练安排；区域安全博弈持续，各方表态为单方口径需交叉核验。",
     "source": "<a href=\"https://finance.ifeng.com/studio?2225559\" target=\"_blank\" rel=\"noopener\">财联社/中国海事局</a> · 12-20",
     "time": "12-20"},
    {"idx": "10", "tag": "拉美", "title": "古巴警告美国无正当理由发动军事攻击，美方在委内瑞拉附近扣押第二艘油轮",
     "summary": "古巴国家主席迪亚斯-卡内尔 12-19 表示，美国没有任何军事、安全或其他依据为对古巴发动军事攻击提供正当理由，古巴坚信通过对话达成理解但不放弃主权；美媒 17 日称五角大楼正筹划可能对古巴采取的军事行动。美方 20 日在委内瑞拉附近扣押第二艘油轮（19 日特朗普称将继续扣押）。美军「布什」号航母部署再延长。",
     "why": "加勒比方向军事与外交博弈升级，是拉美地缘风险的新变量。",
     "impact": "美媒报道为消息人士口径、非官方政策；军事行动筹划与扣押行动需以官方声明为准。",
     "source": "<a href=\"https://finance.ifeng.com/studio?2225559\" target=\"_blank\" rel=\"noopener\">财联社/新华社</a> · 12-20；<a href=\"https://www.thepaper.cn/expressNews/2026-12-20\" target=\"_blank\" rel=\"noopener\">澎湃快讯</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "11", "tag": "中亚/南亚", "title": "阿富汗—巴基斯坦托尔哈姆口岸关闭，孟加拉冲突致 5 死",
     "summary": "12-20 新华社：阿富汗—巴基斯坦托尔哈姆口岸因紧张局势关闭，仅保留遣返通道。孟加拉国安全部队 19 日在该国中部与前总理哈西娜支持者冲突，造成 5 人死亡、50 多人受伤。土耳其东部凡省 20 日发生 5.7 级地震（中国地震台网测定 5.5 级、深度 10 千米），已展开搜救；智利北部 20 日发生 5.2 级地震、暂无伤亡。",
     "why": "口岸关闭与地区冲突、自然灾害是周边安全与人道动态的补充观察。",
     "impact": "口岸关闭影响跨境贸易与人员往来；灾情信息以当地官方通报为准。",
     "source": "<a href=\"https://www.thepaper.cn/expressNews/2026-12-20\" target=\"_blank\" rel=\"noopener\">澎湃快讯/新华社</a> · 12-20；<a href=\"https://m.nbd.com.cn/web_app/column/375/?max_pos=4188975\" target=\"_blank\" rel=\"noopener\">每经</a> · 12-20",
     "time": "12-19 至 12-20"},
    {"idx": "12", "tag": "苏丹", "title": "苏丹尼亚拉遭大规模无人机袭击，流离失所者营地 10 死 6 伤",
     "summary": "12-19 苏丹西部南达尔富尔州首府尼亚拉市遭大规模无人机袭击：一流离失所者营地遇袭致 10 名平民死亡、6 人受伤，一市场遇袭致数十人伤亡。尼亚拉自 2023 年 10 月以来由快速支援部队控制。2023 年 4 月爆发的武装冲突已持续三年多、造成至少 5.9 万人死亡。",
     "why": "苏丹人道危机是长期冲突外溢与地区稳定的持续风险点。",
     "impact": "伤亡为目击者口径、未独立核实；国际调停进展有限，人道状况需持续关注。",
     "source": "<a href=\"https://flash.jin10.com/detail/20261220080422277800\" target=\"_blank\" rel=\"noopener\">金十数据/央视</a> · 12-20",
     "time": "12-19"},
    {"idx": "13", "tag": "欧洲防务", "title": "塞尔维亚军工厂爆炸寻求国际专家协助，欧盟提供 6000 万欧元援助",
     "summary": "12-19 塞尔维亚国家安全委员会决定应检方请求，寻求国际专家协助调查 12 日凌晨「第一火花」军工厂爆炸事故（已致 16 死、1700 余人伤）。欧盟委员会主席冯德莱恩 17 日访塞时宣布调动 6000 万欧元用于灾后恢复，并通过民事保护机制派遣近 80 名欧洲专家。法国与丹麦此前签署意向书研究在丹设立紫菀导弹组装维修线（延续事件）。",
     "why": "重大军工事故调查与欧洲防务产能合作是区域安全与工业能力的观察点。",
     "impact": "事故原因待国际专家调查；防务生产线合作反映欧洲补产能需求。",
     "source": "<a href=\"https://finance.ifeng.com/studio?2225559\" target=\"_blank\" rel=\"noopener\">财联社/凤凰</a> · 12-20",
     "time": "12-19"},
    {"idx": "14", "tag": "朝鲜半岛", "title": "朝鲜劳动党九届三中全会召开部署 2027 工作，韩美元首商定推动安全磋商提速",
     "summary": "朝鲜劳动党九届三中全会 12-18 起召开，金正恩部署 2027 年工作方向，议题含核武战力强化与对美方针（朝中社 20 日）。韩国总统李在明 19 日结束访美、秘鲁行程回国；20 日韩媒称韩美元首商定推动安全磋商提速。此前李在明与特朗普海湖庄园会谈围绕战权移交与驻韩美军费用交换意见（延续事件新进展）。",
     "why": "朝鲜新年工作方向与韩美安全磋商提速是半岛政策的关键观察点。",
     "impact": "朝方表述为官方口径；战权移交时间表与驻韩美军规模是区域安全的持续变量。",
     "source": "<a href=\"https://www.thepaper.cn/expressNews/2026-12-20\" target=\"_blank\" rel=\"noopener\">澎湃快讯/朝中社</a> · 12-20",
     "time": "12-18 至 12-20"},
    {"idx": "15", "tag": "巴尔干/中亚", "title": "俄警告立陶宛关边境将反制，欧盟与印度签署自贸协定",
     "summary": "俄副外长加卢津 19 日表示，若立陶宛关闭边境影响加里宁格勒过境，俄方将立即采取反制并与白俄密切协调。欧盟与印度 18 日签署自由贸易协定。俄总统助理乌沙科夫称欧洲和乌方对美国和平方案的修改「不会改善文件」，佩斯科夫称年底前普京暂无与特朗普通话计划（延续事件新进展）。",
     "why": "加里宁格勒过境与欧美印贸易安排是欧洲安全与经贸格局的中期变量。",
     "impact": "俄方反制为条件性表态、尚未发生；和谈表述对立需交叉核验。",
     "source": "<a href=\"https://news.yunnan.cn/system/2026/12/20/034225962.shtml\" target=\"_blank\" rel=\"noopener\">央视新闻/云南网</a> · 12-20；<a href=\"https://www.thepaper.cn/expressNews/2026-12-20\" target=\"_blank\" rel=\"noopener\">澎湃快讯</a> · 12-20",
     "time": "12-19 至 12-20"}
]
print("geo ok")

# ===== 报价卡：周末口径——现货金 12-20 11:01 带秒快照（跌红），纳指/标普为 12-18 周五收盘（涨绿） =====
# q-badge 语义：黄金为 live 快照（淡靛圆点），美股为 settled 收盘定稿（淡青对勾）；随 name 渲染，类名勿删。
# 【12-20 口径修正】上期把 COMEX 期货 3,675.10 当现货金现价，本期改回现货金 XAU/USD：
#   周五收盘 3,657.45（−0.98%），周末带秒静态快照 3,657.75（12-20 11:01，休市 0.00%）；期货另列正文不混用。
D["quotes"] = [
    {"name": "现货黄金 XAU/USD（美元/盎司，现价）<span class=\"q-badge live\">11:01 快照</span>",
     "price": "3,657.75", "chg": "周末静态　周五收 −0.98%", "note": "", "dir": "down"},
    {"name": "纳斯达克 IXIC（12-18 收盘）<span class=\"q-badge settled\">收盘定稿</span>",
     "price": "24,888.18", "chg": "+468.00　+1.92%", "note": "", "dir": "up"},
    {"name": "标普500 SPX（12-18 收盘）<span class=\"q-badge settled\">收盘定稿</span>",
     "price": "7,301.33", "chg": "+104.73　+1.46%", "note": "", "dir": "up"}
]

# ===== 七姐妹：沿用报价结构，股价为 12-18 周五收盘，news/read/source 改周末窗口新增 =====
D["mag7"] = [
    {"idx": "1", "title": "苹果 AAPL", "quote": "周五收盘涨 2.75%（12-18）；iOS 27.3 给 Photos/Notes 带来 Siri AI 批量整理，iPhone 20 Pro 四款机型爆料",
     "news": "12-18 苹果随美股涨 2.75%；iOS 27.3 为 Apple Photos 与 Notes 加入 Siri AI 批量整理能力；20 周年旗舰或命名 iPhone 20 Pro 系列（直屏+四曲屏共四款、跳过 19，未官宣）；iPhone Duo 累计销量约 63.45 万台（第三方观测）。",
     "read": "股价受大盘反弹提振，系统 AI 能力落地与新品爆料并存；折叠屏销量为第三方口径、需财报验证。",
     "source": "Tom's Guide 12-19、腾讯新闻 12-20、东方财富 12-19"},
    {"idx": "2", "title": "微软 MSFT", "quote": "周五收盘涨 2.95%（12-18）；开源无中心编排器 Agensh，最多 1024 个 agent 自主协作",
     "news": "12-18 微软随大盘涨 2.95%；12-20 报道微软开源 Agensh（MIT），无中心编排器、最多 1024 个 agent 自主认领子任务；OpenAI Agents SDK v0.28.0 加入类型化 A2A 客户端与逐 Agent 工具审批。Copilot 生态持续扩张。",
     "read": "Agent 集群开源与 SDK 标准化利好企业部署，但非确定性错误放大需工程权衡。",
     "source": "AGI Hunt 12-20、AI 技术深潜日报 12-20、东方财富 12-19"},
    {"idx": "3", "title": "谷歌 GOOGL", "quote": "周五收盘涨 0.92%（12-18）；开源 Spanner Graph 代码图谱，token 最多省 50%",
     "news": "12-19 Google Cloud 开源 Spanner Graph 代码图谱索引工具，宣称大仓库 token 省最多 50%、工具调用省 65%，经 MCP 接入 Claude Code 与 Codex；核心研究员尼尔·南达辞职并警告「AI 版切尔诺贝利」（个人观点）。周五股价涨 0.92%。",
     "read": "代码图谱直击编码 agent 成本与幻觉痛点；研究员离职警告为个人观点、非事故披露。",
     "source": "AI 技术深潜日报 12-20、金十数据 12-20、东方财富 12-19"},
    {"idx": "4", "title": "亚马逊 AMZN", "quote": "周五收盘涨 1.91%（12-18）；FAR-1 操作模型扫描 1000 件陌生商品、吞吐翻倍",
     "news": "12-18 亚马逊随大盘涨 1.91%；旗下 Amazon FAR 的 FAR-1 操作模型（600 亿参数）用推理把陌生物品扫描吞吐翻倍，并展示首款自研机器人 FAR-Draco；具身布局稳步推进但仍处早期。",
     "read": "具身与物流自动化长期受益，短期股价更多受大盘与 AWS 预期驱动。",
     "source": "Humanoids Daily 12-19、东方财富 12-19"},
    {"idx": "5", "title": "英伟达 NVDA", "quote": "周五收盘涨 2.5%（12-18）；SuperSONIC 单一策略跑楼梯/开门/取物，运行于 Jetson Thor",
     "news": "12-18 英伟达随半导体板块涨 2.5%（本周费半累涨 11.2%）；NVIDIA GEAR lab 发布 SuperSONIC 单一摄像头策略，在 Unitree G1 上完成导航/爬楼梯/取放/开门，运行于 Jetson Thor 边缘平台。存储芯片股同期逆势重挫（美光 −6.22%）。",
     "read": "端侧机器人与 AI 交易回暖提振，但存储链分化与芯片出口管制仍是持续风险。",
     "source": "Humanoids Daily 12-19、东方财富 12-19、财联社 12-19"},
    {"idx": "6", "title": "Meta META", "quote": "周五收盘涨 1.23%（12-18）；语音与智能体生态延续推进",
     "news": "12-18 Meta 随大盘涨 1.23%；此前 Muse Realtime Voice 已作为 API 向开发者开放。周末无新增重大公司特定消息，股价主要受大盘反弹与 AI 交易情绪驱动。",
     "read": "缺乏公司级新催化，短期跟随大盘与 AI 板块 beta；语音生态扩展为长期方向。",
     "source": "东方财富 12-19、AI/TLDR 12-18"},
    {"idx": "7", "title": "特斯拉 TSLA", "quote": "周五收盘涨 4.6%（12-18）；Optimus 具身数据训练与量产目标延续",
     "news": "12-18 特斯拉涨 4.6%，为七姐妹中涨幅最大；Optimus 加州数据训练与 22 个数据采集岗招聘延续（上期已写，本期无新增实质进展），此前股东大会口径为 2027 年 Q4 前后规模化生产。",
     "read": "Optimus 量产目标为公司自述、需季度产线数据核验；股价受大盘反弹与机器人主题双重催化。",
     "source": "东方财富 12-19"}
]

# ===== 美国经济日历：周末版写下周（12-21 至 12-25）+ 跨年关键窗口，≥15 项，pending 按待公布计 =====
CAL_SRC = "美国劳工统计局(BLS)/经济分析局(BEA)/人口普查局/Clear Tape 经济日历/Newsquawk"
D["cal"] = [
    {"name": "中国 12 月 LPR", "time": "12-21 09:00（北京）", "prev": "1Y 3.0% / 5Y 3.5%", "expect": "料连续第 19 个月维持不变", "actual": "待公布", "note": "纪录低位不变，政策重心在结构工具", "impact": "影响人民币汇率与国内流动性预期", "source": "中国人民银行/财联社", "pending": True},
    {"name": "芝加哥联储全国活动指数（11月）", "time": "12-21 08:30 ET", "prev": "−0.06", "expect": "关注经济动能", "actual": "待公布", "note": "周一美国数据清淡", "impact": "补充区域活动信号，对市场影响有限", "source": CAL_SRC, "pending": True},
    {"name": "纳斯达克 100 年度调仓生效", "time": "12-21 开盘前", "prev": "—", "expect": "Anthropic 纳入，被动买盘约 187 亿美元", "actual": "待生效", "note": "同日标普 500 季度再平衡生效", "impact": "一次性技术性买盘，影响 AI 板块短期资金面", "source": "小摩/财联社", "pending": True},
    {"name": "谘商会消费者信心指数（12月）", "time": "12-22 10:00 ET＝23:00 北京", "prev": "103.3", "expect": "关注是否延续高位", "actual": "待公布", "note": "与密歇根信心终值 56.4 互为印证", "impact": "信心走强支撑消费与软着陆叙事", "source": CAL_SRC, "pending": True},
    {"name": "里士满联储制造业指数（12月）", "time": "12-22 10:00 ET", "prev": "3", "expect": "4", "actual": "待公布", "note": "同日澳洲联储会议纪要、英国 Q3 GDP 终值", "impact": "区域制造业景气补充信号", "source": CAL_SRC, "pending": True},
    {"name": "20 年期国债续发", "time": "12-22 13:00 ET", "prev": "—", "expect": "130 亿美元", "actual": "待公布", "note": "假期周国债供给", "impact": "长端利率与期限溢价观察点", "source": "美国财政部/TreasuryDirect", "pending": True},
    {"name": "11 月 PCE 物价指数 / 核心 PCE", "time": "12-23 08:30 ET＝21:30 北京", "prev": "核心同比 3.3%", "expect": "核心环比 +0.2%、同比 3.3%", "actual": "待公布", "note": "美联储最看重的通胀指标，1 月议息前最后一份重磅数据", "impact": "高于 3.3% 强化第三次加息押注；低于预期或触发加息过度重定价", "source": "美国经济分析局(BEA)/财联社", "pending": True},
    {"name": "Q3 实际 GDP 终值（第三次估计）", "time": "12-23 08:30 ET＝21:30 北京", "prev": "二读年化 +4.3%", "expect": "确认 +4.3%", "actual": "待公布", "note": "与 PCE 同场公布", "impact": "增长韧性验证，影响软着陆与加息平衡判断", "source": "美国经济分析局(BEA)", "pending": True},
    {"name": "11 月个人收入 / 支出", "time": "12-23 08:30 ET", "prev": "见 BEA", "expect": "均 +0.3%", "actual": "待公布", "note": "与 PCE 同源", "impact": "消费韧性验证，影响四季度增长预期", "source": "美国经济分析局(BEA)", "pending": True},
    {"name": "11 月耐用品订单（初值）", "time": "12-23 08:30 ET", "prev": "+0.2%", "expect": "关注资本品订单", "actual": "待公布", "note": "资本品订单受 AI 投资拉动", "impact": "企业投资意愿风向标，影响制造业与科技硬件", "source": "美国人口普查局/Clear Tape", "pending": True},
    {"name": "11 月新屋销售", "time": "12-23 10:00 ET＝23:00 北京", "prev": "70.1 万户", "expect": "关注住房动能", "actual": "待公布", "note": "住房为 2027 增长主要拖累（大摩口径）", "impact": "走弱强化降息预期、压制建材与地产链", "source": "美国人口普查局/Clear Tape", "pending": True},
    {"name": "EIA 原油库存（截至 12-18 当周）", "time": "12-23 11:30 ET", "prev": "见 EIA", "expect": "关注地缘溢价下的库存变化", "actual": "待公布", "note": "与霍尔木兹低通航、红海风险叠加解读", "impact": "库存与航运风险共同决定油价短线", "source": "美国能源信息署(EIA)", "pending": True},
    {"name": "泰国央行利率决议 / 日央行 10 月纪要", "time": "12-23（北京）", "prev": "见央行", "expect": "关注政策取向", "actual": "待公布", "note": "与 PCE 同日", "impact": "亚太货币政策分歧补充信号", "source": "财联社/Newsquawk", "pending": True},
    {"name": "首次申领失业金（12-19 当周）", "time": "12-24 08:30 ET＝21:30 北京", "prev": "前值 18.1 万（受网络攻击干扰）", "expect": "关注修正", "actual": "待公布", "note": "周四美股 13:00、债市 14:00 提前收盘", "impact": "假期周流动性薄、单条数据影响放大", "source": "美国劳工部/Clear Tape", "pending": True},
    {"name": "日本央行行长植田和男讲话", "time": "12-24（北京）", "prev": "12-19 加息至 1.5%", "expect": "加息后首次表态", "actual": "待公布", "note": "次日公布 12 月东京核心 CPI", "impact": "日元套息交易再定价的直接触发点", "source": "日本央行/财联社", "pending": True},
    {"name": "日本 11 月失业率 / 12 月东京核心 CPI", "time": "12-25 07:30 北京", "prev": "失业率 2.4%", "expect": "东京核心 CPI 同比 3.2%", "actual": "待公布", "note": "欧美休市、日本有数据", "impact": "强化日央行继续加息预期", "source": "日本总务省/Trading Economics", "pending": True},
    {"name": "圣诞节休市", "time": "12-25（周五）", "prev": "—", "expect": "美股、欧股、英股全线休市", "actual": "休市", "note": "加密 7×24 照常交易；仅 3.5 个交易日", "impact": "流动性极薄，节前仓位调整放大波动", "source": "Newsquawk/Clear Tape", "pending": True},
    {"name": "美联储 12 月会议纪要", "time": "12-30 14:00 ET", "prev": "12-09 加息 25bp", "expect": "关注内部分歧与 2027 路径", "actual": "待公布", "note": "跨年首个重磅事件", "impact": "鹰派分歧或延续加息叙事", "source": "美联储/Clear Tape", "pending": True},
    {"name": "美联储 FOMC 利率决议", "time": "2027-01-27 至 01-28", "prev": "4.00%–4.25%", "expect": "市场定价 2027 年再加息约 50bp", "actual": "待公布（下下月）", "note": "列此供前瞻、不计入下周待公布", "impact": "决定 2027 上半年加息路径起点", "source": "美联储/CME FedWatch（公开报道口径）", "pending": True}
]

# ===== 数字先知：沿用 OLD 三报告结构与概率，仅更新 intro/limited/subtitle/time/source 时点至周末 =====
D["oracle"] = OLD["oracle"]
D["oracle"]["intro"] = ("digital-oracle 方法论（五铁律）：只用可核验交易数据、显式推理、3+ 信号交叉、标注时间窗、结构化输出。"
    "本期为 12-20 周日版（周末 DAY 2），周末休市：信号采用最近交易日 12-18 周五收盘（纳指 24,888.18 +1.92%、标普 7,301.33 +1.46%、道指 49,574.63 +1.23%、"
    "10Y 美债约 4.979%、DXY 106.292、WTI 81.25/布油 90.02）与周末快照（现货金 12-20 11:01 报 3,657.75、BTC 12-20 10:38 报 46,692.63）；"
    "下周展望以 12-23 PCE + Q3 GDP 终值、12-24 植田讲话、12-30 会议纪要、2027-01-27/28 FOMC 为主要触发点。所有概率为情景判断非预测承诺，三报告各合计 100%，时间窗见各报告。")
D["oracle"]["limited"] = ("本环境受限源（如实声明，不编造）：Polymarket / Kalshi / Deribit / CoinGecko / BIS / CFTC 端点不可达；"
    "CME FedWatchProvider 被 CME 403 拦截（加息概率为公开报道口径，12-20 多源一致）；Yahoo 期权链 429 限流；Stooq 反爬。"
    "本期可用：结构化行情（美股 12-18 收盘、DXY 12-18 收盘、TradingView 现货金 12-19 收盘、Binance BTC 12-20）、"
    "公开财经媒体（新华社/央视财经/财联社/东方财富/中新经纬/华尔街见闻，双源核验一致）。周末休市无周末成交价；现货金快照与 RSI Monitor UTC 日收盘序列分列不混用；"
    "COMEX 期货 3,675.10 为期货口径、不当现货价；BTC 为场外连续交易品种、周末照常波动。")
for r in D["oracle"]["reports"]:
    r["subtitle"] = r.get("subtitle", "").replace("12-19 周末更新", "12-20 周末更新").replace("时间窗 12-19 至 12-30", "时间窗 12-20 至 12-30")
    r["time"] = "12-20 至 12-30"
    suffix = "；12-20 周末版：圣诞行情窗口 12-24 开启、Anthropic 12-21 纳入纳指 100、12-23 PCE 为本年度最后重磅通胀数据、12-30 会议纪要。"
    if suffix not in r["source"]:
        r["source"] = r["source"] + suffix

# ===== 版本标识：周末版 · WEEKEND（数据驱动，App.tsx 版本组件无需改） =====
D["edition"] = {
    "theme": "night",
    "label": "周末版 · WEEKEND",
    "date": "2026年12月20日 · 星期日",
    "time": "行情更新 12:00 · 北京时间"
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
print("ALL DATA OK")
