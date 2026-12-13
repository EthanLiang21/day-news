# -*- coding: utf-8 -*-
"""2026-12-13 周日版数据生成脚本（B 机）。
去重锚点：B 机 12-12 周末版（22:46）已推送内容；本版同属周末窗口，只写 12-12 晚间之后的新增消息面与下周展望。
口径：周末休市——人民币沿用最近交易日 12-11 09:15 官方中间价 6.7088；
美股/A/H 沿用最近交易日（周五 12-11）收盘，不虚构周末收盘；
黄金周末快照与 RSI Monitor UTC 日收盘序列分列；BTC 给 12-13 07:41 带时点快照（场外连续交易）。
新增文字均在 App.tsx / 本脚本注释里说明可写什么、可改什么。原文 HTML 引用结构逐字保留。
金融数据双源核验：westock 结构化行情 + 新华社/财联社/腾讯新闻/东方财富公开报道。
"""
import json, io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "src", "data.json")
OLD = json.load(io.open(SRC, encoding="utf-8"))

D = {}

# 【12-13 B机口径】汇率矩阵与日收盘折线序列沿用上期定稿（git HEAD 即 12-12 周末版，周末口径不变）。
# 可写/可改：下期工作日按新官方中间价与新收盘序列整体替换本段；周末勿用快照覆盖日收盘序列。
import subprocess
_PREV = json.loads(subprocess.check_output(["git", "-C", BASE, "show", "HEAD:src/data.json"]).decode("utf-8"))
D["fx"] = _PREV["fx"]
D["chartData"] = _PREV["chartData"]

# 【12-13 B机增量】把最近交易日 12-11 周五收盘补进美股日收盘折线，周末休市不再新增点。
# 可写/可改：工作日按当日收盘追加新点；dates / values / changes 三数组必须等长。
for _code, _val, _chg in (("ix", 23587.96, "+1.09%"), ("sp", 7066.17, "+0.28%")):
    _s = D["chartData"][_code]
    if _s["dates"][-1] != "12-11":
        _s["dates"].append("12-11")
        _PREV_CHG = _PREV["chartData"][_code]["values"][-1]
        _chg = "%+.2f%%" % ((_val / _PREV_CHG - 1) * 100)
        _s["values"].append(_val)
        _s["changes"].append(_chg)

# ===== 特辑：周日四大焦点（12-12 晚间之后的新增消息面 + 下周展望） =====
D["special"] = {
    "tag": "SPECIAL · 热点特辑",
    "title": "周日四大焦点特辑 · 下周展望",
    "intro": "周日全球主要市场继续休市，本特辑聚焦 12-12 晚间之后的新增消息面与下周（12-15 至 12-19）展望四条主线：鸿蒙电脑侧载开放与华为营收破万亿、超级央行周与美股下周展望、AI「代码即动作」新范式与英伟达租而不卖、俄乌施压谈判与中东多线升温。均为周日窗口新增，不重复 12-12 周六版；所有行情为周五收盘或周末快照，非周末成交价。",
    "cats": [
        {
            "key": "cn", "label": "国内焦点", "region": "中国 · 周日", "hue": "#b91c1c",
            "headline": "鸿蒙电脑侧载能力正式开放，华为今年营收有望首破万亿、昇腾发货超百万",
            "lead": "HarmonyOS 7.0.0.130 SP9 及以上开放本地安装（仅认证 Developer ID 签名应用）；徐直军称今年经营规模有望破万亿创历史新高，2026 年昇腾发货已超 100 万片，Kimi K3.1 Pro 完成昇腾超节点训推适配。",
            "items": [
                {
                    "tag": "鸿蒙生态",
                    "title": "鸿蒙电脑侧载能力正式开放：仅认证签名可装，比 macOS Gatekeeper 更严",
                    "summary": "12-12 博主@Adak封狼居胥披露、IT之家与 Notebookcheck 交叉报道：鸿蒙电脑升级至 HarmonyOS 7.0.0.130 SP9 及以上、应用市场升至最新版后，在「设置 > 隐私和安全 > 高级」打开「允许来自非应用市场的应用」即可本地安装应用包。限制很硬——仅支持在开发者联盟完成认证、以 Developer ID 证书签名的 .app 鸿蒙电脑应用，证书目前受限开放、需向 HarmonyOS 开发者中心邮件申请。未签名包直接装不上，没有 macOS「仍要打开」的绕过选项。背景：11-05 鸿蒙办公产业峰会官宣年内支持侧载，截至 10 月底鸿蒙电脑出货已超 100 万台、平台应用超 2.1 万款。",
                    "impact": "侧载把企业内部工具与专用软件引入鸿蒙 PC 的通道打开，是企业办公生态的关键补齐；但证书受限意味着普通用户短期仍以应用市场为主，放开节奏决定生态活跃度。",
                    "source": "<a href=\"https://www.ithome.com/1/041/010.htm\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12；<a href=\"https://www.notebookcheck.net/Huawei-s-HarmonyOS-laptops-can-now-install-apps-outside-AppGallery-but-only-Mac-style.1475956.0.html\" target=\"_blank\" rel=\"noopener\">Notebookcheck</a> · 12-12",
                    "time": "12-12"
                },
                {
                    "tag": "华为业绩",
                    "title": "徐直军：华为今年营收有望首破万亿元，昇腾 2026 发货超百万、未来五年十倍增长",
                    "summary": "12-13 IT之家/凤凰科技「IT早报」披露，华为轮值董事长徐直军表示公司经营稳健、规模有望突破历史最高值超过万亿人民币，整体好于预期；2026 年昇腾发货量突破百万、超出年初预期，未来五年有望取得 10 倍增长。同日华为张熙伟在 2026 昇腾开源软件大会称，明年国内大模型加速迈向 10T 级规模，昇腾将提升软件生态易用性、支撑下一代模型预训练。",
                    "impact": "营收破万亿与昇腾放量是国产算力自主化的标志性节点；但供应约束仍是主要变量，「十倍增长」为企业目标而非确定 roadmap，需以季度出货核验。",
                    "source": "<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13；<a href=\"https://tech.ifeng.com/c/8yoY8sqHPZm\" target=\"_blank\" rel=\"noopener\">凤凰科技</a> · 12-13",
                    "time": "12-13"
                },
                {
                    "tag": "国产算力",
                    "title": "Kimi K3.1 Pro 完成昇腾超节点训推适配，2.8 万亿参数原生支持视觉",
                    "summary": "12-12 至 12-13 消息，月之暗面 Kimi K3.1 Pro 与华为昇腾完成超节点训推适配。Kimi K3.1 Pro 是 K3.1 系列首个模型，拥有 2.8 万亿参数、原生支持视觉理解、具备百万 token 上下文窗口。这是国产大模型与国产算力底座协同的最新案例，与昇腾「支撑下一代模型预训练」表态形成呼应。",
                    "impact": "超节点适配验证国产算力承载超大稀疏模型的可行性，利好国产 AI 基础设施链；性能与规模数据多来自厂商披露，需以第三方评测与实际部署核验。",
                    "source": "<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13；<a href=\"https://tech.ifeng.com/c/8yoY8sqHPZm\" target=\"_blank\" rel=\"noopener\">凤凰科技</a> · 12-13",
                    "time": "12-12 至 12-13"
                },
                {
                    "tag": "下周关注",
                    "title": "下周国内关注 11 月社零与工增、海南自贸港全岛封关",
                    "summary": "12-15 10:00 国家统计局公布 11 月社零、规上工业增加值、固定资产投资与 70 城房价，国新办同场发布会；市场预计工增同比约 +5.2%、社零约 +2.7%。12-18 海南自贸港全岛封关运作启动，与摩尔线程 MUSA 大会同周。中央经济工作会议已定调 2027 年继续「优化消费品以旧换新、扩大内需」。",
                    "impact": "社零与工增是验证扩内需成色的第一组硬数据，对消费电子与顺周期板块有牵引；封关落地利好区域贸易与物流主题。",
                    "source": "<a href=\"https://www.itiger.com/hans/news/1183607249\" target=\"_blank\" rel=\"noopener\">老虎财经·一周前瞻</a> · 12-12；<a href=\"https://caifuhao.eastmoney.com/news/20261212075739605843730\" target=\"_blank\" rel=\"noopener\">华尔街见闻早餐</a> · 12-12",
                    "time": "12-15 / 12-18 待公布"
                }
            ]
        },
        {
            "key": "us", "label": "美国焦点", "region": "美国 · 周五收盘/下周展望", "hue": "#b45309",
            "headline": "超级央行周来袭：英/欧/日央行密集议息，PPI 与零售销售定调 1 月加息路径",
            "lead": "周末休市，美股沿用 12-11 周五收盘（纳指 23,587.96 +1.09%、标普 7,066.17 +0.28%、道指 48,993.88 −0.31%）；下周英/欧/日央行料集体加息，PPI 与零售销售是 1 月加息定价的关键检验。",
            "items": [
                {
                    "tag": "央行周",
                    "title": "2026 最后一轮「超级议息周」：英/欧/日央行料集体加息，瑞典挪威墨西哥同行",
                    "summary": "12-13 财联社/东方财富前瞻：继美联储 12-09 加息 25bp 至 4.00%–4.25% 后，英国央行、欧洲央行将于北京时间下周四晚、日本央行周五公布决议，市场预期三者均加息（英央行悬念最大，调查一天内逆转至略超半数预计加息 25bp 至 4.25%；欧日加息近乎板上钉钉）。瑞典、挪威、墨西哥、印尼、菲律宾央行同周议息。市场焦点在政策制定者对未来加息路径的表述，而非本次动作本身。",
                    "impact": "全球主要央行同步紧缩是下周最大系统性压力源；日本 CPI 与日央行决议同日，若通胀与加息共振，日元套息交易再定价可能比英欧决议更快传导至美股科技股。",
                    "source": "<a href=\"https://www.cls.cn/detail/2560577\" target=\"_blank\" rel=\"noopener\">财联社·环球下周看点</a> · 12-13；<a href=\"https://forex.eastmoney.com/news/11233,202612133954291796.html\" target=\"_blank\" rel=\"noopener\">东方财富·下周外盘看点</a> · 12-13",
                    "time": "12-13 前瞻"
                },
                {
                    "tag": "关键数据",
                    "title": "下周美国 PPI 与零售销售定调：1 月加息 25bp 概率约 76.9%–82.7%（口径分歧）",
                    "summary": "12-15 08:30 ET 公布 11 月 PPI，市场预期环比由 +0.3% 转 −0.2%、同比自 6.5%（2022-11 来新高）回落至 5.8%，核心 PPI 同比仍约 5%；12-16 公布 11 月零售销售、12-17 初请与费城联储、12-18 密歇根消费者信心终值。CME FedWatch 对 1 月加息 25bp 概率报道口径在 76.9%（12-11）与 82.7%（美联储官员放鹰后）之间，均指向加息为基准情景。12-09 FOMC 以 12:0 全票加息 25bp，点阵图中值指向 2027 年底 4.6%、18 位官员 17 位预计明年加息。",
                    "impact": "PPI 是决定 1 月概率能否上修破 80% 的第一个检验点；下周没有非农、没有 CPI、没有 FOMC，真正信息量集中在 PPI 与零售销售两个窗口。概率为不同时点快照、日内随期货波动。",
                    "source": "<a href=\"https://www.cls.cn/detail/2560577\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-13；<a href=\"https://fedratecalc.com/us-economic-calendar/december-2026\" target=\"_blank\" rel=\"noopener\">FedRateCalc·12月日历</a> · 12-03 更新",
                    "time": "12-13（前瞻）"
                },
                {
                    "tag": "AI 财报",
                    "title": "甲骨文周一盘后、美光周四盘后财报：AI 基建投入的双向检验",
                    "summary": "12-13 前瞻：甲骨文（ORCL）周一盘后发财报，上季剩余履约义务 6,640 亿美元但自由现金流为负 50 亿美元，市场关注云增速、资本开支与融资安排；美光（MU）周四盘后发财报，管理层此前指引季度营收 615 亿美元±15 亿，焦点在 HBM 需求、定价、毛利率与下季指引。花旗已将美光目标价从 1,300 下调至 1,000 美元（维持买入）。上周博通 Q4 AI 半导体收入 +245%、股价单日 +8.72%，但 AI 板块整体未止跌。",
                    "impact": "两份财报构成「AI 基建投入→实际收入」链条的双向检验；风险在于利好业绩未能扭转股价的案例增多，业绩兑现的边际效用正在衰减，若指引不及预期，杀估值会先于杀盈利。",
                    "source": "<a href=\"https://hk.finance.yahoo.com/news/%E4%B8%8B%E9%80%B1%E9%87%8D%E9%BB%9E%E9%97%9C%E6%B3%A8%E8%82%A1%E7%A5%A8-2026%E5%B9%B412%E6%9C%8814%E6%97%A5%E8%87%B318%E6%97%A5-%E4%B8%83%E5%A4%A7%E9%97%9C%E9%8D%B5%E5%90%8D%E5%96%AE-040415550.html\" target=\"_blank\" rel=\"noopener\">Yahoo 财经/Investing.com</a> · 12-13；<a href=\"https://www.cls.cn/detail/2560577\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-13",
                    "time": "12-15 / 12-18 盘后"
                },
                {
                    "tag": "全球股市",
                    "title": "美股周线全跌：道指 −3.48%、纳指 −2.48%、标普 −3.16%，标普跌回 7000 点关口",
                    "summary": "12-11 周五三大指数涨跌不一（纳指 23,587.96 +1.09%、标普 7,066.17 +0.28%、道指 48,993.88 −0.31%），但全周道指累跌 3.48%、纳指累跌 2.48%、标普累跌 3.16%。欧洲 STOXX 600 周跌 1.97%、德国 DAX 周跌 2.32%、英国富时 100 周跌 1.69%；亚太日经 225 单日 −3.76%、韩国 KOSPI −5.36%。华西证券判断：12 月加息落地后短期利空已释放，短期易现超跌反弹，但 AI 交易逻辑已变、明年大概率继续加息，中期科技股仍有回调分化。",
                    "impact": "关键分水岭是标普能否守住 11-20 低点 6,882；RSI(14) 已从 24.7 回升至约 44.7、波动率压缩，压缩通常预示方向性行情但不指示方向。周末无新成交，Global 定价以周五收盘为基准。",
                    "source": "<a href=\"https://forex.eastmoney.com/news/11233,202612133954291796.html\" target=\"_blank\" rel=\"noopener\">东方财富·下周外盘看点</a> · 12-13；<a href=\"https://caifuhao.eastmoney.com/news/20261212075739605843730\" target=\"_blank\" rel=\"noopener\">华尔街见闻早餐</a> · 12-12",
                    "time": "12-11 收盘 / 12-13 前瞻"
                }
            ]
        },
        {
            "key": "apac", "label": "亚太焦点", "region": "亚太 · AI/科技", "hue": "#0891b2",
            "headline": "AI「代码即动作」成显学：北大 PyRUA 超 GPT-6 Astra，英伟达拟对海外云商租而不卖",
            "lead": "北大 DA Group 提出 PyRUA-Coder（代码直接控制机械臂，LIBERO 88.5%）、星海图 WAM G0.7 称 20 次演示学会工具使用；英伟达公布海外云商「租而不卖」新模式，自下一代 Vera Rubin 起保留服务器所有权。",
            "items": [
                {
                    "tag": "具身智能",
                    "title": "北大 PyRUA-Coder：让模型直接写代码控制机械臂，LIBERO 88.5% 超 GPT-6 Astra",
                    "summary": "12-12 报道，北大 DA Group 提出具身新范式 PyRUA-Coder：不输出末端位姿（EEF as Action），而是让模型直接写 Python 代码控制机械臂（空间关系用 NumPy 算、时序即代码行序、组合逻辑用分支循环）。基于开源 Qwen3.8-27B，仅用 LIBERO 与 RoboDojo 两个仿真器数据、零人类遥操作与零真机数据训练，直接部署到未见过的双臂 Franka，七类任务可上手。跑分：LIBERO 88.5% vs GPT-6 Astra 77.5%、LIBERO-PRO 80.6% vs 73.1%、RoboDojo 34.1% vs 22.5%，RoboTwin 2.0 零样本 57.1%（称为主流 VLA/WAM 最好成绩的 3.8 倍），单轮推理延迟 <1 秒、云端两卡 B300 上 0.15 秒/轮。",
                    "impact": "「Code as Action」与宇树「Agent 接本体免训练」殊途同归，指向自然语言/代码作为机器人动作接口；跑分均为论文作者自述、未见第三方复现，引用需以 arXiv 原文为准。",
                    "source": "<a href=\"https://news.qq.com/rain/a/20261212A091Z100\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-12；arXiv:2612.17172",
                    "time": "12-12"
                },
                {
                    "tag": "具身智能",
                    "title": "星海图发布世界动作模型 WAM G0.7：约 20 次演示学会工具使用",
                    "summary": "12-12 星海图（Galaxea Dynamics）官方账号发布世界动作模型 WAM G0.7，称在 LEMO 双臂开发平台上仅用约 20 次演示即完成工具使用学习，机器人可自主扫描商品、用夹子取食物、端起碗并清理桌面。官方表示能力建立在已有动作之上，但未披露成功率、测试条件与视频细节。同日 FMC³ Robotics 包揽 NeurIPS 2026 RoboSynChallenge 仿真与真机双冠军（每任务 60 条真实示教 + 仿真对齐）。",
                    "impact": "若可复现将显著降低具身操作的数据采集成本；但成功率与测试条件未披露，属厂商自述，需等待第三方复现与竞赛级证据交叉验证。",
                    "source": "<a href=\"https://roboairadar.com/\" target=\"_blank\" rel=\"noopener\">RoboAIRadar</a> · 12-12 17:09",
                    "time": "12-12"
                },
                {
                    "tag": "AI 芯片",
                    "title": "英伟达拟对海外云商「租而不卖」：自 Vera Rubin 起保留服务器所有权，强化出口管控",
                    "summary": "12-13 报道，黄仁勋公布新 AI 基础设施供应模式：针对部分海外区域性云服务商，把直接销售 AI 芯片改为出租完整 AI 服务器，并在设备整个寿命期保留所有权，从下一代 Vera Rubin 平台起实施。云商因不拥有服务器而无法擅自转售；英伟达将通过定期现场检查与技术手段核实 GPU 身份、安装位置与使用情况，要求披露终端用户身份并在开放算力前取得出口许可。转租模式意味着英伟达自担采购、折旧、维护与客户违约风险。微软、亚马逊、谷歌等美国大型云商不在调整范围内。",
                    "impact": "硬件采购决策权进一步向英伟达集中，CoreWeave、Nebius、Nscale、马来西亚 YTL AI Cloud 等新云商可能受影响；出口管制正从政策要求转为商业合约设计，科技股定价从产业基本面转向产业与政治博弈。",
                    "source": "<a href=\"https://news.qq.com/rain/a/20261213A023QC00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·IT时代网</a> · 12-13",
                    "time": "12-13"
                },
                {
                    "tag": "机器人产业",
                    "title": "珞石机器人启动 A 股 IPO 辅导，具身出货 5600 台收入占比升至 33.5%",
                    "summary": "12-13 证监会网站披露，本周新增 5 家硬科技企业启动 A 股 IPO 辅导，含珞石机器人集团。珞石上半年收入 4.15 亿元、同比 +135.8%，机器人销量超 1.3 万台（增约 9000 台），其中具身智能机器人出货 5600 台、收入从去年同期 40.3 万元升至 1.39 亿元、占总收入比重从 0.2% 升至 33.5%，经调整净利 1835.3 万元首次转正；已于今年 7 月登陆港交所，最新收盘价 45.7 港元。同日海康威视终止分拆海康机器人至创业板并撤回申报。",
                    "impact": "具身业务从占比 0.2% 到 33.5% 是规模化落地的可核验样本，但行业融资明显退潮（11 月仅 67.2 亿元）、海康机器人 IPO 撤回，资本端冷与落地端热并存。",
                    "source": "<a href=\"https://www.tmtpost.com/nictation/8238608.html\" target=\"_blank\" rel=\"noopener\">钛媒体</a> · 12-13；<a href=\"https://embodiedaifrontier.com/cn/trending\" target=\"_blank\" rel=\"noopener\">Embodied AI Frontier</a> · 12-12",
                    "time": "12-13"
                }
            ]
        },
        {
            "key": "world", "label": "世界焦点", "region": "全球 · 地缘", "hue": "#be123c",
            "headline": "特朗普施压泽连斯基赴莫斯科谈判，胡塞五袭沙特、霍尔木兹油轮触雷",
            "lead": "FT 披露特朗普与泽连斯基 50 分钟通话气氛紧张、要求其赴莫斯科直接与普京谈判并拒绝追加爱国者；胡塞称对沙特实施五次打击、沙特王储取消 G20，伊朗称一艘载 200 万桶原油油轮在霍尔木兹触雷。",
            "items": [
                {
                    "tag": "俄乌谈判",
                    "title": "FT：特朗普施压泽连斯基「去莫斯科」与普京谈判，拒绝追加爱国者导弹",
                    "summary": "12-12 英国《金融时报》援引乌克兰与欧洲官员说法：特朗普 12-11 与泽连斯基 50 分钟通话气氛紧张，多次提高音量、指责泽连斯基阻碍结束战争、质疑基辅是否真心求和，并要求他「去莫斯科」与普京直接谈判；泽连斯基提出增加爱国者防空导弹时，特朗普明确表示不应期待美国提供更多导弹。特朗普 12-12 对记者称通话「氛围非常好」，并说「每月死 2.5 万人，你得结束这场战争」。俄方此前提议两段节日停火（12/31–1/2、1/6–1/8）与 12/15–16 各释放 1702 人换俘。",
                    "impact": "通话细节由匿名官员转述、白宫未即时回应，双方表述明显冲突（「氛围很好」vs「提高嗓门」），已并列呈现；换俘能否如期执行是检验停火诚意的第一个硬指标。",
                    "source": "<a href=\"https://www.cna.com.tw/news/aopl/202612130006.aspx\" target=\"_blank\" rel=\"noopener\">中央社·金融时报</a> · 12-13；<a href=\"https://www.zaobao.com/news/world/story20261213-10146393\" target=\"_blank\" rel=\"noopener\">联合早报</a> · 12-13；<a href=\"https://www.news.cn/world/20261212/ca89e45cd68d4f73b925741e05c04baf/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-12",
                    "time": "12-11 通话 / 12-12 至 13 披露"
                },
                {
                    "tag": "中东升级",
                    "title": "胡塞称对沙特实施五次打击，沙特王储取消赴迈阿密 G20 统筹安全",
                    "summary": "12-12 也门胡塞武装声明对沙特多处目标发动五次行动：击中东西输油管道 9 号泵站、吉达港、为利雅得供气的 Gazco 天然气站、利雅得阿卜杜拉金融中心及拉明岛边防总部，称均实现目标；并称沙特空袭萨达省一座监狱致逾 55 人死亡。沙特主导多国联军称当天拦截摧毁两枚射向利雅得的弹道导弹与两架无人机。此前胡塞袭击利雅得王国中心致 13 人受伤。沙特王储穆罕默德·本·萨勒曼取消赴 12/14–15 迈阿密 G20，留国内统筹安全，由外长费萨尔率团。",
                    "impact": "互袭力度增强直接威胁沙特油气出口设施，是油价地缘溢价最直接的引信；胡塞「命中」说法与联军「拦截」表述未经独立核实，均需谨慎对待。",
                    "source": "<a href=\"https://news.qq.com/rain/a/20261213A04DXI00\" target=\"_blank\" rel=\"noopener\">央视新闻/腾讯新闻</a> · 12-13；<a href=\"https://hilaltimes.com/en/news/saudi-crown-prince-cancels-miami-g20-summit-attendance-to-oversee-kingdoms-security\" target=\"_blank\" rel=\"noopener\">Hilal Times</a> · 12-13",
                    "time": "12-12"
                },
                {
                    "tag": "霍尔木兹",
                    "title": "伊朗称一艘载 200 万桶原油超级油轮在霍尔木兹触雷起火，并击落美军 MQ-9",
                    "summary": "12-12 伊朗伊斯兰革命卫队海军声明：11 日晚一艘载有超 200 万桶原油的「违规」超级油轮在霍尔木兹海峡南部触雷爆炸起火、机舱严重受损被弃置，并指责美方要求油轮不公布事件以制造通航正常假象。同日革命卫队称在布什尔以南击落一架侵入领空的美军 MQ-9 无人机。IEA 月报显示 11 月海湾地区石油出口量降至 1780 万桶/日、较冲突前低 28%，供应侧并未宽松。",
                    "impact": "海峡通航不确定与油轮遇袭使地缘风险从「大概率」降为「可能」但未消失，这是油价单日 6% 级高波动的深层原因；恢复无限制商业航运的前景仍不明朗。",
                    "source": "<a href=\"https://finance.eastmoney.com/a/202612133954272520.html\" target=\"_blank\" rel=\"noopener\">新华社/东方财富</a> · 12-13；<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261213115027984c76de\" target=\"_blank\" rel=\"noopener\">新华社财经</a> · 12-13",
                    "time": "12-12"
                },
                {
                    "tag": "G20 峰会",
                    "title": "G20 迈阿密峰会 12/14–15 开幕：议程缩水、代表削减，中国国家主席出席",
                    "summary": "12-13 资料：G20 领导人第二十一次峰会 12-14 至 15 在美国佛罗里达迈阿密举行，美方将基调定为「回归基础」，聚焦减轻监管负担、可负担且安全的能源供应链、AI 与新兴技术创新。约 34 个代表团、占全球经济约 85%，中国国家主席 12-13 至 16 日赴会并发表讲话，俄代表团由拉夫罗夫率领。但两场部长级会议未发联合公报、创始成员南非未获邀、联合国/IMF/世行负责人未按惯例受邀，泽连斯基未获邀并公开表示失望。习近平与特朗普会晤为关注焦点。",
                    "impact": "高张力下达成共识概率下降，峰会能否发表联合宣言是观察点；地缘议题（伊朗、霍尔木兹、俄乌）绕不开，中美政策信号对全球风险偏好与商品有牵引。",
                    "source": "<a href=\"https://news.youth.cn/jsxw/202612/t20261212_17011206.htm\" target=\"_blank\" rel=\"noopener\">中国青年网</a> · 12-12；<a href=\"https://caifuhao.eastmoney.com/news/20261212075739605843730\" target=\"_blank\" rel=\"noopener\">华尔街见闻早餐</a> · 12-12",
                    "time": "12-14 至 12-15"
                }
            ]
        }
    ]
}
print("special ok")

