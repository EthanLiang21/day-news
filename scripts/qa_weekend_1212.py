# -*- coding: utf-8 -*-
"""2026-12-12 周末版三宽 QA（B 机）。
Chrome headless --dump-dom + iframe 包装 + 只读注入探针；探针只读 DOM / cssRules，不点击按钮。
本期断言：日历 19 行（pending 19、soon 17）、67 条齐全、周末主题 night、
周末标识「周末版 · WEEKEND」与 .weekend-notice 可见、黄金上涨绿色、clip-path/q-badge/无竖条保留。
跑完清理临时副本，不改 dist/index.html 本体。
"""
import os, re, json, subprocess, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIST = os.path.join(ROOT, 'dist')
INDEX = os.path.join(DIST, 'index.html')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

qa_page = os.path.join(DIST, 'index-qa.html')
wrapper = os.path.join(DIST, 'qa-wrap.html')

# 从 data.json 动态取当期日历期望值，避免写死上一期数字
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
      var notice=d.querySelector('.weekend-notice');
      var noticeStyle=notice?w.getComputedStyle(notice):null;
      var ribbon=d.querySelector('.ribbon')||d.querySelector('.focus-strip');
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
        weekend:badge.indexOf('周末版')>=0 && badge.indexOf('WEEKEND')>=0,
        meta:txt('.meta'),
        ribbon:n('.focus-strip'),
        notice:n('.weekend-notice'),
        noticeText:notice?notice.textContent.slice(0,40):'',
        noticeBg:noticeStyle?noticeStyle.backgroundImage:'none',
        noticeVBar:noticeStyle?noticeStyle.borderLeftWidth:'none',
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


def dump(url):
    cmd = [CHROME, '--headless=new', '--disable-gpu', '--disable-webgl', '--disable-3d-apis',
           '--allow-file-access-from-files', '--no-first-run', '--no-default-browser-check',
           '--virtual-time-budget=12000', '--window-size=1600,1000', '--dump-dom', url]
    r = subprocess.run(cmd, capture_output=True, timeout=90)
    return r.stdout.decode('utf-8', 'replace')


def main():
    make_qa_page()
    results = []
    try:
        for w in (1440, 820, 390):
            make_wrapper(w)
            dom = dump('file:///' + wrapper.replace('\\', '/'))
            m = re.search(r'QA_RESULT\s+(\{.*?\})|QA_FAIL\s+([^<]*)', dom, re.S)
            if not m:
                results.append({'width': w, 'raw': 'NO_RESULT', 'dom_head': dom[:200]})
                print('[%d] NO_RESULT' % w)
                continue
            if m.group(2):
                results.append({'width': w, 'fail': m.group(2)})
                print('[%d] FAIL %s' % (w, m.group(2)))
                continue
            obj = json.loads(html.unescape(m.group(1)))
            results.append(obj)
            print('[%d] overflow=%d items=%d m7=%d cal=%d pending=%d soon=%d quotes=%d special=%d oracle=%d theme=%s weekend=%s notice=%d errors=%d'
                  % (obj['width'], obj['overflow'], obj['items'], obj['m7'], obj['calRows'], obj['pendingRows'],
                     obj['soonRows'], obj['quotes'], obj['special'], obj['oracle'],
                     obj['theme'], obj['weekend'], obj['notice'], len(obj['errors'])))
            print('    title=%s | badge=%s | gold=%s %s | clip=%s/%s | noticeBg=%s | qbadge=%s/%s'
                  % (obj['title'], obj['badge'], obj['gold'], obj['goldDir'], obj['chipClip'], obj['numClip'],
                     obj['noticeBg'][:34], obj['qbadgeRadius'], obj['qbadgeBg'][:30]))
            for e in obj['errors']:
                print('   ERR', e[:160])

        ok = all(r.get('overflow', 99) <= 1 and r.get('items') == 67 and r.get('m7') == 7
                 and r.get('calRows') == EXP_CAL and r.get('pendingRows') == EXP_PENDING
                 and r.get('soonRows') == EXP_SOON
                 and r.get('quotes') == 3 and r.get('special') == 4 and r.get('oracle') == 3
                 and r.get('weekend') and r.get('theme') and r.get('ribbon') == 1
                 and r.get('notice') == 1 and '周末休市' in r.get('noticeText', '')
                 and 'linear-gradient' in r.get('noticeBg', '')
                 and '14px' in r.get('chipClip', '')
                 and ('12px' in r.get('numClip', '') or '10px' in r.get('numClip', ''))
                 and '999px' in r.get('qbadgeRadius', '')
                 and 'linear-gradient' in r.get('qbadgeBg', '')
                 and 'up' in r.get('goldDir', '') and not r.get('errors')
                 and '12-12' in r.get('title', '') for r in results)
        print('EXPECT cal=%d pending=%d soon=%d' % (EXP_CAL, EXP_PENDING, EXP_SOON))
        print('QA_RESULT', 'PASS' if ok else 'CHECK')
        with open(os.path.join(ROOT, 'shots', 'qa_weekend_1212.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'expect': {'cal': EXP_CAL, 'pending': EXP_PENDING, 'soon': EXP_SOON},
                       'results': results}, f, ensure_ascii=False, indent=2)
    finally:
        for p in (qa_page, wrapper):
            if os.path.exists(p):
                os.remove(p)


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'shots'), exist_ok=True)
    main()
