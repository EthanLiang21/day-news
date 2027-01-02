# -*- coding: utf-8 -*-
"""2027-01-02 12:15 周末版（元旦假期·周六）data.json 增量生成器。

以 B 机 2027-01-02 08:45 晚间版（源码 3b0cd21 / Pages 0d15c4f）为去重锚点：
- 继承 fx 9×9、chartData 日收盘序列、special 4×4、cal 20、oracle 3 报告结构；
- 仅替换 08:45—12:15 窗口有新增进展的条目与数值，并同步刷新 oracle 中上期快照；
- 新增文字均附中文注释说明「可写什么/可改什么」（本脚本内注释 + 输出 JSON 结构不变）。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data.json"

D = json.loads(DATA.read_text(encoding="utf-8"))


def A(url, label):
    """生成可点击来源链接；禁止 http 与占位 URL。"""
    assert url.startswith("https://"), url
    return f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>'


def item(idx, tag, title, summary, why, impact, source, time_):
    return dict(idx=idx, tag=tag, title=title, summary=summary, why=why,
                impact=impact, source=source, time=time_)


# 【可写/可改】版本标识是唯一换版开关：theme=night 沿用周末深色，label 含「周末」触发三条周末门控。
D["edition"] = {
    "theme": "night",
    "label": "周末版 · WEEKEND（元旦假期·周六）",
    "date": "2027年1月2日 · 星期六",
    "time": "行情更新 12:15 · 北京时间",
}

# 【可写/可改】黄金主口径仍为休市最后成交价 3,577.03（源端 1-1 05:57、非带秒快照），
# 涨跌按 12-31 纽约尾盘口径 +50.63 / +1.44% 校准；纳指/标普为 12-31 真实收盘定稿不动。
D["quotes"][0]["chg"] = "+50.63\u3000+1.44%"

# ============ AI 板块（15 条，本轮刷新 09 / 12 / 15，新增 08:45 之后进展） ============
ai = D["sections"]["ai"]
assert len(ai) == 15

def set_item(arr, idx, **kw):
    for i, it in enumerate(arr):
        if it["idx"] == idx:
            arr[i] = item(idx, **kw)
            return
    raise AssertionError(f"idx {idx} not found")

set_item(ai, "09",
    tag="AI coding · 发布节奏统计",
    title="12 月编码智能体发布节奏：21 个工具中 17 个共发 229 个稳定版，OpenClaw 31 次居首",
    summary="第三方跟踪口径显示，2026 年 12 月 21 个受跟踪 coding agent 中有 17 个发布 229 个稳定版本；发布数依次为 OpenClaw 31、Grok Build 27、Qwen Code 24、Claude Code 21、Antigravity CLI 20。与新年首日无新基础模型发布形成对照，竞争焦点集中在控制面、权限隔离与长时任务续接。",
    why="这是判断 AI coding 从「模型能力竞赛」转向「工具链高频迭代」的可量化证据，也与本期 Qwen Code v0.36.0 的双引擎与 Dream 记忆固化方向相互印证。",
    impact="高频稳定版迭代抬高企业采购与运维的升级管理成本，同时降低单一模型锁定风险；对开发效率的真实增益仍待独立评测验证。",
    source=A("https://tesseract.dev/reports/coding-agents/month/2026-12", "Tesseract 12 月发布统计") + "、" +
           A("https://aicoder.com/news/news-20270101-qwen-code-v0-36-0-managed-reasoning-post-swarm-dream-dual-engine", "AIcoder"),
    time_="2026-12 月度统计／2027-01-02 汇总")

set_item(ai, "12",
    tag="具身智能 · 量产交付",
    title="人形机器人交付三线并进：1X NEO 启动湾区首批交付、优必选累计下线超 5,000 台、元点 M1 苏州交付 5,000 台",
    summary="1X 12 月 29 日公开信确认 NEO 首批交付旧金山湾区亲友，定价 2 万美元或 499 美元/月租赁、2027 年向开发者开放；优必选截至 12 月 26 日工业人形机器人累计下线超 5,000 台，12 月 29 日中标盐城项目约 2.44 亿元；元点 M1 12 月 31 日在苏州举行 5,000 台量产下线交付仪式。",
    why="本条补上「能否按台交付」这一商业化核验维度；三个案例分别对应海外家庭/开发者、国内工业与消费级量产。",
    impact="交付规模放大后，运维人力比与单机毛利成为下一阶段约束；高工咨询预计 2027 年 1.2—1.6 米整机价格由约 11.5 万元降至 10 万元，本体厂商毛利承压。",
    source=A("https://aidailybrief.cn/en/archives/2027-01-02", "AI Daily Brief") + "、" +
           A("https://www.cls.cn/detail/2579230", "财联社"),
    time_="2026-12-26—31／2027-01-02 汇总")

set_item(ai, "15",
    tag="具身智能 · 架构之辩",
    title="马斯克与杨立昆罕见达成架构共识：50 毫秒语义压缩、卷积编码配极小解码，杨立昆称「VLA 基本已失败」",
    summary="因 Optimus Gen 3 演示视频引发的对话中，马斯克承认「没有任何大型模型能在足够低的功耗和延迟下实时控制机器人」，称工程核心是对海量视频流每约 50 毫秒做一次语义压缩并输出高自由度控制比特流；他确认底层卷积模块接体积小但密度高的 Transformer，自回归解码器「小得惊人」，并称 LLM 缩写或该退休。杨立昆推测底层为类卷积局部时空注意力，公开表示「VLA 基本上已经失败了」，仍押注 JEPA 世界模型加显式规划。",
    why="这是「55 毫秒动作周期」披露之后的新增架构层对话，给出双方共识与分歧的边界；属社交平台个人披露，未附论文或工程文档，不可视为官方技术规格。",
    impact="具身智能算力配置进一步向感知编码端倾斜，利好低功耗边缘推理与专用视觉编码硬件；同时提示纯 VLA 路线在功耗、延迟约束下面临重估。",
    source=A("https://finance.sina.cn/tech/2027-01-02/detail-inkheyzt5017576.d.html", "新浪财经") + "、" +
           A("https://m.10jqka.com.cn/20270102/c683508387.shtml", "同花顺"),
    time_="2027-01-01—02（社交平台对话，非官方技术文档）")

# ============ 科技板块（15 条，本轮刷新 05 / 06 / 12 / 15） ============
tech = D["sections"]["tech"]
assert len(tech) == 15

set_item(tech, "05",
    tag="苹果 · 折叠屏",
    title="苹果折叠屏 iPhone Duo 减产、首批用户二手价倒挂近 4,600 元，CINNO 下调 2027 折叠屏预测",
    summary="报道称 iPhone Duo 因铰链与内屏良率问题减产，首批用户在二手市场已亏近 4,600 元，社交媒体评价由「社交货币」转向负面；CINNO Research 发布折叠屏预测，认为苹果入场改变固有格局但销量预期回调。另据外媒征集的苹果 2027 愿望清单，折叠屏、AI 眼镜与机械臂智能家居位列前三。",
    why="本条补上折叠屏首销后的真实供需反馈与第三方预测修正，避免沿用未经证实的渲染爆料。",
    impact="折叠屏供应链的铰链、UTG 内屏与维修备件节奏面临重排；国行需求若持续走弱，将影响 2027 上半年苹果产业链排产与高端机型均价。",
    source=A("https://i.ifeng.com/c/8yV5aNrLW2A", "凤凰网科技") + "、" +
           A("https://www.163.com/dy/article/LFI3CJJQ0511BBQT.html", "CINNO 预测") + "、" +
           A("https://www.huanqiu.com/article/4UfDxE2zY20", "环球网"),
    time_="2027-01-01—02")

set_item(tech, "06",
    tag="CES 2027 · 前瞻",
    title="CES 2027 主旨演讲换主角、芯片巨头押注「物理 AI」，AI Agent 与人形机器人成四大看点",
    summary="CES 2027 前瞻显示，本届主旨演讲阵容调整，芯片厂商把叙事重心从纯生成式 AI 转向与真实物理世界交互的「物理 AI」；四大看点集中在 AI Agent、人形机器人、自动驾驶与 AI 消费电子。三星已披露斩获 4 项「最佳创新奖」，联想 moto razr X 则定档下周、被称为 2027 年首款阔折叠。",
    why="CES 是 1 月 4 日全球复市前最重要的科技产业信息窗口，与本期 AI 具身主线形成产业侧呼应，但事件层面与 AI 板块不重复。",
    impact="若展会确认边缘算力、机器人感知与端侧 Agent 的量产订单，将影响 1 月半导体与消费电子板块的风险偏好；前瞻内容尚未经展会实机验证。",
    source=A("https://news.qq.com/rain/a/20270102A06H8D00", "腾讯新闻") + "、" +
           A("https://www.mrjjxw.com/articles/2026-12-30/4691423.html", "每日经济新闻") + "、" +
           A("https://www.cet.com.cn/cms/show-10683393.html", "中国经济时报"),
    time_="2026-12-30—2027-01-02")

set_item(tech, "12",
    tag="鸿蒙 · 生态里程碑",
    title="微信鸿蒙版安装量破亿：首个非华为官方应用破亿，MatePad 获 HarmonyOS 7.0.0.130 实装 AI 快捷栏",
    summary="IT之家 1 月 2 日早报披露，微信鸿蒙版安装量突破 1 亿，成为首个破亿的非华为官方鸿蒙应用；同期微信公众号上线语音评论功能，腾讯 Chatterfly 鸿蒙版完成全平台布局。华为 MatePad 系列获得 HarmonyOS 7.0.0.130 升级，AI 快捷栏实装。",
    why="本条以「破亿」这一可核验生态规模指标升级主叙，标志性意义高于单点功能更新。",
    impact="头部国民应用完成规模验证后，鸿蒙原生生态从「可用」进入「常用」阶段，有助于提升平板与整机留存，并影响 2027 年国产操作系统适配投入。",
    source=A("https://www.ithome.com/1/050/851.htm", "IT之家") + "、" +
           A("https://www.onlinedown.net/article/10052492.htm", "升级日志"),
    time_="2027-01-02（IT之家早报）")

set_item(tech, "15",
    tag="国产安卓 · 1 月档期",
    title="1 月 4—7 日国产新机密集定档：荣耀 X90 Pro Max、华为 nova 17、vivo Y700 Pro Max 与小米 18 Pro 印度登场",
    summary="继荣耀 X90 Pro Max 定档 1 月 4 日（13,500mAh、7 英寸）后，华为 nova 17 系列与 vivo Y700 Pro Max/Y700 Pro Lite 均定档 1 月 5 日 14:30，其中 nova 17 SE 配 12,100mAh、Y700 Pro Max 配 12,300mAh；小米 18 Pro 与 OPPO Reno 17 系列定档 1 月 7 日印度发布。",
    why="本条合并为下周档期全景，把单品视角让位给档期节奏，避免与 TECH 07/08/09 事件层面重复。",
    impact="大电池与阔直板成为开年共同卖点，叠加国补退场后的自主降价，1 月上旬中高端机型价格带与续航规格竞争将直接决定一季度出货。",
    source=A("https://gadgets.beebom.com/news/all-new-phones-launching-january-2027", "Beebom 1 月新机档期") + "、" +
           A("https://mobile.yesky.com/34/393534.shtml", "天极网"),
    time_="2027-01-01—02 汇总")

# ============ 金融与市场（15 条，本轮刷新 01 / 02 / 04 / 09） ============
fin = D["sections"]["fin"]
assert len(fin) == 15

set_item(fin, "01",
    tag="能源 · 暗盘",
    title="油价暗盘冲高后收敛：10:04 布伦特一度 95.62、WTI 87.3，12:03 电子盘回落至 90.16 / 80.64",
    summary="受美以对伊朗新一轮行动影响，1 月 2 日 10:04 布伦特原油暗盘涨超 6% 报 95.62 美元/桶、WTI 暗盘涨超 8% 报 87.3 美元/桶；据金十内外盘折算工具 12:03 更新，布伦特 90.16（+5.49%）、WTI 80.640（+4.15%）。12 月 31 日结算价分别为布伦特 90.33（+7.13%）与 WTI 约 80.64—80.87。",
    why="本条给出 10:04 高点与 12:03 收敛两段新进展；节假日流动性稀薄放大波动，暗盘与电子盘均非正式结算价。",
    impact="地缘溢价能否留存取决于能源设施是否实质受损与霍尔木兹通行状态；若 1 月 4 日正式结算站稳 90 美元上方，将强化通胀与加息交易、压制成长股估值。",
    source=A("https://finance.eastmoney.com/a/202701023969948636.html", "东方财富／21财经") + "、" +
           A("https://qihuo.jin10.com/topic/internal_external_price_converter.html", "金十 12:03 折算") + "、" +
           A("https://finance.eastmoney.com/a/202701023969948757.html", "央视财经"),
    time_="2027-01-02 10:04 暗盘高点／12:03 电子盘")

set_item(fin, "02",
    tag="加密 · 场外连续",
    title="比特币 1 月 2 日 11:08 报 47,150.16 美元（24h −4.55%），24h 区间 46,411—49,657",
    summary="CoinGlass 11:08:48（GMT+8）显示 BTC 报 47,150.16 美元、24 小时跌 4.55%，24 小时区间 46,411.19—49,657.06；TradingView Bitstamp 11:54 报 47,232（−3.92%），新浪财经/财闻同日报 47,272.2（−4.1%）。两天前 BTC 刚升破 50,000 美元，2026 年 BTC ETF 全年净流出 74 亿美元。",
    why="本条按双源与明确北京时间戳给出午前水平，并保留场外连续、不标收盘价的口径。",
    impact="美股与伦敦休市期间加密市场成为唯一实时消息定价场，杠杆多头承压；下方 46,500—47,000 为短线支撑，上方 49,500/51,000 为阻力。",
    source=A("https://www.coinglass.com/zh/convert/btc-to-usd", "CoinGlass 11:08") + "、" +
           A("https://www.tradingview.com/symbols/BTCUSD?refid=20250477", "TradingView 11:54") + "、" +
           A("https://finance.sina.com.cn/stock/t/2027-01-02/doc-inkhfmrp4866365.shtml", "新浪财经"),
    time_="2027-01-02 11:08:48／11:54（北京时间，场外连续）")

set_item(fin, "04",
    tag="黄金 · 多源分列",
    title="现货金休市最后成交价 3,577.03（+50.63／+1.44%），12:03 折算参考 3,577.46 与日收序列严格分列",
    summary="1 月 2 日周六伦敦金与 COMEX 休市，主口径仍为 12 月 31 日纽约尾盘现货金 3,577.03 美元/盎司（+50.63、+1.44%，源端接口更新标示 1-1 05:57）；金十 12:03 折算工具显示 3,577.46（+1.46%）仅为休市参考价，暗盘曾下探 3,567.8（约 −0.43%）。另有 12-31 收官 3,577.76、COMEX 2027-02 结算 3,588.9（+1.56%）及 RSI Monitor UTC 12-30 日收 3,527.05，多源分歧如实并列。",
    why="按 12-31 纽约尾盘主源校准为 +50.63/+1.44%，并补入 12:03 折算参考；假日现货金不伪装带秒快照，日收盘序列绝不混插。",
    impact="高利率与实际利率（10Y TIPS 12 月均值约 2.99%）压制不生息资产，黄金在战争消息下仅有限反抽；1 月 4 日若不能站上 3,600，说明避险溢价未获确认。",
    source=A("https://caifuhao.eastmoney.com/news/20270102100119792612530", "观势南山休市复盘") + "、" +
           A("https://qihuo.jin10.com/topic/internal_external_price_converter.html", "金十 12:03 折算"),
    time_="12-31 纽约尾盘（源端 1-1 05:57）／2027-01-02 12:03 参考")

set_item(fin, "09",
    tag="利率 · 美债",
    title="10 年期美债收益率站上 5.2%：12-31 收 5.212%（+13.76bp），2 年期 4.994% 逼近 5%",
    summary="东方财富 1 月 2 日 06:52:47 报价显示 10 年期美债收益率 5.2141%（+0.0248）；12 月 31 日 10Y 收约 5.212%（单日 +13.76—15bp），为 2001 年以来首次在全年最后一个交易日收于 5% 以上；2 年期 4.994%（+14.65bp）、30 年期 5.594%（+10.95bp）。同日精炼铜 15% 关税生效、油价大涨与 12 月 FOMC 纪要偏鹰共同推升期限溢价。",
    why="本条将 10Y 利率升级为独立主叙并补齐 2Y/30Y 与 1 月加息 87.3% 概率的背景；1 月 1—2 日债市休市，无新交易数据。",
    impact="若 2Y 突破 5%，意味着市场定价 2027 年加息接近三次；高利率滞后效应可能先体现在房地产再融资、商业地产贷款滚动与高杠杆企业资本开支上。",
    source=A("https://quote.eastmoney.com/unify/r/171.US10Y", "东方财富 US10Y") + "、" +
           A("https://oil.fx678.com/news/202701020103498811", "汇通财经／债券市场警告") + "、" +
           A("https://news.10jqka.com.cn/20270102/c683508228.shtml", "同花顺"),
    time_="2026-12-31 收盘／2027-01-02 06:52:47 报价（债市休市）")

# ============ 国际地缘政治（15 条，本轮刷新 02 / 05 / 09 / 10 / 12） ============
geo = D["sections"]["geo"]
assert len(geo) == 15

set_item(geo, "02",
    tag="军事行动 · 新增披露",
    title="特朗普称打击动用 B-1、B-2 已就绪且「远未结束」；美军十年来首次使用 GBU-43「炸弹之母」",
    summary="特朗普 1 月 2 日 10:01 前后对美媒表示，对伊军事打击「远未结束」，行动动用 B-1 远程轰炸机、B-2 已准备就绪；《纽约时报》称美军使用被称为「炸弹之母」的 GBU-43 炸弹，为十年来首次；以媒称美军打击了纳坦兹核设施附近的镐山地下核设施。以方消息人士称行动预计 3—7 天，美官方未证实。",
    why="本条补入 10:00 窗口的特朗普表态、GBU-43 与镐山三项新增披露。",
    impact="武器层级与地下核设施目标上移，意味着冲突从「精准有限」表述向更深打击纵深滑移；但能源设施是否实质受损仍是油价与全球风险资产的核心开关。",
    source=A("https://world.people.com.cn/n1/2027/0102/c1002-40862255.html", "人民网") + "、" +
           A("https://news.qq.com/rain/a/20270102A075YJ00", "腾讯新闻实时汇总"),
    time_="2027-01-02 10:01 前后（部分为美媒单源披露）")

set_item(geo, "05",
    tag="伊朗反击 · 行动命名",
    title="革命卫队启动「明确胜利」反击与「黎明」无人机行动，以军称伊朗已发射约 30 枚弹道导弹",
    summary="伊朗伊斯兰革命卫队 1 月 2 日声明启动代号「明确胜利」的军事行动，以导弹和无人机打击美以目标；伊朗军方另宣布启动「黎明」无人机行动，打击美国在中东的军事基地。以色列国防军称已监测到约 30 枚来袭弹道导弹并实施拦截，暂无人员伤亡或重大损失报告；沙特国防部称拦截 5 枚射向海尔季市的导弹。",
    why="本条按新华社与以军口径补齐两项行动代号及拦截数量，双方口径并列、不推断战果。",
    impact="反击已从单向空袭转为双向交火，且海湾多国卷入防空拦截；若美以人员或设施出现实质损失，冲突升级阈值将显著下移。",
    source=A("https://my-h5news.app.xinhuanet.com/h5/article.html?articleId=202701025091731261b84ce58f2407abf56ad04a", "新华社") + "、" +
           A("https://finance.eastmoney.com/a/202701023969948636.html", "东方财富／新华社引述"),
    time_="2027-01-02 凌晨—上午")

set_item(geo, "09",
    tag="外溢范围 · 海湾预警",
    title="科威特 09:41 拉响防空警报、伊拉克卡尔巴拉遭空袭，美国务院升级海湾旅行警告",
    summary="据科威特通讯社，科威特 1 月 2 日凌晨拉响防空警报；伊拉克民兵武装称卡尔巴拉当天凌晨遭美以空袭，伊拉克领空已关闭；约旦称正应对侵入领空的导弹。美国国务院 1 月 1 日升级旅行警告，建议美国公民不要前往沙特阿拉伯、卡塔尔与阿联酋。另迪拜上空约 4:10 传出疑似爆炸声，尚未获官方证实。",
    why="本条按财联社与新华社已确认的科威特、伊拉克、约旦及美国务院预警拆出确证部分，仅迪拜保留未证实标注。",
    impact="冲突外溢至多个海湾国家防空与民航运行，霍尔木兹海峡周边航运保险与原油运输成本面临上行；已确认事实与未证实传闻严格分层。",
    source=A("https://www.cls.cn/subject/1556", "财联社环球市场情报") + "、" +
           A("https://my-h5news.app.xinhuanet.com/h5/article.html?articleId=202701025091731261b84ce58f2407abf56ad04a", "新华社"),
    time_="2027-01-02 凌晨—09:41（迪拜声响未证实）")

set_item(geo, "10",
    tag="目标与伤亡 · 未证实分层",
    title="伊媒称前最高国安委秘书贾利利在空袭中死亡（官方未证实）；马什哈德袭击致 2 死约 20 伤",
    summary="伊朗塔司尼姆通讯社 1 月 2 日 10:03 报道，伊朗前最高国家安全委员会秘书、前核谈判代表赛义德·贾利利在美以空袭中死亡，伊朗官方尚未证实；伊朗媒体另报马什哈德袭击造成 2 人死亡、约 20 人受伤。关于最高领袖穆杰塔巴·哈梅内伊马什哈德地堡遭袭及其个人命运，特朗普称两人均已死亡可能性为 50%—70%、预计 24—48 小时内获知结果，伊朗官方亦未确认。",
    why="本条补入 10:03 新增的贾利利消息与马什哈德伤亡数字，并把已证实伤亡、伊媒单源、特朗普概率判断三层证据显式分开。",
    impact="若高层损失获官方确认，伊朗内部权力重组与强硬派话语权将上升；单凭概率表态或单方通报不足以作为局势定论，需等待官方证实。",
    source=A("https://news.qq.com/rain/a/20270102A075YJ00", "腾讯新闻实时汇总") + "、" +
           A("https://world.people.com.cn/n1/2027/0102/c1002-40862255.html", "人民网") + "、" +
           A("https://www.jfdaily.com/staticsg/res/html/web/newsDetail.html?id=1241200&sid=11", "解放日报·新民环球智库"),
    time_="2027-01-02 10:03（贾利利消息伊朗官方未证实）")

set_item(geo, "12",
    tag="美国政局 · 最新进展",
    title="特朗普预告北京时间今晚 22:00 就对伊打击开会，众议员称 1 月 3 日提交弹劾条款",
    summary="特朗普 1 月 1 日宣称对伊朗打击「十分成功」，将于美东 2 日 9 时（北京时间 22:00）召开新闻发布会，参谋长联席会议主席凯恩、国防部长赫格塞思、CIA 局长拉特克利夫与国家情报总监克莱顿出席；众议员康纳称安杰拉·冈萨雷斯-托雷斯将于 1 月 3 日提交针对特朗普的弹劾条款，参议院民主党领袖舒默称将动用一切宪法工具制约总统。",
    why="本条补入 08:29 弹劾时间点与 09:25 发布会安排，构成 12:00 窗口最直接的美国政治增量。",
    impact="国会战争权力之争与行政分支军事行动并行，1 月 4 日复市前政策不确定性上升；发布会内容将决定市场对冲突久期与能源目标的重新定价。",
    source=A("https://www.cls.cn/subject/1556", "财联社 09:25／08:29") + "、" +
           A("https://news.qq.com/rain/a/20270102A0895H00", "腾讯新闻"),
    time_="2027-01-02 08:29—09:25")

# ============ 七姐妹：同步 iPhone Duo 与 Optimus 架构对话，避免正文已换而七姐妹残留 ============
for m in D["mag7"]:
    if m["title"].startswith("苹果"):
        m["news"] = ("股价驱动：1 月 1 日国补退场首日 iPhone 17 256GB 到手价由 5299 回升至 5799 元、苹果未跟进国产安卓降价；"
                     "台积电传 1 月起晶圆代工价上调 3%—6%（台积电不评论价格），叠加三星 2027Q1 内存报价上调约 30%—40%，成本端压力再定价；"
                     "新增折叠屏 iPhone Duo 减产与首批用户二手价倒挂近 4,600 元、CINNO 下调折叠屏预测（详见科技板块），"
                     "iVerify 估算多达 3.5 亿部 iPhone 未升级至 iOS 27.3。")
    elif m["title"].startswith("特斯拉"):
        m["news"] = ("股价驱动：Optimus Gen 3 演示的后续新增进展为马斯克与杨立昆就底层架构对话——"
                     "每约 50 毫秒视频语义压缩、卷积编码配极小自回归解码、马斯克称 LLM 缩写或该退休、杨立昆称 VLA 基本已失败（详见 AI 板块，属个人披露非官方规格）；"
                     "特斯拉回应「视频造假/皮套」质疑，演示页标注「当前不可购买」、尚无一台交付客户，上期「全自主演示」的催化进入真伪验证期。")

# ============ oracle：同步刷新上期 08:45 / 94.5 / 93.459 / 85.257 / 47,264 / 08:19 ============
O = D["oracle"]
O["intro"] = O["intro"].replace("2027-01-02 08:45 北京时间", "2027-01-02 12:15 北京时间")

REPS = [
    ("1-2 布油暗盘一度涨超 5% 至 94.5、WTI 暗盘 85.257",
     "1-2 布油暗盘 10:04 一度涨超 6% 至 95.62、WTI 暗盘 87.3，12:03 电子盘回落至 90.16／80.64"),
    ("布伦特一度涨超5%报94.5、其后93.459/+3.29%；WTI暗盘85.257/+5.24%",
     "布伦特10:04暗盘一度95.62/+超6%、12:03电子盘90.16/+5.49%；WTI暗盘87.3/+超8%、12:03电子盘80.64/+4.15%（12-31结算90.33/80.87）"),
    ("BTC 1-2 08:19报47,264/−4.26%（场外连续）；高盛称美国超额进口铜150—170万吨、上半年伦铜承压",
     "BTC 1-2 11:08报47,150.16/−4.55%（CoinGlass，场外连续）；高盛称美国超额进口铜150—170万吨、上半年伦铜承压"),
    ("四连跌叠加布油暗盘94.5与10Y 5.21%",
     "四连跌叠加布油暗盘高点95.62、12:03回落90.16与10Y 5.21%"),
    ("布油暗盘94.5/WTI 85.257与美以空袭",
     "布油暗盘高点95.62／12:03电子盘90.16、WTI 87.3／80.64与美以空袭"),
    ("90.33（12-31结算）／93.459（1-2暗盘）",
     "90.33（12-31结算）／95.62（1-2 10:04暗盘高点）→90.16（12:03电子盘）"),
    ("47,264（1-2 08:19，−4.26%）",
     "47,150.16（1-2 11:08 CoinGlass，−4.55%）"),
    ("布油暗盘一度94.5/+超5%、WTI 85.257/+5.24%",
     "布油暗盘10:04一度95.62/+超6%、WTI 87.3/+超8%；12:03电子盘90.16／80.64"),
    ("Kraken 1-2 08:19报47,264/−4.26%；Gemini 06:00报47,784同向",
     "CoinGlass 1-2 11:08报47,150.16/−4.55%；TradingView 11:54报47,232/−3.92%同向"),
    ("93.459（1-2 暗盘）",
     "95.62（1-2 10:04 暗盘高点）→90.16（12:03 电子盘）"),
    ("47,264（1-2 08:19）",
     "47,150.16（1-2 11:08）"),
    ("1-2 暗盘一度 94.5（+超 5%）",
     "1-2 暗盘 10:04 一度 95.62（+超 6%）、12:03 电子盘回落 90.16"),
    ("80.87（12-31结算）／85.257（1-2暗盘）",
     "80.87（12-31结算）／87.3（1-2 10:04暗盘高点）→80.64（12:03电子盘）"),
    ("现货金为休市最后成交价（与 12-31 收官价、COMEX 期货及 RSI UTC 日收序列严格分列）",
     "现货金为休市最后成交价 3,577.03（+50.63/+1.44%，与 12:03 折算参考 3,577.46、12-31 收官价、COMEX 期货及 RSI UTC 日收序列严格分列）"),
]

blob = json.dumps(O, ensure_ascii=False)
for old, new in REPS:
    assert old in blob, f"oracle replacement target missing: {old}"
    blob = blob.replace(old, new)
O = json.loads(blob)
D["oracle"] = O

# ============ 硬断言 ============
assert sorted(D.keys()) == ["cal", "chartData", "edition", "fx", "mag7", "oracle", "quotes", "sections", "special"]
assert len(D["fx"]) == 9 and all(len(row["cells"]) == 9 for row in D["fx"])
for _k, _v in D["chartData"].items():
    assert len(_v["dates"]) == len(_v["values"]) == len(_v["changes"]), _k
for k in ("ai", "tech", "fin", "geo"):
    assert len(D["sections"][k]) == 15, k
assert len(D["mag7"]) == 7
assert len(D["cal"]) >= 15
assert len(D["special"]["cats"]) == 4 and all(len(c["items"]) == 4 for c in D["special"]["cats"])
assert len(D["oracle"]["reports"]) == 3
for r in D["oracle"]["reports"]:
    assert len(r["watch"]) == 4 and all(len(w) == 4 for w in r["watch"])
    assert len(r["probRows"]) == 4 and sum(int(p[1].rstrip("%")) for p in r["probRows"]) == 100
    assert len(r["subs"]) == 3 and all(len(s) == 3 for s in r["subs"])
    for layer in r["layers"]:
        assert set(layer.keys()) == {"name", "desc", "rows"}
        for row in layer["rows"]:
            assert set(row.keys()) == {"sig", "data", "meaning"}

final = json.dumps(D, ensure_ascii=False)
for stale in ("08:45", "94.5", "93.459", "85.257", "47,264", "08:19", "http://"):
    assert stale not in final, f"stale string remains: {stale}"
urls = re.findall(r'https://[^\s"<>]+', final)
assert len(urls) >= 60, len(urls)

DATA.write_text(json.dumps(D, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("OK data.json updated | edition:", D["edition"])
print("sections:", {k: len(v) for k, v in D["sections"].items()}, "mag7:", len(D["mag7"]), "cal:", len(D["cal"]), "urls:", len(urls))