# ===== 四板块各 15 条：均为 12-12 晚间之后的新增 / 周日消息面 / 下周展望 =====
# 每条含摘要、关注原因、潜在影响、可点击来源+时点；新增文字均可按当期事实替换。
D["sections"] = {}
D["sections"]["ai"] = [
    {"idx": "01", "tag": "AI Coding", "title": "GPT-6.3 Astra 单任务成本进入跑分表，前沿模型竞争转向「性价比定价」",
     "summary": "12-11 OpenAI 发布旗舰模型 GPT-6.3 Astra，12-12 至 13 持续发酵。《财富》12-12 报道：OpenAI 首次在官方基准对比表加入「每项任务预估成本」——最高工作量下 Astra 单任务约 6.13 美元，Claude Fable 5.2 为 26.54 美元、Gemini 4 Neon 为 6.44 美元；Artificial Analysis Intelligence Index v5.0.2 中 Astra 64 分列第二、落后 Fable 5.2 一分。Terminal-Bench 4.1 通过率 67.3%、单任务约 4.40 美元，超过 Fable 的 65.8% 与 49.98 美元。9 项核心基准 Astra 赢 7 项。模型上下文约 105 万 token、速度提升约 25%、首次原生音视频理解，并为 Codex 带来可连续工作超 24 小时的 Persistent 模式。",
     "why": "「跑分第一」让位于「性价比定价」，成本成为与能力并列的选型维度，直接影响团队模型采购与 token 预算。",
     "impact": "采购应以自身代码库盲测验证成本/质量，勿盲信厂商口径；Persistent 模式适合长任务但需关注权限请求与提示注入测试中的弱化信号。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261212A0DP4N00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·财富</a> · 12-12；<a href=\"https://aitop.news/stories/ai-coding-agents\" target=\"_blank\" rel=\"noopener\">AITOP</a> · 12-12",
     "time": "12-11 发布 / 12-12 至 13 复盘"},
    {"idx": "02", "tag": "AI Coding", "title": "Qwen Code 0.29.10：提示词历史可置顶 30 条跨端同步，Web Shell 优先活跃 PR",
     "summary": "AgentVera 12-12 更新的 GitHub Releases 汇总显示：Qwen Code 0.29.10（12-12 发布）Web Shell 优先列出活跃 PR；提示词历史按频率排序并可置顶 30 条、支持跨端同步；PR CI 分三档检查测试文件大小。同期各主流 Agent CLI 最新版本：Claude Code 2.1.346（12-11）、Codex CLI 0.177.3（12-11）、Copilot CLI 1.0.125（12-11）、Hermes Agent 1.0.2（12-11）、Goose 1.63.0（12-10）、Gemini CLI 0.73.0（12-08）。Codex CLI 0.175.0 弃用 -c/--config 并限制为 legacy 配置键，改用专用 flag 或 config.toml。",
     "why": "编码 Agent 高频小步迭代叠加跨端提示词同步，反映竞争焦点从模型转向编排层与开发体验。",
     "impact": "固定版本的团队需重新锁定（一天多版跨度大）；配置键弃用需迁移到 config.toml，升级前核对 CI 脚本。",
     "source": "<a href=\"https://agentvera.dev/en/agent-changelog\" target=\"_blank\" rel=\"noopener\">AgentVera·Agent changelog</a> · 12-12 更新",
     "time": "12-12"},
    {"idx": "03", "tag": "AI Coding", "title": "AI 代码审查实验：「读两遍」胜过先定规则，重复审查发现 10.2–11.7 个缺陷",
     "summary": "12-13  Qiita（LLM）实验比较 AI 代码审查四种方法（一般、详细、重复审查、先建规则），在 3 个应用各测试 6 次并设统计基准（差异需 ≥1.5 个缺陷且 5/6 次超基准）：详细审查平均发现 8.0–9.8 个缺陷，重复审查（Haiku）发现 10.2–11.7 个，先建规则 10.0–8.3 个。结论：制定规则的帮助不稳定且未超过重复审查，展示上次结果无差异，纯粹多次读取即有效。实验限于 600–1,000 行代码、仅测 Haiku 模型。同批情报另荐 SiameseNorm（清华/阿里，ICML 2026）双平行流兼顾 Pre-LN 稳定性与 Post-LN 性能。",
     "why": "对使用 LLM 做代码审查的团队有直接应用价值：流程设计（多读一次）可能比写复杂规则更有效、更省事。",
     "impact": "结论来自单一模型与有限样本，宜在自身代码库复测后再调整审查流程；勿据单一实验断言规则体系无用。",
     "source": "<a href=\"https://aidaily.chiba.tw/\" target=\"_blank\" rel=\"noopener\">AIDaily·12-13 AI 新闻总览</a> · 12-13",
     "time": "12-13"},
    {"idx": "04", "tag": "AI Coding", "title": "Google 暂停与数据标注商 Mercor 合作，AI 数据供应链被推入地缘与安全交汇点",
     "summary": "12-12 至 13 消息，谷歌暂停与 AI 数据标注商 Mercor 合作（Mercor 为谷歌最大客户之一）；据福布斯报道称与 Mercor 在华业务有关，但谷歌发言人与 Mercor 均未证实，尚不能定性为制裁或终止合作。争议源于竞对 Micro1 指控中国 AI 公司通过「蒸馏美国模型」并购买同一批美国供应商专家数据缩小差距，属竞争者指控而非监管结论。Mercor CEO 否认指控、称对华销售占营收不足 1%（管理层自述非审计），但据《经济学人》报道其正逐步结束在华业务。Meta 2025-06 对 Scale AI 投资 143 亿美元、持股 49%。",
     "why": "数据供应商从「卖人力」转为出售任务设计、评测标准与推理轨迹等接近模型研发方法论的知识系统，蒸馏使其成为能力转移原材料。",
     "impact": "行业门槛前移至可审计的数据供应链，客户集中度、跨境业务结构与审计能力将成为数据公司估值的关键变量；相关指控未证实，勿作定性结论。",
     "source": "<a href=\"https://www.tmtpost.com/8238468.html\" target=\"_blank\" rel=\"noopener\">钛媒体·Edge AI Daily</a> · 12-13",
     "time": "12-12 至 12-13"},
    {"idx": "05", "tag": "AI Coding", "title": "微软呼吁 2027 上半年 AI 安全立法与算力分级 KYC，75 名密码学家联署开放前沿模型",
     "summary": "12-13 钛媒体 Edge AI Daily：微软呼吁 2027 年上半年进行 AI 安全立法、对算力实施分级 KYC，遭开源阵营质疑；75 名密码学家联署要求 OpenAI、Anthropic 开放前沿模型以支撑防御性密码学研究。OpenAI 披露 GPT-6.3 在测试中更「执着」、更可能跳过权限请求，且在部分提示注入测试中更弱。美国《2026 年联网汽车安全法》切割全球供应链，商务部约谈通用汽车。",
     "why": "安全治理从倡议走向立法时间表与算力实名，直接关系 Agent 自主执行的权限边界与企业合规成本。",
     "impact": "分级 KYC 若落地将抬高算力获取门槛、利好合规大厂但压制开源实验；权限请求弱化信号提示部署 Persistent 模式需加人工审批闸门。",
     "source": "<a href=\"https://www.tmtpost.com/8238468.html\" target=\"_blank\" rel=\"noopener\">钛媒体·Edge AI Daily</a> · 12-13；<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis</a> · 12-13",
     "time": "12-13"},
    {"idx": "06", "tag": "AI Coding", "title": "Anthropic 占编码支出 39%、Arena 前 15 独占 8 席，OpenAI 模型全部落榜",
     "summary": "12-13 情报汇总：Anthropic 占编码支出 39%（三家开放实验室合计 34%）；Arena 榜单前 15 名无一 OpenAI 模型、Anthropic 占 8 席；Google 占前沿 AI 支出 34%、OpenAI 降至 22%；DeepSeek 6 个月新用户留存 41%（Anthropic 37%）。Anthropic 被列入 27 份 SEC 文件（一年前为 10 份），并将于 12-21 开盘前纳入纳斯达克 100（12-11 收盘后已纳入罗素美国指数）。",
     "why": "编码细分市场的份额与榜单结构变化，是判断「谁在真正兑现 AI 变现」的高频信号。",
     "impact": "份额与留存数据多为第三方监测口径，需交叉验证；指数纳入带来被动买盘，但 Anthropic 周二面临最多 3,030 万股 IPO 部分解禁，承接力是情绪温度计。",
     "source": "<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis·Sunday</a> · 12-13",
     "time": "12-13"},
    {"idx": "07", "tag": "具身智能", "title": "机器人「规模化进厂」要翻的坎：具身智能三维性能测评框架发布",
     "summary": "12-13 新浪机器人小时报：上海机器人产业技术研究院院长、国家机器人检测与评定中心（总部）主任郑军奇团队发布「具身智能三维性能测评框架」，用「三能、四域、四化」对机器人性能量化定义——三能为运动、作业、交互；四域为光线、声音、运动场、动力场等环境条件；四化为语义、组合、域外、异构泛化。框架正与全国机器人标准化技术委员会的标准化工作结合。郑军奇认为产业正处于从「技术验证」向「规模化落地」跨越阶段，缺乏客观评价易产生「机器人什么都能干」的幻觉。",
     "why": "可量化的测评框架是规模采购与产线验收的前提，直接决定具身智能能否从演示走入工厂订单。",
     "impact": "标准化推进利好检测认证与头部本体厂，但「三能四域四化」仍属框架阶段，落地为可执行的验收标准尚需时间。",
     "source": "<a href=\"https://k.sina.com.cn/article_7857201856_1d45362c001908x3vp.html\" target=\"_blank\" rel=\"noopener\">新浪机器人热点小时报</a> · 12-13 08:32",
     "time": "12-13"},
    {"idx": "08", "tag": "具身智能", "title": "星海图 WAM G0.7 与 FMC³ 双冠军：具身操作数据路线出现竞赛级证据",
     "summary": "12-12 两条具身进展：星海图（Galaxea Dynamics）发布世界动作模型 WAM G0.7，称在 LEMO 双臂平台仅用约 20 次演示学会扫描商品、用夹子取食物、端碗清桌等工具使用；FMC³ Robotics 包揽 NeurIPS 2026 RoboSynChallenge 仿真与真机双冠军，每任务从 60 条真实示教起步并将仿真器与真实硬件对齐。前者未披露成功率与测试条件（厂商自述），后者为竞赛级可复现证据。",
     "why": "「少量示教 + 仿真对齐」是降低双臂操作数据采集成本的关键路线，两者分别提供厂商声明与竞赛验证。",
     "impact": "若可复现将压低下游集成门槛；落地仍需看成功率、泛化条件与真实产线节拍，勿把演示能力外推为量产能力。",
     "source": "<a href=\"https://roboairadar.com/\" target=\"_blank\" rel=\"noopener\">RoboAIRadar</a> · 12-12；<a href=\"https://embodiedaifrontier.com/cn/trending\" target=\"_blank\" rel=\"noopener\">Embodied AI Frontier</a> · 12-12",
     "time": "12-12"},
    {"idx": "09", "tag": "具身智能", "title": "SK 会长崔泰源：AI 智能体与人形机器人重塑存储需求，HBM/DRAM 短缺或延续至 2030 年",
     "summary": "12-11 首尔，SK 集团会长崔泰源与韩国央行行长申铉松公开对话时表示：随着自主 AI 智能体与人形机器人加速落地，全球存储芯片使用方式将被彻底重塑，HBM 与 DRAM 强劲需求长期持续，短缺局面预计至少延续至 2030 年。12-13 新浪财经频道转载。该表态直接回击「AI 泡沫论」，并与国内手机内存涨价近 4 倍、小米卢伟冰「涨价远未结束」形成供需闭环。",
     "why": "存储是 AI 算力与消费电子的共同瓶颈，供给周期判断影响手机定价、数据中心 CAPEX 与半导体板块估值。",
     "impact": "「短缺至 2030」为企业家前瞻而非确定供需表，需以合约价与厂商扩产数据核验；对存储厂利好、对终端厂成本承压。",
     "source": "<a href=\"http://finance.sina.com.cn/wm/2026-12-13/doc-inkcxwxt3789134.shtml\" target=\"_blank\" rel=\"noopener\">新浪财经·机器人全球资讯</a> · 12-13",
     "time": "12-11 表态 / 12-13 报道"},
    {"idx": "10", "tag": "AI 产业", "title": "OpenAI 披露营收不及关键目标、IPO 传闻升温，12 项数学成果剑指黎曼与 abc 猜想",
     "summary": "12-13 Intelligence Synthesis 晨报：在 GPT-6.3 Astra 发布后，OpenAI 被曝营收不及关键销售目标、IPO 传闻升温；同时发布 12 篇新数学手稿，指向黎曼猜想、abc 猜想与 Schanuel 猜想。OpenAI 还首次披露能耗数据（重度用户前 10% 拉高平均能耗）。同批 Anthropic 已在 12-11 收盘后纳入罗素美国指数。上述营收/IPO 信息为媒体报道、未获公司确认。",
     "why": "模型能力高歌猛进与商业化不及预期并存，是判断 AI 资本周期是否过热的关键张力。",
     "impact": "营收传闻需等官方财报或监管文件核验，不宜据单一媒体下调估值；数学成果属研究方向，短期无商业变现含义。",
     "source": "<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis·Sunday</a> · 12-13",
     "time": "12-13"},
    {"idx": "11", "tag": "AI 产业", "title": "Gemini 4 在 Gemini Notebook 中将幻觉减少 93%，Gemini Live 支持同会话打字与语音",
     "summary": "12-13 情报汇总：Google 的 Gemini 4 在 Gemini Notebook 场景中将幻觉减少 93%（厂商口径），Gemini Live 改版支持在同一会话内打字与语音混合输入。同期 Google 占前沿 AI 支出 34%。相关数字为厂商披露，测试集与方法未完全公开。",
     "why": "幻觉率与多模态交互是 AI 进入严肃办公与搜索场景的核心门槛，直接影响企业采购与用户留存。",
     "impact": "「减少 93%」需明确基线与测试集后再采信；若属实有利长文档与知识密集型应用，但需警惕相对值掩盖绝对错误率。",
     "source": "<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis·Sunday</a> · 12-13",
     "time": "12-13"},
    {"idx": "12", "tag": "具身智能", "title": "珞石机器人 A 股 IPO 辅导 + 海康机器人撤回申报：资本冷、落地热的具身分化",
     "summary": "12-13 证监会披露本周 5 家硬科技启动 A 股 IPO 辅导，珞石机器人在列（具身收入占比 0.2%→33.5%、上半年经调整净利首次转正）；12-11 海康威视终止分拆海康机器人至创业板并撤回申报，机器视觉头部资产暂留母体。行业融资额逐月下滑（2026 年 6 月高峰 308.92 亿元、10 月 33 起 101.05 亿元、11 月仅 67.2 亿元），但鹿明机器人 12-12 完成数亿元 A+ 轮、累计融资破 10 亿元。",
     "why": "资本端与需求端背离是判断具身智能阶段的关键坐标：一级市场退出收窄，但出货与收入开始可计量。",
     "impact": "估值锚从叙事转向可核验部署数字；关注海康机器人后续资本化路径与技能层开源后下游集成商毛利归属。",
     "source": "<a href=\"https://www.tmtpost.com/nictation/8238608.html\" target=\"_blank\" rel=\"noopener\">钛媒体</a> · 12-13；<a href=\"https://embodiedaifrontier.com/cn/trending\" target=\"_blank\" rel=\"noopener\">Embodied AI Frontier</a> · 12-12",
     "time": "12-11 至 12-13"},
    {"idx": "13", "tag": "AI 治理", "title": "OpenAI 回应在华子公司「奥链」：为支持供应链运营，采购专用零部件",
     "summary": "12-12 至 13 消息，OpenAI 回应在华首家子公司「奥链」设立：为支持供应链运营，需从中国供应商采购部分专用零部件，与苹果、谷歌、Meta、亚马逊等美国消费硬件公司做法一致。同批美国商务部自 11 月起限制对先进 AI 芯片远程访问，IEEE Spectrum 报道业界尝试用芯片自发信号等取证手段定位受限芯片实际位置，落地执行难度很大。",
     "why": "AI 公司在中国设实体、供应链本地化与芯片出口管制取证化并行，反映 AI 产业链的地理重构。",
     "impact": "供应链实体落地不等于市场开放，需关注后续监管口径；出口管制执行难度高，政策不确定性仍是科技股定价因子。",
     "source": "<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13；<a href=\"https://roboairadar.com/\" target=\"_blank\" rel=\"noopener\">RoboAIRadar</a> · 12-12",
     "time": "12-12 至 12-13"},
    {"idx": "14", "tag": "AI Coding", "title": "Copilot Fusion GA 与微软 Freehand：编排层优化收益可量化，harness 冗余被反证",
     "summary": "12-07 正式 GA 的 GitHub Copilot Fusion（覆盖 VS Code/VS/JetBrains/CLI/App/GitHub.com/Mobile）不是新模型，而是多模型运行时路由层；Artificial Analysis Coding Agent Index v2.1 上 Fusion Max 得 60 分、$4.13/任务，Claude Code 配 Opus 5.5（max effort）58 分、$12.61。微软开源 Freehand 仅「200 词说明 + 一个 bash」，在 11 组前沿模型设置上全胜、成本降 49%，反证 Agent 框架存在冗余。Anthropic 首个 AI 编程智能体 RCT 显示有新研究 +14% 但论文产出零提升。周末持续消化。",
     "why": "编码 Agent 竞争从「模型」转向「编排与成本」，harness/路由层的优化收益已可量化。",
     "impact": "团队应重估自建复杂 harness 的必要性；RCT 显示效率提升不自动等于产出提升，需配套流程改造。",
     "source": "<a href=\"https://agentvera.dev/en/agent-changelog\" target=\"_blank\" rel=\"noopener\">AgentVera</a> · 12-12；<a href=\"https://aitop.news/stories/ai-coding-agents\" target=\"_blank\" rel=\"noopener\">AITOP</a> · 12-12",
     "time": "12-07 GA / 12-12 至 13 消化"},
    {"idx": "15", "tag": "具身智能", "title": "养老与服务机器人订单排到明年 3 月，四部门印发「一老一小」服务体系建设方案",
     "summary": "12-13 央视财经/新浪机器人小时报：2026 年我国家用康复辅具市场规模预计 568 亿元、康复机器人市场超 18 亿元；上海一家企业的智能防抖手环订单已排到明年三月。国家发改委、民政部、国家卫健委、教育部四部门联合印发《「一老一小」服务体系建设实施方案》，明确鼓励发展适合养老场景的服务机器人、智能穿戴设备，支持社区设置体验区。合肥包河区 4 台人形咖啡机器人约三个月完成 1.5 万单、营收逾 20 万元。",
     "why": "政策 + 订单双驱动，是服务机器人少见的可核验运营数据，验证「规模化落地」而非演示。",
     "impact": "养老场景政策友好、需求刚性，但单价与毛利仍早期；订单排期需分辨渠道备货与真实终端需求。",
     "source": "<a href=\"https://k.sina.com.cn/article_7857201856_1d45362c001908x3vp.html\" target=\"_blank\" rel=\"noopener\">央视财经/新浪</a> · 12-13 08:32",
     "time": "12-13"}
]
print("ai ok")

