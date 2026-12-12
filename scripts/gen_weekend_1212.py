# -*- coding: utf-8 -*-
"""2026-12-12 周末版数据生成脚本（B 机）。
去重锚点：B 机 12-11 晚间版（21:15）已推送内容；本版只写周末窗口新增消息面与下周展望。
口径：周末休市——人民币沿用最近交易日 12-11 09:15 官方中间价 6.7088；
美股沿用最近交易日（周五 12-11）收盘，不虚构周末收盘；
黄金用 12-12 22:28 带秒刷新快照并与日收盘序列分列；BTC/DXY 给带时点快照。
新增文字均在 App.tsx / 本脚本注释里说明可写什么、可改什么。原文 HTML 引用结构逐字保留。
"""
import json, io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "src", "data.json")
OLD = json.load(io.open(SRC, encoding="utf-8"))

D = {}

# ===== 特辑：周末四大焦点（消息面 + 下周展望，均为晚间版之后的新增） =====
D["special"] = {
    "tag": "SPECIAL · 热点特辑",
    "title": "周末四大焦点特辑 · 下周展望",
    "intro": "周末两天全球主要市场休市，本特辑聚焦 12-11 晚间版之后的新增消息面与下周（12-15 至 12-19）展望四条主线：内存涨价下的国产手机变局、美股周五科技反弹与美联储密集放鹰、AI 编程 Agent 与机器人技能库打通、俄乌节日停火与中东协议博弈。均为周末窗口新增，不重复旧闻；所有行情为周五收盘或周末快照，非周末成交价。",
    "cats": [
        {
            "key": "cn", "label": "国内焦点", "region": "中国 · 周末", "hue": "#b91c1c",
            "headline": "内存涨近 4 倍改写手机定价：小米18 站上 5499 元，鸿蒙终端破 1 亿",
            "lead": "华为 W49 份额 26.4% 领先苹果 21.1%；徐直军称今年经营规模首破 1 万亿、但明后年终端或因存储涨价遇暂时困难。中央定调明年继续「国补」。",
            "items": [
                {
                    "tag": "手机定价",
                    "title": "内存成本涨近 4 倍：小米18 标准版 5499 元起，数字旗舰首破 5000 元",
                    "summary": "小米18 标准版 12-10 晚发布即开售，12+256GB 定价 5499 元（国补后 4999 元），较上代小米17 首发 4499 元高出 1000 元。卢伟冰称 2025Q3 至今手机内存成本上涨近 4 倍，是从业 20 多年压力最大的一年；16+512GB 机型存储占整机物料成本比重从 2025Q3 的 14% 升至 2026Q3 的 43%，运行内存已超越主芯片成为最贵单一器件。配置上把 Pro 级「双 2 亿」徕卡影像、2nm 骁龙 8 至尊版、7250mAh 电池下放标准版。",
                    "impact": "成本推动的涨价是全行业共同特征（荣耀 Magic9 涨 500 元、vivo X500/OPPO Find X10 涨 1100 元），能否用清晰体验升级对冲「价涨量跌」是高端化成败关键。",
                    "source": "<a href=\"https://www.cnstock.com/commonDetail/841329\" target=\"_blank\" rel=\"noopener\">中国证券网·上证报</a> · 12-10；<a href=\"https://news.qq.com/rain/a/20261212A0FQAS00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-12",
                    "time": "12-10 发布 / 12-12 复盘"
                },
                {
                    "tag": "鸿蒙生态",
                    "title": "徐直军：鸿蒙终端突破 1 亿台，华为今年经营规模预计首破 1 万亿元",
                    "summary": "12-12 华为轮值董事长徐直军表示，今年经营规模预计首破 1 万亿元创历史新高；昇腾芯片 2026 年出货已超 100 万片，未来五年计划约「一年一代、算力翻倍」的十倍增长，但供应仍是主要约束。截至 2026 年 11 月，搭载 HarmonyOS 的终端设备突破 1 亿台，应用与服务超 46 万项、注册开发者超 1200 万；小艺输入法安装量破亿，成为首款「破亿」鸿蒙应用。",
                    "impact": "操作系统跨过规模门槛后，竞争焦点从硬件参数转向系统、生态与跨设备体验；但徐直军同时预警存储涨价与消费低迷下明后年终端或遇暂时困难。",
                    "source": "<a href=\"https://www.stcn.com/article/detail/4378680.html\" target=\"_blank\" rel=\"noopener\">证券时报网</a> · 12-12；<a href=\"https://news.qq.com/rain/a/20261212A09U2Y00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·鸿蒙一亿</a> · 12-12",
                    "time": "12-12"
                },
                {
                    "tag": "市场份额",
                    "title": "W49 国内份额：华为 26.4% 连续两周第一，苹果 21.1%，小米不足华为一半",
                    "summary": "12-11 博主@RD观测发布 2026 年第 49 周（11.30–12.6，Sell out 口径）国内手机份额：华为 26.4%（含 OSTA 0.1%）、苹果 21.1%、荣耀 13.8%、OPPO 12.7%、小米 11.8%、vivo 11.3%，六家合计 97.1%。华为环比 +3.6pct 受 Mate X8 与 Mate 90 Air 12-04 开售拉动；苹果进入 iPhone 18 Pro 平销期，两周份额仅挪 0.1pct。6000 元以上市场苹果与华为长期合计占九成以上。",
                    "impact": "小米18 首销有 4 天落在 W50（12.7–12.13），从 11.8% 冲第三需跨过荣耀 13.8%（约多两成周销量），W50 数据是产品策略验证点。份额为第三方博主测算，非官方口径。",
                    "source": "<a href=\"https://m.cnmo.com/news/824399.html\" target=\"_blank\" rel=\"noopener\">CNMO 手机中国</a> · 12-11；<a href=\"https://www.163.com/dy/article/LDVFKMNP051181D5.html\" target=\"_blank\" rel=\"noopener\">网易科技</a> · 12-11",
                    "time": "12-11"
                },
                {
                    "tag": "下周关注",
                    "title": "中央定调明年继续「国补」，12-15 中国 11 月社零等数据落地",
                    "summary": "12 月 9–10 日中央经济工作会议提出「优化消费品以旧换新政策、扩大内需」，专家判断 2027 年国补延续，是含小米18「国补后 4999 元」在内的手机定价关键变量。下周 12-15 10:00 国家统计局公布 11 月社零、规模以上工业增加值、固定资产投资与 70 城房价，国新办同场发布会；华泰预计工增同比回升至 5.2%、社零回落至 2.7%（受汽车补贴退坡与双十一效应减弱拖累）。",
                    "impact": "国补延续与否直接决定换机需求的政策底色；11 月社零与工增是验证「扩内需」成色的第一组硬数据，对消费电子板块情绪有牵引。",
                    "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12；<a href=\"https://www.itiger.com/hans/news/1183607249\" target=\"_blank\" rel=\"noopener\">老虎财经·一周前瞻</a> · 12-12",
                    "time": "12-15 待公布"
                }
            ]
        },
        {
            "key": "us", "label": "美国焦点", "region": "美国 · 周五收盘", "hue": "#b45309",
            "headline": "周五科技股反弹纳指 +1.09%，但美联储四官员密集放鹰、1 月加息概率升至 82.7%",
            "lead": "周末休市，美股沿用 12-11 周五收盘：纳指 23,587.96 +1.09%、标普 7,066.17 +0.28%、道指 48,993.88 −0.31%；费半 +4.24%。油价暴跌与官员放鹰构成多空拉锯。",
            "items": [
                {
                    "tag": "美股收盘",
                    "title": "周五三大指数涨跌不一：纳指 +1.09%、标普 +0.28%、道指 −0.31%，周线仍全跌",
                    "summary": "12-11 美东周五收盘（周末休市，为最近交易日收盘）：纳斯达克综合指数 23,587.96（+253.62/+1.09%），标普500 7,066.17（+19.60/+0.28%），道琼斯 48,993.88（−154.71/−0.31%）。标普 11 大板块六涨五跌，科技 +1.21%、通信服务 +1.04% 领涨，能源 −4.85%、公用事业 −2.56% 领跌。费城半导体指数 +4.24%，博通 +8.72%、美光 +6.62%。本周纳指累跌 2.48%、标普累跌 3.16%、道指累跌 3.48%。",
                    "impact": "周五反弹仅收复部分失地，周线仍全跌；科技反弹与能源暴跌并存，反映「AI 资本开支担忧缓解 + 油价风险溢价挤出」的结构性修复，而非全面转向。",
                    "source": "<a href=\"https://finance.eastmoney.com/a/202612123954161184.html\" target=\"_blank\" rel=\"noopener\">新华财经/东方财富</a> · 12-12；结构化行情 westock usIXIC/usINX/usDJI 12-11 收盘",
                    "time": "12-11 收盘"
                },
                {
                    "tag": "利率预期",
                    "title": "美联储四官员密集放鹰：1 月加息 25bp 概率升至 82.7%",
                    "summary": "12-11 静默期结束后美联储官员集体偏鹰：理事沃勒支持 12 月加息 25bp 并称「12 月+1 月各 25bp 等于一次更大幅度加息」；理事库克称加息「还不够，至少还应加息两到三次」，并宣布 2027 年 5 月召开金融稳定会议聚焦 AI 基建融资风险；芝加哥联储古尔斯比担忧服务通胀与 AI 建设相关通胀、称行动「绝对有可能迟了」；里士满联储巴尔金倾向「缓慢而稳健」。CME FedWatch 显示 1 月加息 25bp 概率从 75.8% 升至 82.7%，维持不变 17.3%（前一日 24.2%）。",
                    "impact": "点阵图指向 2027 年底利率中值上调至 4.6%，「更高更久」定价强化；下周威廉姆斯讲话与 PPI 数据将决定 1 月加息能否站上 90%。",
                    "source": "<a href=\"https://www.cfi.net.cn/p20261212000269.html\" target=\"_blank\" rel=\"noopener\">中财网</a> · 12-12；<a href=\"https://www.cls.cn/detail/2559435\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-10",
                    "time": "12-11"
                },
                {
                    "tag": "原油",
                    "title": "国际油价周五暴跌：WTI −6.06% 报 76.95 美元，本周累跌逾 7%",
                    "summary": "12-11 美东结算，WTI 原油期货（12 月合约）收 76.95 美元/桶（−4.96/−6.06%），日内区间 75.68–81.39，本周累跌 7.15%；布伦特收 84.43 美元（−6.37%）。驱动因素：中东风险溢价回吐（以色列新政府被认为可能收敛对伊姿态、众议院第四次通过限制对伊动武决议）、供应过剩预期与美元走强。美股能源板块重挫，标普能源指数 −4.85% 创 2025 年 4 月来最大跌幅，哈里伯顿跌近 8%、雪佛龙/埃克森美孚/康菲跌超 5%。",
                    "impact": "油价下行压低整体 CPI（11 月环比已 −0.1%），但核心通胀更黏；若持续低位，可能削弱美联储再加息两次的必要性——这是当前最大的鸽派期权。",
                    "source": "<a href=\"https://finance.eastmoney.com/a/202612123954123369.html\" target=\"_blank\" rel=\"noopener\">东方财富·隔夜欧美</a> · 12-12；结构化行情 westock fuCL/fxDINIW 12-11 结算",
                    "time": "12-11 结算"
                },
                {
                    "tag": "黄金/美元",
                    "title": "周末快照：现货金 3,730.44 反弹 1.28%，美元指数 105.50 高位震荡",
                    "summary": "12-12 22:28:27 现货黄金页面刷新快照 3,730.44 美元/盎司（+47.06/+1.28%，前收 3,683.38），日内 3,641.46–3,740.04；公开源刷新粒度约 1–3 分钟、时间戳精确到秒但非逐笔秒级，另有源在 12:19:45 报 3,729.70，差异属快照时点不同。COMEX 黄金期货 3,753.4（+0.20%）为不同口径不混用。美元指数 12-12 22:46:28 报 105.50（−0.17%），前一交易日曾大涨 1.06% 至 105.68 创 2025 年 3 月来新高。",
                    "impact": "黄金周四单日暴跌近 4% 后周五反弹，周日收盘序列末值（12-11 约 3,683）与周末快照分列；金价年内较 1 月高点回撤约 35%，或创 2013 年来最大年度跌幅。",
                    "source": "<a href=\"https://www.ijinjia.com/international\" target=\"_blank\" rel=\"noopener\">金价网·国际金价</a> · 12-12 22:28:27；<a href=\"https://www.thepaper.cn/newsDetail_forward_34678285\" target=\"_blank\" rel=\"noopener\">澎湃新闻</a> · 12-12；结构化行情 westock fxDINIW 12-12 22:46:28",
                    "time": "12-12 22:28 快照"
                }
            ]
        },
        {
            "key": "apac", "label": "亚太焦点", "region": "亚太 · 科技", "hue": "#0891b2",
            "headline": "AI 编程 Agent 与机器人技能库打通：宇树开源 RobotSkills，Gemini 3.8 Flash 主打长程编程",
            "lead": "12-11 Claude Code 发 2.1.346、Codex 一天四连发、Copilot 上线 GPT-6.3 Astra；宇树把机器人技能写成 Agent 可读的 SKILL.md，具身智能进入「接口打通」阶段。",
            "items": [
                {
                    "tag": "AI Coding",
                    "title": "Claude Code 2.1.346 发布：新增沙箱选项、可观测性与密钥脱敏，约 54 项修复",
                    "summary": "Anthropic 12-11 19:54 UTC 发布 Claude Code 2.1.346：新增约 6 项功能、54 项修复与 23 项其他变更。macOS 新增 sandbox.allowNewRepositories；Linux 沙箱改为优先使用系统 bwrap/socat（breaking change，可用托管设置指定路径）；新增 OTEL_LOG_SYSTEM_PROMPTS 等 OpenTelemetry 字段，失败轮次状态改为 error；claude mcp get 对 header/环境变量敏感值显示 [REDACTED]；auto 模式检查 PreToolUse/PermissionRequest hook 脚本改动。同期发布 Claude Agent SDK 0.2.192。",
                    "impact": "从「能写代码」走向「可审计、可观测、可管控」的工程化；运维需检查依赖失败轮次计数的仪表盘与 Linux 沙箱路径，升级前先核对。",
                    "source": "<a href=\"https://wittywires.com/forums/topic/claude-code-2-1-346-adds-sandbox-options-richer-telemetry-and-fixes\" target=\"_blank\" rel=\"noopener\">Anthropic Watch</a> · 12-11；<a href=\"https://toolstash.xyz/news/releases?view=notes\" target=\"_blank\" rel=\"noopener\">Toolstash·AI release notes</a> · 12-11",
                    "time": "12-11 19:54 UTC"
                },
                {
                    "tag": "具身智能",
                    "title": "宇树开源 RobotSkills：一句话让机器人画画下棋，技能库一天从 10 增至 17 个",
                    "summary": "宇树科技 12-11 以 Apache 2.0 开源 Unitree RobotSkills：每个技能是 SKILL.md（操作说明）+ 有界代码工具（拍照、动臂、开合夹爪、回零），接入 Claude Code、Codex、DeepSeek-Harness 等 Agent 即可让 R1-D、R1-7a、G1-D 免采集数据、免训练模型完成绘画、五子棋、整理台面等任务。首发 10 个技能/8 类任务，一天内增至 17 个技能/15 类任务；17 个中 12 个标注 Claude Fable 5.2。关键限定：校准数值是「参考设置下的起点而非定律」，换机器人或场地需重新标定；R1-D 六项家用技能端到端硬件验证仍待完成，演示视频经加速。",
                    "impact": "开源的是「给 Agent 写机器人操作手册的方式」，不是已学会的机器人；编程 Agent 与机器人 Agent 的接口打通是具身智能工程化的关键一步，但现场标定与急停监督不可省。",
                    "source": "<a href=\"https://news.qq.com/rain/a/20261211A0FSYQ00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·凤凰科技</a> · 12-11；<a href=\"https://robrief.com/en/articles/unitree-robotskills-agent-skills-hand-measured-not-trained\" target=\"_blank\" rel=\"noopener\">Robrief</a> · 12-12",
                    "time": "12-11 开源 / 12-12 扩增"
                },
                {
                    "tag": "具身智能",
                    "title": "北大等团队开源 Motion Mamba 2.0：276ms 生成 2 秒动作，宇树 G1 真机 94/100 成功",
                    "summary": "12-11 报道，北大等团队开源 Motion Mamba 2.0，结合自回归扩散、Mamba-3、局部注意力与持久内容记忆，276ms 生成 2 秒动作；在 39.52 秒长时序评测中根部与末端关节约束误差达参评最优。部署在宇树 G1 上进行多阶段动作、表现性动作、键盘/鼠标控制四类真机实验，100 次实验成功 94 次且无摔倒，键鼠交互中位延迟 351/360ms、1.5 秒内响应比例 98.7%/97.3%。",
                    "impact": "从离线动作生成走向在线动态交互，为人形机器人实时控制与交互式动画提供新路径；长时序可控性是通用物理智能的关键指标。",
                    "source": "<a href=\"http://news.sxcntv.com/kx/20261211/117542.html\" target=\"_blank\" rel=\"noopener\">机器之心/视点陕西</a> · 12-11 04:04",
                    "time": "12-11"
                },
                {
                    "tag": "产业大会",
                    "title": "XAIR 2026 深圳开幕：具身智能「先练手艺再算硬账」，2027 或成物理 AI 元年",
                    "summary": "12-11 以「AI 跃迁 具身明智」为主题的 2026 粤港澳大湾区人工智能与机器人产业大会（XAIR 2026）在深圳前海开幕，3000 余位嘉宾到场。现场：超维动力类人竞技机器人接旋转球；千寻智能物料分拣称基础模型效率较此前顶尖视频学习提升八成；苏度科技「大模型规划+底层技能模型」把机械臂分药从 60 多秒降到 48 秒、60 分钟真机首次抓取成功率约 98%。腾讯副总裁司晓称 AI 每次智能生成的成本约七成是难以摊薄的刚性消耗。广东省工商联主席陈志列称 2027 年或成物理 AI 元年。",
                    "impact": "产业从「炫技」转向算清投入产出；数据安全与试错环境是规模落地前提，佳都科技指出打通设备数据壁垒、把老师傅经验转译为机器可读规则仍是最大难关。",
                    "source": "<a href=\"https://www.sohu.com/a/1113742979_115354\" target=\"_blank\" rel=\"noopener\">搜狐网·XAIR 2026</a> · 12-11",
                    "time": "12-11"
                }
            ]
        },
        {
            "key": "world", "label": "世界焦点", "region": "全球 · 地缘", "hue": "#be123c",
            "headline": "俄乌定局节日停火与最大规模换俘，中东协议「比任何时候都接近」但海峡仍关闭",
            "lead": "普京与特朗普通话 45 分钟定局两段节日停火与 12/15–16 各 1702 人换俘；以色列新政府上台、美伊 60 天停火与 14 点备忘录草案流出但均未签署，霍尔木兹海峡仍各执一词。",
            "items": [
                {
                    "tag": "俄乌停火",
                    "title": "普京提议两段节日停火，特朗普支持并加提 12/24–26，累计 9 天",
                    "summary": "12-11 普京与特朗普通话约 45 分钟（克宫称「建设性且真诚」）。普京提议在整条交战接触线两次停火：2026-12-31 00:01 至 2027-01-02 00:01（新年）、2027-01-06 00:01 至 01-08 00:01（东正教圣诞节），特朗普当场支持并加提 12-24 至 12-26（西方圣诞），俄乌正考虑。泽连斯基与特朗普通话逾 50 分钟表示支持，列出三段共 9 天，并继续索要「爱国者」防空系统。配套 12-15 至 12-16 大规模换俘，俄乌各释放 1702 人、合计 3404 人，为冲突以来最大规模。",
                    "impact": "停火为可验证的短期降温信号，但领土与扎波罗热核电站共管两大分歧未解；20 点和平计划修改版仍未定稿，不宜把 9 天低烈度窗口外推为持久和平。",
                    "source": "<a href=\"https://www.news.cn/world/20261212/ca89e45cd68d4f73b925741e05c04baf/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-12；<a href=\"https://m.gmw.cn/2026-12/12/content_1304594278.htm\" target=\"_blank\" rel=\"noopener\">光明网</a> · 12-12",
                    "time": "12-11"
                },
                {
                    "tag": "欧盟制裁",
                    "title": "欧盟就第 22 轮对俄制裁达成一致，现有经济制裁延长 36 个月",
                    "summary": "12-11 欧盟轮值主席国爱尔兰表示，成员国代表就第 22 轮对俄制裁方案达成一致，同时把现有对俄行业性制裁延长 36 个月。新制裁涉及能源、银行等领域，涵盖「影子舰队」与军工人员、规避渠道封堵、签证收紧，并限制俄代表队/运动员在欧盟境内以俄罗斯国旗参赛。欧盟各国外长预计 12-14 正式批准。冯德莱恩称新制裁将限制俄重建能源基础设施与获取武器零部件的能力。",
                    "impact": "与节日停火并行的是制度性施压加码；12-14 外长会表决结果与对俄资产处理是下周地缘第一观察点。",
                    "source": "<a href=\"https://news.qq.com/rain/a/20261212A023JR00\" target=\"_blank\" rel=\"noopener\">央视新闻/腾讯新闻</a> · 12-12",
                    "time": "12-11 达成一致 / 12-14 表决"
                },
                {
                    "tag": "中东变局",
                    "title": "以色列新政府上台：艾森科特任总理，新防长称「无意吞并」但只有以军能解除哈马斯武装",
                    "summary": "以色列议会 12-10 晚以 58 票赞成、50 票反对、12 票弃权或缺席通过信任投票，中间派正直党领导人艾森科特就任总理，内塔尼亚胡结束约 19 年执政转任反对党领袖；拉皮德任外长、利伯曼任防长、戈兰任国家安全部长，新政府为少数派政府、执政基础脆弱。利伯曼 12-11 称以方「无意以任何形式吞并」叙利亚、黎巴嫩和加沙土地，但不会留下「安全真空」，加沙重建须与哈马斯解除武装同步且「除以军外无人能解除哈马斯武装」，并将组建独立于空军的导弹部队、恢复对西岸极端定居者行政拘留。",
                    "impact": "「不吞并」是战术性姿态调整而非战略转向；以方坚持军事主导权为长期驻留加沙留下理由，国际稳定部队能否真正接手安全事务存疑。",
                    "source": "<a href=\"https://www.news.cn/world/20261212/710b6c76a2e44a8599b5672341c9e4e4/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-11；<a href=\"https://news.china.com.cn/2026-12/12/content_118810416.shtml\" target=\"_blank\" rel=\"noopener\">中国网</a> · 12-12",
                    "time": "12-10 就职 / 12-11 表态"
                },
                {
                    "tag": "美伊博弈",
                    "title": "美伊协议细节流出：延长停火 60 天、重开霍尔木兹，但海峡「仍然关闭」",
                    "summary": "12-12 沙特阿拉比亚电视台披露美伊协议要点：延长停火 60 天、重新开放霍尔木兹海峡、美国逐步解除制裁与海上封锁，60 天内就浓缩铀谈判。伊朗迈赫尔通讯社同日公布据称的 14 点谅解备忘录草案（含 30 天解除海上封锁、3000 亿美元重建计划、解冻 240 亿美元资产等），伊美官方均未确认。特朗普 12-12 称「美国完全控制着霍尔木兹海峡」，伊朗波斯湾海峡管理局则称海峡「仍然关闭」，除非美方接受条件。专家指核心分歧是先开放还是先让步的顺序之争。11 日晚一艘载逾 200 万桶原油的「违规」超级油轮在海峡南部触雷起火，UKMTO 通报 12 日一艘油轮被不明发射物击中。",
                    "impact": "协议「比任何时候都更接近」但两份文本均未签署；海峡能否实质重开（船东与保险市场实际通行，而非官方声明）是油价与金价的关键触发点，单方口径均需谨慎核验。",
                    "source": "<a href=\"https://6nis.ycwb.com/app/template/displayTemplate/news/newsDetail/100009/54171184.html\" target=\"_blank\" rel=\"noopener\">羊城晚报</a> · 12-12；<a href=\"https://m.chinanews.com/wap/detail/cht/zw/10677143.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-12",
                    "time": "12-12（未官宣）"
                }
            ]
        }
    ]
}

