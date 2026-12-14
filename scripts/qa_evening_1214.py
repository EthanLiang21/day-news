# -*- coding: utf-8 -*-
"""2026-12-14（周一）工作日晚间版三宽 QA（B 机）。
Chrome headless --dump-dom + iframe 包装 + 只读注入探针；探针只读 DOM / cssRules，不点击按钮。
断言：晚间徽章「晚间版 · EVENING」、theme-night、title 12-14 晚间版、
session-strip 4 胶囊含 2 枚 .settled 静态对勾（本期可见优化）、无周末提示条、
日历行数/pending/soon 从 data.json 动态读取；67 条齐全、黄金下跌红色、clip-path/q-badge/无左侧竖条保留。
跑完清理临时副本，不改 dist/index.html 本体。
"""
import os, re, json, subprocess, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIST = os.path.join(ROOT, 'dist')
INDEX = os.path.join(DIST, 'index.html')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

qa_page = os.path.join(DIST, 'index-qa.html')
wrapper = os.path.join(DIST, 'qa-wrap.html')

d = json.load(open(os.path.join(ROOT, 'src', 'data.json'), encoding='utf-8'))
EXP_CAL = len(d['cal'])
EXP_PENDING = sum(1 for c in d['cal'] if c.get('pending'))
EXP_SOON = sum(1 for c in d['cal'] if c.get('pending') and '即将公布' in c['name'])

INJECT = """<script>
window.__qaErrors=[];
window.addEventListener('error',function(e){window.__qaErrors.push(String(e.message||e.error));});
window.addEventListener('unhandledrejection',function(e){window.__qaErrors.push('rejection:'+String(e.reason));});
var _ce=console.error;console.error=function(){window.__qaErrors.push('console:'+[].slice.call(arguments).join(' '));_ce.apply(console,arguments);};
</script>"""


def make_qa_page():
    with open(INDEX, encoding='utf-8') as f:
        s = f.read()
    with open(qa_page, 'w', encoding='utf-8') as f:
        f.write(s.replace('<head>', '<head>' + INJECT, 1))


def make_wrapper(width):
    doc = """<!doctype html><html><head><meta charset="utf-8"></head><body style="margin:0">
<iframe id="f" src="index-qa.html" style="width:%dpx;height:900px;border:0"></iframe>
<pre id="qa-result">PENDING</pre>
<script>
var f=document.getElementById('f');
f.onload=function(){
  setTimeout(function(){
    try{
      var d=f.contentDocument,w=f.contentWindow,de=d.documentElement;
      function txt(sel){var e=d.querySelector(sel);return e?e.textContent.trim():'';}
      function n(sel){return d.querySelectorAll(sel).length;}
      var badge=txt('.edition-badge');
      var chip=d.querySelector('.focus-chip'),num=d.querySelector('.block-num');
      var qbadge=d.querySelector('.qcard .q-badge');
      var qbStyle=qbadge?w.getComputedStyle(qbadge):null;
      var strip=d.querySelector('.session-strip');
      var settled=d.querySelectorAll('.session-strip .ss-pill.settled');
      var s0=settled[0]?w.getComputedStyle(settled[0],'::after'):null;
      var out={
        width:f.clientWidth,
        title:d.title,
        scrollW:de.scrollWidth,clientW:de.clientWidth,
        overflow:de.scrollWidth-de.clientWidth,
        items:n('.item-grid .item'),
        m7:n('.m7-grid .item'),
        blocks:n('.block-card'),
        calRows:n('table.cal tbody tr'),
        pendingRows:n('table.cal tbody tr.pending'),
        soonRows:n('table.cal tbody tr.soon'),
        quotes:n('.qcard'),
        special:n('.special-item'),
        oracle:n('.oracle-report'),
        theme:n('html.theme-night')>0,
        badge:badge,
        evening:badge.indexOf('晚间版')>=0 && badge.indexOf('EVENING')>=0,
        meta:txt('.meta'),
        ribbon:n('.focus-strip'),
        sessionPills:n('.session-strip .ss-pill'),
        settled:n('.session-strip .ss-pill.settled'),
        settledContent:s0?s0.content:'none',
        settledRadius:s0?s0.borderRadius:'none',
        stripLeft:strip?w.getComputedStyle(strip).borderLeftWidth:'none',
        stripRight:strip?w.getComputedStyle(strip).borderRightWidth:'none',
        weekendNotice:n('.weekend-notice'),
        gold:txt('.qcard .price'),
        goldDir:(d.querySelector('.qcard .chg')||{className:''}).className,
        chipClip:chip?w.getComputedStyle(chip).clipPath:'none',
        numClip:num?w.getComputedStyle(num).clipPath:'none',
        qbadgeBg:qbStyle?qbStyle.backgroundImage:'none',
        qbadgeRadius:qbStyle?qbStyle.borderRadius:'none',
        hasVBar:qbStyle?qbStyle.borderLeftWidth:'none',
        errors:(w.__qaErrors||[]).slice(0,5)
      };
      document.getElementById('qa-result').textContent='QA_RESULT '+JSON.stringify(out);
    }catch(e){document.getElementById('qa-result').textContent='QA_FAIL '+String(e);}
  },1800);
};
</script></body></html>""" % width
    with open(wrapper, 'w', encoding='utf-8') as f:
        f.write(doc)