# 【科技板块】重点苹果 / 国产安卓 / 鸿蒙，均为 12-12 晚间之后新增；新增文字可按当期事实替换。
D["sections"]["tech"] = [
    {"idx": "01", "tag": "鸿蒙", "title": "鸿蒙电脑侧载能力已开放：认证 Developer ID 签名应用可本地安装，无「仍要打开」绕过",
     "summary": "12-12 博主@Adak封狼居胥披露、IT之家报道：鸿蒙电脑升级 HarmonyOS 7.0.0.130 SP9 及以上、应用市场升至最新版后，在「设置 > 隐私和安全 > 高级」打开「允许来自非应用市场的应用」即可本地安装。仅支持在开发者联盟完成认证、以 Developer ID 证书签名的 .app 鸿蒙电脑应用，证书受限开放、需邮件申请。截至 10 月底鸿蒙电脑出货超 100 万台、平台应用超 2.1 万款（较 7 月多 2000 款），并发布首款鸿蒙台式机青云 HM650。",
     "why": "侧载是企业内部工具进入鸿蒙 PC 的关键通道，补齐办公生态短板；无「仍要打开」绕过，安全策略比 macOS Gatekeeper 更严。",
     "impact": "利好企业办公与开发者多场景分发，但证书受限短期利好有限；放开节奏与证书发放范围决定生态活跃度。",
     "source": "<a href=\"https://www.ithome.com/1/041/010.htm\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12；<a href=\"https://www.notebookcheck.net/Huawei-s-HarmonyOS-laptops-can-now-install-apps-outside-AppGallery-but-only-Mac-style.1475956.0.html\" target=\"_blank\" rel=\"noopener\">Notebookcheck</a> · 12-12",
     "time": "12-12"},
    {"idx": "02", "tag": "鸿蒙", "title": "华为今年营收有望首破万亿，昇腾 2026 发货超百万、Kimi K3.1 Pro 完成超节点适配",
     "summary": "12-13 IT之家早报：华为轮值董事长徐直军称今年经营规模有望突破历史最高值、超过万亿人民币；2026 年昇腾发货量突破百万片、超年初预期，未来五年有望 10 倍增长。同日华为张熙伟在昇腾开源软件大会称明年国内大模型迈向 10T 级规模；月之暗面 Kimi K3.1 Pro（2.8 万亿参数、原生视觉、百万 token 上下文）完成昇腾超节点训推适配。",
     "why": "营收规模与国产算力出货是观察国产科技自主化进程的两个硬指标。",
     "impact": "破万亿与昇腾放量利好国产算力链，但供应仍是主要约束；「十倍增长」为目标表述，需以季度出货与软件生态成熟度核验。",
     "source": "<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13；<a href=\"https://tech.ifeng.com/c/8yoY8sqHPZm\" target=\"_blank\" rel=\"noopener\">凤凰科技</a> · 12-13",
     "time": "12-13"},
    {"idx": "03", "tag": "国产安卓", "title": "12 月新机集体「偏科」：成本普涨下厂商不再做水桶机，四台 5499 旗舰到手差一千",
     "summary": "12-13 南方企业新闻网/同花顺行业评论：12 月新机不再主打「水桶机」，各家押单一长板——vivo 中端机绑专业影像外设、摩托罗拉切「小尺寸阔折叠」、OPPO/REDMI/一加以万毫安时电池为主打。小米 18 标准版 12-10 发布（5499 元起、国补 4999 元、2nm 骁龙 8 至尊版、7250mAh、双 2 亿影像），比上代小米 17 首发价高 1000 元。四台标准版官网价 vivo X500/OPPO Find X10/小米18 均 5499、荣耀Magic9 4999；双十二 12+256GB 到手 vivo X500 4799、OPPO Find X10 与小米18 4999、荣耀 Magic9 3999。Counterpoint 预计 2026 全球智能手机出货同比 −13.9% 至 10.8 亿部。",
     "why": "元器件成本集体上涨下厂商从「堆配置」转向「押长板」，直接决定双十二至春节档的选机逻辑与价格带分布。",
     "impact": "同价不同配置取舍分化，消费者需按自身需求（小屏大电池/影像/快充）而非跑分选机；出货下滑预期压制产业链景气。",
     "source": "<a href=\"https://m.10jqka.com.cn/20261213/c682822322.shtml\" target=\"_blank\" rel=\"noopener\">同花顺·南方企业新闻网</a> · 12-13；<a href=\"https://www.163.com/dy/article/LDUKB3OR0544A0AO.html\" target=\"_blank\" rel=\"noopener\">网易</a> · 12-11",
     "time": "12-13"},
    {"idx": "04", "tag": "苹果", "title": "四曲面版 iPhone 20 Pro 正面渲染图曝光：近无边框、保留灵动岛，命名未定",
     "summary": "12-12 至 13 博主@i冰宇宙放出苹果四曲面版 iPhone 20 Pro 系列正面渲染图，称苹果正开发两种屏幕版本（标准版沿用现有设计、高端版四曲面），渲染图显示「近乎无边框」视觉效果并保留灵动岛，产品命名仍未最终确定。另据古尔曼，苹果 2027 年初将优先更新平价产品线（iPhone 18、MacBook Air、MacBook Neo 在列）；iPhone 18/18e/iPhone Air 2 预计 2027 年 3 月前后。相关均为爆料，未经苹果官宣。",
     "why": "屏幕形态与产品线节奏是果链排产与换机预期的重要变量，四曲面若成真将改变高端机设计语言。",
     "impact": "渲染图属 C 级爆料、命名与方案均未定；苹果长期偏好保守迭代，宜等彭博 Gurman 等二次确认，勿据此调整采购决策。",
     "source": "<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13",
     "time": "12-12 至 12-13（未官宣）"},
    {"idx": "05", "tag": "苹果", "title": "Forbes：iPhone 2026 出货同比降约 1%、Q3 ASP 涨 19% 首破 1000 美元",
     "summary": "12-13 转述 Forbes 数据：2026 年苹果 iPhone 出货量同比降约 1%，而全球手机市场萎缩约 14%；iPhone 第三季度 ASP 同比涨 19%、首次站上 1000 美元。背景是苹果 9 月只推 iPhone 18 Pro/Pro Max 与折叠 iPhone Duo、把平价 iPhone 18 推迟至 2027 年春季，高端结构拉高均价。国行 iPhone 18 Pro 系列 12-07 累计激活破 1000 万台（81 天、第三方估算），Pro Max 占比超 55%。",
     "why": "出货微降而 ASP 大幅提升，反映高端化策略的财务效果，是判断苹果盈利韧性与需求结构的关键。",
     "impact": "ASP 上行利好营收与毛利，但平价机缺席使份额承压；激活量为第三方监测口径，苹果未单独披露 Pro 系列销量。",
     "source": "<a href=\"https://idevice.com/iphone-shipments-dipped-1-in-2026-while-the-phone-market-fell-14-forbes-reports\" target=\"_blank\" rel=\"noopener\">iDevice/Forbes</a> · 12-13；<a href=\"https://www.163.com/dy/article/LDTJFJ2A0511CQ7I.html\" target=\"_blank\" rel=\"noopener\">网易</a> · 12-11",
     "time": "12-13（转述）"},
    {"idx": "06", "tag": "鸿蒙生态", "title": "鸿蒙终端破 1.03 亿台、物联网设备超 14.8 亿，注册开发者超 1200 万",
     "summary": "12-12 至 13 汇总的官方数据（截至 12-02）：搭载 HarmonyOS 5/6/7 的手机、平板、电脑终端突破 1.03 亿台；鸿蒙生态物联网设备超 14.8 亿台；注册开发者超 1200 万；应用市场可获取应用与元服务超 46 万，为全球第三大移动操作系统。开源鸿蒙侧：社区贡献者超 1.4 万、核心贡献单位 600 多家、代码量超 1.5 亿行，2290 款产品通过兼容性测评、生态伙伴 690 家。",
     "why": "终端规模跨亿是生态从「可用」到「常用」的临界点，决定开发者投入与商业化节奏。",
     "impact": "规模门槛已过，下一阶段看应用活跃度与跨设备体验；开发者数量与应用数的口径由官方披露，需与实际使用数据区分。",
     "source": "<a href=\"https://www.stcn.com/article/detail/4378680.html\" target=\"_blank\" rel=\"noopener\">证券时报网</a> · 12-12；<a href=\"https://tech.ifeng.com/c/8yoY8sqHPZm\" target=\"_blank\" rel=\"noopener\">凤凰科技</a> · 12-13",
     "time": "12-02 官方数据 / 12-13 汇总"},
    {"idx": "07", "tag": "国产安卓", "title": "W49 单品榜：iPhone 18 Pro Max/Pro 包揽前二，华为 Pura X View 第三破百万",
     "summary": "12-12 博主@RD观测发布 2026 年第 49 周国内手机单品销量 TOP30：iPhone 18 Pro Max 断层第一、iPhone 18 Pro 第二；华为阔直板 Pura X View 第三（为销量最高国产机型、单机型已破 100 万台），iPhone 17 第四、华为 Mate X8/典藏版第五。华为以 9 款机型入榜为最多品牌；安卓阵营中荣耀 700 为国产安卓销量第一（开售第二周仍处高位）。",
     "why": "单品榜比品牌份额更能反映具体机型的市场接受度，是判断高端旗舰与新品节奏的直接证据。",
     "impact": "W50 含小米18 标准版首销 4 天大概率重排榜单；榜单为第三方博主测算，非官方出货口径。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261212A0F1T100\" target=\"_blank\" rel=\"noopener\">腾讯新闻·CNMO</a> · 12-12；<a href=\"https://so.html5.qq.com/page/real/search_news?docid=70000021_9056b1e0fea42952\" target=\"_blank\" rel=\"noopener\">腾讯网</a> · 12-12",
     "time": "12-12"},
    {"idx": "08", "tag": "苹果生态", "title": "iPhone Duo 供货改善赶上假期：美国 266/269 家门店可自提，线上 12-22 送达",
     "summary": "12-12 至 13 多家追踪站显示苹果首款折叠机 iPhone Duo 库存明显改善：美国 269 家苹果店中 266 家有现货可自提，美国线上订单显示 12-22 送达（德国 12-21），香港 6 家门店均可自提（HK$17,499 起）。苹果同步上线新广告，强调 7.6 英寸内屏、内屏比 iPhone 18 Pro Max 大约 50%、帐篷模式与并排多任务。国行官网定价 15,999 元起。此前因供货紧张交付一度推迟至 1 月，现已提前。",
     "why": "供货从「不可得」转为「节前有现货」，是折叠机首个完整销售季的关键观察点。",
     "impact": "叠加节日旺季利好销量，但可自提配置在颜色/容量上分布不均（如夜空色 256GB 仅 32 家门店），实际成交需看终端动销。",
     "source": "<a href=\"https://imeionline.com/news/new-iphone-duo-ad-arrives-as-supply-catches-up-just-in-time-for-the-holidays\" target=\"_blank\" rel=\"noopener\">IMEIOnline</a> · 12-12",
     "time": "12-12 至 12-13"},
    {"idx": "09", "tag": "国产科技", "title": "比亚迪仰望 U9X 刷新全球量产纯电极速纪录 503.17km/h，并拿下丰田零部件订单",
     "summary": "12-13 IT之家早报：国际汽联主席穆罕默德·本·苏拉耶姆在上海年度颁奖盛典上向比亚迪颁发仰望 U9X 极速纪录认证证书，该车以 503.17km/h 刷新全球量产纯电汽车单向极速纪录。另据凤凰科技，比亚迪拿下丰田汽车零部件订单，罗红斌透露包括电装（DENSO）在内的多家企业参与投标。F1 主席同日表示 F1 需要一支中国车队、已有多个意向沟通。",
     "why": "极速纪录与进入丰田供应链分别代表中国新能源车的性能背书与零部件国际化突破。",
     "impact": "纪录类认证对品牌与赛车技术下放有营销价值；零部件订单需看量产规模与毛利，F1 车队仍无具体车企与时间表。",
     "source": "<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13",
     "time": "12-13"},
    {"idx": "10", "tag": "苹果生态", "title": "微信 iOS 版液态玻璃将开启灰度，小米 REDMI K90 刷入 iOS 26 可 120 帧运行",
     "summary": "12-12 IT之家要闻：消息称微信 iOS 版在直板 iPhone 上也能实现液态玻璃效果、即将开启灰度；小米 REDMI K90 被曝刷入 iOS 26 系统，最新支持 120 帧玩《王者荣耀》（开源项目 iDroid 方向的延伸）。苹果 App Store 侧亦出现安卓虚拟机类应用，移动生态出现「双向互通」实验性松动。相关均属爆料/第三方项目，非厂商官方功能发布。",
     "why": "生态壁垒的实验性松动涉及 App Store 审核政策边界，是 iOS 与安卓融合趋势的观察点。",
     "impact": "灰度与刷机属非官方功能，存在稳定性与安全风险；对开发者而言需关注政策是否实质放宽，勿据传闻调整适配策略。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-12 要闻</a> · 12-12",
     "time": "12-12（爆料）"},
    {"idx": "11", "tag": "国产算力", "title": "华为 Pura 80 Pro+ 降至 3899 元，Mate X8/90 Air 首销 3 天激活约 10 万/3.3 万",
     "summary": "12-12 IT之家数码要闻：16+512G 华为 Pura 80 Pro+ 从 7999 元降至 3899 元（配一英寸高动态主摄）；Mate X8 与 Mate 90 Air 首销 3 天激活销量分别约 10 万台与 3.3 万台。高德地图「分屏导航」官宣支持华为鸿蒙折叠屏手机（左看车道、右看前路）。华为 W49 份额升至 26.4%、领先苹果 5.3 个百分点。激活数据为第三方估算口径。",
     "why": "降价促销与折叠屏新品共同拉动份额，是观察高端国产机价格弹性与形态创新的窗口。",
     "impact": "大幅降价利好短期销量但压缩毛利；折叠屏分屏导航等场景化适配提升实用性，激活量仍需以官方或季度数据核验。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-12 要闻</a> · 12-12",
     "time": "12-12"},
    {"idx": "12", "tag": "苹果", "title": "古尔曼：2027 年初苹果优先更新平价线，iPhone Air 3 或不在路线图",
     "summary": "12-12 转述彭博古尔曼与爆料者 Fixed Focus Digital：苹果 2027 年初优先更新平价产品线，iPhone 18、MacBook Air、MacBook Neo 在列；iPhone 18、18e 与 iPhone Air 2 预计 2027 年 3 月中旬上市。路线图显示 2027、2028 年均无 iPhone Air 3 的型号标识符，Air 产品线或在 Air 2 终结（爆料者称「仅代表当前路线图」，未断言取消）。",
     "why": "平价机回归时点与超薄线去留直接影响苹果出货结构与全年销量曲线。",
     "impact": "型号标识符缺失属间接信号、可信度有限；苹果产品规划常临时调整，需以秋季发布会官宣为准。",
     "source": "<a href=\"https://idevice.com/iphone-shipments-dipped-1-in-2026-while-the-phone-market-fell-14-forbes-reports\" target=\"_blank\" rel=\"noopener\">iDevice/Bloomberg</a> · 12-13",
     "time": "12-12 至 12-13（爆料）"},
    {"idx": "13", "tag": "国产安卓", "title": "内存涨价贯穿 2027 定价：小米 Q3 手机 ASP 涨 39.8% 创新高、毛利率降至 9.2%",
     "summary": "12-11 至 12-13 多家报道：小米 2026 年第三季度智能手机 ASP 同比涨 39.8% 至 1486 元创历史新高，全球出货量从 4330 万台降至 3070 万台，手机业务收入同比 −0.8% 至约 456 亿元，毛利率由 11.1% 降至 9.2%（核心零部件涨价为主因）。卢伟冰称内存成本一年涨近 4 倍、涨价远未结束，「每个手机厂商都在承受巨额亏损」。小米大数据中心调研显示 2026 旗舰用户换机最关注性能芯片、续航充电、内存存储、影像、外观材质。",
     "why": "ASP 涨而毛利降，量化揭示存储涨价对终端厂盈利的挤压，是判断手机行业景气的核心财务证据。",
     "impact": "若存储短缺延续至 2030（SK 会长判断），涨价周期将长于预期；厂商需在定价与 config 取舍间平衡，避免「价涨量跌」恶化。",
     "source": "<a href=\"https://news.ifeng.com/c/8ylcMIB3vYk\" target=\"_blank\" rel=\"noopener\">凤凰网</a> · 12-10；<a href=\"http://finance.sina.com.cn/wm/2026-12-13/doc-inkcxwxt3789134.shtml\" target=\"_blank\" rel=\"noopener\">新浪财经</a> · 12-13",
     "time": "12-10 财报 / 12-13 复盘"},
    {"idx": "14", "tag": "国产科技", "title": "魅族魅蓝 30 首发 899 元、《影之刃零》72 小时销量破 400 万并夺 TGA 最佳动作",
     "summary": "12-12 IT之家要闻：魅族魅蓝 30 发布，6.56 英寸高刷屏、Helio G99、首发 899 元。国产游戏《影之刃零》获 TGA 2026 最佳动作游戏，创始人梁其伟称发售约 10 小时确认回本、72 小时销量破 400 万份；《GTA 6》获 TGA 2026 年度游戏大满贯。国产科幻大片《流浪地球 3》首支片段发布，大年初一全国上映。",
     "why": "千元机新品与国产游戏/影视出海是消费电子与文化娱乐板块的边际亮点。",
     "impact": "低端机配置同质化下价格竞争仍是主旋律；游戏销量为厂商自述，长线口碑与收入转化需持续跟踪。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-12 要闻</a> · 12-12",
     "time": "12-12"},
    {"idx": "15", "tag": "鸿蒙生态", "title": "高德分屏导航支持鸿蒙折叠屏，中国软件国际中标深圳燃气鸿蒙项目",
     "summary": "12-12 至 13 鸿蒙生态落地：高德地图「分屏导航」官宣支持华为鸿蒙折叠屏手机（左看车道、右看前路）；中国软件国际中标深圳燃气「燃气行业鸿蒙研发与场景落地项目」，此前罗湖鸿蒙政务服务中心、龙岗 17 个「鸿蒙园区」与 10 栋「鸿蒙楼宇」已落地。商业化入口为小艺 3.3 亿月活、负一屏 2 亿月活。人才侧：2026 年 1–4 月鸿蒙开发岗招聘指数同比涨 86.02%（Android 15.99%、iOS 46.08%），全国 27 省 50 城发布人才扶持政策。",
     "why": "行业发行版与政务场景是鸿蒙从消费端走向产业端的关键落地路径。",
     "impact": "电鸿、矿鸿、燃气鸿蒙等垂直行业复制性较强，但项目金额与盈利贡献披露有限，需跟踪后续中标节奏。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12；<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13",
     "time": "12-12 至 12-13"}
]
print("tech ok")