print("special ok")

# ===== 四板块各 15 条：均为 12-11 晚间版（21:15）之后的新增 / 周末消息面 / 下周展望 =====
# 每条含摘要、关注原因、潜在影响、可点击来源+时点；新增文字均可按当期事实替换。
D["sections"] = {}
D["sections"]["ai"] = [
    {"idx": "01", "tag": "AI Coding", "title": "Claude Code 2.1.346：新增沙箱选项、OpenTelemetry 可观测性与密钥脱敏",
     "summary": "Anthropic 12-11 19:54 UTC 发布 Claude Code v2.1.346，约 6 项新功能、54 项修复、23 项其他变更。macOS 新增 sandbox.allowNewRepositories（沙箱内可 clone/建 git 仓库）；Linux 沙箱改为优先调用系统 bwrap/socat，属破坏性变更，可用托管设置指定路径；新增 OTEL_LOG_SYSTEM_PROMPTS 及 span 的 error.type / 请求设置 / 工具名，失败轮次状态改为 error；claude mcp get 对 header 与环境变量敏感值显示 [REDACTED]。同期发布 Claude Agent SDK 0.2.192，一周内连更 2.1.341→345→346。",
     "why": "是从「能写代码」转向「可审计、可观测、可管控」的工程化节点，直接影响企业 CI/CD 与合规接入。",
     "impact": "运维需核查依赖失败轮次计数的仪表盘（状态改 error）与 Linux 沙箱 bwrap/socat 路径，升级前先核对，避免监控口径突变。",
     "source": "<a href=\"https://wittywires.com/forums/topic/claude-code-2-1-346-adds-sandbox-options-richer-telemetry-and-fixes\" target=\"_blank\" rel=\"noopener\">Anthropic Watch</a> · 12-11 19:54 UTC；<a href=\"https://toolstash.xyz/news/releases?view=notes\" target=\"_blank\" rel=\"noopener\">Toolstash 更新日志</a> · 12-11",
     "time": "12-11 19:54 UTC"},
    {"idx": "02", "tag": "AI Coding", "title": "GitHub Copilot 上线 GPT-6.3 Astra：按量计费，多平台逐步推送",
     "summary": "GitHub 12-11 把 OpenAI GPT-6.3 Astra 加入 Copilot，面向 Pro+/Max/Business/Enterprise 逐步推送，覆盖 VS Code、Visual Studio、Copilot CLI、github.com、移动端、JetBrains、Xcode、Eclipse 与 coding agent。按 AI credits 使用量计费（OpenAI 标价：每百万输入 8 美元、缓存输入 0.4 美元、输出 40 美元；上下文约 105 万 token、最大输出 128K）。GitHub 称早期测试中终端任务不亚于 GPT-6.2 Astra 但 token 与步骤更少、代码评审发现真实问题数接近 GPT-6.1 Sol 两倍（未公布测试集与方法，属厂商口径）。",
     "why": "头部 IDE 全平台切换新旗舰模型，且改为按量计费，改变团队 AI 编码的单位成本结构。",
     "impact": "管理员需重设模型策略并监控 token 支出；性能宣称多为厂商自测，采购前宜用自己的代码库做盲测再定是否切换。",
     "source": "<a href=\"https://webairadar.com/en/news/github-copilot-adds-gpt-6-3-astra-image-generation-and-programmatic-tool-calling\" target=\"_blank\" rel=\"noopener\">WebAiRadar / GitHub Changelog</a> · 12-11",
     "time": "12-11"},
    {"idx": "03", "tag": "AI Coding", "title": "Copilot 程序化工具调用公测：模型写 JavaScript 一次跑完多步，默认关闭",
     "summary": "GitHub 12-10 让 programmatic tool calling 进入公测、全部套餐可用但默认关闭。模型不再每调用一次工具就返回，而是写一段短 JavaScript、通过 run_program 在受限本地环境里串联调用、循环与过滤，只把最终结果回传。程序无法直接访问文件系统、网络或 shell，每次调用仍走原有权限提示、hooks 与沙箱。开启方式：Copilot CLI ≥1.0.123 用 /settings programmaticToolCalling on，app ≥1.7.0 在实验设置开启，VS Code ≥1.150.0 与 SDK ≥2.0.11 设对应开关。",
     "why": "把「多轮往返」压缩为「一次本地执行」，是降低长任务上下文噪声与 token 成本的关键工程改动。",
     "impact": "企业默认关闭、权限链保持不变，安全边界未放宽；开启后可显著减少多步骤任务耗时，但需评估受限环境的兼容范围。",
     "source": "<a href=\"https://webairadar.com/en/news/github-copilot-adds-gpt-6-3-astra-image-generation-and-programmatic-tool-calling\" target=\"_blank\" rel=\"noopener\">WebAiRadar</a> · 12-10；<a href=\"https://www.sohu.com/a/1113609994_123071131\" target=\"_blank\" rel=\"noopener\">搜狐·海外 AI 15 件事</a> · 12-11",
     "time": "12-10（公测）"},
    {"idx": "04", "tag": "AI Coding", "title": "OpenAI Codex CLI 一天连发四版，GPT-6.3 Astra 设为目录默认模型",
     "summary": "12-11 Codex CLI 同日发布 0.176.1→0.177.0→0.177.1→0.177.3 四个版本。0.177.0 新增在 Cloud 中用 /plugins 搜索已安装 ChatGPT 插件并以自动补全提及，会话、side chat 与 Command Center 任务切换时保留实时输出与编辑器状态；0.177.3 把 GPT-6.3 Astra 设为内置目录默认模型，并支持在 Amazon Bedrock 与 Google Vertex AI 上使用。Codex app 12-10 更新项目折叠、Code Review 中 Recents 与测试文件折叠开关。",
     "why": "高频迭代叠加插件生态与多云后端，反映编码 Agent 正从单一工具走向平台化入口。",
     "impact": "团队固定版本需重新锁定（一天四版跨度大）； Bedrock/Vertex 接入让企业可在既有云合规框架内部署。",
     "source": "<a href=\"https://toolstash.xyz/news/releases?view=notes\" target=\"_blank\" rel=\"noopener\">Toolstash·AI release notes</a> · 12-11",
     "time": "12-11"},
    {"idx": "05", "tag": "AI Coding", "title": "Gemini 3.8 Flash 全面可用：Terminal-bench 90.8%，主打长程软件工程",
     "summary": "Google 的 Gemini 3.8 Flash（模型 ID gemini-3.8-flash）12-08 发布、12-11 前后文档更新并全面可用，104 万 token 上下文、65536 输出上限。官方定位「迄今最智能的主力模型」，面向长跨度软件工程、自主智能体与复杂企业流程。开发者基准：Terminal-bench 2.1 从 3.7 Flash 的 81.6% 升至 90.8%，SWE-Bench Pro 61.6%、SWE-Atlas 51.9%。新增 thinking_level（LOW/MEDIUM/HIGH，默认 MEDIUM），并移除 temperature/top_p 等旧参数；Google Cloud 公布后台批量任务可排闲时最多半价、微调版免加价托管、Agent Sandbox 正式可用（热启动约 1 秒）。",
     "why": "把智能体编码基准推到 90% 以上，并以思考等级换 token  efficiency，重塑长任务的成本/性能取舍。",
     "impact": "老代码迁移需注意被移除的采样参数；跑批量任务的团队可重新核算成本，闲时半价对离线重构、批量评审友好。",
     "source": "<a href=\"https://www.gatenode.info/zh-tw/news/detail/gemini-38-flash-launches-with-software-engineering-and-agentic-task-gains-26144840\" target=\"_blank\" rel=\"noopener\">Gate 大门</a> · 12-08；<a href=\"https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/guides/gemini-3-8-flash?hl=zh-tw\" target=\"_blank\" rel=\"noopener\">Google Cloud 开发指南</a> · 12-11",
     "time": "12-08 发布 / 12-11 文档更新"},
    {"idx": "06", "tag": "具身智能", "title": "宇树 RobotSkills 开源一天从 10 增至 17 个技能，接入 Claude Code / Codex 免训练",
     "summary": "12-11 宇树以 Apache 2.0 开源 Unitree RobotSkills：每个技能是 SKILL.md 说明 + 有界代码工具（拍照、动臂、开合夹爪、回零），接入 Claude Code、Codex、DeepSeek-Harness 即可让 R1-D、R1-7a、G1-D 免采集数据、免训练完成绘画、下棋、整理台面等任务。首发 10 技能/8 类任务，一天内增至 17 技能/15 类任务（README 曾写 16/14，口径略有出入），17 个中 12 个标注 Claude Fable 5.2。关键限定：所有标定值是「参考设置的起点、非定律」，换新机器人或场地需重测；R1-D 六项家用技能的端到端硬件验证仍待完成，演示视频经加速。",
     "why": "把机器人技能写成编码 Agent 能读的 SKILL.md，打通「编程 Agent 与机器人 Agent 接口」，是具身智能工程化的标志性尝试。",
     "impact": "开源的是「技能编写范式」而非即插即用的已训练机器人；落地仍需现场标定与急停监督，R1-D 家用技能可用性待硬件验证。",
     "source": "<a href=\"https://robrief.com/en/articles/unitree-robotskills-agent-skills-hand-measured-not-trained\" target=\"_blank\" rel=\"noopener\">Robrief</a> · 12-12；<a href=\"https://news.qq.com/rain/a/20261211A0FSYQ00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·凤凰科技</a> · 12-11",
     "time": "12-11 开源 / 12-12 扩增"},
    {"idx": "07", "tag": "具身智能", "title": "北大等团队开源 Motion Mamba 2.0：276ms 生成 2 秒动作，宇树 G1 真机 100 次成功 94 次",
     "summary": "12-11 报道，北大等团队开源 Motion Mamba 2.0，把自回归扩散、Mamba-3、局部注意力与持久内容记忆结合，在有界历史上下文下兼顾长时序精度与实时生成：276ms 生成 2 秒动作，在 39.52 秒评测中根部约束误差与末端关节约束误差达参评最优。结合 SONIC 全身跟踪控制器在 MuJoCo 验证前进后退切换、行走转向、上肢动作与行走转换；部署到宇树 G1 做多阶段动作、表现性动作、键鼠控制四类真机实验，100 次中成功 94 次且无摔倒，键鼠中位延迟 351/360ms、1.5 秒内响应比例 98.7%/97.3%。",
     "why": "从「离线动作生成」走向「在线动态交互」，长时序可控 + 实时响应是通用物理智能的关键能力。",
     "impact": "为实时人形控制、交互式动画提供新路径；真机 94% 成功率与零摔倒说明可用性提升，但样本量仍有限，需扩大场景验证。",
     "source": "<a href=\"http://news.sxcntv.com/kx/20261211/117542.html\" target=\"_blank\" rel=\"noopener\">机器之心 / 视点陕西</a> · 12-11 04:04",
     "time": "12-11"},
    {"idx": "08", "tag": "具身智能", "title": "王兴兴：具身智能「GPT 时刻」接近临界点，海外大厂自造机器人抢数据",
     "summary": "12-10 杭州国际人工智能开放创新会议上，宇树科技王兴兴表示，具身智能机器人的「GPT 时刻」基本已接近临界点，最直接证据是海外几家头部大模型公司在机器人领域大规模甚至「疯狂」投入——自己造机器人、采集海量数据，国内大模型公司也在跟进，「很大概率明年会带来很多惊喜」。中原证券梳理：2026 年最本质的变化是通用大模型进入物理 AI，OpenAI 的 GPT-6 Astra 可结合视觉与本体状态做任务拆解并直接输出末端执行器位姿指令，特斯拉 Optimus 采用与 FSD 同源端到端架构。机器人 ETF 汇添富标的指数 12-11 翻红四连涨。",
     "why": "头部大模型公司「下场造本体 + 抢数据」被视为行业拐点信号，直接牵动量产节奏与产业链预期。",
     "impact": "「明年很多惊喜」为企业家判断而非确定 roadmap，供应链与二级市场情绪先行，实际量产仍取决于数据采集规模与成本；追高需防预期透支。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261211A0CESR00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-11",
     "time": "12-10 表态 / 12-11 报道"},
    {"idx": "09", "tag": "具身智能", "title": "XAIR 2026 深圳开幕：具身智能「先练手艺再算硬账」，2027 或成物理 AI 元年",
     "summary": "12-11 以「AI 跃迁 具身明智」为主题的 2026 粤港澳大湾区人工智能与机器人产业大会（XAIR 2026）在深圳前海启幕，3000 余位嘉宾。展区：超维动力类人竞技机器人接旋转球；千寻智能物料分拣称基础模型较此前顶尖视频学习方法效率提升八成、模仿学习方案提效 6 倍。苏度科技披露机械臂分药由大模型直接指挥需 60 多秒，改「大模型规划 + 底层技能模型执行」后同药单 48 秒，60 分钟真机首次抓取成功率约 98%。腾讯副总裁司晓称 AI 每次智能生成成本约七成是难以摊薄的刚性消耗。",
     "why": "从炫技转向「算清投入产出」，分工架构与成本结构是具身智能能否规模商用的核心。",
     "impact": "「大模型规划 + 技能模型执行」的分层方案被实测验证有效；但数据壁垒与安全规范仍是落地关口，行业需要开放试错环境与细分规范。",
     "source": "<a href=\"https://www.sohu.com/a/1113742979_115354\" target=\"_blank\" rel=\"noopener\">搜狐网</a> · 12-11",
     "time": "12-11"},
    {"idx": "10", "tag": "具身智能", "title": "地平线发布具身基座世界模型 HWM-0，从逾 10 万小时交互经验中学习",
     "summary": "12-09 地平线机器人实验室发布第一代具身基座世界模型 HWM-0，基于统一世界建模，把具身理解、世界预测与动作预测整合进同一模型，从逾 10 万小时人类、机器人与仿真交互经验中学习，探索面向通用物理智能的规模化学习路径。这是 12-11 晚间之后在本期作为具身智能「数据与模型底座」主线补入的新增追踪（晚间为 Monday 模型/技能层，本条为世界模型层）。",
     "why": "世界模型是机器人「预判动作后果」的能力底座，统一建模有望减少对真机数据的依赖。",
     "impact": "10 万小时量级的数据规模是关键门槛，但泛化到真实开放环境仍需验证；属厂商发布口径，独立复现结果待公布。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261211A0CESR00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·东吴证券点评</a> · 12-11",
     "time": "12-09 发布 / 12-11 报道"},
    {"idx": "11", "tag": "具身智能", "title": "逐际动力亮相迪拜 GITEX 2026：Oli / Luna / TRON 2 打开中东市场",
     "summary": "12-08 至 12-11，深圳逐际动力在迪拜 GITEX GLOBAL 2026 面向中东展出全系列产品：全尺寸通用人形 Oli（COSA 人形大脑，多语言问候、引导、实时语音对话）、交互人形 Luna（双机群控舞蹈）、多形态具身机器人 TRON 2（轮足态背负 20kg 爬楼梯、双足态视觉定位自主抓取网球）。展会首设 GITEX World RobotiX 机器人专区，预计汇聚超 6000 家科技企业。",
     "why": "中国人形机器人企业加快全球化，中东展会是出海与场景落地的重要窗口。",
     "impact": "导览、演艺、零售等是可快速商用的轻量场景；但中东高温、语言与本地化适配是规模化变量。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261211A0G00400\" target=\"_blank\" rel=\"noopener\">腾讯新闻·极目新闻</a> · 12-11",
     "time": "12-08 至 12-11"},
    {"idx": "12", "tag": "AI Coding", "title": "AWS 开源 Neptune Memory：编程 Agent 按需检索团队规则，最多省 80 倍上下文 token",
     "summary": "12-11 AWS 开源 Neptune Memory，把决策、理由、证据与团队规则存进客户自己账号的图数据库，Agent 按语义检索、顺着链接找依据。Cursor、Codex、Kiro CLI 与 Claude Code 均可通过 MCP 接入。AWS 称最多可省 80 倍上下文 token（测试条件未公开，属厂商口径）。",
     "why": "智能体记的东西多了，难点从「存得下」转为「取得准、取得省」，这是检索侧的基础设施。",
     "impact": "规则文件宜写短、团队经验入库按需检索并定期清理过期条目；80 倍为厂商自测，落地需用自己的会话核算。",
     "source": "<a href=\"https://www.sohu.com/a/1113609994_123071131\" target=\"_blank\" rel=\"noopener\">搜狐·海外 AI 15 件事</a> · 12-11",
     "time": "12-11"},
    {"idx": "13", "tag": "AI Coding", "title": "亚马逊审计 AutomationBench：约 40% 公开任务有缺陷，同模型三框架得分差三倍",
     "summary": "12-11 披露，经亚马逊审计，AI Agent 基准 AutomationBench 的 78 条校验规则中有 29 条把正确答案判错、20 条把错误答案判对，公开任务约 40% 有缺陷。同一模型在三种运行框架下成绩分别为 40.7%、30.0% 和 13.24%，差异超过三倍。谷歌 Transcribe 同期升级：8 小时录音一次转完、可加 1000 个术语、支持 93 种语言与词级时间戳，价格降 37%（约每分钟 0.0032 美元、仅云端）。",
     "why": "基准本身被审计出缺陷，直接动摇「刷榜即能力」的评估逻辑，是选型时的重要反证。",
     "impact": "在修订版出来前，模型选型宜用自己的真实流程实测，不盲信公开榜单；转录类任务成本下降利好批量语音处理。",
     "source": "<a href=\"https://www.sohu.com/a/1113609994_123071131\" target=\"_blank\" rel=\"noopener\">搜狐·海外 AI 15 件事</a> · 12-11",
     "time": "12-11"},
    {"idx": "14", "tag": "AI Coding", "title": "段永平：Claude 已写 99% 代码；Zyphra 开源 ZAYA1.5，8B 双阶段自验证",
     "summary": "12-12 IT之家数码要闻援引段永平观点：Claude 已经写了 99% 的代码。同日前后，Zyphra 开源 ZAYA1.5（Apache 2.0），8.8B 总参数、每词仅激活 1.3B，用同一套权重先起草再自行验证，厂商称解码最多快 2.1 倍，官方测得单块 B200 单请求每秒约 1200 词，vLLM 首日支持英伟达与 AMD 显卡（技术报告尚未发布，属厂商自测）。TetherAI 研究团队开源 TranscribePsy2 语音识别模型，0.6B 版支持 25 种欧洲语言、另有 254M 手机版。",
     "why": "头部投资人公开表态叠加小模型自验证路线，反映 AI 编码渗透率与端侧轻量化的双向推进。",
     "impact": "「99% 代码由 AI 写」为个人观点而非统计口径；小模型性能多为厂商自测，落地需在目标任务上复测。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-12 要闻</a> · 12-12；<a href=\"https://www.sohu.com/a/1113609994_123071131\" target=\"_blank\" rel=\"noopener\">搜狐</a> · 12-11",
     "time": "12-11 至 12-12"},
    {"idx": "15", "tag": "AI 治理", "title": "英国发布前沿 AI 最佳实践初稿，印度央行出金融业负责任采用 AI 指引",
     "summary": "12-11 前后，英国 AI 安全研究所公布前沿 AI 开发技术最佳实践初稿三份，征求公众意见：对高风险内部部署实施监控、披露 AI 研发被自动化的程度、在大规模训练等高风险活动前形成风险记录并由一名高管负责，要求提出可被检验的安全主张并接受独立核验（自愿规范、不产生新法律义务）。印度储备银行发布《金融业负责任采用人工智能指引（2026）》，覆盖机构 AI 战略、全生命周期管理、第三方 AI 依赖、客户保护等八方面，适用于为印度金融产品提供 AI 的各方。Anthropic 风险推演称算力弹性上升时 219 情景中 94% 在 2028 年底前达能力指数 300（厂商外推）。",
     "why": "监管从原则走向可检验、可核验的具体要求，金融业率先形成行业级 AI 治理框架。",
     "impact": "自愿规范暂不产生法律义务，但可被检验的安全主张会推动企业留存评估证据；跨境金融 AI 供应商需对齐印度新指引。",
     "source": "<a href=\"https://www.sohu.com/a/1113609994_123071131\" target=\"_blank\" rel=\"noopener\">搜狐·海外 AI 15 件事</a> · 12-11",
     "time": "12-11"}
]
print("ai ok")

