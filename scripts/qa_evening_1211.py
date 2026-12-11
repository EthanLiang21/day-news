# -*- coding: utf-8 -*-
"""12-11 晚间版三宽 QA：Chrome headless --dump-dom + iframe 包装 + 只读注入探针。
适配本期：日历 15 行（pending 6、soon 0），67 条齐全、晚间主题、clip-path 保留，
新增断言 .q-badge 时点胶囊生效。探针只读 DOM / cssRules，不点击按钮，跑完清理临时副本。
"""
import os, re, json, subprocess, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIST = os.path.join(ROOT, 'dist')
INDEX = os.path.join(DIST, 'index.html')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

qa_page = os.path.join(DIST, 'index-qa.html')
wrapper = os.path.join(DIST, 'qa-wrap.html')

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
        evening:badge.indexOf('晚间版')>=0,
        meta:txt('.meta'),
        ribbon:n('.focus-strip'),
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
            print('[%d] overflow=%d items=%d m7=%d cal=%d pending=%d soon=%d quotes=%d special=%d oracle=%s theme=%s evening=%s errors=%d'
                  % (obj['width'], obj['overflow'], obj['items'], obj['m7'], obj['calRows'], obj['pendingRows'],
                     obj['soonRows'], obj['quotes'], obj['special'], obj['oracle'],
                     obj['theme'], obj['evening'], len(obj['errors'])))
            print('    title=%s | badge=%s | gold=%s %s | clip=%s/%s | qbadge=%s/%s'
                  % (obj['title'], obj['badge'], obj['gold'], obj['goldDir'], obj['chipClip'], obj['numClip'],
                     obj['qbadgeRadius'], obj['qbadgeBg'][:40]))
            for e in obj['errors']:
                print('   ERR', e[:160])

        ok = all(r.get('overflow', 99) <= 1 and r.get('items') == 67 and r.get('m7') == 7
                 and r.get('calRows') == 15 and r.get('pendingRows') == 7 and r.get('soonRows') == 0
                 and r.get('quotes') == 3 and r.get('special') == 4 and r.get('oracle') == 3
                 and r.get('evening') and r.get('theme') and r.get('ribbon') == 1
                 and '14px' in r.get('chipClip', '')
                 and ('12px' in r.get('numClip', '') or '10px' in r.get('numClip', ''))
                 and '999px' in r.get('qbadgeRadius', '')
                 and 'linear-gradient' in r.get('qbadgeBg', '')
                 and 'down' in r.get('goldDir', '') and not r.get('errors')
                 and '12-11' in r.get('title', '') for r in results)
        print('QA_RESULT', 'PASS' if ok else 'CHECK')
        with open(os.path.join(ROOT, 'shots', 'qa_evening_1211.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'results': results}, f, ensure_ascii=False, indent=2)
    finally:
        for p in (qa_page, wrapper):
            if os.path.exists(p):
                os.remove(p)


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'shots'), exist_ok=True)
    main()