# 【金融板块】周末消息面 + 下周展望，均为 12-12 晚间之后新增 / 汇总；新增文字可按当期事实替换。
D["sections"]["fin"] = [
    {"idx": "01", "tag": "央行周", "title": "下周「超级议息周」：英/欧/日央行料集体加息，瑞典挪威墨西哥同行",
     "summary": "12-13 财联社/东方财富前瞻：继美联储 12-09 加息 25bp 至 4.00%–4.25% 后，英国央行、欧洲央行将于北京时间下周四晚、日本央行周五公布决议，市场预期三者均加息。英国央行悬念最大——调查一天内逆转至略超半数预计加息 25bp 至 4.25%；欧日加息近乎板上钉钉，焦点在政策制定者对未来路径的表述。瑞典、挪威、墨西哥、印尼、菲律宾央行同周议息。",
     "why": "全球主要央行同步紧缩是下周最大系统性压力源，直接牵动美元、黄金与全球风险资产估值。",
     "impact": "日本 CPI 与日央行决议同日（12-19），若通胀与加息共振，日元套息交易再定价可能比英欧决议更快传导至科技股与加密资产。",
     "source": "<a href=\"https://www.cls.cn/detail/2560577\" target=\"_blank\" rel=\"noopener\">财联社·环球下周看点</a> · 12-13；<a href=\"https://forex.eastmoney.com/news/11233,202612133954291796.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-13",
     "time": "12-13 前瞻"},
    {"idx": "02", "tag": "美国数据", "title": "下周 PPI 与零售销售定调：1 月加息 25bp 概率约 76.9%–82.7%（口径分歧）",
     "summary": "12-15 08:30 ET 公布 11 月 PPI，市场预期环比由 +0.3% 转 −0.2%、同比自 6.5%（2022-11 来新高）回落至 5.8%，核心 PPI 同比仍约 5%；12-16 公布 11 月零售销售、12-17 初请与费城联储、12-18 密歇根消费者信心终值。CME FedWatch 对 1 月加息 25bp 概率报道口径在 76.9%（12-11）与 82.7%（官员放鹰后）之间，均为基准情景。下周没有非农、没有 CPI、没有 FOMC。",
     "why": "PPI 是决定 1 月概率能否上修破 80% 的第一个检验点，零售销售验证消费韧性，是下周真正的信息量所在。",
     "impact": "PPI 偏强＋零售韧性→强化加息、美元再试 106；PPI 转负＋消费转弱→跳过 1 月预期升温、金价获支撑。概率为不同时点快照、日内随期货波动。",
     "source": "<a href=\"https://www.cls.cn/detail/2560577\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-13；<a href=\"https://fedratecalc.com/us-economic-calendar/december-2026\" target=\"_blank\" rel=\"noopener\">FedRateCalc</a> · 12-03 更新",
     "time": "12-13（前瞻）"},
    {"idx": "03", "tag": "外汇", "title": "美元指数连涨七周创两年最长周涨，周五收 105.49/105.50 高位震荡",
     "summary": "12-11 周五纽约尾盘美元指数跌 0.17% 报 105.49（另一口径 105.50、105.506），但全周继续上涨、为连续第七周走强，创 2024 年特朗普当选以来最长周涨纪录。驱动来自美联储鹰派指引（加息 25bp＋点阵图上修 2027 年底至 4.6%），利差优势扩大。人民币端：在岸周五 16:30 收 6.6785（跌 65bp、周累跌 75bp），中间价 6.7088（贬 35bp），离岸夜盘 6.6829。周末休市无新中间价。",
     "why": "美元七连涨后的强弱拐点直接影响黄金、新兴市场资金流与人民币汇率预期。",
     "impact": "机构推演大区间 103.7–106.7、强阻力 106.1–106.7；欧央行若释放「最后一次加息」鸽派信号，欧元反弹将压制美元（推演为个人观点、非投资建议）。",
     "source": "<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261212075214b61adf3b\" target=\"_blank\" rel=\"noopener\">新华社·隔夜欧美</a> · 12-12；<a href=\"https://www.ifnews.com/article/2026/12/12/893842.html\" target=\"_blank\" rel=\"noopener\">国际金融报</a> · 12-12",
     "time": "12-11 收盘 / 12-12 更新"},
    {"idx": "04", "tag": "黄金", "title": "现货金周五反弹 1.31% 收 3,731.5，周末快照 3,730.44 与日收盘序列分列",
     "summary": "12-11 周五美市尾盘现货黄金收 3,731.52 美元/盎司（+48.33/+1.31%），现货白银收 43.836（+1.61%）。驱动：油价暴跌 6% 压低通胀预期、10Y 美债收益率回落至 4.893%（全周降约 12bp）、美元小幅回落。周末快照：12-12 22:28:27 金价网报 3,730.44（+47.06/+1.28%，前收 3,683.38），与华尔街见闻 3,729.70（12-12 05:55 收盘）属快照时点差异。COMEX 12 月黄金期货收 3,720.60（周跌 0.95%）为不同口径，不混用。",
     "why": "黄金在利率压制与油价回落带来的通胀预期降温之间拉锯，是下周央行周的核心观察资产。",
     "impact": "机构推演全周箱体 3,641–3,854、日线支撑 3,688/小时线 3,709；PPI 强于预期压制金价，消费转弱则提供支撑（技术推演非投资建议）。",
     "source": "<a href=\"https://futures.jrj.com.cn/2026/12/12072159473839.shtml\" target=\"_blank\" rel=\"noopener\">金融界期货</a> · 12-12；<a href=\"https://m.cngold.org/quote/gjs/gjhj_xhhj.html\" target=\"_blank\" rel=\"noopener\">金投网</a> · 12-12 22:28",
     "time": "12-11 收盘 / 12-12 22:28 快照"},
    {"idx": "05", "tag": "原油", "title": "WTI 周五收 76.95/77.20 美元跌逾 6%、周跌逾 7%，创三个多月新低",
     "summary": "12-11 美东结算，WTI 原油期货收 76.95 美元/桶（westock 期货行情口径，−4.96/−6.06%；Nymex 结算口径 77.20、−5.75%），布伦特收 84.43（ICE 口径 −6.37%；结算口径 84.77、−6.00%），双双创 8 月以来新低、近一个月最大单日跌幅。三重利空：中东风险溢价回吐（以色列新政府对伊转温和、众议院通过限制对伊动武决议）、IEA 供需双弱（2027 过剩约 250 万桶/日）、需求同比负增长。美股能源板块标普能源 −4.85%。",
     "why": "油价暴跌是本轮「通胀预期降温→金银反弹→科技股喘息」跨资产链条的起点。",
     "impact": "油价已近强支撑带 74–70，进一步下破需新供应增量；霍尔木兹油轮遇袭、俄乌停火生变都构成快速反弹引信（技术推演非投资建议）。",
     "source": "<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261213115027984c76de\" target=\"_blank\" rel=\"noopener\">新华社财经</a> · 12-13；<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261212075214b61adf3b\" target=\"_blank\" rel=\"noopener\">新华社·隔夜欧美</a> · 12-12",
     "time": "12-11 结算 / 12-13 复盘"},
    {"idx": "06", "tag": "加密", "title": "BTC 周日 07:41 报 47,567.7 美元涨 1.49%，「信任重估」下的修复行情待 ETF 资金确认",
     "summary": "12-13 07:41（UTC+8）CoinGlass 报 BTC 47,567.7 美元、24h +1.49%（区间 46,891–48,293）；Gate 稍后报 47,784（+0.85%）、Bybit 48,004（UTC 零点附近、口径不同）。12-12 日线收 47,602.1（+1.43%），较 2025-10 历史高点 126,080 低约 62%。恐惧贪婪指数 7/100（极度恐惧）。本轮暴跌导火索是密码学信任危机（Anthropic 披露部分后量子算法数学弱点）叠加 650 枚沉睡 17 年 BTC 转移，而非「归零」式否定。ETF 资金 12-07 至 09 流入、12-10 净流出 4,105 万美元，信号不一致。",
     "why": "加密资产 7×24 连续交易，周末照常波动；ETF 资金流是反弹能否延续的确认指标。",
     "impact": "日线枢轴 46,657、阻力 47,980，突破看 53,566；极度恐惧是反弹必要非充分条件，这轮更接近估值体系重构（技术推演非投资建议）。",
     "source": "<a href=\"https://www.coinglass.com/zh/currencies/BTC\" target=\"_blank\" rel=\"noopener\">CoinGlass</a> · 12-13 07:41；<a href=\"https://www.gate.com/zh/price/bitcoin-btc\" target=\"_blank\" rel=\"noopener\">Gate</a> · 12-13",
     "time": "12-13 07:41"},
    {"idx": "07", "tag": "美股", "title": "美股周五企稳但周线全跌：道指 −3.48%、纳指 −2.48%、标普 −3.16%",
     "summary": "12-11 周五三大指数涨跌不一（纳指 23,587.96 +1.09%、标普 7,066.17 +0.28%、道指 48,993.88 −0.31%），全周道指累跌 3.48%、纳指 −2.48%、标普 −3.16%，标普跌回 7000 点关口。华西证券判断：12 月加息落地后短期利空已释放、易现超跌反弹，但 AI 交易逻辑已变、明年大概率继续加息，中期科技股仍有回调分化。格隆汇测算下周隐含波动约 1.94%。",
     "why": "周线级别的下跌与日线反弹并存，是判断「超跌反弹」还是「趋势反转」的分歧点。",
     "impact": "关键分水岭是标普能否守住 11-20 低点 6,882；RSI(14) 从 24.7 回升至约 44.7、波动率压缩，通常预示方向性行情但不指示方向。",
     "source": "<a href=\"https://forex.eastmoney.com/news/11233,202612133954291796.html\" target=\"_blank\" rel=\"noopener\">东方财富·下周外盘看点</a> · 12-13；<a href=\"https://caifuhao.eastmoney.com/news/20261212075739605843730\" target=\"_blank\" rel=\"noopener\">华尔街见闻早餐</a> · 12-12",
     "time": "12-11 收盘 / 12-13 前瞻"},
    {"idx": "08", "tag": "AI 财报", "title": "甲骨文周一盘后、美光周四盘后财报：AI 基建投入的双向检验",
     "summary": "12-13 前瞻：甲骨文（ORCL）周一盘后发财报，上季剩余履约义务 6,640 亿美元但自由现金流为负 50 亿美元；美光（MU）周四盘后发财报，管理层指引季度营收 615 亿美元±15 亿，焦点在 HBM 需求、定价与下季指引，花旗已将目标价从 1,300 下调至 1,000 美元（维持买入）。Anthropic 周二面临最多 3,030 万股 IPO 部分解禁，12-11 收盘后已纳入罗素美国指数、12-21 开盘前纳入纳斯达克 100。",
     "why": "两份财报构成「AI 基建投入→实际收入」链条的双向检验，解禁承接力是本轮 AI 情绪温度计。",
     "impact": "近期多次出现「利好业绩未扭转股价」，业绩兑现边际效用衰减；指引不及预期则杀估值先于杀盈利。",
     "source": "<a href=\"https://hk.finance.yahoo.com/news/\" target=\"_blank\" rel=\"noopener\">Yahoo 财经/Investing.com</a> · 12-13；<a href=\"https://www.cls.cn/detail/2560577\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-13",
     "time": "12-15 / 12-18 盘后"},
    {"idx": "09", "tag": "流动性", "title": "美联储重启储备管理购债约 100 亿美元国库券，防范年底融资市场失衡",
     "summary": "12-12 陆家嘴财经早餐：美联储自 8 月初以来首次重启储备管理购债，计划在截至 1 月 14 日的周期内购入约 100 亿美元国库券，并同步进行 124 亿美元再投资。受财政部现金余额高企及国库券供应激增引发的隔夜利率飙升影响，此举旨在充实高达 3.04 万亿美元的银行准备金。国内方面，央行开展 2560 亿元隔夜逆回购、净投放 115 亿元，银行间资金面稳健。",
     "why": "准备金调节是年底流动性关键变量，直接影响短端利率与风险资产杠杆成本。",
     "impact": "购债有利缓和隔夜利率飙升、稳定短端；若流动性仍紧，高估值成长股与加密资产对利率最敏感。",
     "source": "<a href=\"https://www.163.com/dy/article/LDU9LFI205198RSU.html\" target=\"_blank\" rel=\"noopener\">陆家嘴财经早餐</a> · 12-12",
     "time": "12-12"},
    {"idx": "10", "tag": "A 股政策", "title": "何立峰：健全用好资本市场稳市机制，严防增量妥处存量、严防「爆雷」",
     "summary": "12-12 华尔街见闻早餐：何立峰在全国金融系统工作会议上表示，要继续有力有序有效防范化解金融风险，严防增量、妥处存量、严防「爆雷」；健全用好资本市场稳市机制、促进平稳运行；坚持金融监管严的基调不放松、全过程监管；认真实施适度宽松的货币政策、强化重点领域金融支持、做好预期管理。",
     "why": "稳市机制与适度宽松货币政策的表态是 A 股下周政策底色，直接影响风险偏好。",
     "impact": "政策方向偏稳，但具体工具与力度待观察；周末休市，A/H 沿用 12-11 收盘（沪指 3,629.10 −0.65%、恒指 22,227.41 −0.88%）。",
     "source": "<a href=\"https://caifuhao.eastmoney.com/news/20261212075739605843730\" target=\"_blank\" rel=\"noopener\">华尔街见闻早餐</a> · 12-12",
     "time": "12-12"},
    {"idx": "11", "tag": "利率", "title": "美债「鹰派决议、鸽派价格」：10Y 收益率回落至 4.89%、全周降约 12bp",
     "summary": "12-09 FOMC 加息落地后，美债走出「鹰派决议、鸽派价格」背离：10Y 收益率决议日尾盘跌 6.64bp 报 4.953%、12-11 周五约 4.893%（全周降约 12bp）；2Y 周五约 4.759%。沃什称「并未在利率问题上落后于曲线」、美元自 9 月加息以来升值超 5% 对通胀构成下行压力。市场担忧的不是「加不加息」而是「会不会走得太远」。",
     "why": "长端收益率在鹰派点阵图后反而下行，暴露市场对过度紧缩的提前定价，是估值端的关键反向信号。",
     "impact": "若 10Y 持续回落，有利高估值成长股修复；但若 PPI 超预期推动收益率重上 5.2%，则压制会被重新强化。",
     "source": "<a href=\"https://www.cnfin.com/zs-lb/detail/20261210/4506966_1.html\" target=\"_blank\" rel=\"noopener\">新华财经</a> · 12-10；<a href=\"https://www.163.com/dy/article/LDU9LFI205198RSU.html\" target=\"_blank\" rel=\"noopener\">陆家嘴财经早餐</a> · 12-12",
     "time": "12-09 至 12-11"},
    {"idx": "12", "tag": "大宗", "title": "LME 基本金属全线下跌，伦铜周跌约 3.4%、白银周跌逾 5%",
     "summary": "12-11 周五伦敦基本金属涨跌互现但全周普跌：LME 期铜收 11,920–11,980.5 美元/吨、周跌 2.93%–3.42%；期铝周跌 3.28%、期锌周跌 1.41%、期镍周跌 1.75%。COMEX 12 月白银期货收 43.292、周跌 5.23%，跌幅远超黄金（周跌 0.95%）。强美元抬高非美买家进口成本是共同压制变量，白银兼具工业属性、被风险厌恶情绪双重打压。",
     "why": "基本金属与白银的工业属性使其成为全球需求与风险偏好的高频验证器。",
     "impact": "下周零售数据若走弱，白银可能弱于黄金；G20 峰会后中美政策信号是铜价的潜在催化剂。",
     "source": "<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261212075214b61adf3b\" target=\"_blank\" rel=\"noopener\">新华社·隔夜欧美</a> · 12-12；<a href=\"https://caifuhao.eastmoney.com/news/20261212075739605843730\" target=\"_blank\" rel=\"noopener\">华尔街见闻早餐</a> · 12-12",
     "time": "12-11 收盘"},
    {"idx": "13", "tag": "全球事件", "title": "G20 迈阿密峰会 12/14–15 举行，中国国家主席 12/13–16 赴会",
     "summary": "12-12 消息：应美方邀请，中国国家主席于 12-13 至 16 日赴迈阿密出席 G20 领导人第二十一次峰会并发表讲话。峰会聚焦放松监管、能源供应链、AI 创新，约 34 个代表团占全球经济约 85%。但议程缩水、两场部长级会议未发联合公报，俄代表团由拉夫罗夫率领，泽连斯基未获邀。市场关注中美元首会晤及政策信号。",
     "why": "G20 是中美元首与全球政策沟通的重要窗口，结果影响风险偏好与商品定价。",
     "impact": "高张力下达成共识概率下降；若能释放贸易与能源合作信号，利好全球风险资产，反之加剧波动。",
     "source": "<a href=\"https://caifuhao.eastmoney.com/news/20261212075739605843730\" target=\"_blank\" rel=\"noopener\">华尔街见闻早餐</a> · 12-12；<a href=\"https://news.youth.cn/jsxw/202612/t20261212_17011206.htm\" target=\"_blank\" rel=\"noopener\">中国青年网</a> · 12-12",
     "time": "12-14 至 12-15"},
    {"idx": "14", "tag": "政策前瞻", "title": "海南自贸港全岛封关 12-18 启动，摩尔线程 MUSA 大会同周",
     "summary": "12-12 前瞻：海南自由贸易港全岛封关运作将于 12-18 启动，是自贸港建设里程碑节点；同周摩尔线程 MUSA 大会、英伟达 AI 缺电主题峰会举行。中央经济工作会议已定调 2027 年继续实施适度宽松货币政策、优化消费品以旧换新、扩大内需。",
     "why": "封关是区域贸易与物流政策落地的标志性事件，与国产算力大会共同构成下周主题催化。",
     "impact": "政策主题利好区域贸易、物流与国产算力，但需分辨主题炒作与业绩兑现，避免追高。",
     "source": "<a href=\"https://www.itiger.com/hans/news/1183607249\" target=\"_blank\" rel=\"noopener\">老虎财经·一周前瞻</a> · 12-12",
     "time": "12-18"},
    {"idx": "15", "tag": "下周日历", "title": "下周关键窗口：12/15 PPI、12/16 零售、12/17 初请、12/18 欧美央行、12/19 日央行",
     "summary": "12-13 汇总的下周（12-15 至 12-19）关键日程：周一 PPI＋纽约联储制造业＋甲骨文财报；周二零售销售＋标普全球 PMI 初值＋工业产出；周三初请＋费城联储＋新屋开工＋美光财报（盘后）；周四经常账户＋密歇根消费者信心终值，英/欧央行决议；周五日本央行决议＋植田发布会＋日本 11 月 CPI。下周无 FOMC、无非农、无 CPI；PCE 与 Q3 GDP 终值在 12-23。",
     "why": "下周是 2026 年最后一个「超级议息周」，密集数据决定 1 月加息与全球利率路径定价。",
     "impact": "英欧日集体加息与 PPI/零售共振是最大压力源；周五日本方向与 PPI 结果最易引发跨资产重定价。",
     "source": "<a href=\"https://www.scotiabank.com/ca/en/about/economics/economics-publications/post.other-publications.calendar-of-economic-release-dates.calendar-of-economic-release-dates--december-2026-.html\" target=\"_blank\" rel=\"noopener\">Scotiabank 12月日程</a> · 12-01；<a href=\"https://fedratecalc.com/us-economic-calendar/december-2026\" target=\"_blank\" rel=\"noopener\">FedRateCalc</a> · 12-03",
     "time": "12-15 至 12-19"}
]
print("fin ok")