# 【科技板块】重点苹果 / 国产安卓 / 鸿蒙，均为晚间版之后新增；新增文字可按当期事实替换。
D["sections"]["tech"] = [
    {"idx": "01", "tag": "苹果", "title": "iPhone 18 Pro 国行累计激活超 1000 万台，用时 81 天",
     "summary": "12-11 消息，苹果 iPhone 18 Pro 系列国行累计激活量突破 1000 万台，用时 81 天（9 月 18 日上市，搭载 2nm A20 Pro 芯片、起售价 9999 元）。该数据为第三方估算，苹果官方未公布销量。同期苹果在 6000 元以上高端市场与华为长期合计占九成以上，四大国产安卓品牌合计不到 10%。",
     "why": "激活量是观察高端机真实需求与苹果基本盘的稀缺指标，第三方口径需标注。",
     "impact": "进入平销期后份额两周仅挪 0.1pct，短期缺乏反弹动力；折叠 iPhone Duo 供货缓解与节日旺季或带来年末小幅回升。",
     "source": "<a href=\"https://www.ithome.com/mobile/\" target=\"_blank\" rel=\"noopener\">IT之家·手机频道</a> · 12-11",
     "time": "12-11（第三方估算）"},
    {"idx": "02", "tag": "苹果", "title": "iPhone Duo 供货大幅缓解：美国 269 家 Apple Store 中 266 家可自提，订单提前至节前",
     "summary": "12-12 报道，苹果首款折叠机 iPhone Duo（15999 元起，9 月 9 日发布、10 月 23 日开售）供货明显改善：苹果发布新广告并把原排至 1 月的订单提前，截至 12-12 美国 269 家 Apple Store 中 266 家至少有一种配置可到店自提；美国线上订单预计 12-22 送达、德国 12-21 发货。中国成都太古里店 iPhone Duo、18 Pro Max、18 Pro 均有现货。苹果称内屏「少量」开裂（非召回），因维修件短缺无配件门店可能换新机；iFixit 提示铰链进灰风险，CNET 机器折叠测试截至 12-10 超 100 万次仍正常、约 40 万次后转轴开始松动。",
     "why": "供货从「不可得」转为「节前有现货」，是折叠机首个完整销售季的关键观察点。",
     "impact": "供货改善叠加节日旺季利好销量，但内屏开裂与维修件短缺构成口碑风险，建议购机首周留意屏幕并考虑 AppleCare+。",
     "source": "<a href=\"https://imeionline.com/news/new-iphone-duo-ad-arrives-as-supply-catches-up-just-in-time-for-the-holidays\" target=\"_blank\" rel=\"noopener\">IMEIOnline</a> · 12-12；<a href=\"http://www.applenews.me/en/product/iphone-duo\" target=\"_blank\" rel=\"noopener\">Apple资讯</a> · 12-12",
     "time": "12-12"},
    {"idx": "03", "tag": "苹果", "title": "折叠 iPhone 下一代代号 V78：Gurman 称争取屏下 Face ID，或延至 Duo 3",
     "summary": "12-11 汇总的爆料显示，iPhone Duo 2 代号 V78，Gurman 称将争取加入屏下 Face ID、Action Button 与更薄机身，但 Face ID 可能延后至 Duo 3；数字充电站称工程机仍为 7.6/5.4 英寸双屏 + 侧边 Touch ID，计划明年秋季。Gurman 另称苹果 2027 年初将优先更新平价产品线（含 iPhone 18、MacBook Air、MacBook Neo），iPhone 18/18e 预计 2027 年春季。相关信号按可信度分级，均未经苹果官宣。",
     "why": "产品节奏与生物识别方案影响折叠机竞争力，是果链排产预期的重要变量。",
     "impact": "Face ID 是否上机仍有分歧，工程机信号属 C 级爆料；供应链与二级市场预期先行，宜等彭博 Gurman 等二次确认。",
     "source": "<a href=\"http://www.applenews.me/en/product/iphone-duo\" target=\"_blank\" rel=\"noopener\">Apple资讯·信号分级</a> · 12-12；<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12",
     "time": "12-11 至 12-12（未官宣）"},
    {"idx": "04", "tag": "苹果生态", "title": "苹果 App Store 上架安卓虚拟机，iPhone/iPad 可运行安卓 App",
     "summary": "12-11 至 12-12 消息，苹果 App Store 上架安卓虚拟机类应用（如 Andarium），iPhone 与 iPad 可运行安卓 App；反向的开源项目 iDroid 则可在安卓手机上跑 iOS 27（最高 120 帧，已在上一期作为单独条目推送，此处仅补苹果侧方向）。另有消息称微信 iOS 版在直板 iPhone 也能实现液态玻璃，即将开启灰度。",
     "why": "移动生态壁垒出现「双向互通」的实验性松动，涉及 App Store 审核政策边界。",
     "impact": "虚拟机类应用能否长期留在 App Store 取决于审核政策，短期更多是能力展示；灰度功能以官方发布为准。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-12 要闻</a> · 12-12",
     "time": "12-11 至 12-12"},
    {"idx": "05", "tag": "国产安卓", "title": "W49 国内份额：华为 26.4% 连续两周第一，苹果 21.1%，小米 11.8%",
     "summary": "12-11 @RD观测发布 2026 年第 49 周（11.30–12.6，Sell out 口径）国内份额：华为 26.4%（含 OSTA 0.1%）、苹果 21.1%、荣耀 13.8%、OPPO 12.7%、小米 11.8%、vivo 11.3%，六家合计 97.1%。华为环比 +3.6pct（Mate X8 与 Mate 90 Air 12-04 开售拉动），荣耀 −1.3pct、OPPO −0.8pct、小米 −0.3pct、vivo −0.7pct，苹果基本持平。华为与苹果合计 47.5%，接近大盘一半。",
     "why": "头部座次稳定但份额此消彼长，是观察新机节奏与产品竞争力的高频指标。",
     "impact": "份额为第三方博主测算、非官方口径；小米18 首销 4 天落在 W50，能否从 11.8% 冲过荣耀 13.8% 需周销量多约两成。",
     "source": "<a href=\"https://m.cnmo.com/news/824399.html\" target=\"_blank\" rel=\"noopener\">CNMO 手机中国</a> · 12-11；<a href=\"https://www.163.com/dy/article/LDVFKMNP051181D5.html\" target=\"_blank\" rel=\"noopener\">网易</a> · 12-11",
     "time": "12-11（第三方测算）"},
    {"idx": "06", "tag": "国产安卓", "title": "小米18 首销 4 小时超上代同期 28 小时，超八成用户选 512GB",
     "summary": "12-11 早间卢伟冰公布：小米18 开售 4 小时销量已超过上代同期 28 小时；小米中国区总裁王晓雁透露超 8 成用户选择 512GB 版本。需注意：本次是标准版单品对小米17 标准版单品（上代为三机齐发、标准版基数不高），可比性有限。小米18 定位「标准版 Pro」：2nm 第六代骁龙8至尊版、6.4 英寸小屏（边框 0.99mm）、7250mAh 电池、光影猎人960 主摄 + 2 亿像素潜望长焦，5499 元起（国补后 4999 元）。",
     "why": "首销增速是验证「Pro 配置下放 + 小屏旗舰」策略是否踩中需求的第一手信号。",
     "impact": "数据基数低、叠加国补与以旧换新，不宜直接外推为长期销量；W50 完整首销周份额才是更可靠验证点。",
     "source": "<a href=\"https://t.cj.sina.com.cn/articles/view/9150169078/221647ff607201e46e\" target=\"_blank\" rel=\"noopener\">新浪财经</a> · 12-11；<a href=\"https://www.cnstock.com/commonDetail/841329\" target=\"_blank\" rel=\"noopener\">中国证券网</a> · 12-10",
     "time": "12-11"},
    {"idx": "07", "tag": "国产安卓", "title": "卢伟冰：内存成本涨近 4 倍、2027 仍看涨，存储占整机 BOM 升至 43%",
     "summary": "12-11 至 12-12 卢伟冰多次表示：从 2025Q3 至今手机内存成本上涨近 4 倍，是从业 20 多年压力最大的一年，预测 2027 年价格还会继续上涨。机构追踪显示，16+512GB 机型存储占整机物料成本比重从 2025Q3 的 14% 升至 2026Q3 的 43%，自 2026Q2 起运行内存超越主芯片成为最贵单一器件。荣耀 Magic9 涨 500 元、vivo X500 与 OPPO Find X10 涨 1100 元。小米 2026Q3 手机收入 456 亿元（−0.8%）、出货 3070 万台（−29.1%）、ASP 1486.1 元（+39.8% 创新高）、毛利率 9.2%。Counterpoint 称 2026Q3 全球出货同比 −20%、年内零售价涨约 20%。",
     "why": "成本端的 4 倍级上涨是全行业定价与毛利率的核心变量，根源是 AI/HBM 挤占先进存储产能。",
     "impact": "「价升量跌」是全行业特征，结构升级可缓冲收入但难自动换来品牌升级；若涨价只是成本转嫁，高端化将变成危险的数量交换。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261212A0FQAS00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-12；<a href=\"https://dzb.hxnews.com/news/kjzx/202612/11/2282252.shtml\" target=\"_blank\" rel=\"noopener\">海峡网</a> · 12-11",
     "time": "12-11 至 12-12"},
    {"idx": "08", "tag": "鸿蒙", "title": "徐直军：鸿蒙终端超 1 亿台，明后年或因存储涨价与消费低迷遇暂时困难",
     "summary": "12-12 华为轮值董事长徐直军表示：华为今年经营规模预计首破 1 万亿元创历史新高，昇腾芯片 2026 年出货已超 100 万片、未来五年计划十倍增长（约一年一代、算力翻倍），但供应仍是主要约束。鸿蒙终端已超 1 亿台（截至 2026 年 11 月，应用与服务超 46 万项、注册开发者超 1200 万）；但因存储大幅涨价与全球消费低迷，2027、2028 年华为终端可能遇到暂时困难，应对策略是把 AI 与终端结合、打造精品。12-05「鸿蒙星光盛典」在深圳湾落幕。小艺输入法安装量破亿，成首款「破亿」鸿蒙应用。",
     "why": "华为首次公开预警终端业务中期压力，与其规模创新高形成对照，是产业链景气度的重要信号。",
     "impact": "1 亿台跨过操作系统冷启动门槛，竞争转向生态与系统层；但存储成本同样打击折叠与高端线，明后年增长斜率或放缓。",
     "source": "<a href=\"https://www.stcn.com/article/detail/4378680.html\" target=\"_blank\" rel=\"noopener\">证券时报网</a> · 12-12；<a href=\"https://news.qq.com/rain/a/20261212A09U2Y00\" target=\"_blank\" rel=\"noopener\">腾讯新闻·鸿蒙一亿</a> · 12-12",
     "time": "12-12"},
    {"idx": "09", "tag": "鸿蒙", "title": "HarmonyOS 7 升级智能体架构，鸿蒙电脑开放侧载，小红书首发指关节圈选",
     "summary": "12-11 至 12-12 汇总：HarmonyOS 7 把系统级 AI 升级为「智能体架构」，日程、闹钟、位置等能力由小艺统一调度，可通过一次对话完成大麦购票与选座；小红书鸿蒙端首发指关节圈选识图搜笔记与碰一碰分享名片笔记。鸿蒙电脑（HarmonyOS 7.0.0.130 SP9 及以上）已开放侧载本地 .app 安装（需 DeveloperID 证书）。AppGallery 12-10 公布 2026 年度 25 款鸿蒙应用（含 WorkBuddy、元星空、千问办公等）。鸿蒙一亿「感恩有礼」细则：设备使用一天=100 积分、最高价值 883 元。",
     "why": "操作系统从「功能搬运」进入「系统级 AI 调度 + 生态共创」阶段，是国产系统差异化竞争的关键。",
     "impact": "侧载开放扩大开发者空间但需 DeveloperID 证书；系统级权限统一调度对隐私与稳定性提出更高要求。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261212A09U2Y00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-12；<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12",
     "time": "12-10 至 12-12"},
    {"idx": "10", "tag": "鸿蒙智行", "title": "华为 Mate X8 / Pura X Max 出海：折叠 5G 重返海外，无 GMS",
     "summary": "12-10 至 12-12 汇总：华为 Mate X8（8.2 英寸内屏 / 6.54 英寸外屏、外屏最高 12000nits、麒麟9050 Pro、磁吸平整铰链）11 月底国内发布后正筹备欧洲上市（无 GMS）；Pura X Max 全球版 12-10 海外发布，确认支持 5G（华为多年后重返海外折叠 5G），搭载麒麟9030 Pro、EMUI16。此前玛莎拉蒂与鸿蒙智行、江淮、引望三方合作「玛界」已在上一期推送，本期不重复。",
     "why": "折叠 5G 重返海外与无 GMS 生态并行，是国产高端机国际化的关键测试。",
     "impact": "无 GMS 会影响海外用户体验，5G 与自研芯片是差异化卖点；欧洲上市节奏与本地化服务决定出海成效。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-12 要闻</a> · 12-12",
     "time": "12-10 至 12-12"},
    {"idx": "11", "tag": "国产安卓", "title": "荣耀首届全球创作者盛典定档 12-16 至 17，Magic9 Pro Max 新配色将亮相",
     "summary": "12-11 荣耀 CEO 李健宣布，2026 荣耀全球创作者盛典暨腰果派对定档 12 月 16 至 17 日、落地深圳大鹏金沙湾，主题「敢想，敢不同」，与阿莱（ARRI）战略合作全面升级，官方合作直播媒体为电影频道融媒体中心、指定用车小鹏 GX。活动标签含「荣耀 Magic9 Pro Max 幸运红」，指向新配色。同日荣耀 CMO 关海涛回应 W49 份额 13.8%：依旧安卓第一、持续向优秀学习。",
     "why": "影像旗舰新配色与生态合作是荣耀巩固安卓第一、冲击高端的营销节点。",
     "impact": "下周活动为消息面催化，实际产品力仍看 Magic9 系列销量；份额领先优势仅 0.5pct（对 OPPO），并不稳固。",
     "source": "<a href=\"https://m.cnmo.com/news/824399.html\" target=\"_blank\" rel=\"noopener\">CNMO</a> · 12-11；<a href=\"https://www.ithome.com/mobile/\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-11",
     "time": "12-11（12-16 至 17 举办）"},
    {"idx": "12", "tag": "国产安卓", "title": "vivo S70 系列发布、OPPO 阔折叠疑似入网，Counterpoint 称四成消费者或转翻新机",
     "summary": "12-11 vivo S70 系列召开新品发布会，OriginOS 7 十二月版本推送、vivo/iQOO 首次支持第三方图标包。OPPO 阔折叠新机疑似入网：2nm 骁龙 8 Gen6 系列 + AI 加速芯、7.6 英寸无感折痕内屏 / 5.5 英寸外屏、高配支持北斗卫星通信（时间未官宣）。小米新机代号 Leeds 将首发高通 Firewheel AI 协处理器（功耗 8W、散热待解）。Counterpoint 12-11 调研：中美英德印五大市场约四成消费者或因涨价考虑二手/翻新机、65% 全款购机，美国品牌忠诚度显著更高。",
     "why": "涨价预期正在改变消费行为，翻新机与二手市场或受益。",
     "impact": "OPPO 阔折叠与小米 Leeds 均为入网/爆料阶段、未官宣；涨价对需求的抑制是更确定的行业变量。",
     "source": "<a href=\"https://www.ithome.com/mobile/\" target=\"_blank\" rel=\"noopener\">IT之家·手机频道</a> · 12-11",
     "time": "12-11"},
    {"idx": "13", "tag": "科技产业", "title": "英伟达将黄仁勋年薪降至 1 美元、2028 财年结束前无奖金",
     "summary": "12-12 IT之家要闻：英伟达将 CEO 黄仁勋的年薪降至 1 美元，2028 财年结束前无任何奖金。此前 12-11 晚间已推送「黄仁勋承诺收紧 AI 芯片管控」（保留设备所有权、披露最终用户，外交部已回应），本条为薪酬治理层面的新增，不重复芯片管控内容。需要说明：同批要闻中另有一条「辞去 CEO 后又恢复职务」的传闻，经交叉核验存在明显矛盾且未获权威来源确认，本期不予采信、不作为事实写入。",
     "why": "薪酬结构调整涉及公司治理与股东回报，是英伟达在高估值阶段的治理信号。",
     "impact": "1 美元年薪多为象征性安排，实际激励需看股权与长期计划；传闻类信息已按红线剔除，避免误导。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家·12-12 要闻</a> · 12-12",
     "time": "12-12"},
    {"idx": "14", "tag": "消费电子", "title": "魅族魅蓝 30 发布 899 元起，小米 18 同款滤镜下放老机型",
     "summary": "12-11 至 12-12：魅族魅蓝 30 新机发布，6.56 英寸高刷屏、Helio G99 处理器、首发 899 元；小米相册编辑 2.10.43.3.4 全量推送，小米 17 系列可体验小米18 同款滤镜调色盘（支持原图恢复与滤镜重选）。小米同期发布 Watch 6（2499 元起、eSIM 2799 元）、手环 11 原神定制版（499 元）、AI 眼镜 Pro 等全生态产品，发布会近一半时间用于非手机业务。",
     "why": "低端新机与老机型软件下放，反映存量市场下厂商以生态与服务留存的策略。",
     "impact": "软件下放提升老用户体验与品牌黏性；低端机竞争仍以性价比为主，利润空间有限。",
     "source": "<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12；<a href=\"https://www.ithome.com/mobile/\" target=\"_blank\" rel=\"noopener\">IT之家·手机</a> · 12-11",
     "time": "12-11 至 12-12"},
    {"idx": "15", "tag": "下周关注", "title": "英伟达 AI 缺电主题峰会、摩尔线程 MUSA 大会下周登场",
     "summary": "下周（12-15 至 12-19）科技事件密集：英伟达将举办应对 AI 缺电主题峰会，聚焦数据中心电力瓶颈；摩尔线程 MUSA 开发者大会召开；海南自贸港 12-18 全岛封关。财报方面，美光科技 12-17 盘后发布财报（本周已因存储涨价预期涨超 6%），是 AI 存储景气度风向标；埃森哲、耐克、联邦快递等亦发布财报。",
     "why": "AI 电力瓶颈与存储景气是科技板块下周的两条主线，直接关联算力与存储产业链。",
     "impact": "美光财报与存储涨价预期互相验证，若指引超预期或强化涨价逻辑；缺电峰会关注算力扩张的能源约束。",
     "source": "<a href=\"https://www.itiger.com/hans/news/1183607249\" target=\"_blank\" rel=\"noopener\">老虎财经·一周前瞻</a> · 12-12",
     "time": "12-15 至 12-19"}
]
print("tech ok")

