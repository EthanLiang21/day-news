# -*- coding: utf-8 -*-
"""从上期 QA 派生本期 2027-01-02 晚间版（元旦假期·周末）三宽 QA 脚本。"""
from pathlib import Path

src = (Path(__file__).resolve().parent / "qa_evening_0101.py").read_text(encoding="utf-8")
reps = [
    ("2027-01-01（元旦假期）晚间版三宽 QA", "2027-01-02（元旦假期·周末）晚间版三宽 QA"),
    ("'2027-01-01' in r['title']", "'2027-01-02' in r['title']"),
    ("晚间焦点卡顶部渐变高光线、时点条收盘定稿顶部状态高光线、晚间四态等分栅格",
     "晚间焦点卡顶部渐变高光线、时点条收盘定稿顶部状态高光线、周末休市条顶部状态高光线、晚间四态等分栅格"),
    ("bodyText.indexOf('行情更新 10:35')>=0 || bodyText.indexOf('生成日期 2026-12-31（北京时间 10:35）')>=0",
     "bodyText.indexOf('行情更新 15:30')>=0 || bodyText.indexOf('生成日期 2027-01-01（北京时间 15:30）')>=0"),
    ("txt('.meta').indexOf('晚间版 · EVENING（元旦假期）')>=0",
     "txt('.meta').indexOf('晚间版 · EVENING（元旦假期·周末）')>=0"),
    ("bodyText.indexOf('49,270')>=0", "bodyText.indexOf('47,264')>=0"),
    ("txt('.qcard .price').indexOf('3,577.76')>=0", "txt('.qcard .price').indexOf('3,577.03')>=0"),
    ("need('up' in r['goldDir'], 'gold dir=%s (gold rose +1.49%%, should be up/green)' % r['goldDir'])",
     "need('up' in r['goldDir'], 'gold dir=%s (gold rose +1.47%%, should be up/green)' % r['goldDir'])"),
    ("need(r['hasEveningGold'], 'holiday gold price 3,577.76 missing')",
     "need(r['hasEveningGold'], 'holiday gold price 3,577.03 missing')"),
    ("need(r['hasBtc'], 'BTC tape value 49,270 missing')",
     "need(r['hasBtc'], 'BTC tape value 47,264 missing')"),
    ("need(r['weekendNotice'] == 0, 'weekend notice=%s (should be 0 on holiday evening)' % r['weekendNotice'])",
     "need(r['weekendNotice'] == 1, 'weekend notice=%s (should be 1 on holiday weekend evening)' % r['weekendNotice'])"),
    ("need(r['calStatus'] == 6 and r['calStatusPills'] == 19, 'calStatus=%s pills=%s' % (r['calStatus'], r['calStatusPills']))",
     "need(r['calStatus'] == 8 and r['calStatusPills'] == 27, 'calStatus=%s pills=%s' % (r['calStatus'], r['calStatusPills']))"),
    ("qa_evening_0101.json", "qa_evening_0102.json"),
    ("var evWaitLine=evWait?w.getComputedStyle(evWait,'::before').backgroundImage:'none';",
     "var evWaitLine=evWait?w.getComputedStyle(evWait,'::before').backgroundImage:'none';\n"
     "      var wnEl=d.querySelector('.weekend-notice');\n"
     "      var wnLine=wnEl?w.getComputedStyle(wnEl,'::before').backgroundImage:'none';\n"
     "      var wnTxt=wnEl?wnEl.querySelector('.wn-txt'):null;\n"
     "      var wnTxtGrow=wnTxt?w.getComputedStyle(wnTxt).flexGrow:'0';"),
    ("evWaitLine:evWaitLine,", "evWaitLine:evWaitLine,\n        wnLine:wnLine,\n        wnTxtGrow:wnTxtGrow,"),
]
for old, new in reps:
    assert src.count(old) >= 1, "MISSING: " + old[:100]
    src = src.replace(old, new, 1)

anchor = "    need('gradient' in r['settledLine'] and 'gradient' in r['closedLine'], 'session-strip settled/closed top highlight missing: settled=%s closed=%s' % (r['settledLine'], r['closedLine']))"
assert anchor in src
src = src.replace(anchor, anchor + "\n    need('gradient' in r['wnLine'], 'weekend-notice top highlight missing: %s' % r['wnLine'])\n    need(float(r['wnTxtGrow']) >= 1, 'weekend-notice wn-txt flexGrow=%s (expect >=1)' % r['wnTxtGrow'])", 1)

out = Path(__file__).resolve().parent / "qa_evening_0102.py"
out.write_text(src, encoding="utf-8")
print("OK:", out.name)