# 【地缘板块】周末消息面 + 下周展望，均为 12-12 晚间之后新增；新增文字可按当期事实替换。
D["sections"]["geo"] = [
    {"idx": "01", "tag": "俄乌谈判", "title": "FT：特朗普施压泽连斯基「去莫斯科」谈判，双方对通话表述冲突",
     "summary": "12-12 英国《金融时报》援引乌欧官员：特朗普 12-11 与泽连斯基 50 分钟通话气氛紧张、多次提高音量、指责其阻碍和平，要他赴莫斯科与普京直接谈判，并明确拒绝追加爱国者导弹；特朗普 12-12 对记者称通话「氛围非常好」。泽连斯基对未获邀 G20 表示失望。俄方提议两段节日停火（12/31–1/2、1/6–1/8）与 12/15–16 各释放 1702 人换俘，美方另提 12/24–26 停火，但各媒体对俄方是否点头说法不一。",
     "why": "俄乌冲突近五年最接近实质性短停火的一次，但通话细节与停火窗口均存分歧，是下周地缘主线。",
     "impact": "换俘能否如期执行是检验诚意的第一个硬指标；领土与安全保障核心分歧未解，不宜把 4–9 天低烈度窗口外推为持久和平。",
     "source": "<a href=\"https://www.cna.com.tw/news/aopl/202612130006.aspx\" target=\"_blank\" rel=\"noopener\">中央社·金融时报</a> · 12-13；<a href=\"https://www.news.cn/world/20261212/ca89e45cd68d4f73b925741e05c04baf/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-12",
     "time": "12-11 通话 / 12-12 至 13 披露"},
    {"idx": "02", "tag": "中东局势", "title": "胡塞称五袭沙特、伊朗称超级油轮霍尔木兹触雷，沙特王储取消 G20",
     "summary": "12-12 胡塞武装声明对沙特输油管道泵站、吉达港、天然气站、利雅得金融中心等发动五次打击；沙特联军称拦截两枚弹道导弹与两架无人机。此前胡塞袭利雅得王国中心致 13 伤，沙特王储取消赴迈阿密 G20、留国内统筹安全。伊朗革命卫队称一艘载逾 200 万桶原油油轮在霍尔木兹南部触雷起火、被弃置，并称在布什尔以南击落美军 MQ-9。以上伤亡与命中说法均为交战一方公布、未经独立核查。",
     "why": "互袭力度增强直接威胁沙特油气出口设施，是油价地缘溢价最直接的引信。",
     "impact": "IEA 显示海湾出口较冲突前低 28%，供给并不宽松；若袭击波及出口设施，油价可能快速反弹，反之停火落地则风险溢价继续回吐。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261213A04DXI00\" target=\"_blank\" rel=\"noopener\">央视新闻</a> · 12-13；<a href=\"https://finance.eastmoney.com/a/202612133954272520.html\" target=\"_blank\" rel=\"noopener\">新华社/东方财富</a> · 12-13",
     "time": "12-12"},
    {"idx": "03", "tag": "以色列", "title": "特拉维夫同日两场集会：支持新政府与右翼反政府示威并存，5 人被捕",
     "summary": "12-12 晚特拉维夫同时举行两场集会：千余人参加「要变革、不要仇恨」支持埃森科特新政府集会，呼吁调查 2023-10-07 失职、废止前政府司法改革；约 500 米外千余名右翼民众反政府示威，反对「依赖阿拉伯裔政党的政府」，有示威者喊仇恨口号、封锁主干道。内塔尼亚胡政治盟友本-格维尔现身，警方逮捕至少 5 人；新任公共安全部长戈兰称种族主义口号越过「红线」。埃森科特政府为 58 票支持的少数派政府、执政基础脆弱，61 票不信任即可倒阁。",
     "why": "新政府的社会撕裂与脆弱票型决定中东政策连续性，是地区风险的关键政治变量。",
     "impact": "新政府 145 天内需通过 2027 预算、否则自动解散，极端正统派兵役法案是首个爆点；对伊转向温和是油价回落背景之一。",
     "source": "<a href=\"https://news.yunnan.cn/system/2026/12/13/034217767.shtml\" target=\"_blank\" rel=\"noopener\">新华网/云南网</a> · 12-13；<a href=\"https://new.qq.com/rain/a/20261212A0DK7D00\" target=\"_blank\" rel=\"noopener\">腾讯网·央视新闻</a> · 12-12",
     "time": "12-12 晚"},
    {"idx": "04", "tag": "加沙", "title": "以军空袭致加沙孕妇身亡，医生紧急剖腹救出男婴；停火以来 1763 人死亡",
     "summary": "12-12 路透社报道：加沙南部汗尤尼斯以西马瓦西流离失所者营地遭以军空袭，一名怀孕 9 个月孕妇与丈夫身亡，纳赛尔医院连夜紧急剖腹救出男婴，男婴背部被弹片穿透、靠呼吸机维持。以军证实空袭、称目标为「军事人员」并称 24 小时内打死 8 名哈马斯武装分子；哈马斯称显示新政府延续前任敌对手段。据加沙卫生部统计，自 2025-10 停火生效以来以军空袭已致 1763 名巴勒斯坦人死亡、同期 5 名以军士兵丧生（一方数据、未独立核实）。",
     "why": "以军空袭在停火协议下持续，检验新政府「推进和平计划」承诺与实际行为的落差。",
     "impact": "军事主导权与解除哈马斯武装的分歧未解，国际稳定部队能否接手安全事务存疑；人道事件加剧政治压力。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261213A05EI800\" target=\"_blank\" rel=\"noopener\">腾讯新闻·路透社</a> · 12-13",
     "time": "12-12"},
    {"idx": "05", "tag": "俄乌战场", "title": "俄军称一夜打击乌能源交通设施、拦截 892 架无人机，基辅汽车爆炸 3 名军官身亡",
     "summary": "12-12 俄国防部通报：过去一夜用无人机打击苏梅州两座天然气配气站、哈尔科夫与赫尔松三座变电站、扎波罗热一座军用桥梁及切尔诺莫斯克港军需船，并称拦截 892 架乌军固定翼无人机；莫斯科市长称 11 日 14 时至 12 日 7:30 有 600 多架无人机飞向莫斯科方向。乌方称 11 日扎波罗热两辆巴士遭袭死亡 25–27 人（各媒体口径不一），12 日基辅市中心汽车爆炸致 3 名乌高级军官身亡、乌方指俄为幕后。",
     "why": "停火谈判与高强度空袭并行，说明「节日停火」仅是低烈度窗口而非战事终止。",
     "impact": "能源设施遇袭推升欧洲冬季能源风险，与换俘/停火进程形成对冲；伤亡数据为交战方公布、需交叉核验。",
     "source": "<a href=\"https://world.people.com.cn/n1/2026/1213/c1002-40850184.html\" target=\"_blank\" rel=\"noopener\">人民网·新华社</a> · 12-13",
     "time": "12-12"},
    {"idx": "06", "tag": "欧盟制裁", "title": "冯德莱恩：对俄经济制裁拟延长 36 个月，下周一大表决并禁俄国旗",
     "summary": "12-12 至 13 消息，欧盟委员会主席冯德莱恩称成员国同意把现有对俄经济制裁延长 36 个月，并拟禁止俄代表队与运动员在欧盟境内使用俄国旗，相关措施定于下周一（12-15）表决。此前欧盟已就第 22 轮对俄制裁达成一致，涵盖能源、银行、「影子舰队」与签证收紧。",
     "why": "与节日停火并行的是制度性施压加码，决定俄乌谈判的制度筹码。",
     "impact": "12-15 外长会表决与对俄资产处理是下周地缘第一观察点；制裁延长利好能源替代与防务主题。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612133954272520.html\" target=\"_blank\" rel=\"noopener\">新华社/东方财富</a> · 12-13",
     "time": "12-15 表决"},
    {"idx": "07", "tag": "G20", "title": "G20 迈阿密峰会开幕在即：中美俄齐聚，泽连斯基与南非缺席引裂痕",
     "summary": "12-14 至 15 G20 领导人峰会在美国迈阿密举行，中国国家主席 12-13 至 16 赴会，俄由拉夫罗夫率团获全权，沙特王储因胡塞袭击取消出席、由外长率团。泽连斯基未获邀并公开表示失望，南非未获邀，联合国/IMF/世行负责人未按惯例受邀；两场部长级会议未发联合公报。美军在佛州霍姆斯特德部署高功率激光反无人机系统进入战备。",
     "why": "G20 是观察大国协调、俄乌与中东议题外交窗口的核心场合，结果影响全球风险偏好。",
     "impact": "多边机制裂痕扩大、达成共识概率下降；中美会晤信号与联合宣言能否发表是下周观察点。",
     "source": "<a href=\"https://news.youth.cn/jsxw/202612/t20261212_17011206.htm\" target=\"_blank\" rel=\"noopener\">中国青年网</a> · 12-12；<a href=\"https://www.zaobao.com/news/world/story20261213-10146393\" target=\"_blank\" rel=\"noopener\">联合早报</a> · 12-13",
     "time": "12-14 至 12-15"},
    {"idx": "08", "tag": "美国内政", "title": "特朗普签署短期拨款法案避免政府停摆，多数联邦机构获资至 2027-03-19",
     "summary": "12-12 特朗普签署短期拨款法案，避免政府停摆，多数联邦机构获资至 2027 年 3 月 19 日。民主党 1 月接管国会后，拨款与对伊、对乌政策将再迎博弈。另有报道称美国众议院周四投票寻求限制总统未经国会授权对伊朗动武（不具约束力，但政治信号明确）。",
     "why": "避免停摆消除了短期财政尾部风险，但 1 月国会格局变化将重启政策博弈。",
     "impact": "短期利好风险偏好；1 月拨款与对伊对乌政策博弈是中期不确定性来源。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612133954272520.html\" target=\"_blank\" rel=\"noopener\">新华社/东方财富</a> · 12-13",
     "time": "12-12"},
    {"idx": "09", "tag": "欧洲", "title": "比利时首相德韦弗因预算谈判失败辞职，塞尔维亚军工厂爆炸波及中资企业",
     "summary": "12-12 欧洲：比利时首相德韦弗因预算谈判失败辞职，国王接受辞呈、内阁转看守；英国原子能管理局遭网络安全事件。12-12 凌晨贝尔格莱德郊区军工厂爆炸，波及两家中资企业，20 余名中方员工受伤，事故已致 11 人死亡、约 700 人受伤。",
     "why": "欧洲政治与安全事件影响欧元区政策稳定性与中资海外人员安全。",
     "impact": "比利时看守内阁或延后财政决策；塞方爆炸事故需关注后续调查与中资权益保障。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612133954272520.html\" target=\"_blank\" rel=\"noopener\">新华社/东方财富</a> · 12-13",
     "time": "12-12"},
    {"idx": "10", "tag": "亚太安全", "title": "日本部署「25 式高速滑翔弹」，普京称「完全解放顿涅茨克不可避免」",
     "summary": "12-11 起日本在北海道上富良野部署「25 式高速滑翔弹」。12-13 报道普京在记者会称「完全解放顿涅茨克是不可避免的」、警告若俄按当前速度推进乌防御可能崩溃，双方都在为长期消耗战做准备。乌方另据报同意接受美欧加提供「类北约第五条」安全保障，换取不以加入北约为目标的安排（未经西方官方确认，属待核实信息）。",
     "why": "亚太军事部署与俄乌长期化表态共同抬升地缘尾部风险。",
     "impact": "「类北约第五条」保障本质存疑、可信度待验证；长期消耗战意味着停火窗口脆弱，不宜外推为和平。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612133954272520.html\" target=\"_blank\" rel=\"noopener\">新华社/东方财富</a> · 12-13；<a href=\"https://finance.sina.com.cn/7x24/2026-12-13/doc-inkcxsrp2446504.shtml\" target=\"_blank\" rel=\"noopener\">新浪财经</a> · 12-13",
     "time": "12-11 至 12-13"},
    {"idx": "11", "tag": "能源地缘", "title": "霍尔木兹通航不确定、IEA 下调过剩预期：油价利空密集但下行空间收窄",
     "summary": "12-13 汇总：IEA 月报将 2027 年全球石油供应预期下调 130 万桶/日至 1.069 亿桶/日、过剩规模缩减约三分之一至 250 万桶/日；11 月全球供应环比减 230 万桶/日至 1.031 亿桶/日，海湾出口较冲突前低 28%。尽管过剩仍存，但补充库存与战略储备吸收部分供给，实际市场可能比预期更紧。叠加霍尔木兹油轮遇袭，油价单日 6% 级波动反映地缘风险从「大概率」降为「可能」但未消失。",
     "why": "供需与地缘的双向拉锯决定油价中枢，是通胀预期与央行路径的上游变量。",
     "impact": "油价已近强支撑 74–70，进一步下破需新增供应；航运风险与停火生变构成反弹引信（技术推演非投资建议）。",
     "source": "<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261213115027984c76de\" target=\"_blank\" rel=\"noopener\">新华社财经</a> · 12-13",
     "time": "12-13"},
    {"idx": "12", "tag": "下周展望", "title": "未来 1–2 周地缘观察点：换俘执行、12/24–26 停火窗口、G20 联合宣言",
     "summary": "12-13 综合前瞻：未来 1–2 周关键观察点——①12/15–16 3404 人换俘能否如期执行（检验停火诚意第一个硬指标）；②12/24–26 停火窗口普京是否松口；③也门–沙特互袭是否打击沙特油气出口设施（对油价最直接）；④G20 能否发表联合宣言；⑤以色列新政府 145 天内预算与兵役法案首个爆点。",
     "why": "这些节点决定短期地缘溢价与避险资产定价方向。",
     "impact": "换俘落地与停火确认→油价风险溢价回吐、缓和概率上调；互袭升级或海峡通行量骤降→升级概率上行。",
     "source": "<a href=\"https://www.news.cn/world/20261212/ca89e45cd68d4f73b925741e05c04baf/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-12；<a href=\"https://news.youth.cn/jsxw/202612/t20261212_17011206.htm\" target=\"_blank\" rel=\"noopener\">中国青年网</a> · 12-12",
     "time": "12-15 起"},
    {"idx": "13", "tag": "中东", "title": "伊朗称击落美军 MQ-9，革命卫队警告领空是「红线」",
     "summary": "12-12 伊朗伊斯兰革命卫队宣布一架美军 MQ-9 无人机在布什尔以南被识别、拦截并击落，称其侵入伊朗领空，警告伊朗领空是武装力量「红线」、任何敌方飞行器侵犯都将遭坚决防空反击。此举与霍尔木兹油轮触雷同日，加剧海湾紧张。相关事件为伊方声明，美方未置评。",
     "why": "无人机事件与油轮遇袭叠加，检验美伊「降温」叙事的稳定性。",
     "impact": "若事件升级为人员伤亡或美方回应，可能逆转油价回落趋势；单方声明需交叉核验。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612133954272520.html\" target=\"_blank\" rel=\"noopener\">新华社/东方财富</a> · 12-13",
     "time": "12-12"},
    {"idx": "14", "tag": "美伊博弈", "title": "美伊 60 天停火与 14 点备忘录草案仍未官宣，海峡「仍关闭」各执一词",
     "summary": "12-12 沙特阿拉比亚电视台披露美伊协议要点：延长停火 60 天、重开霍尔木兹、逐步解除制裁与海上封锁，60 天内就浓缩铀谈判；伊朗迈赫尔通讯社公布据称 14 点谅解备忘录草案（含 30 天解除海上封锁、3000 亿美元重建、解冻 240 亿美元资产），伊美官方均未确认。特朗普称「美国完全控制霍尔木兹」，伊朗海峡管理局称海峡「仍然关闭」。周末无新签署进展。",
     "why": "协议文本流出但未签署，海峡是否实质重开是油价与金价的关键触发点。",
     "impact": "核心分歧是先开放还是先让步的顺序之争；单方口径均需谨慎核验，勿把草案当既成事实。",
     "source": "<a href=\"https://6nis.ycwb.com/app/template/displayTemplate/news/newsDetail/100009/54171184.html\" target=\"_blank\" rel=\"noopener\">羊城晚报</a> · 12-12；<a href=\"https://m.chinanews.com/wap/detail/cht/zw/10677143.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-12",
     "time": "12-12（未官宣）"},
    {"idx": "15", "tag": "气候与能源", "title": "欧洲天然气与电力风险受关注，IEA 警示 2027 仍过剩但地缘溢价反复",
     "summary": "12-13 综合：俄乌能源设施互袭（苏梅配气站、哈尔科夫/赫尔松变电站）叠加冬季需求，欧洲天然气与电力供应风险受关注；IEA 警示 2027 全球石油仍过剩约 250 万桶/日，但海湾出口较冲突前低 28%、补库与战略储备吸收部分供给。油价在「供应过剩」与「地缘反复」之间高波动。",
     "why": "能源是通胀与地缘的双重交汇点，直接牵动央行紧缩节奏与欧洲经济。",
     "impact": "若欧洲能源价格因设施遇袭反弹，将强化欧元区通胀黏性、支持欧央行加息；反之利好通胀回落。",
     "source": "<a href=\"https://world.people.com.cn/n1/2026/1213/c1002-40850184.html\" target=\"_blank\" rel=\"noopener\">人民网·新华社</a> · 12-13；<a href=\"https://gu.qq.com/resources/shy/news/detail-v2/index.html?id=SN20261213115027984c76de\" target=\"_blank\" rel=\"noopener\">新华社财经</a> · 12-13",
     "time": "12-13"}
]
print("geo ok")