# 【金融与市场板块】周末消息面 + 下周展望；周五收盘为最近交易日、周末休市不虚构。
D["sections"]["fin"] = [
    {"idx": "01", "tag": "美股收盘", "title": "周五科技股反弹：纳指收 23,587.96 +1.09%、标普 7,066.17 +0.28%、道指 −0.31%",
     "summary": "12-11 周五美股三大指数收盘涨跌不一（周末休市，此为最近交易日收盘）：纳指 23,587.96（+253.62/+1.09%）、标普500 7,066.17（+19.60/+0.28%）、道指 48,993.88（−154.71/−0.31%）。标普 11 大板块六涨五跌，科技 +1.21%、通信 +1.04% 领涨，能源 −4.85%、公用事业 −2.56% 领跌。费半 +4.24%，博通 +8.72%、美光 +6.62%、AMD +3.15%、台积电 +2.07%。本周纳指累跌 2.48%、标普累跌 3.16%、道指累跌 3.48%。",
     "why": "周五反弹仅收复部分失地，周线仍全跌，是判断「超跌修复」还是「趋势反转」的关键分歧点。",
     "impact": "科技反弹与能源重挫并存，市场在定价「利率高位更久」而非衰退；散户日均买入已从年初 23 亿美元降至 11 月约 5 亿美元，抄底意愿偏弱。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612123954161184.html\" target=\"_blank\" rel=\"noopener\">新华财经</a> · 12-12；<a href=\"https://finance.eastmoney.com/a/202612123953951578.html\" target=\"_blank\" rel=\"noopener\">中新经纬</a> · 12-12；westock 12-11 收盘",
     "time": "12-11 收盘"},
    {"idx": "02", "tag": "美联储", "title": "四官员密集放鹰，CME：2027 年 1 月加息 25bp 概率升至 82.7%",
     "summary": "12-11 多位美联储官员发声：理事沃勒支持 12 月加息 25bp、称「12 月+1 月各 25bp 相当于一次更大幅加息」；理事库克称加息幅度「还不够，至少还应加息两到三次」并宣布 2027-05-21 召开金融稳定会议聚焦 AI 基建融资风险；芝加哥联储古尔斯比（2027 票委）担忧服务通胀与 AI 建设通胀、称行动「绝对有可能迟了」；里士满联储巴尔金（2027 票委）倾向「缓慢稳健」。CME FedWatch：1 月加息 25bp 概率从 75.8% 升至 82.7%，维持不变 17.3%（前一日 24.2%）。下次议息为 2027-01-26 至 27，下周无 FOMC。",
     "why": "官员集体放鹰叠加点阵图中值上调，是下周资产定价的核心锚。",
     "impact": "摩根士丹利预计 1/3/4 月各加 25bp，巴克莱预计 1/3 月各加后长期按兵；下周 PPI 与威廉姆斯讲话决定 1 月加息能否站上 90%。",
     "source": "<a href=\"https://www.cfi.net.cn/p20261212000269.html\" target=\"_blank\" rel=\"noopener\">中财网</a> · 12-12；<a href=\"https://www.cls.cn/detail/2559435\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-10",
     "time": "12-11"},
    {"idx": "03", "tag": "原油", "title": "油价周五暴跌：WTI 结算 76.95 美元 −6.06%，布油 84.43 −6.37%，本周累跌逾 7%",
     "summary": "12-11 美东结算，WTI 原油期货主力（12 月合约）收 76.95 美元/桶（−4.96/−6.06%），日内 75.68–81.39，本周累跌 7.15%；布伦特收 84.43 美元（−5.75/−6.37%）。驱动：中东风险溢价回吐（以色列新政府被认为或收敛对伊姿态、美众院第四次通过限制对伊动武决议）、EIA 商业原油库存连续第六周增加、美元走强。标普 500 能源指数 −4.85% 创 2025 年 4 月来最大跌幅，哈里伯顿跌近 8%、雪佛龙/埃克森美孚/康菲跌超 5%。",
     "why": "油价单周跌逾 7% 是通胀与地缘风险溢价的双重定价，直接影响下周 PPI 与能源股。",
     "impact": "低油价压低整体 CPI（11 月环比已 −0.1%），是潜在鸽派变量；但霍尔木兹海峡仍未实质重开，供给风险未真正解除，油价或维持高波动。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612123954123369.html\" target=\"_blank\" rel=\"noopener\">东方财富·隔夜欧美</a> · 12-12；结构化行情 westock fuCL/hf_OIL 12-11 结算",
     "time": "12-11 结算"},
    {"idx": "04", "tag": "黄金", "title": "现货金周末快照 3,730.44 +1.28%，与日收盘序列分列不混用",
     "summary": "12-12 22:28:27 现货黄金页面刷新快照 3,730.44 美元/盎司（+47.06/+1.28%，前收 3,683.38），日内区间 3,641.46–3,740.04；公开源刷新粒度约 1–3 分钟、时间戳精确到秒但非逐笔秒级，另有源 12:19:45 报 3,729.70，属快照时点差异。现货银 43.79 +1.55%。COMEX 黄金期货 3,753.4（+0.20%）、本周累跌 0.79% 为不同口径不混用。世界黄金协会：金价 1 月曾冲上 5500 美元，截至 11 月底年内跌约 16%、较高点回撤近 35%，或创 2013 年来最大年度跌幅；瑞银把年底目标从 4500 下调至 4250 美元。",
     "why": "周末快照与日收盘序列口径不同，必须分列；黄金年内大幅回撤是资产配置的重要背景。",
     "impact": "周末为场外快照、非周末成交价；下周看威廉姆斯表态与 PMI 初值：PMI 走弱或引防御性买盘，否则实际利率上行继续压制金价。",
     "source": "<a href=\"https://www.ijinjia.com/international\" target=\"_blank\" rel=\"noopener\">金价网</a> · 12-12 22:28:27；<a href=\"https://www.thepaper.cn/newsDetail_forward_34678285\" target=\"_blank\" rel=\"noopener\">澎湃新闻</a> · 12-12",
     "time": "12-12 22:28 快照"},
    {"idx": "05", "tag": "美元/利率", "title": "美元指数周末报 105.50 −0.17%，1 月加息 25bp 概率升至 82.7%",
     "summary": "12-12 22:46:28 美元指数报 105.50（−0.18/−0.17%），日内 104.96–105.71；前一交易日曾单日大涨 1.06% 至 105.68，创 2025 年 3 月来（约一年半）新高。纽约尾盘离岸人民币对美元跌 22 点报 6.6855。CME FedWatch（12-11）：美联储 2027 年 1 月加息 25bp 概率 82.7%（前一日 75.8%）、维持不变 17.3%。四位官员密集放鹰（沃勒、库克、古尔斯比、巴尔金）；库克称加息「至少还应两到三次」并宣布 2027-05-21 金融稳定会议聚焦 AI 基建融资风险。10Y 美债 12-11 收 4.893%（−1.61bp）、2Y 4.759%（+0.88bp）。",
     "why": "美元与实际利率是黄金、成长股与新兴市场资金的定价锚，加息概率重定价牵动全市场。",
     "impact": "下周威廉姆斯讲话与 PPI 是 1 月加息能否站上 90% 的关键；美元若再试 105.7–106 上方，人民币与贵金属承压。",
     "source": "<a href=\"https://www.cfi.net.cn/p20261212000269.html\" target=\"_blank\" rel=\"noopener\">中财网</a> · 12-12；结构化行情 westock fxDINIW 12-12 22:46:28；<a href=\"https://finance.eastmoney.com/a/202612123954123369.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-12",
     "time": "12-12 22:46 快照"},
    {"idx": "06", "tag": "加密资产", "title": "比特币周末报 46,768.8 美元，较历史高点低约 62.9%，24 小时约 10 万人爆仓",
     "summary": "12-12 07:03（北京时间）BTC 报 46,768.8 美元（CoinGlass，24h −0.03%，区间 45,620.9–47,470.5）；另一综合源 12-12 19:50 报约 47,700–47,900（+1.3%~1.8%）、24h 区间 45,650–47,900，盘中曾跌破 4.6 万美元、约 10 万人爆仓。较 2025-10-06 历史峰值 126,198.1 美元低约 62.9%，流通市值约 9407 亿美元、排名第 1（12-12 快照）。BTC 属场外连续交易品种，周末照常波动、非休市。",
     "why": "加密资产是流动性高 Beta 资产，杠杆结构脆弱，对美元与实际利率敏感。",
     "impact": "下周美国 PPI、零售销售与日本央行决议是三个波动触发点；若日央行加息落地，日元套息平仓或传导至加密市场。",
     "source": "<a href=\"https://www.coinglass.com/zh/currencies/BTC\" target=\"_blank\" rel=\"noopener\">CoinGlass·BTC</a> · 12-12 07:03；周末市场速览（综合源）· 12-12 19:50",
     "time": "12-12 07:03 快照"},
    {"idx": "07", "tag": "美股结构", "title": "费半大涨 4.24%、博通 +8.72%、美光 +6.62%，存储与光通信强势",
     "summary": "12-11 周五，费城半导体指数大涨 4.24%：博通 +8.72%、Coherent +6.96%、美光 +6.62%、Ciena +4.04%、Lumentum +4.01%、AMD +3.15%、台积电 +2.07%、SK海力士 +3.39%。存储芯片普涨（闪迪周四因瑞银下调 2027 NAND 预期暴跌逾 8% 后周五微涨、换手 8.06%）。光通信随 AI 互联需求走强。纳斯达克中国金龙指数 +2.89%：爱奇艺涨超 13%、理想 +7.89%、百度 +6.94%、蔚来 +6.05%、拼多多 +4.64%。",
     "why": "半导体内部分化（存储/光通信强、部分个股弱）显示资金在 AI 链内部轮动而非无差别抛售。",
     "impact": "美光 12-17 盘后财报将验证存储涨价逻辑；中概股普涨受风险偏好修复与油价回落提振。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612123953951578.html\" target=\"_blank\" rel=\"noopener\">中新经纬</a> · 12-12；<a href=\"https://forex.eastmoney.com/a/202612123953961969.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-12",
     "time": "12-11 收盘"},
    {"idx": "08", "tag": "利率路径", "title": "点阵图指向 2027 年底利率中值 4.6%，大摩预计三次加息、巴克莱预计两次",
     "summary": "美联储 12-09 决议加息 25bp 至 4.00%–4.25%（12 票全票通过，年内第二次、累计 50bp）。点阵图 18 位官员中 17 位预计 2027 年加息（9 人两次、8 人三次），2027 年底利率中值由 4.1% 上调至 4.6%、长期中性利率由 3.2% 升至 3.4%；2026 GDP 增速由 2.3% 上调至 2.9%、2027 核心 PCE 由 2.5% 升至 2.7%。卖方路径：摩根士丹利预计 2027 年 1/3/4 月各加 25bp；巴克莱预计 1/3 月各加 25bp 后长期按兵、直到 2028 年 9/11 月才降。下次议息为 2027-01-26 至 27。",
     "why": "「利率高位更久」已被市场接受，路径分歧集中在时间锚而非方向。",
     "impact": "对新兴市场而言名义利率见顶时间被推后；估值端压制难快速解除，宜均衡配置、避免单次点阵图方向性押注。",
     "source": "<a href=\"https://www.cls.cn/detail/2559435\" target=\"_blank\" rel=\"noopener\">财联社</a> · 12-10；<a href=\"https://3w.huanqiu.com/a/c36dc8/4UNjAksUr09\" target=\"_blank\" rel=\"noopener\">环球网</a> · 12-10",
     "time": "12-09 决议 / 12-11 定价"},
    {"idx": "09", "tag": "个股风险", "title": "戴尔科技两日累跌 15%，游戏驿站单日跌超 17%",
     "summary": "12-11 周五，戴尔科技跌近 9%、两日累计跌幅达 15%；游戏驿站跌超 17%，创 2025 年 6 月 12 日以来最大单日跌幅。同期石油股暴跌（标普能源指数 −4.9%），哈里伯顿跌约 8%。大型科技股多数上涨：Meta 涨超 5%（收 687.34 +5.85%）、英伟达 +1.56%、亚马逊 +1.00%、特斯拉 +0.37%，谷歌 −1.15%、苹果 −0.81%、微软 −0.38%。",
     "why": "指数反弹之下个股剧烈分化，提示「AI 交易降温 + 融资担忧」的尾部风险仍在释放。",
     "impact": "高估值与高杠杆个股对利率与资本开支预期更敏感；指数层面反弹不等于个股风险解除。",
     "source": "<a href=\"https://forex.eastmoney.com/a/202612123953961969.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-12；结构化行情 westock 12-11 收盘",
     "time": "12-11 收盘"},
    {"idx": "10", "tag": "AI 融资", "title": "库克把 AI 基建融资列为金融稳定议题，甲骨文资本开支上调 150 亿美元后暴跌逾 10%",
     "summary": "美联储理事库克 12-11 宣布 2027-05-21 召开金融稳定会议，重点讨论家庭风险偏好上升与 AI 相关金融稳定风险，尤其 AI 基础设施建设、华尔街对 AI 的应用及网络风险。本周甲骨文因资本开支指引上调 150 亿美元、云收入不及预期暴跌超 10%，CoreWeave、Nebius 单日跌 6%–10%。此前 12-11 晚间已推送「马斯克警告 AI 数据中心债务危机」，本条补入监管回应与个股落地。",
     "why": "AI 资本开支的融资链条正从「产业话题」升级为「金融稳定议题」，可能影响信用利差与科技股估值。",
     "impact": "若高利率持续，AI 资本开支预期下修会同时打击铜、科技股与信用利差；下周美光财报是一线验证点。",
     "source": "<a href=\"https://www.cfi.net.cn/p20261212000269.html\" target=\"_blank\" rel=\"noopener\">中财网</a> · 12-12；周末市场速览（综合源）· 12-12",
     "time": "12-11 至 12-12"},
    {"idx": "11", "tag": "欧洲市场", "title": "欧股 12-11 全线下跌：德 DAX −1.13%、英 FTSE −0.79%、法 CAC −0.37%",
     "summary": "12-11 欧洲三大股指全线下跌：英国富时100 收 10,790.92（−0.79%）、法国 CAC40 收 8,230.29（−0.37%）、德国 DAX 收 25,315.60（−1.13%）。市场预期欧洲央行即将加息、AI 相关交易降温压制风险偏好。欧债收益率集体下跌：英国 10Y 5.028%（−7.2bp）、德国 10Y 3.122%（−1.3bp）。",
     "why": "欧股走弱与美股科技反弹背离，反映区域货币政策预期差异。",
     "impact": "下周 12-18 英国央行（预期降息 25bp 至 3.75%）与欧洲央行决议（预期维持）是「降息周期尾声」的验证点。",
     "source": "<a href=\"https://finance.eastmoney.com/a/202612123954161184.html\" target=\"_blank\" rel=\"noopener\">新华财经</a> · 12-12；<a href=\"https://finance.sina.com.cn/wm/2026-12-12/doc-inkcvpsv4591989.shtml\" target=\"_blank\" rel=\"noopener\">央视财经/新浪</a> · 12-12",
     "time": "12-11 收盘"},
    {"idx": "12", "tag": "下周日历·通胀", "title": "11 月 PPI 12-15 公布，是「关税传导」最直接的观察窗口",
     "summary": "按美国劳工统计局（BLS）正式日程，11 月 PPI 于 2026-12-15 08:30 ET（北京 21:30）公布；10 月 PPI 同比 +6.5%、环比 +0.3%。市场关注 PPI 与服务通胀是否印证「关税传导」，以及能否支撑 1 月加息定价站上 90%。数据日历多源口径存在分歧：部分前瞻稿把「11 月非农/CPI」列为下周，实际 BLS 日程为 11 月非农 12-04、11 月 CPI 12-10 已公布，11 月 PCE 与 Q3 GDP 终值在 12-23，均不在下周；本版以 BLS/BEA 官网为准。",
     "why": "PPI 是下周通胀端第一块拼图，直接决定利率路径重定价方向。",
     "impact": "PPI 偏强→1 月加息更充分定价、美元再试新高；明显回落→「跳过 1 月」预期回升、美元回吐。",
     "source": "<a href=\"https://www.bls.gov/schedule/2026/12_sched_list.htm\" target=\"_blank\" rel=\"noopener\">美国劳工统计局·12月日程</a> · 更新 11-09；<a href=\"https://economyfacts.us/releases\" target=\"_blank\" rel=\"noopener\">Economy Facts</a> · 12-12",
     "time": "12-15 08:30 ET（待公布）"},
    {"idx": "13", "tag": "下周日历·就业", "title": "12-16 非农修正与 10 月零售销售落地，12-18 初请前值 19.3 万",
     "summary": "下周就业与消费数据密集：12-16（部分源列为 12-16，BLS 日程中 11 月非农已于 12-04 单独发布 −6000 人、失业率 4.0%）为合并/修正与 10 月零售销售（前值环比 +0.2%）；12-17 EIA 原油库存；12-18 初请失业金（前值 19.3 万、4 周均值约 19.6 万）与续请。12-18 欧元区与英国央行决议同日，12-19 日本央行决议（市场几乎完全定价加息 25bp 至 0.75%）与日本 11 月 CPI（核心预期 +3.0%）。具体日期以 BLS/BEA 与各央行官网为准。",
     "why": "就业高频指标与零售销售是验证「增长韧性 + 利率更久」组合的关键。",
     "impact": "初请维持低位+PPI 偏强会强化加息定价；日央行若明确新一轮加息周期，套息交易平仓或冲击全球风险资产。",
     "source": "<a href=\"https://www.bls.gov/schedule/2026/12_sched_list.htm\" target=\"_blank\" rel=\"noopener\">BLS 日程</a>；<a href=\"https://www.itiger.com/hans/news/1183607249\" target=\"_blank\" rel=\"noopener\">老虎财经·一周前瞻</a> · 12-12；<a href=\"https://economyfacts.us/releases\" target=\"_blank\" rel=\"noopener\">Economy Facts</a>",
     "time": "12-16 至 12-19（待公布）"},
    {"idx": "14", "tag": "资金面", "title": "美联储继续 RMP 购债，中国央行下周有 4000 亿买断式逆回购到期",
     "summary": "下周流动性：美联储继续实施 RMP（准备金管理）购债；中国央行公开市场 66.85 亿元逆回购到期（周一至周五分别 1223/1173/1898/1186/1205 亿元）+ 4000 亿元 182 天买断式逆回购到期 + 800 亿元国库现金定存到期。中美利差仍处高位，国内货币政策空间更多取决于物价与信用环境。",
     "why": "月末与跨年前准备金波动叠加中国大额到期，是资金面的季节性扰动源。",
     "impact": "需关注央行对冲操作力度；流动性边际变化对短端利率与风险偏好有直接影响。",
     "source": "周末市场速览（综合源，注：到期规模为机构汇总口径）· 12-12",
     "time": "12-15 至 12-19"},
    {"idx": "15", "tag": "市场情绪", "title": "恐慌指数处历史低位区，分析师对下周金价分歧：43% 看涨 / 21% 看跌",
     "summary": "12-12 金价网调查：14 位分析师中 43% 看涨、21% 看跌、36% 看盘整；112 位散户中 55% 看涨、28% 看跌、17% 看平。美股方面，摩根大通统计 11 月散户日均买入约 5 亿美元，显著低于年初约 23 亿美元；巴克莱援引 2018 年「经济增长放缓 + 美联储鹰派致股指跌约 20%」类比，但认为本次经济火热、难见接飞刀的因素。",
     "why": "机构与散户情绪分歧、抄底资金转弱，是判断反弹持续性的辅助信号。",
     "impact": "情绪指标为辅、非方向承诺；在核心通胀黏性与利率高位背景下，单边押注风险较高。",
     "source": "<a href=\"https://www.huangjinjiage.cn/golden/139849.html\" target=\"_blank\" rel=\"noopener\">金价查询网·下周预测</a> · 12-12；<a href=\"https://finance.eastmoney.com/a/202612123954161184.html\" target=\"_blank\" rel=\"noopener\">新华财经</a> · 12-12",
     "time": "12-12"}
]
print("fin ok")

