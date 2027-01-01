# -*- coding: utf-8 -*-
"""从上期 QA 脚本派生本期 2027-01-01 晚间版三宽 QA 脚本（精确替换 + 新增本期高光线断言）。"""
from pathlib import Path

p = Path(__file__).resolve().parent / "qa_evening_1230.py"
src = p.read_text(encoding="utf-8")
reps = [
    ("2026-12-30（周三）工作日晚间版三宽 QA", "2027-01-01（元旦假期）晚间版三宽 QA"),
    ("'2026-12-30' in r['title']", "'2027-01-01' in r['title']"),
    ("晚间焦点卡顶部渐变高光线、晚间四态等分栅格", "晚间焦点卡顶部渐变高光线、时点条收盘定稿顶部状态高光线、晚间四态等分栅格"),
    ("bodyText.indexOf('行情更新 10:46')>=0 || bodyText.indexOf('生成日期 2026-12-30（北京时间 10:46）')>=0",
     "bodyText.indexOf('行情更新 10:35')>=0 || bodyText.indexOf('生成日期 2026-12-31（北京时间 10:35）')>=0"),
    ("txt('.meta').indexOf('晚间版 · EVENING（工作日）')>=0",
     "txt('.meta').indexOf('晚间版 · EVENING（元旦假期）')>=0"),
    ("(bodyText.indexOf('12-30 盘前分化')>=0 && bodyText.indexOf('谷歌 −1.59%% 居首')>=0)",
     "(bodyText.indexOf('12-31 一涨六跌')>=0 && bodyText.indexOf('特斯拉 +0.63%% 唯一收涨')>=0)"),
    ("bodyText.indexOf('48,721')>=0", "bodyText.indexOf('49,270')>=0"),
    ("txt('.qcard .price').indexOf('3,529.81')>=0", "txt('.qcard .price').indexOf('3,577.76')>=0"),
    ("need('down' in r['goldDir'], 'gold dir=%s (gold fell -0.37%%, should be down/red)' % r['goldDir'])",
     "need('up' in r['goldDir'], 'gold dir=%s (gold rose +1.49%%, should be up/green)' % r['goldDir'])"),
    ("need(r['hasEveningGold'], 'evening gold price 3,529.81 missing')",
     "need(r['hasEveningGold'], 'holiday gold price 3,577.76 missing')"),
    ("need(r['hasBtc'], 'BTC tape value 48,721 missing')",
     "need(r['hasBtc'], 'BTC tape value 49,270 missing')"),
    ("need(r['weekendNotice'] == 0, 'weekend notice=%s (should be 0 on workday evening)' % r['weekendNotice'])",
     "need(r['weekendNotice'] == 0, 'weekend notice=%s (should be 0 on holiday evening)' % r['weekendNotice'])"),
    ("qa_evening_1230.json", "qa_evening_0101.json"),
    ("var cStyle=closed?w.getComputedStyle(closed):null;",
     "var cStyle=closed?w.getComputedStyle(closed):null;\n"
     "      var settledLine=settled?w.getComputedStyle(settled,'::before').backgroundImage:'none';\n"
     "      var closedLine=closed?w.getComputedStyle(closed,'::before').backgroundImage:'none';"),
    ("closedLeft:cStyle?cStyle.borderLeftWidth:'none',",
     "settledLine:settledLine,\n        closedLine:closedLine,\n        closedLeft:cStyle?cStyle.borderLeftWidth:'none',"),
]
for old, new in reps:
    assert src.count(old) >= 1, "MISSING: " + old[:90]
    src = src.replace(old, new, 1)

anchor = "    need('gradient' in r['chipBeforeImage'], 'theme-night focus-chip ::before highlight=%s' % r['chipBeforeImage'])"
assert anchor in src
src = src.replace(anchor, anchor + "\n    need('gradient' in r['settledLine'] and 'gradient' in r['closedLine'], 'session-strip settled/closed top highlight missing: settled=%s closed=%s' % (r['settledLine'], r['closedLine']))", 1)

out = p.parent / "qa_evening_0101.py"
out.write_text(src, encoding="utf-8")
print("OK:", out.name)