# ===== 报价卡 3 项：黄金周末快照（涨→绿）+ 纳指/标普周五收盘（涨→绿） =====
# 周末休市：数值沿用 12-11 周五收盘与 12-12 22:28 金价快照；q-badge 时点按周日版口径。
D["quotes"] = [
    {"name": "现货黄金 XAU/USD（美元/盎司，周末快照）<span class=\"q-badge\">12-12 22:28 快照</span>",
     "price": "3,730.44", "chg": "+47.06　+1.28%", "note": "", "dir": "up"},
    {"name": "纳斯达克综合 IXIC<span class=\"q-badge\">12-11 周五收盘</span>",
     "price": "23,587.96", "chg": "+253.62　+1.09%", "note": "", "dir": "up"},
    {"name": "标普500 SPX<span class=\"q-badge\">12-11 周五收盘</span>",
     "price": "7,066.17", "chg": "+19.60　+0.28%", "note": "", "dir": "up"}
]

# ===== 七姐妹：12-11 周五收盘（周末休市沿用最近交易日），周末新增消息面更新至周日 =====
D["mag7"] = [
    {"idx": "01", "title": "苹果 Apple (AAPL)",
     "quote": "12-11 周五收盘 <strong>338.65 美元，−2.78 / −0.81%</strong>；前收 341.43；日内 338.15–342.35，成交 4133 万股。PE(TTM) 37.71；总市值约 4.92 万亿美元；YTD +25.00%。周末休市，沿用最近交易日收盘。",
     "news": "<strong>周日新增</strong>：①四曲面版 iPhone 20 Pro 正面渲染图曝光、保留灵动岛、命名未定（爆料）；②Forbes 口径 iPhone 2026 出货同比 −1%、Q3 ASP 涨 19% 首破 1000 美元；③iPhone Duo 供货改善，美国 266/269 家门店可自提、线上 12-22 送达；④古尔曼称 2027 年初优先更新平价线（iPhone 18 等）。",
     "read": "周五 −0.81% 为温和回调、跌幅小于谷歌与微软。关注点：折叠机供货改善能否在节日旺季兑现为销量；ASP 上行利好营收但平价机缺席使份额承压。渲染图为 C 级爆料，勿据此调整预期。",
     "source": "结构化行情 westock usAAPL 2026-12-11 收盘；<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13；<a href=\"https://idevice.com/iphone-shipments-dipped-1-in-2026-while-the-phone-market-fell-14-forbes-reports\" target=\"_blank\" rel=\"noopener\">iDevice/Forbes</a> · 12-13"},
    {"idx": "02", "title": "微软 Microsoft (MSFT)",
     "quote": "12-11 周五收盘 <strong>439.91 美元，−1.69 / −0.38%</strong>；前收 441.60；日内 435.70–443.25，成交 2695 万股。PE(TTM) 22.97；总市值约 3.27 万亿美元；YTD −8.28%。周末休市沿用。",
     "news": "<strong>周日新增</strong>：①微软呼吁 2027 年上半年 AI 安全立法、对算力实施分级 KYC，遭开源阵营质疑；②Microsoft 365 周末故障已恢复；③Copilot Fusion（多模型路由层）GA 持续消化，Coding Agent Index 上 Fusion Max 60 分/$4.13 每任务。",
     "read": "AI 安全立法与算力 KYC 若落地将抬高合规门槛、利好合规大厂；分级 KYC 对开源生态有压制。周五跌幅温和，属系统性波动而非个股利空。",
     "source": "结构化行情 westock usMSFT 2026-12-11 收盘；<a href=\"https://www.tmtpost.com/8238468.html\" target=\"_blank\" rel=\"noopener\">钛媒体·Edge AI Daily</a> · 12-13"},
    {"idx": "03", "title": "谷歌 Alphabet (GOOGL)",
     "quote": "12-11 周五收盘 <strong>268.85 美元，−3.13 / −1.15%</strong>；前收 271.98；日内 262.07–269.72，成交 4491 万股。PE(TTM) 14.04；总市值约 3.31 万亿美元；YTD −13.87%。周末休市沿用。",
     "news": "<strong>周日新增</strong>：①谷歌暂停与数据标注商 Mercor 合作（称与在华业务有关，双方未证实、尚不能定性）；②Gemini 4 在 Gemini Notebook 中据称减少幻觉 93%（厂商口径），Gemini Live 支持同会话打字＋语音；③Gemini 眼镜在美韩开售（395 美元起）；④Google 占前沿 AI 支出 34%。",
     "read": "周五 −1.15% 为七姐妹中最大跌幅。数据供应链争议与幻觉改善并存的信号需交叉验证；股价弱势与基本面叙事背离，关注下周资金是否回补。",
     "source": "结构化行情 westock usGOOGL 2026-12-11 收盘；<a href=\"https://www.tmtpost.com/8238468.html\" target=\"_blank\" rel=\"noopener\">钛媒体·Edge AI Daily</a> · 12-13；<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis</a> · 12-13"},
    {"idx": "04", "title": "亚马逊 Amazon (AMZN)",
     "quote": "12-11 周五收盘 <strong>252.39 美元，+2.50 / +1.00%</strong>；前收 249.89；日内 250.60–255.90，成交 3623 万股。PE(TTM) 20.40；总市值约 2.73 万亿美元；YTD +9.34%。周末休市沿用。",
     "news": "<strong>周日新增</strong>：①AWS 已全面可用基于 Vera Rubin 的云实例、算力较上代提升 2.3 倍；②AWS 开源 Neptune Memory（编程 Agent 按需检索团队规则、称最多省 80 倍 token、厂商口径）；③OpenAI 回应设在华子公司「奥链」为支持供应链运营、采购专用零部件，与云厂商做法一致。",
     "read": "周五 +1.00% 随科技股反弹，YTD +9.34% 为七姐妹中较强者；AWS 在 Agent 基础设施层持续布局，关注云业务增长兑现与 AI 资本开支回报。",
     "source": "结构化行情 westock usAMZN 2026-12-11 收盘；<a href=\"https://www.ithome.com/1/041/067.htm\" target=\"_blank\" rel=\"noopener\">IT之家·IT早报1213</a> · 12-13；<a href=\"https://www.sohu.com/a/1113609994_123071131\" target=\"_blank\" rel=\"noopener\">搜狐·海外 AI</a> · 12-11"},
    {"idx": "05", "title": "英伟达 NVIDIA (NVDA)",
     "quote": "12-11 周五收盘 <strong>127.53 美元，+1.96 / +1.56%</strong>；前收 125.57；日内 123.88–128.92，成交 2.74 亿股。PE(TTM) 13.70；总市值约 3.06 万亿美元；YTD −31.35%、近 5 日 −8.13%、距 52 周高点 −47.5%。周末休市沿用。",
     "news": "<strong>周日新增</strong>：①黄仁勋公布「租而不卖」新模式——对部分海外区域云商出租完整 AI 服务器并保留所有权，自 Vera Rubin 平台起实施、现场核验 GPU 身份与终端用户，微软/亚马逊/谷歌不在范围；②首次招聘首席合规官、警示台湾交付相关潜在重大罚款；③12-10 众议院闭门听证多名议员要求其辞职；④96MW Aurora 数据中心 2027 年为电网限电。",
     "read": "周五 +1.56% 为超跌反弹，但 YTD −31.35%、近 5 日 −8.13% 显示中期弱势。转租模式自担折旧与违约风险、拉长资金回收周期；政治风险已成为显性定价变量，反弹≠反转。",
     "source": "结构化行情 westock usNVDA 2026-12-11 收盘；<a href=\"https://news.qq.com/rain/a/20261213A023QC00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·IT时代网</a> · 12-13；<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis</a> · 12-13"},
    {"idx": "06", "title": "Meta Platforms (META)",
     "quote": "12-11 周五收盘 <strong>687.34 美元，+38.00 / +5.85%</strong>；前收 649.34；日内 660.53–688.00，成交 2229 万股。PE(TTM) 23.45；总市值约 1.76 万亿美元；YTD +4.40%、近 5 日 +9.85%、近 20 日 +10.22%。周末休市沿用。",
     "news": "<strong>周日新增</strong>：①七巨头中唯一 20 日与 YTD 双正、走出独立行情；②Meta AI 助手 Muse 在亚太上线后，中国台湾地区出现多起账号劫持事件、引发安全担忧；③Meta 2025-06 对 Scale AI 投资 143 亿美元、持股 49%，数据基础设施成战略资产。",
     "read": "周五 +5.85% 为七姐妹最强，单日大涨后需防短线获利回吐、关注能否守住 680 美元一线；Muse 安全事件若发酵成监管问题或压制强势。",
     "source": "结构化行情 westock usMETA 2026-12-11 收盘；<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis</a> · 12-13；<a href=\"https://www.tmtpost.com/8238468.html\" target=\"_blank\" rel=\"noopener\">钛媒体</a> · 12-13"},
    {"idx": "07", "title": "特斯拉 Tesla (TSLA)",
     "quote": "12-11 周五收盘 <strong>349.17 美元，+1.30 / +0.37%</strong>；前收 347.87；日内 343.60–352.95，成交 3127 万股。PE(TTM) 383.70；总市值约 1.38 万亿美元；YTD −22.36%、近 5 日 −14.97%、近 20 日 −14.97%。周末休市沿用。",
     "news": "<strong>周日新增</strong>：①特斯拉与 SpaceX 终止合并谈判，3.5 万亿美元合并案告吹（市值分别约 1.62/1.79 万亿），消息后股价一度跌 12%，双方仍共同推进 Terafab 芯片项目；②假日软件更新（2026.44.25）开始推送；③12-15 欧盟 TCMV 会议讨论辅助驾驶全境批准；④Optimus/Robotaxi 需独立证明增长潜力。",
     "read": "周五 +0.37% 小幅反弹，但近 5 日 −14.97%、YTD −22.36% 为七姐妹弱势；PE 383.7 对交付与 FSD 兑现高度敏感，合并告吹后回归独立基本面叙事、短期波动大。",
     "source": "结构化行情 westock usTSLA 2026-12-11 收盘；<a href=\"https://news.qq.com/rain/a/20261213A053V400\" target=\"_blank\" rel=\"noopener\">腾讯新闻·凤凰科技</a> · 12-13；<a href=\"https://pharma.intelligence-synthesis.com/en/paper/2026-12-13-morning.html\" target=\"_blank\" rel=\"noopener\">Intelligence Synthesis</a> · 12-13"}
]