# 【地缘政治板块】周末消息面 + 下周展望；延续事件只写晚间版之后的新进展，未官宣消息显式标注。
D["sections"]["geo"] = [
    {"idx": "01", "tag": "俄乌", "title": "普京与特朗普通话 45 分钟，提议两段节日停火；特朗普当场支持",
     "summary": "12-11 晚，俄总统助理乌沙科夫称普京与特朗普通话约 45 分钟（克宫称「建设性且真诚」）。普京提议在整条交战接触线两次停火：2026-12-31 00:01 至 2027-01-02 00:01（新年）、2027-01-06 00:01 至 01-08 00:01（东正教圣诞节），特朗普当场支持；美方另提议 12-24 至 12-26（西方圣诞）停火，俄乌正在考虑。泽连斯基与特朗普通话逾 50 分钟表示支持，称讨论时段累计 9 天。普京通报「战略主动权在俄军手中」，警告若乌无人机对加里宁格勒构成实际威胁将严厉回应。",
     "why": "元首层直接敲定节日停火框架，是冲突以来罕见的短期降温共识。",
     "impact": "停火为低烈度窗口而非和平落地，领土与核电站共管两大分歧仍未解；泽连斯基继续索要「爱国者」系统。",
     "source": "<a href=\"https://www.news.cn/world/20261212/ca89e45cd68d4f73b925741e05c04baf/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-12；<a href=\"https://www.zaobao.com.sg/news/world/story20261212-10143016\" target=\"_blank\" rel=\"noopener\">联合早报</a> · 12-12",
     "time": "12-11"},
    {"idx": "02", "tag": "俄乌", "title": "俄乌敲定冲突以来最大规模换俘：12-15 至 16 各释放 1702 人、共 3404 人",
     "summary": "12-11 特朗普称已与普京就阿布扎比三方会谈（11-11）达成的换俘协议敲定具体安排：俄乌各释放 1702 名被俘人员、总计 3404 人，为近五年冲突中最大规模一次，时间定在 12-15 至 12-16。泽连斯基表示双方团队正按协议筹备，期待尽快落实；Axios 称特普与泽连斯基通话「并不轻松」、特朗普一度提高声量。",
     "why": "换俘是近期最可验证的进展指标，可为节日停火提供信誉基础。",
     "impact": "若如期执行，为停火积累互信；若受阻，则 12-24 至 26 那次停火大概率一并落空。",
     "source": "<a href=\"https://www.news.cn/world/20261212/ca89e45cd68d4f73b925741e05c04baf/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-12；<a href=\"https://m.gmw.cn/2026-12/12/content_1304594278.htm\" target=\"_blank\" rel=\"noopener\">光明网</a> · 12-12",
     "time": "12-11 敲定 / 12-15 至 16 执行"},
    {"idx": "03", "tag": "俄乌", "title": "泽连斯基提交 20 点和平计划修改版：主张对等撤军，领土问题仍未谈妥",
     "summary": "12-11 泽连斯基证实已向美方提交修改后的和平协议（由 28 点压缩为 20 点、拆为框架协议/安全保障/战后重建等多份文件）但「尚未最终定稿」。两大分歧：顿涅茨克领土（美方提议乌军撤出设「自由经济区」、俄方称「非军事区」，乌方主张对等撤军 5 或 10 公里、最终由选举或公投决定）与扎波罗热核电站共管。已形成共识：乌战后保留 80 万军队、哈尔科夫/苏梅/第聂伯罗彼得罗夫斯克方向俄军撤出、扎波罗热与赫尔松接触线「冻结」。俄方拉夫罗夫称安克雷奇共识（乌中立、不结盟、无核化）可作起点；乌沙科夫 12-12 称修改版「显然不利于俄方」。",
     "why": "领土与安全保障条款是和平计划能否落地的核心，双方表述仍南辕北辙。",
     "impact": "签字概率不宜高估；白宫希望圣诞前形成清晰共识，但俄方持否定姿态，下周或以威特科夫赴俄接触为主。",
     "source": "<a href=\"https://3w.huanqiu.com/a/3458fa/4PVhqzuqiVf\" target=\"_blank\" rel=\"noopener\">环球网/新华社</a> · 12-12",
     "time": "12-11"},
    {"idx": "04", "tag": "俄乌", "title": "乌美欧三方国安助理视频会晤，俄方停火条件清单经路透披露",
     "summary": "12-12 乌美欧三方国家安全事务助理举行视频会晤（乌方乌梅罗夫主持），讨论协调立场与和平计划后续步骤；欧洲筹组「国防工作组」专司对乌安全保障，乌总理斯维里坚科率团赴美谈经济复苏与投资。同日路透披露一份不具名俄方停火条件清单：核心仍是乌不加入北约、境内外军不得部署、克里米亚及四州归属俄罗斯（未获俄方公开确认）。",
     "why": "多方协调机制启动，但条件清单的匿名属性意味着分歧仍在台面下博弈。",
     "impact": "清单为单方匿名口径、需谨慎核验；真正进展看 12-15 至 16 换俘与后续安全保障条款具体化。",
     "source": "周末地缘综述（综合新华社/路透/中国新闻网转引）· 12-12",
     "time": "12-12"},
    {"idx": "05", "tag": "欧盟制裁", "title": "欧盟就第 22 轮对俄制裁达成一致，现有经济制裁延长 36 个月",
     "summary": "12-11 欧盟轮值主席国爱尔兰表示，成员国代表已就第 22 轮对俄制裁方案达成一致，同时把现有对俄行业性制裁延长 36 个月。新制裁涉及能源、银行等领域，涵盖「影子舰队」、军工人员、规避渠道封堵、签证收紧，并禁止俄代表队/运动员在欧盟境内以俄罗斯国旗参赛。预计 12-14 欧盟外长会正式表决。冯德莱恩称新制裁将限制俄重建能源基础设施与获取武器零部件的能力。（12-11 晚间为「谈判陷入僵局、保加利亚反对」，本条为从僵局到达成一致的新进展。）",
     "why": "与节日停火并行的是制度性施压加码，欧盟对俄政策进入新一轮周期。",
     "impact": "12-14 外长会表决与对俄资产处理是变数；比利时对「共同分担法律风险」仍保留。",
     "source": "<a href=\"https://news.qq.com/rain/a/20261212A023JR00\" target=\"_blank\" rel=\"noopener\">央视新闻/腾讯新闻</a> · 12-12",
     "time": "12-11 达成一致 / 12-14 表决"},
    {"idx": "06", "tag": "中东", "title": "以色列权力交接：艾森科特就任总理，内塔尼亚胡约 19 年执政结束",
     "summary": "12-10 晚以色列议会以 58 票赞成、50 票反对、12 票弃权或缺席通过信任投票，中间派正直党领导人加迪·艾森科特宣誓就任总理，内塔尼亚胡转任利库德集团领袖。拉皮德任外长、利伯曼任国防部长、戈兰任国家安全部长。新政府为少数派、执政基础脆弱。艾森科特称战争目标「尚未实现」、伊朗仍是「极其严重的威胁」，将阻止伊核能力、瓦解哈马斯治理与军事能力，美以同盟是安全核心。（12-11 晚间为「施政纲领细节」，本条补入表决结果与内塔尼亚胡时代落幕。）",
     "why": "以色列政治周期切换，直接牵动加沙战后安排与对伊姿态。",
     "impact": "分析认为多为战术调整而非战略转向；内塔尼亚胡或面临法律追责但影响力短期不消，新政府预算与征兵法存变数。",
     "source": "<a href=\"https://www.news.cn/world/20261212/710b6c76a2e44a8599b5672341c9e4e4/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-11；<a href=\"https://news.china.com.cn/2026-12/12/content_118810416.shtml\" target=\"_blank\" rel=\"noopener\">中国网</a> · 12-12",
     "time": "12-10 表决"},
    {"idx": "07", "tag": "中东", "title": "以新防长利伯曼：无意吞并加沙土地，但「除以军外无人能解除哈马斯武装」",
     "summary": "12-11 以色列国防部声明，新任防长利伯曼与总参谋部高级军官会谈时表示，以方「无意以任何形式吞并」叙利亚、黎巴嫩和加沙土地，但不会留下让恐怖组织有机可乘的「真空」；将执行特朗普加沙「20 点计划」，重建须与哈马斯解除武装同步，且「除以军外，没有人能解除哈马斯武装」。将组建独立于空军的导弹部队（指向对伊远程打击）、恢复对西岸极端定居者的行政拘留。同日以军仍空袭加沙城、拜特拉希亚、汗尤尼斯致 8 死多伤。",
     "why": "「不吞并」与「军事主导」并置，揭示以方政策调整的真实边界。",
     "impact": "承诺不吞并可降低外部合作阻力，但坚持解除武装由以军主导使国际稳定部队难以真正接手安全事务；政策表态与军事节奏未同步。",
     "source": "<a href=\"https://www.news.cn/world/20261212/710b6c76a2e44a8599b5672341c9e4e4/c.html\" target=\"_blank\" rel=\"noopener\">新华网</a> · 12-11",
     "time": "12-11"},
    {"idx": "08", "tag": "中东", "title": "加沙第二阶段：哈马斯与各派别同意武器清点方案，国际稳定部队首批 500 人待进场",
     "summary": "12-12 埃及国家电视台称，哈马斯与各巴勒斯坦派别已同意执行加沙停火第二阶段方案：由加沙国家行政委员会监督并实施武器清点与封存的渐进程序，起始节点与委员会进入加沙、国际稳定部队（ISF）部署挂钩；调解方（埃及、卡塔尔、土耳其）近期将在开罗开会确认。特朗普称「和平委员会」已就哈马斯及所有武装组织完全解除武装达成「历史性协议」，分阶段执行。ISF 首批约 500 人将在 60 天内进入加沙（来自摩洛哥、阿尔巴尼亚、埃及、约旦等），以色列 11-29 批准的是「缩小版」试点部署（仅保留解除武装任务）。联合国称到 12 月底约 140 万人（约 67% 人口）面临危机级饥饿。",
     "why": "加沙从「停火」进入「解除武装 + 重建」的执行阶段，但链条仍停留在纸面。",
     "impact": "以色列未签署该协议、强调去军事化前不撤军；认捐 170 亿美元到账率不足 2%，执行进度取决于以方是否放行委员会与 ISF。",
     "source": "<a href=\"https://epaper.timedg.com/ebook/article/576027\" target=\"_blank\" rel=\"noopener\">东莞日报</a> · 12-05；周末地缘综述（引中国日报/新华社）· 12-12",
     "time": "12-12（纸面推进）"},
    {"idx": "09", "tag": "中东", "title": "沙特披露美伊协议要点：延长停火 60 天、重开霍尔木兹，伊朗另公布 14 点草案",
     "summary": "12-12 沙特阿拉比亚电视台披露美伊协议细节：延长停火 60 天、重新开放霍尔木兹海峡、美国逐步解除制裁与海上封锁，60 天内就伊浓缩铀谈判，各方立即停止进攻性军事行动。同日伊朗迈赫尔通讯社公布据称的 14 点谅解备忘录草案（全域永久停火、30 天解除海上封锁、3000 亿美元重建计划、解冻 240 亿美元资产、60 天谈判最终协议、导弹计划排除在议程外等）——伊美官方均未确认，属未官宣披露口径。伊朗外长阿拉格齐称提议「平衡且公正」、曾按调解建议缩短至 2 天可执行。",
     "why": "两份文本同时流出，显示各方接近达成框架，但均未正式签署。",
     "impact": "协议「比任何时候都更接近」但非最终文本；最大障碍是霍尔木兹「先开放还是先让步」的顺序之争，需以官方签署为准。",
     "source": "<a href=\"https://6nis.ycwb.com/app/template/displayTemplate/news/newsDetail/100009/54171184.html\" target=\"_blank\" rel=\"noopener\">羊城晚报</a> · 12-12；<a href=\"https://m.weibo.cn/status/5309081115956027\" target=\"_blank\" rel=\"noopener\">参考消息（转引迈赫尔）</a> · 12-12",
     "time": "12-12（未官宣）"},
    {"idx": "10", "tag": "中东", "title": "霍尔木兹海峡各执一词：特朗普称「美完全控制」，伊朗称「仍然关闭」",
     "summary": "12-12 特朗普称「美国完全控制着霍尔木兹海峡」并将继续控制，称伊朗已无海军空军；同日伊朗波斯湾海峡管理局表示美方反复宣称海峡已重开改变不了「仍然关闭」的事实，除非美方接受条件。中国国际问题研究院李子昕指双方强调的都是「限制敌方可通过的能力」而非恢复有序通航，核心分歧是先后顺序（美主张先开放再谈、伊坚持先满足条件）与议题绑定（美想去政治化、伊绑定全面政治解决）。伊朗最高国安委秘书雷扎伊列出复航条件：全域停火、解除封锁、解冻资产、解除制裁、赔偿损失。",
     "why": "海峡实际通航状态是全球油价与航运成本的关键变量，双方表述完全对立。",
     "impact": "真正的核验点是船东与保险市场的实际通行，而非官方声明；海峡瘫痪状态未改，供给端风险溢价挤出后仍可能反复。",
     "source": "<a href=\"https://m.chinanews.com/wap/detail/cht/zw/10677143.shtml\" target=\"_blank\" rel=\"noopener\">中国新闻网</a> · 12-12",
     "time": "12-12"},
    {"idx": "11", "tag": "中东", "title": "霍尔木兹袭船未停：逾 200 万桶超级油轮触雷起火，UKMTO 通报另一油轮被击中",
     "summary": "12-11 晚伊朗革命卫队称一艘载逾 200 万桶原油的「违规」超级油轮在霍尔木兹海峡南部触雷爆炸起火（此前数小时内另有 2 艘「违规」油轮触雷起火）。英国海上贸易行动办公室（UKMTO）通报 12-12 一艘油轮被不明发射物击中、船员安全。伊方还称俘获或控制美军侦察无人机（含 3 架「红龙」）与第三艘「蓝鳍金枪鱼-600」式无人潜航器。伊朗波斯湾海峡管理局宣布自 2027-01-01 起，凡曾停靠以色列港口的船只两年内禁止通行霍尔木兹（尚未生效）。",
     "why": "协议谈判推进的同时实体袭船仍在发生，说明降温并未转化为海上安全。",
     "impact": "油轮风险与保险成本维持高位；2027-01-01 禁航令若落地将进一步扰动航运，需关注执行细则。",
     "source": "周末地缘综述（综合源转引革命卫队/UKMTO）· 12-12（单方战报，需谨慎核验）",
     "time": "12-11 晚至 12-12"},
    {"idx": "12", "tag": "美国政治", "title": "美众议院第四次通过要求结束对伊战争决议，白宫称「不具法律效力」",
     "summary": "12-10 美国众议院以微弱优势通过要求总统结束对伊战争的决议，为同类决议第四次；白宫称其「不具法律效力」。特朗普称美国「正在赢得对伊朗的战争」、拒绝此时撤军。（12-11 晚间已推送「213:208 通过战争权力决议限制对伊动武」，本条补入白宫回应与「第四次」的累计口径，不重复计次。）",
     "why": "国会与白宫在战争权限上的拉锯，是美伊局势的国内约束变量。",
     "impact": "决议不具法律效力、短期难改变军事部署；但持续的政治压力影响谈判筹码与中期选举叙事。",
     "source": "周末地缘综述（综合新华社/央视转引）· 12-12",
     "time": "12-10"},
    {"idx": "13", "tag": "中东", "title": "联合国：加沙约 140 万人面临危机级饥饿，和平委员会认捐到账率不足 2%",
     "summary": "12-11 至 12-12 联合国通报，预计到 12 月底加沙约 140 万人（约 67% 人口）处于「危机级饥饿或更严重」状态。和平委员会认捐 170 亿美元到账率不足 2%，正考虑动用以色列代征的约 60 亿美元巴方税款（巴方反对）。联合国明确不参与国际稳定部队，相关职责限于人道主义援助。",
     "why": "资金到位率是加沙重建能否启动的现实约束，远超政治协议的纸面进度。",
     "impact": "人道危机与资金缺口叠加，国际合作推进困难；税款动用争议或引发新的巴以摩擦。",
     "source": "<a href=\"https://epaper.timedg.com/ebook/article/576027\" target=\"_blank\" rel=\"noopener\">东莞日报</a> · 12-05；周末地缘综述（引联合国）· 12-12",
     "time": "12-11 至 12-12"},
    {"idx": "14", "tag": "下周展望", "title": "12-14 欧盟外长会表决第 22 轮制裁，12-15 至 16 换俘是最近可验证节点",
     "summary": "下周（12-14 至 12-20）地缘五个关键窗口：①12-14 欧盟外长会布鲁塞尔表决第 22 轮对俄制裁（已获 Coreper 共识、通过概率高）；②12-15 至 16 俄乌大规模换俘（各 1702 人）是近期最可验证进展指标；③和平计划文本博弈（安全保障条款具体化、顿涅茨克「自由经济区」对等撤军写法），俄方对修改版持否定、签字概率不宜高估；④中东两份文本签字窗口，核验海峡是否实质重开、美方是否 30 天内解除封锁并解冻首笔 120 亿美元资产、以色列新政府是否公开支持；⑤加沙开罗调解方会议能否举行、ISF 首批 500 人是否按期进场。",
     "why": "把周末消息面转化为下周可核验的观察点，便于跟踪「降温是否落地」。",
     "impact": "基准判断是「双线降温但不落地」；尾部风险在停火结束后——俄方是否整补再起诉求、以新政府是否被内部撬动重回强硬路线。",
     "source": "周末地缘综述（综合新华社/路透/中国新闻网）· 12-12",
     "time": "12-14 至 12-20"},
    {"idx": "15", "tag": "全球治理", "title": "西班牙休达移民危机：两天约 5 万人越境、至少 34 人死亡",
     "summary": "12-12 综合报道，西班牙北非飞地休达（Ceuta）出现 unprecedented 移民危机：数千人从摩洛哥方向突破边界、经海陆涌入，过去两天约 5 万人抵达，至少 34 人在试图进入飞地时死亡。西班牙正向当地派遣数十名警察。事件与加沙人道局势、欧洲移民压力上升同步发酵。",
     "why": "大规模移民事件牵动西班牙与摩洛哥关系及欧盟边境政策，是欧洲安全议程的新增变量。",
     "impact": "短期内西班牙边境管控压力骤增；若持续，或推动欧盟层面移民政策讨论，属快速演进事件、数据以官方后续通报为准。",
     "source": "<a href=\"https://www.chinadailyhk.com/upload/main/pdf/2026/08/01/c6ed24298be347aa2f5190da67a7cb96.pdf\" target=\"_blank\" rel=\"noopener\">China Daily HK（综合路透）</a> · 12-12",
     "time": "12-12"}
]
print("geo ok")

