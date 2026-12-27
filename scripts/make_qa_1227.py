# -*- coding: utf-8 -*-
"""由 12-26 QA 模板生成 12-27 周日版 QA 脚本（精确替换断言）。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
s = (ROOT / 'qa_weekend_1226.py').read_text(encoding='utf-8')
REP = [
    ('2026-12-26（周六）周末版三宽 QA', '2026-12-27（周日）周末版 DAY 2 三宽 QA'),
    ('本期新增「周末双口径对照条」', '本期新增「周日增量三组进展」纯 CSS 胶囊条并保留「周末双口径对照条」'),
    ("'05:57:40 · 3,634.34'", "'00:44:39 UTC · 3,636.99'"),
    ("        gold:txt('.qcard .price'),",
     "        day2Strip:(d.body.innerText||'').indexOf('周日增量')>=0 && (d.body.innerText||'').indexOf('Qwen Code 0.32.0 · 优必选第 5000 台下线')>=0,\n        gold:txt('.qcard .price'),"),
    ("need(r['calStatus'] >= 8 and r['calStatusPills'] >= 25,",
     "need(r['calStatus'] >= 9 and r['calStatusPills'] >= 29,"),
    ("need('周六版 · DAY 1' in r['wnDay'],", "need('周日续更 · DAY 2' in r['wnDay'],"),
    ("need(r['dualStrip'], '周末双口径对照条 missing')",
     "need(r['dualStrip'], '周末双口径对照条 missing')\n    need(r['day2Strip'], '周日增量三组进展条 missing')"),
    ("need(r['gold'] == '3,634.34'", "need(r['gold'] == '3,636.99'"),
    ("need(r['hasBtc'], 'BTC tape value 49,450 missing')", "need(r['hasBtc'], 'BTC tape value 49,280 missing')"),
    ("'2026-12-26' in r['title']", "'2026-12-27' in r['title']"),
    ("'49,450'", "'49,280'"),
    ('qa_weekend_1226.json', 'qa_weekend_1227.json'),
    ("'build': {'js': 'index-CyumGoi0.js', 'css': 'index-FbClusLn.css', 'data': 'report-data-DC0-wQgY.js'}",
     "'build': {'js': 'index-C1JE7bpD.js', 'css': 'index-FbClusLn.css', 'data': 'report-data-DufGiugB.js'}"),
]
for old, new in REP:
    assert old in s, old
    s = s.replace(old, new)
(ROOT / 'qa_weekend_1227.py').write_text(s, encoding='utf-8')
print('OK qa_weekend_1227.py generated')