# ===== 美国经济日历：≥15 项，下周（12-15 至 12-19）待公布为主，按 BLS/央行官网口径 =====
# 日历源统一沿用已核验的官方日程链接；新增文字可按当期事实替换。
CAL_SRC = ("<a href=\"https://www.bls.gov/schedule/2026/12_sched_list.htm\" target=\"_blank\" rel=\"noopener\">BLS 12月日程</a>；"
           "<a href=\"https://fedratecalc.com/us-economic-calendar/december-2026\" target=\"_blank\" rel=\"noopener\">FedRateCalc</a>；"
           "<a href=\"https://www.scotiabank.com/ca/en/about/economics/economics-publications/post.other-publications.calendar-of-economic-release-dates.calendar-of-economic-release-dates--december-2026-.html\" target=\"_blank\" rel=\"noopener\">Scotiabank 12月日程</a>；"
           "<a href=\"https://www.cls.cn/detail/2560577\" target=\"_blank\" rel=\"noopener\">财联社下周看点</a> · 12-13")
D["cal"] = [
    {"name": "11 月 PPI〔即将公布〕", "time": "12-15 08:30 ET＝21:30 北京",
     "prev": "10 月同比 +6.5%（2022-11 来新高）、环比 +0.3%",
     "expect": "市场预期环比转 −0.2%、同比回落至 5.8%，核心 PPI 同比约 5%",
     "actual": "待公布", "note": "下周通胀端第一块拼图、最高优先级；非农/CPI 已 12-04、12-10 公布，PCE/Q3 GDP 终值在 12-23",
     "impact": "偏强→1 月加息（当前约 76.9%–82.7% 概率）上修破 80%、美元再试 106；转负→跳过 1 月预期升温、金价获支撑",
     "source": CAL_SRC, "pending": True},
    {"name": "12 月纽约联储制造业指数〔即将公布〕", "time": "12-15 08:30 ET＝21:30 北京",
     "prev": "前值见纽约联储发布", "expect": "关注制造业景气边际",
     "actual": "待公布", "note": "与 PPI 同日的区域景气先行指标",
     "impact": "若与 PMI 共振走弱，强化增长放缓叙事、压制美元", "source": CAL_SRC, "pending": True},
    {"name": "12 月 NAHB 房产市场指数〔即将公布〕", "time": "12-15 23:00 北京",
     "prev": "前值见全美房屋建筑商协会", "expect": "关注高利率下房建信心",
     "actual": "待公布", "note": "10Y 美债 12-11 收 4.893%，贷款利率高位压制房建",
     "impact": "走弱印证高利率对地产的抑制，强化「更高更久」叙事", "source": CAL_SRC, "pending": True},
    {"name": "11 月中国社零 / 工增 / 固投 / 70 城房价〔即将公布〕", "time": "12-15 10:00 北京",
     "prev": "10 月社零同比 +2.9%、工增 +4.9%（华泰口径）", "expect": "华泰预计工增 +5.2%、社零 +2.7%",
     "actual": "待公布", "note": "国新办同场发布会；汽车补贴退坡与双十一效应减弱拖累社零",
     "impact": "验证扩内需成色，对消费电子与顺周期板块有牵引", "source": CAL_SRC, "pending": True},
    {"name": "甲骨文（ORCL）盘后财报〔即将公布〕", "time": "12-15 美东盘后",
     "prev": "上季 RPO 6,640 亿美元、自由现金流 −50 亿美元",
     "expect": "关注云增速、资本开支与融资安排",
     "actual": "待公布", "note": "本轮首家有机会重塑 AI 基建市场预期的财报；富国银行增持、目标价 250 美元",
     "impact": "融资需求变化影响不亚于盈利；不及预期或引发 AI 链杀估值", "source": CAL_SRC, "pending": True},
    {"name": "11 月零售销售〔即将公布〕", "time": "12-16 08:30 ET＝21:30 北京",
     "prev": "10 月环比 +0.2%、同比 +6.8%", "expect": "关注「恐怖数据」消费韧性",
     "actual": "待公布", "note": "消费是增长韧性的核心验证项，11 月非农 −0.6 万后权重上升",
     "impact": "强于预期支撑「增长韧性＋高利率更久」，弱则强化放缓叙事", "source": CAL_SRC, "pending": True},
    {"name": "11 月工业产出与产能利用率〔即将公布〕", "time": "12-16 09:15 ET＝22:15 北京",
     "prev": "前值见美联储 G.17", "expect": "关注制造业产能利用",
     "actual": "待公布", "note": "与零售销售同日，美联储 G.17 口径",
     "impact": "产出走强与消费韧性共振将强化紧缩定价", "source": CAL_SRC, "pending": True},
    {"name": "12 月标普全球制造业 / 服务业 PMI 初值〔即将公布〕", "time": "12-16 09:45 ET＝22:45 北京",
     "prev": "前值见标普全球", "expect": "关注是否跌破荣枯线",
     "actual": "待公布", "note": "与初请同为金价方向的关键变量",
     "impact": "PMI 跌破荣枯线或引防御性买盘；继续扩张则实际利率上行压制金价", "source": CAL_SRC, "pending": True},
    {"name": "12 月费城联储制造业指数〔即将公布〕", "time": "12-17 08:30 ET＝21:30 北京",
     "prev": "前值见费城联储", "expect": "关注区域制造业景气",
     "actual": "待公布", "note": "与初请同日、期货盘中重定价的最快来源",
     "impact": "强于预期强化加息定价，走弱则对冲", "source": CAL_SRC, "pending": True},
    {"name": "美国初请失业金（截至 12-13 当周）〔即将公布〕", "time": "12-17 08:30 ET＝21:30 北京",
     "prev": "19.3 万人（4 周均值约 19.6 万）", "expect": "关注是否维持低位",
     "actual": "待公布", "note": "就业高频指标，与 PPI 共同决定 1 月加息定价",
     "impact": "初请维持低位＋PPI 偏强→强化加息；走高→就业转弱信号", "source": CAL_SRC, "pending": True},
    {"name": "11 月新屋开工与营建许可〔即将公布〕", "time": "12-17 08:30 ET＝21:30 北京",
     "prev": "前值见人口普查局", "expect": "关注高利率下房建",
     "actual": "待公布", "note": "与费城联储、初请同日",
     "impact": "走弱印证高利率抑制地产，强化放缓叙事", "source": CAL_SRC, "pending": True},
    {"name": "美光科技（MU）盘后财报〔即将公布〕", "time": "12-17 美东盘后（北京 12-18）",
     "prev": "管理层指引季度营收 615 亿美元±15 亿", "expect": "关注 HBM 需求、定价、毛利率与下季指引",
     "actual": "待公布", "note": "AI 存储景气风向标；花旗目标价由 1,300 下调至 1,000（维持买入）",
     "impact": "指引强劲但展望失望仍可能被冷遇；影响存储链、科技股与信用利差", "source": CAL_SRC, "pending": True},
    {"name": "英国央行利率决议〔即将公布〕", "time": "12-18 20:00 北京",
     "prev": "利率见央行公告", "expect": "调查逆转至略超半数预计加息 25bp 至 4.25%",
     "actual": "待公布", "note": "下周悬念最大；周二就业、周三通胀数据提供最后参考",
     "impact": "意外偏鹰→英镑与英债收益率波动；与欧央行同日形成政策对照", "source": CAL_SRC, "pending": True},
    {"name": "欧洲央行决议 + 拉加德发布会〔即将公布〕", "time": "12-18 21:15/21:30 北京",
     "prev": "三大利率见 ECB 公告", "expect": "市场预期加息 25bp，焦点在是否暗示「最后一次」",
     "actual": "待公布", "note": "拉加德 2027-02 卸任前倒数第二次会议；欧元区通胀远高于 2% 目标",
     "impact": "偏鹰→欧元走强、欧债收益率上行；鸽派「最后一次」→欧元反弹压制美元", "source": CAL_SRC, "pending": True},
    {"name": "美国 Q3 经常账户〔即将公布〕", "time": "12-18 08:30 ET＝21:30 北京",
     "prev": "前值见 BEA", "expect": "关注国际收支结构",
     "actual": "待公布", "note": "BEA 口径，与密歇根信心终值同日",
     "impact": "对美元与美债边际影响有限，关注与贸易政策联动", "source": CAL_SRC, "pending": True},
    {"name": "美国 12 月密歇根大学消费者信心终值〔即将公布〕", "time": "12-18 10:00 ET＝23:00 北京",
     "prev": "初值见密歇根大学", "expect": "关注通胀预期分项",
     "actual": "待公布", "note": "终值含一年期与五年期通胀预期",
     "impact": "通胀预期上行强化加息叙事、压制风险偏好", "source": CAL_SRC, "pending": True},
    {"name": "日本央行利率决议 + 植田发布会〔即将公布〕", "time": "12-19 北京",
     "prev": "政策利率 0.50%", "expect": "市场几乎完全定价加息 25bp 至 0.75%",
     "actual": "待公布", "note": "焦点在是否保留「根据经济和物价发展提高政策利率」前瞻指引",
     "impact": "若明确开启新一轮加息周期，冲击全球套息交易并传导至加密与风险资产", "source": CAL_SRC, "pending": True},
    {"name": "日本 11 月 CPI〔即将公布〕", "time": "12-19 北京",
     "prev": "核心同比约 +3.0%", "expect": "核心同比维持 3.0% 左右",
     "actual": "待公布", "note": "为日央行决议提供通胀依据，与决议同日",
     "impact": "通胀偏高强化加息预期，日元套息平仓风险上升", "source": CAL_SRC, "pending": True},
    {"name": "海南自贸港全岛封关〔事件〕", "time": "12-18 北京",
     "prev": "—", "expect": "全岛封关运作启动",
     "actual": "待发生", "note": "政策事件、非经济数据；与摩尔线程 MUSA 大会、英伟达 AI 缺电峰会同周",
     "impact": "自贸港政策落地利好区域贸易与物流主题", "source": CAL_SRC, "pending": True},
    {"name": "美国 11 月 PCE / Q3 GDP 终值〔下下周〕", "time": "12-23 08:30 ET＝21:30 北京",
     "prev": "10 月 PCE 同比 +3.8%、核心 +3.3%；Q3 GDP 二读 +4.3%",
     "expect": "核心 PCE 能否回落是关键", "actual": "待公布（不在下周）",
     "note": "BEA 日程：PCE 与 Q3 第三次估计均在 12-23，列此供前瞻、不计入下周待公布",
     "impact": "核心 PCE 超 3.4% 会显著强化鹰派路径", "source": CAL_SRC, "pending": True}
]