# ===== 报价卡 3 项：黄金周末带秒快照（涨→绿） + 纳指/标普周五收盘（涨→绿） =====
D["quotes"] = [
    {"name": "现货黄金 XAU/USD（美元/盎司，周末快照）<span class=\"q-badge\">12-12 22:28 快照</span>",
     "price": "3,730.44", "chg": "+47.06　+1.28%", "note": "", "dir": "up"},
    {"name": "纳斯达克综合 IXIC<span class=\"q-badge\">12-11 周五收盘</span>",
     "price": "23,587.96", "chg": "+253.62　+1.09%", "note": "", "dir": "up"},
    {"name": "标普500 SPX<span class=\"q-badge\">12-11 周五收盘</span>",
     "price": "7,066.17", "chg": "+19.60　+0.28%", "note": "", "dir": "up"}
]

# 汇率矩阵：周末无新中间价，沿用最近交易日 12-11 09:15 官方 6.7088（结构与数值原样保留，非成交价）
D["fx"] = OLD["fx"]

# 折线图：沿用同一来源逐日收盘序列（RSI Monitor UTC 切日），不写入周末快照与周末休市值
D["chartData"] = OLD["chartData"]

# ===== 七姐妹：12-11 周五收盘（周末休市沿用最近交易日），7 条 =====
# 【可写/可改】quote 为周五收盘原文，news 为周末消息面增量；价格与报价口径保持一致，涨绿跌红。
D["mag7"] = [
    {"idx": "01", "title": "苹果 Apple (AAPL)",
     "quote": "12-11 周五收盘 <strong>338.65 美元，−2.78 / −0.81%</strong>；前收 341.43；日内 338.15–342.35，成交 4133 万股。PE(TTM) 37.71；总市值约 4.92 万亿美元；YTD +25.00%。周末休市，沿用最近交易日收盘。",
     "news": "<strong>周末新增</strong>：①iPhone 18 Pro 国行累计激活超 1000 万台（81 天、第三方估算）；②折叠 iPhone Duo 供货缓解，美国 269 家 Apple Store 中 266 家可自提、订单提前至 12-22 节前送达；③段永平称「Claude 已写 99% 代码」引发程序员讨论；苹果自身无新监管/诉讼定稿。",
     "read": "周五 −0.81% 属大盘科技股中的温和回调，跌幅小于谷歌、微软。关注点：折叠机供货改善能否在节日旺季兑现为销量；验证点：内屏开裂与维修件短缺的口碑风险是否扩散，激活量为第三方估算口径。",
     "source": "<a href=\"https://www.coinglass.com/zh/currencies/BTC\" target=\"_blank\" rel=\"noopener\">结构化行情 westock usAAPL 2026-12-11 收盘</a>；<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12；<a href=\"http://www.applenews.me/en/product/iphone-duo\" target=\"_blank\" rel=\"noopener\">Apple资讯</a> · 12-12"},
    {"idx": "02", "title": "微软 Microsoft (MSFT)",
     "quote": "12-11 周五收盘 <strong>439.91 美元，−1.69 / −0.38%</strong>；前收 441.60；日内 435.70–443.25，成交 2695 万股。PE(TTM) 22.97；总市值约 3.27 万亿美元；YTD −8.28%。周末休市沿用。",
     "news": "<strong>周末新增</strong>：①GitHub Copilot 12-11 上线 GPT-6.3 Astra、12-10 图像生成 GA 与程序化工具调用公测（默认关闭）——微软 AI 编码产品线密集迭代；②无个股级利空定稿，股价随大盘波动。",
     "read": "Copilot 密集更新强化 AI 变现叙事，但按量计费与模型成本上升对利润率的影响待观察；周五跌幅温和，属系统性波动而非个股利空。",
     "source": "结构化行情 westock usMSFT 2026-12-11 收盘；<a href=\"https://webairadar.com/en/news/github-copilot-adds-gpt-6-3-astra-image-generation-and-programmatic-tool-calling\" target=\"_blank\" rel=\"noopener\">WebAiRadar</a> · 12-11"},
    {"idx": "03", "title": "谷歌 Alphabet (GOOGL)",
     "quote": "12-11 周五收盘 <strong>268.85 美元，−3.13 / −1.15%</strong>；前收 271.98；日内 262.07–269.72，成交 4491 万股。PE(TTM) 14.04；总市值约 3.31 万亿美元；YTD −13.87%。周末休市沿用。",
     "news": "<strong>周末新增</strong>：①Gemini 3.8 Flash 全面可用，Terminal-bench 2.1 达 90.8%、主打长程软件工程，新增 thinking_level、移除旧采样参数；②Google Cloud 后台批量任务可排闲时最多半价、Agent Sandbox 正式可用；③谷歌披露安卓抗量子密码迁移进展（已在上一期推送，不重复）。",
     "read": "周五 −1.15% 为七姐妹中最大跌幅。Gemini 3.8 Flash 基准亮眼但属厂商自测，且需迁移旧参数；股价弱势与基本面叙事背离，关注下周资金是否回补。",
     "source": "结构化行情 westock usGOOGL 2026-12-11 收盘；<a href=\"https://www.gatenode.info/zh-tw/news/detail/gemini-38-flash-launches-with-software-engineering-and-agentic-task-gains-26144840\" target=\"_blank\" rel=\"noopener\">Gate 大门</a> · 12-08"},
    {"idx": "04", "title": "亚马逊 Amazon (AMZN)",
     "quote": "12-11 周五收盘 <strong>252.39 美元，+2.50 / +1.00%</strong>；前收 249.89；日内 250.60–255.90，成交 3623 万股。PE(TTM) 20.40；总市值约 2.73 万亿美元；YTD +9.34%。周末休市沿用。",
     "news": "<strong>周末新增</strong>：①AWS 开源 Neptune Memory（编程 Agent 按需检索团队规则，称最多省 80 倍 token，厂商口径）；②AWS 同步推出 Claude Managed Agents 相关能力（海外 AI 综述口径）；③无个股级利空定稿。",
     "read": "周五 +1.00% 随科技股反弹，YTD +9.34% 为七姐妹中表现较强者；AWS 在 Agent 基础设施层持续布局，关注云业务增长兑现。",
     "source": "结构化行情 westock usAMZN 2026-12-11 收盘；<a href=\"https://www.sohu.com/a/1113609994_123071131\" target=\"_blank\" rel=\"noopener\">搜狐·海外 AI</a> · 12-11"},
    {"idx": "05", "title": "英伟达 NVIDIA (NVDA)",
     "quote": "12-11 周五收盘 <strong>127.53 美元，+1.96 / +1.56%</strong>；前收 125.57；日内 123.88–128.92，成交 2.74 亿股。PE(TTM) 13.70；总市值约 3.06 万亿美元；YTD −31.35%、近 5 日 −8.13%。周末休市沿用。",
     "news": "<strong>周末新增</strong>：①费半 12-11 大涨 4.24% 带动存储/光通信走强；②将 CEO 黄仁勋年薪降至 1 美元、2028 财年结束前无奖金（薪酬治理）；③下周将办 AI 缺电主题峰会。芯片管控承诺（保留所有权、披露最终用户）为上一期已推送，不重复。",
     "read": "周五 +1.56% 为超跌反弹，但 YTD −31.35%、近 5 日 −8.13% 显示中期弱势；估值已回落至 PE 13.7，关注 AI 资本开支预期与融资链条风险能否企稳。",
     "source": "结构化行情 westock usNVDA 2026-12-11 收盘；<a href=\"https://www.ithome.com/list/2026-12-12.html\" target=\"_blank\" rel=\"noopener\">IT之家</a> · 12-12；<a href=\"https://forex.eastmoney.com/a/202612123953961969.html\" target=\"_blank\" rel=\"noopener\">东方财富</a> · 12-12"},
    {"idx": "06", "title": "Meta Platforms (META)",
     "quote": "12-11 周五收盘 <strong>687.34 美元，+38.00 / +5.85%</strong>；前收 649.34；日内 660.53–688.00，成交 2229 万股。PE(TTM) 23.45；总市值约 1.76 万亿美元；YTD +4.40%、近 5 日 +9.85%。周末休市沿用。",
     "news": "<strong>周末新增</strong>：周五 +5.85% 为七姐妹中最强，明显跑赢其他六家；无个股级重大消息披露，市场归因于前期超跌修复与 AI 资本开支叙事回暖（归因属市场解读）。",
     "read": "唯一 YTD 为正且近 5 日大涨的七姐妹成员，走出独立行情；单日 +5.85% 后需防短线获利回吐，关注能否守住 680 美元一线。",
     "source": "结构化行情 westock usMETA 2026-12-11 收盘；<a href=\"https://finance.eastmoney.com/a/202612123953951578.html\" target=\"_blank\" rel=\"noopener\">中新经纬</a> · 12-12"},
    {"idx": "07", "title": "特斯拉 Tesla (TSLA)",
     "quote": "12-11 周五收盘 <strong>349.17 美元，+1.30 / +0.37%</strong>；前收 347.87；日内 343.60–352.95，成交 3127 万股。PE(TTM) 383.70；总市值约 1.38 万亿美元；YTD −22.36%、近 5 日 −14.97%。周末休市沿用。",
     "news": "<strong>周末新增</strong>：①中概新能源车走强（理想 +7.89%、蔚来 +6.05%）为行业情绪参考；②无特斯拉个股级重大消息；③Optimus 采用与 FSD 同源端到端架构的产业进展见具身智能板块（不重复）。",
     "read": "周五 +0.37% 小幅反弹，但近 5 日 −14.97%、YTD −22.36% 为七姐妹中弱势；PE 383.7 的估值对交付与 FSD 兑现高度敏感，短期波动大。",
     "source": "结构化行情 westock usTSLA 2026-12-11 收盘；<a href=\"https://news.qq.com/rain/a/20261211A0CESR00\" target=\"_blank\" rel=\"noopener\">腾讯新闻</a> · 12-11"}
]