def run(width):
    make_wrapper(width)
    cmd = [CHROME, '--headless', '--disable-gpu', '--disable-webgl', '--disable-3d-apis',
           '--allow-file-access-from-files', '--virtual-time-budget=12000',
           '--window-size=1600,1000', '--dump-dom',
           'file:///' + wrapper.replace('\\', '/')]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=90)
    m = re.search(r'QA_RESULT (\{.*?\})|QA_FAIL (.+?)</pre>', p.stdout, re.S)
    if not m:
        raise RuntimeError('no QA result at width %d: %s' % (width, p.stdout[-800:]))
    if m.group(2):
        raise RuntimeError('QA_FAIL at width %d: %s' % (width, m.group(2)))
    return json.loads(html.unescape(m.group(1)))


def check(r):
    fails = []
    def need(cond, msg):
        if not cond:
            fails.append(msg)
    need(r['overflow'] == 0, 'overflow=%s' % r['overflow'])
    need(not r['errors'], 'errors=%s' % r['errors'])
    need(r['items'] == 67, 'items=%s' % r['items'])
    need(r['m7'] == 7, 'm7=%s' % r['m7'])
    need(r['blocks'] >= 8, 'blocks=%s' % r['blocks'])
    need(r['calRows'] == EXP_CAL, 'cal=%s exp=%s' % (r['calRows'], EXP_CAL))
    need(r['pendingRows'] == EXP_PENDING, 'pending=%s exp=%s' % (r['pendingRows'], EXP_PENDING))
    need(r['soonRows'] == EXP_SOON, 'soon=%s exp=%s' % (r['soonRows'], EXP_SOON))
    need(r['quotes'] == 3, 'quotes=%s' % r['quotes'])
    need(r['special'] == 4, 'special=%s' % r['special'])
    need(r['oracle'] == 3, 'oracle=%s' % r['oracle'])
    need(r['theme'], 'theme-night missing')
    need(r['evening'], 'badge=%s' % r['badge'])
    need('2026-12-14' in r['title'] and '晚间版' in r['title'], 'title=%s' % r['title'])
    need(r['sessionPills'] == 4, 'sessionPills=%s' % r['sessionPills'])
    need(r['settled'] == 2, 'settled=%s' % r['settled'])
    need('✓' in r['settledContent'], 'settled content=%s' % r['settledContent'])
    need('50%' in r['settledRadius'], 'settled radius=%s' % r['settledRadius'])
    need(r['stripLeft'] == r['stripRight'], 'strip side border %s vs %s' % (r['stripLeft'], r['stripRight']))
    need(r['weekendNotice'] == 0, 'weekend notice=%s (should be 0 on workday evening)' % r['weekendNotice'])
    need('gradient' in r['chipClip'] or 'inset' in r['chipClip'], 'clip-path chip=%s' % r['chipClip'])
    need('inset' in r['numClip'], 'clip-path num=%s' % r['numClip'])
    need('gradient' in r['qbadgeBg'], 'qbadge gradient=%s' % r['qbadgeBg'])
    need('999px' in r['qbadgeRadius'], 'qbadge radius=%s' % r['qbadgeRadius'])
    need('down' in r['goldDir'], 'gold dir=%s (gold fell, should be red/down)' % r['goldDir'])
    return fails


def main():
    make_qa_page()
    results = []
    try:
        for width in (1440, 820, 390):
            r = run(width)
            fails = check(r)
            r['fails'] = fails
            results.append(r)
            print('WIDTH %d overflow=%d items=%d m7=%d cal=%d(pending %d/soon %d) quotes=%d special=%d oracle=%d pills=%d settled=%d goldDir=%s errors=%d FAIL=%d'
                  % (width, r['overflow'], r['items'], r['m7'], r['calRows'], r['pendingRows'], r['soonRows'],
                     r['quotes'], r['special'], r['oracle'], r['sessionPills'], r['settled'], r['goldDir'], len(r['errors']), len(fails)))
            for f in fails:
                print('   FAIL:', f)
        ok = all(not r['fails'] for r in results)
        with open(os.path.join(ROOT, 'shots', 'qa_evening_1214.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'expect': {'cal': EXP_CAL, 'pending': EXP_PENDING, 'soon': EXP_SOON},
                       'build': {'js': 'index-jjmqh7RJ.js', 'css': 'index-DqgfYNvZ.css'},
                       'results': results}, f, ensure_ascii=False, indent=2)
        print('EXP cal=%d pending=%d soon=%d' % (EXP_CAL, EXP_PENDING, EXP_SOON))
        print('QA_RESULT:', 'PASS' if ok else 'FAIL')
        if not ok:
            raise SystemExit(1)
    finally:
        for p in (qa_page, wrapper):
            if os.path.exists(p):
                os.remove(p)


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'shots'), exist_ok=True)
    main()