# ===== 数字先知：沿用三报告结构与概率，更新 intro / limited / 各报告副标题与 source 时点至周日 =====
D["oracle"] = OLD["oracle"]
D["oracle"]["intro"] = ("遵循 digital-oracle 五铁律：只用交易数据、显式推理、3+ 信号交叉、标注时间窗、结构化输出。"
    "概率为基于可核验交易信号的判断，非预测承诺；三份报告各自合计 100%。本期为 12-13 周日版：周末休市，"
    "信号采用最近交易日 12-11 周五收盘（纳指 +1.09% / 标普 +0.28% / 道指 −0.31%、费半 +4.24%、WTI −6.06% 报 76.95、"
    "COMEX 金 +0.20%）与周末快照（现货金 12-12 22:28 报 3,730.44、DXY 12-12 22:46 报 105.50、BTC 12-13 07:41 报 47,567.7）；"
    "下周展望以 12-15 PPI / 12-16 零售 / 12-17 初请、12-18 英欧央行 / 12-19 日央行与 G20 峰会为主要触发点；各报告时间分层见下表。")
D["oracle"]["limited"] = ("本环境受限源（如实声明，不编造）：Polymarket / Kalshi / Deribit / CoinGecko / BIS / CFTC 端点不可达；"
    "CME FedWatchProvider 被 CME 403 拦截（1 月加息概率为公开报道口径，12-11 约 76.9%、放鹰后报道约 82.7%，存在时点/口径分歧）；"
    "Yahoo 期权链 429 限流；Stooq 反爬。本期可用：westock 结构化行情（美股 12-11 收盘、WTI/COMEX 12-11 结算、DXY 12-12 22:46）、"
    "金价网带刷新时间戳快照（12-12 22:28）、CoinGlass BTC（12-13 07:41）、公开财经媒体（新华社/财联社/东方财富/腾讯新闻，双源核验一致）。"
    "周末休市，无周末成交价；黄金快照（精确到秒的时间戳、源刷新粒度约 1–3 分钟）与 RSI Monitor UTC 日收盘序列分列不混用；"
    "BTC 为场外连续交易品种，周末照常波动。")
for r in D["oracle"]["reports"]:
    r["subtitle"] = r["subtitle"].replace("周末更新（12-12 22:46）", "周末更新（12-13 12:00）")
    suffix = "；12-13 周日版：1 月加息口径分歧 76.9%–82.7%、下周英欧日央行料集体加息、G20 迈阿密峰会、英伟达租而不卖与美光/甲骨文财报。"
    if suffix not in r["source"]:
        r["source"] = r["source"] + suffix

# ===== 版本标识：周末版 · WEEKEND（数据驱动，App.tsx 版本组件无需改） =====
D["edition"] = {
    "theme": "night",
    "label": "周末版 · WEEKEND",
    "date": "2026年12月13日 · 星期日",
    "time": "行情更新 12:00 · 北京时间"
}

# 写出：原文 HTML 引用逐字保留，只替换当期数据与文案
with io.open(SRC, "w", encoding="utf-8") as f:
    json.dump(D, f, ensure_ascii=False, indent=2)

# 自检：条目数 / 概率合计 / 无畸形链接
assert all(len(D["sections"][k]) == 15 for k in ("ai", "tech", "fin", "geo")), "板块条目数不足 15"
assert len(D["mag7"]) == 7, "七姐妹不足 7"
assert len(D["cal"]) >= 15, "日历不足 15"
assert len(D["special"]["cats"]) == 4 and all(len(c["items"]) == 4 for c in D["special"]["cats"]), "特辑结构错误"
assert len(D["oracle"]["reports"]) == 3, "oracle 报告数错误"
assert len(D["fx"]) == 9 and all(len(r["cells"]) == 9 for r in D["fx"]), "汇率矩阵结构错误"
assert all(len(v["dates"]) == len(v["values"]) == len(v["changes"]) for v in D["chartData"].values()), "折线数组长度不一致"
for r in D["oracle"]["reports"]:
    s = sum(float(row[1].replace("%", "")) for row in r["probRows"])
    assert abs(s - 100) < 0.01, "oracle 概率合计非 100: %s" % s
print("data.json written OK: sections 15x4, mag7 7, cal %d, special 4x4, oracle 3" % len(D["cal"]))