# ===== 美国经济日历：≥15 项，以下周（12-15 至 12-19）待公布为主，按 BLS/央行官网口径 =====
# 【可写/可改】pending=true 表示待公布；name 含「即将公布」会触发 CSS 琥珀点。日期以 BLS/BEA/央行官网为准。
cal_src = "<a href=\"https://www.bls.gov/schedule/2026/12_sched_list.htm\" target=\"_blank\" rel=\"noopener\">BLS 12月日程</a>；<a href=\"https://economyfacts.us/releases\" target=\"_blank\" rel=\"noopener\">Economy Facts</a>；<a href=\"https://www.itiger.com/hans/news/1183607249\" target=\"_blank\" rel=\"noopener\">一周前瞻</a> · 12-12"
D["cal"] = [
    {"name": "11 月 PPI〔即将公布〕", "time": "12-15 08:30 ET＝21:30 北京", "prev": "10 月同比 +6.5%、环比 +0.3%", "expect": "关注关税传导与服务通胀，市场无统一中值", "actual": "待公布", "note": "下周通胀端第一块拼图，非农/CPI 已于 12-04、12-10 公布，PCE/Q3 GDP 终值在 12-23", "impact": "偏强→1 月加息（当前 82.7% 概率）更充分定价、美元再试 105.7–106；回落→跳过 1 月预期升温", "source": cal_src, "pending": True},
    {"name": "12 月纽约联储制造业指数〔即将公布〕", "time": "12-15 08:30 ET＝21:30 北京", "prev": "前值见 BLS/纽约联储发布", "expect": "关注制造业景气边际", "actual": "待公布", "note": "与 PPI 同日，纽约联储区域景气先行指标", "impact": "若与 PMI 共振走弱，强化增长放缓叙事、压制美元", "source": cal_src, "pending": True},
    {"name": "12 月 NAHB 房产市场指数〔即将公布〕", "time": "12-15 23:00 北京", "prev": "前值见全美房屋建筑商协会", "expect": "关注高利率下房建信心", "actual": "待公布", "note": "10Y 美债 12-11 收 4.893%，贷款利率高位压制房建", "impact": "走弱印证高利率对地产的抑制，强化「更高更久」叙事", "source": cal_src, "pending": True},
    {"name": "11 月中国社零 / 工业增加值 / 固投 / 70 城房价〔即将公布〕", "time": "12-15 10:00 北京", "prev": "10 月社零同比 +2.9%、工增 +4.9%（华泰口径）", "expect": "华泰预计工增 +5.2%、社零 +2.7%", "actual": "待公布", "note": "国新办同场发布会；汽车补贴退坡与双十一效应减弱拖累社零", "impact": "验证扩内需成色，对消费电子与顺周期情绪有牵引", "source": cal_src, "pending": True},
    {"name": "美联储理事米兰讲话〔即将公布〕", "time": "12-15 22:30 北京", "prev": "—", "expect": "关注是否延续鹰派", "actual": "待公布", "note": "静默期结束后官员密集发声周", "impact": "与威廉姆斯讲话共同决定 1 月加息定价", "source": cal_src, "pending": True},
    {"name": "纽约联储主席威廉姆斯经济前景讲话〔即将公布〕", "time": "12-15 23:30 北京", "prev": "—", "expect": "市场对措辞高度敏感", "actual": "待公布", "note": "FOMC 永久票委、副主席，17 日在another 会议再致辞", "impact": "其措辞对 1 月定价影响最大，偏鹰则美元走强、金价承压", "source": cal_src, "pending": True},
    {"name": "11 月失业率 / 非农就业（合并修正）〔即将公布〕", "time": "12-16 08:30 ET＝21:30 北京", "prev": "11 月非农 12-04 已发 −6000 人、失业率 4.0%", "expect": "关注修正值与 10 月部分合并口径", "actual": "待公布", "note": "BLS 日程 11 月非农为 12-04；部分前瞻稿列为下周合并/修正，具体以 BLS 为准", "impact": "就业若下修强化增长担忧，与鹰派加息形成政策张力", "source": cal_src, "pending": True},
    {"name": "10 月零售销售〔即将公布〕", "time": "12-16 08:30 ET＝21:30 北京", "prev": "10 月环比 +0.2%、同比 +6.8%", "expect": "关注「恐怖数据」消费韧性", "actual": "待公布", "note": "消费是增长韧性的核心验证项", "impact": "强于预期支撑「增长韧性 + 高利率更久」，弱则强化放缓叙事", "source": cal_src, "pending": True},
    {"name": "12 月标普全球制造业 / 服务业 PMI 初值〔即将公布〕", "time": "12-16 09:45 ET＝22:45 北京", "prev": "前值见标普全球", "expect": "关注是否跌破荣枯线", "actual": "待公布", "note": "与初请、PCE 同为金价方向的关键变量", "impact": "PMI 跌破荣枯线或引黄金防御性买盘；继续扩张则实际利率上行压制金价", "source": cal_src, "pending": True},
    {"name": "美光科技（MU）盘后财报〔即将公布〕", "time": "12-17 美东盘后", "prev": "本周因存储涨价预期涨超 6%", "expect": "关注 AI 存储景气与 2027 NAND 指引", "actual": "待公布", "note": "AI 存储景气度风向标；瑞银本周曾下调 2027 NAND 市场预期", "impact": "指引超预期或强化存储涨价逻辑，影响铜/科技股/信用利差", "source": cal_src, "pending": True},
    {"name": "EIA 原油库存（至 12-12 当周）〔即将公布〕", "time": "12-17 23:30 北京（API 05:30）", "prev": "12-09 EIA 商业原油库存 +236 万桶（连续第六周增）", "expect": "验证供应过剩叙事", "actual": "待公布", "note": "WTI 12-11 结算 76.95（−6.06%）、本周累跌 7.15%", "impact": "库存再增→油价承压；去库→油价修复，对能源股与通胀预期敏感", "source": cal_src, "pending": True},
    {"name": "英国央行利率决议〔即将公布〕", "time": "12-18 20:00 北京", "prev": "现利率见央行公告", "expect": "市场预期降息 25bp 至 3.75%，或为降息周期尾声", "actual": "待公布", "note": "发达经济体「降息周期进入尾声」验证点", "impact": "若按预期降息，英镑与英债收益率波动；与欧央行同日形成政策对照", "source": cal_src, "pending": True},
    {"name": "欧洲央行决议 + 拉加德发布会〔即将公布〕", "time": "12-18 21:15/21:30 北京", "prev": "三大利率 2.15%/2.40%/2.00%", "expect": "预期维持不变；期货定价年内几无降息、甚至可能加息", "actual": "待公布", "note": "市场预期 ECB 即将加息，是 12-11 欧股全线下跌的背景之一", "impact": "偏鹰→欧元走强、欧债收益率上行；与美联储鹰派形成全球利率共振", "source": cal_src, "pending": True},
    {"name": "美国初请失业金（截至 12-13 当周）〔即将公布〕", "time": "12-18 08:30 ET＝21:30 北京", "prev": "19.3 万人（4 周均值约 19.6 万）", "expect": "关注是否维持低位", "actual": "待公布", "note": "就业高频指标，与 PPI 共同决定 1 月加息定价", "impact": "初请维持低位+PPI 偏强→强化加息；走高→就业转弱信号", "source": cal_src, "pending": True},
    {"name": "日本央行利率决议 + 植田发布会〔即将公布〕", "time": "12-19 北京", "prev": "政策利率 0.50%", "expect": "市场几乎完全定价加息 25bp 至 0.75%", "actual": "待公布", "note": "焦点在是否保留「根据经济和物价发展提高政策利率」前瞻指引及中性利率表述", "impact": "若明确开启新一轮加息周期，冲击全球套息交易并传导至加密与风险资产", "source": cal_src, "pending": True},
    {"name": "日本 11 月 CPI〔即将公布〕", "time": "12-19 北京", "prev": "核心同比约 +3.0%", "expect": "核心同比维持 3.0% 左右", "actual": "待公布", "note": "为日央行决议提供通胀依据", "impact": "通胀偏高强化加息预期，日元套息平仓风险上升", "source": cal_src, "pending": True},
    {"name": "美国 12 月密歇根大学消费者信心终值〔即将公布〕", "time": "12-19 北京", "prev": "初值见密歇根大学", "expect": "关注通胀预期分项", "actual": "待公布", "note": "终值含一年期与五年期通胀预期", "impact": "通胀预期上行会强化加息叙事、压制风险偏好", "source": cal_src, "pending": True},
    {"name": "美国 11 月 PCE / Q3 GDP 终值〔下下周〕", "time": "12-23 08:30 ET＝21:30 北京", "prev": "10 月 PCE 同比 +3.8%、核心 +3.3%；Q3 GDP 二读 +4.3%", "expect": "核心 PCE 能否回落是关键", "actual": "待公布（不在下周）", "note": "BEA 日程：PCE 与 Q3 第三次估计均在 12-23；列此供前瞻，不计入下周待公布；同周耐克、联邦快递、埃森哲发财报", "impact": "核心 PCE 超 3.4% 会显著强化鹰派路径", "source": cal_src, "pending": True},
    {"name": "海南自贸港全岛封关〔事件〕", "time": "12-18 北京", "prev": "—", "expect": "全岛封关运作启动", "actual": "待发生", "note": "政策事件，非经济数据；与摩尔线程 MUSA 大会、英伟达 AI 缺电峰会同周", "impact": "自贸港政策落地利好区域贸易与物流主题", "source": cal_src, "pending": True}
]

