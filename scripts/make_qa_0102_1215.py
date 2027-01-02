# -*- coding: utf-8 -*-
"""由 qa_evening_0102.py 派生 2027-01-02 12:15 周末版三宽 QA 脚本。"""
from pathlib import Path
src = Path("scripts/qa_evening_0102.py").read_text(encoding="utf-8")

reps = [
    ('"""2027-01-02（元旦假期·周末）晚间版三宽 QA（B 机）。',
     '"""2027-01-02 12:15 周末版（元旦假期·周六）三宽 QA（B 机）。'),
    ("断言：晚间徽章、theme-night、title 12-29 晚间版",
     "断言：周末徽章、theme-night、title 2027-01-02 周末版"),
    ("晚间四态等分栅格（1440 四列 / 820 两列 / 390 单列）与本期顶部状态高光线、",
     "周末午间增量四列等分栅格 .weekend-delta（1440 四列 / 820 两列 / 390 单列）与顶部状态高光线、晚间四态条由 label 门控隐藏、"),
    ("无左侧竖条、无周末提示条", "无左侧竖条、周末休市条 1 枚"),
    ("var evDoneLine=evDone?w.getComputedStyle(evDone,'::before').backgroundImage:'none';",
     "var evDoneLine=evDone?w.getComputedStyle(evDone,'::before').backgroundImage:'none';\n      var wd=d.querySelector('.cal-status-strip.weekend-delta');\n      var wdStyle=wd?w.getComputedStyle(wd):null;\n      var wdCols=wdStyle?wdStyle.gridTemplateColumns.split(' ').length:0;\n      var wdDone=wd?wd.querySelector('.css-pill.done'):null;\n      var wdWait=wd?wd.querySelector('.css-pill.wait'):null;\n      var wdDoneLine=wdDone?w.getComputedStyle(wdDone,'::before').backgroundImage:'none';\n      var wdWaitLine=wdWait?w.getComputedStyle(wdWait,'::before').backgroundImage:'none';"),
    ("evening:badge.indexOf('晚间版')>=0 && badge.indexOf('EVENING')>=0,",
     "weekendBadge:badge.indexOf('周末版')>=0 && badge.indexOf('WEEKEND')>=0,"),
    ("metaEvening:txt('.meta').indexOf('晚间版 · EVENING（元旦假期·周末）')>=0,",
     "metaWeekend:txt('.meta').indexOf('周末版 · WEEKEND（元旦假期·周六）')>=0,"),
    ("morningResidue:(bodyText.indexOf('早间版 · MORNING')>=0 || bodyText.indexOf('行情更新 15:30')>=0 || bodyText.indexOf('生成日期 2027-01-01（北京时间 15:30）')>=0),",
     "oldVersionResidue:(bodyText.indexOf('早间版 · MORNING')>=0 || bodyText.indexOf('行情更新 08:45')>=0 || bodyText.indexOf('晚间版 · EVENING（元旦假期·周末）')>=0),"),
    ("eveningCols:evCols,",
     "eveningCols:evCols,\n        weekendDelta:n('.cal-status-strip.weekend-delta'),\n        weekendDeltaPills:wd?wd.querySelectorAll('.css-pill').length:0,\n        weekendDeltaCols:wdCols,\n        wdDoneLine:wdDoneLine,\n        wdWaitLine:wdWaitLine,"),
    ("hasBtc:(bodyText.indexOf('47,264')>=0),",
     "hasBtc:(bodyText.indexOf('47,150')>=0),\n        hasGoldChg:(bodyText.indexOf('+1.44%%')>=0),"),
    ("need(r['evening'], 'badge=%s' % r['badge'])",
     "need(r['weekendBadge'], 'badge=%s' % r['badge'])"),
    ("need(r['metaEvening'], 'meta version=%s' % r['meta'][:60])",
     "need(r['metaWeekend'], 'meta version=%s' % r['meta'][:60])"),
    ("need(not r['morningResidue'], 'morning version residue found')",
     "need(not r['oldVersionResidue'], 'old version residue found')"),
    ("need('2027-01-02' in r['title'] and '晚间版' in r['title'], 'title=%s' % r['title'])",
     "need('2027-01-02' in r['title'] and '周末版' in r['title'], 'title=%s' % r['title'])"),
    ("need(r['calStatus'] == 8 and r['calStatusPills'] == 27, 'calStatus=%s pills=%s' % (r['calStatus'], r['calStatusPills']))",
     "need(r['calStatus'] == 7 and r['calStatusPills'] == 23, 'calStatus=%s pills=%s' % (r['calStatus'], r['calStatusPills']))"),
    ("""    need(r['eveningStatus'] == 1 and r['eveningStatusPills'] == 4, 'evening-status=%s pills=%s' % (r['eveningStatus'], r['eveningStatusPills']))
    exp_cols = 4 if w >= 1000 else (2 if w >= 500 else 1)
    need(r['eveningCols'] == exp_cols, 'evening grid cols=%s exp=%s at iframe %s' % (r['eveningCols'], exp_cols, w))
    need('gradient' in r['evDoneLine'] and 'gradient' in r['evWaitLine'], 'evening-status pill top highlight missing: done=%s wait=%s' % (r['evDoneLine'], r['evWaitLine']))""",
     """    need(r['eveningStatus'] == 0, 'evening-status should be hidden on weekend label, got %s' % r['eveningStatus'])
    need(r['weekendDelta'] == 1 and r['weekendDeltaPills'] == 4, 'weekend-delta=%s pills=%s' % (r['weekendDelta'], r['weekendDeltaPills']))
    exp_cols = 4 if w >= 1000 else (2 if w >= 500 else 1)
    need(r['weekendDeltaCols'] == exp_cols, 'weekend-delta grid cols=%s exp=%s at iframe %s' % (r['weekendDeltaCols'], exp_cols, w))
    need('gradient' in r['wdDoneLine'] and 'gradient' in r['wdWaitLine'], 'weekend-delta pill top highlight missing: done=%s wait=%s' % (r['wdDoneLine'], r['wdWaitLine']))"""),
    ("need('up' in r['goldDir'], 'gold dir=%s (gold rose +1.47%%, should be up/green)' % r['goldDir'])",
     "need('up' in r['goldDir'], 'gold dir=%s (gold rose +1.44%%, should be up/green)' % r['goldDir'])"),
    ("need(r['hasBtc'], 'BTC tape value 47,264 missing')",
     "need(r['hasBtc'], 'BTC tape value 47,150 missing')\n    need(r['hasGoldChg'], 'gold chg +1.44% missing')"),
    ("'shots', 'qa_evening_0102.json'", "'shots', 'qa_weekend_0102_1215.json'"),
    ("evCols=%d tapeClosed=%d", "wdCols=%d tapeClosed=%d"),
    ("r['eveningCols'], r['tapeClosed']", "r['weekendDeltaCols'], r['tapeClosed']"),
]
for a, b in reps:
    assert a in src, a[:70]
    src = src.replace(a, b, 1)
Path("scripts/qa_weekend_0102_1215.py").write_text(src, encoding="utf-8")
print("OK generated qa_weekend_0102_1215.py")
