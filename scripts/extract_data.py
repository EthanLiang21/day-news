# -*- coding: utf-8 -*-
"""从 12-07 日报 HTML 提取结构化数据为 JSON，供 React App 消费。
保留原文 HTML（含链接/粗体），React 用 dangerouslySetInnerHTML 渲染，零文字改动。"""
import io, re, json, os
from html import unescape

SRC = r'C:/Users/Administrator/WorkBuddy/automation-2026-11-20-13-38-24/每日重点资讯与行情日报_2026-12-07.html'
OUT = r'C:/Users/Administrator/WorkBuddy/automation-2026-11-20-13-38-24/daily-report-react/src/data.json'

s = io.open(SRC, encoding='utf-8').read()

def inner_html(td):
    """取 <td>...</td> 内部 HTML，去掉首尾空白。"""
    return td.strip()

def strip_tags(html):
    return unescape(re.sub(r'<[^>]+>', '', html)).strip()

# ---- 1. 资讯板块（AI/科技/金融/地缘）：按 h2 id 分段，提取 item ----
SECTIONS = [
    ('ai', 'AI 板块', 'ai'),
    ('tech', '科技板块', 'tech'),
    ('fin', '金融与市场', 'fin'),
    ('geo', '国际地缘政治', 'geo'),
]

def parse_items(seg):
    items = []
    for m in re.finditer(r'<div class="item">(.*?)</div>\s*(?=<div class="item">|<h2|<!--|</section>|$)', seg, re.S):
        block = m.group(1)
        hm = re.search(r'<span class="idx">(\d+)</span>\s*<h4>(.*?)</h4>', block, re.S)
        if not hm:
            continue
        idx = hm.group(1)
        title_html = hm.group(2).strip()
        tage = re.search(r'<span class="tag[^"]*">(.*?)</span>', title_html)
        tag = strip_tags(tage.group(1)) if tage else ''
        title_clean = re.sub(r'<span class="tag[^"]*">.*?</span>', '', title_html).strip()
        rows = {}
        for rm in re.finditer(r'<tr><th>(.*?)</th><td>(.*?)</td></tr>', block, re.S):
            key = strip_tags(rm.group(1))
            rows[key] = rm.group(2).strip()
        items.append({
            'idx': idx,
            'title': title_clean,
            'tag': tag,
            'summary': rows.get('事件摘要', ''),
            'why': rows.get('关注原因', ''),
            'impact': rows.get('潜在影响', ''),
            'source': rows.get('来源与发布时间', ''),
        })
    return items

result = {'sections': {}, 'quotes': [], 'fx': [], 'cal': [], 'mag7': []}

for anchor, name, key in SECTIONS:
    start = s.find('id="%s"' % anchor)
    if start < 0:
        print('WARN missing section', anchor); continue
    # 到下一个 h2.sec 为止
    nxt = s.find('<h2 class="sec', start + 10)
    seg = s[start:nxt if nxt > 0 else len(s)]
    items = parse_items(seg)
    result['sections'][key] = items
    print('section %-6s -> %d items' % (key, len(items)))

# ---- 2. 报价卡 ----
for m in re.finditer(r'<div class="qcard[^"]*"[^>]*>(.*?)</div>\s*(?=<div class="qcard"|</div>)', s, re.S):
    block = m.group(1)
    nm = re.search(r'<div class="name">(.*?)</div>', block, re.S)
    pm = re.search(r'<div class="price[^"]*">(.*?)</div>', block, re.S)
    cm = re.search(r'<div class="chg[^"]*">(.*?)</div>', block, re.S)
    tm = re.search(r'<div class="tm">(.*?)</div>', block, re.S)
    if nm and pm:
        result['quotes'].append({
            'name': nm.group(1).strip(), 'price': strip_tags(pm.group(1)),
            'chg': strip_tags(cm.group(1)) if cm else '', 'note': tm.group(1).strip() if tm else ''
        })
print('quotes ->', len(result['quotes']))

# ---- 3. 图表数据：从 v7 脚本的 DATA 对象字面量宽松解析 ----
# 实际形如 var DATA={sp:{dates:[...],values:[...],labels:[...]},...}，用 JS 执行取值最稳
import subprocess, tempfile
dm = re.search(r'var\s+DATA\s*=\s*(\{.*?\});\s*\n', s, re.S)
if dm:
    raw = dm.group(1)
    try:
        # 给无引号的键加引号，转成合法 JSON
        fixed = re.sub(r'([{,]\s*)([A-Za-z_$][\w$]*)\s*:', r'\1"\2":', raw)
        result['chartData'] = json.loads(fixed)
        print('chartData keys ->', list(result['chartData'].keys()))
    except Exception as e:
        print('WARN chartData parse', e, '| raw head:', raw[:80])

# ---- 3b. 汇率矩阵 8x8 ----
fxm = re.search(r'<table class="fxmatrix">(.*?)</table>', s, re.S)
if fxm:
    for tr in re.finditer(r'<tr[^>]*>(.*?)</tr>', fxm.group(1), re.S):
        head = '<th' in tr.group(0)
        cells = re.findall(r'<(?:th|td)[^>]*>(.*?)</(?:th|td)>', tr.group(1), re.S)
        cells = [strip_tags(c) for c in cells]
        result['fx'].append({'head': head, 'cells': cells})
print('fx rows ->', len(result['fx']))

# ---- 4. 经济日历表格 ----
cal_seg_start = s.find('id="cal"')
cal_seg = s[cal_seg_start:]
ct = re.search(r'<table class="cal">(.*?)</table>', cal_seg, re.S)
if ct:
    for tr in re.finditer(r'<tr[^>]*>(.*?)</tr>', ct.group(1), re.S):
        tds = re.findall(r'<td[^>]*>(.*?)</td>', tr.group(1), re.S)
        if len(tds) >= 8:
            result['cal'].append({
                'name': tds[0], 'time': tds[1], 'prev': tds[2], 'expect': tds[3],
                'actual': tds[4], 'note': tds[5], 'impact': tds[6], 'source': tds[7],
                'pending': 'pending' in tr.group(0)
            })
print('cal ->', len(result['cal']))

# ---- 5. 七姐妹：<div class="m7"> 内的 .item，字段为 最新行情/重要动态/解读/来源与时间 ----
m7_start = s.find('id="m7"'); m7_end = s.find('id="cal"')
m7_seg = s[m7_start:m7_end]
m7_seg = m7_seg[m7_seg.find('<div class="m7">'):]
for m in re.finditer(r'<div class="item">(.*?)</div>\s*(?=<div class="item">|</div>|<!--|$)', m7_seg, re.S):
    block = m.group(1)
    hm = re.search(r'<span class="idx">(\d+)</span>\s*<h4>(.*?)</h4>', block, re.S)
    if not hm: continue
    rows = {}
    for rm in re.finditer(r'<tr><th>(.*?)</th><td>(.*?)</td></tr>', block, re.S):
        rows[strip_tags(rm.group(1))] = rm.group(2).strip()
    result['mag7'].append({
        'idx': hm.group(1), 'title': hm.group(2).strip(),
        'quote': rows.get('最新行情', ''), 'news': rows.get('重要动态', ''),
        'read': rows.get('解读', ''), 'source': rows.get('来源与时间', ''),
    })
print('mag7 ->', len(result['mag7']))

io.open(OUT, 'w', encoding='utf-8').write(json.dumps(result, ensure_ascii=False, indent=1))
print('WROTE', OUT, os.path.getsize(OUT), 'bytes')