# ===== 数字先知：沿用上期三报告结构与概率，更新 intro / limited / 各报告时点至周末 =====
D["oracle"] = OLD["oracle"]
# 【可写/可改】intro 说明本期为周末版、信号时点；概率为基于可核验交易信号的判断，非预测承诺。
D["oracle"]["intro"] = ("遵循 digital-oracle 五铁律：只用交易数据、显式推理、3+ 信号交叉、标注时间窗、结构化输出。"
    "概率为基于可核验交易信号的判断，非预测承诺；三份报告各自合计 100%。本期为 12-12 周末版：周末休市，"
    "信号采用最近交易日 12-11 周五收盘（纳指 +1.09% / 标普 +0.28% / 道指 −0.31%、费半 +4.24%、"
    "WTI −6.06% 报 76.95、COMEX 金 +0.20%）与 12-12 带时点快照（现货金 22:28 报 3,730.44、"
    "DXY 22:46 报 105.50、BTC 07:03 报 46,768.8），下周展望以 12-15 PPI / 12-16 零售 / 12-18 初请 / "
    "12-19 日央行为主要触发点；各报告时间分层见下表。")
D["oracle"]["limited"] = ("本环境受限源（如实声明，不编造）：Polymarket / Kalshi / Deribit / CoinGecko / BIS / CFTC 端点不可达；"
    "CME FedWatchProvider 被 CME 403 拦截（1 月加息概率 82.7% 引用中财网/CME 公开报道口径）；Yahoo 期权链 429 限流；Stooq 反爬。"
    "本期可用：westock 结构化行情（美股 12-11 收盘、WTI/COMEX 12-11 结算、DXY 12-12 22:46）、金价网带刷新时间戳快照（12-12 22:28）、"
    "CoinGlass BTC（12-12 07:03）、公开财经媒体收盘报道（新华社/东方财富/中新经纬，双源核验一致）。"
    "周末休市，无周末成交价；黄金快照（精确到秒的时间戳、源刷新粒度约 1–3 分钟）与 RSI Monitor UTC 日收盘序列分列不混用；"
    "BTC 为场外连续交易品种，周末照常波动。")
# 更新每份报告的副标题时点为周末版，并在 source 追加周末快照口径（概率与分层不动，避免编造新概率）
for r in D["oracle"]["reports"]:
    if "macro" in r.get("id", ""):
        r["subtitle"] = "多信号综合 · 时间窗 3 个月 · 周末更新（12-12 22:46）"
        r["source"] = str(r.get("source", "")) + "；周末版新增：12-11 周五收盘科技反弹、费半 +4.24%、WTI −6.06%、CME 1 月加息 82.7%（12-11）、12-12 DXY 105.50 快照"
    elif "geo" in r.get("id", ""):
        r["subtitle"] = "多信号综合 · 时间窗 3 个月 · 周末更新（12-12 22:46）"
        r["source"] = str(r.get("source", "")) + "；周末版新增：俄乌节日停火与 12-15/16 换俘、欧盟第 22 轮制裁 12-14 表决、美伊 60 天协议草案未官宣、WTI −6.06% 风险溢价挤出"
    else:
        r["subtitle"] = "多信号综合 · 时间窗 3 个月 · 周末更新（12-12 22:46）"
        r["source"] = str(r.get("source", "")) + "；周末版新增：Claude Code 2.1.346 / Copilot GPT-6.3 Astra / Gemini 3.8 Flash、宇树 RobotSkills 17 技能、XAIR 2026、费半 +4.24%"

# ===== 版本标识：周末版 · WEEKEND（数据驱动，App.tsx 版本组件无需改） =====
D["edition"] = {
    "theme": "night",
    "label": "周末版 · WEEKEND",
    "date": "2026年12月12日 · 星期六",
    "time": "行情更新 22:46 · 北京时间"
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
for r in D["oracle"]["reports"]:
    s = sum(float(row[1].replace("%", "")) for row in r["probRows"])
    assert abs(s - 100) < 0.01, "oracle 概率合计非 100: %s" % s
print("data.json written OK: sections 15x4, mag7 7, cal %d, special 4x4, oracle 3" % len(D["cal"]))
