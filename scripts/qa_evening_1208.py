# -*- coding: utf-8 -*-
"""无 selenium 三宽 QA：Chrome headless --dump-dom + iframe 包装 + 注入探针。
依据项目 MEMORY.md：iframe 固定宽度规避 390 视口被钳到 485px；加 --disable-webgl --disable-3d-apis 防崩溃。
跑完还原 dist/index.html 并清理临时副本，保持工作区干净。
"""
import os, re, json, subprocess, shutil, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DIST = os.path.join(ROOT, 'dist')
INDEX = os.path.join(DIST, 'index.html')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

qa_page = os.path.join(DIST, 'index-qa.html')
wrapper = os.path.join(DIST, 'qa-wrap.html')
sticky_page = os.path.join(DIST, 'index-sticky.html')

INJECT = """<script>
window.__qaErrors=[];
window.addEventListener('error',function(e){window.__qaErrors.push(String(e.message||e.error));});
window.addEventListener('unhandledrejection',function(e){window.__qaErrors.push('rejection:'+String(e.reason));});
var _ce=console.error;console.error=function(){window.__qaErrors.push('console:'+[].slice.call(arguments).join(' '));_ce.apply(console,arguments);};
</script>"""

STICKY_INJECT = """<script>
window.addEventListener('load',function(){
  setTimeout(function(){
    window.scrollTo({top:1400,behavior:'instant'});
    setTimeout(function(){
      var nav=document.querySelector('.topnav');
      var page=document.querySelector('.page');
      var pre=document.createElement('pre');pre.id='sticky-result';
      pre.textContent='STICKY_RESULT '+JSON.stringify({
        scrollY:window.scrollY,
        navTop:nav?Math.round(nav.getBoundingClientRect().top):null,
        stickyWorks:nav?Math.abs(nav.getBoundingClientRect().top)<2:false,
        pageOverflow:page?getComputedStyle(page).overflow:null
      });
      document.body.appendChild(pre);
    },600);
  },400);
});
</script>"""


def make_qa_page():
    with open(INDEX, encoding='utf-8') as f:
        s = f.read()
    with open(qa_page, 'w', encoding='utf-8') as f:
        f.write(s.replace('<head>', '<head>' + INJECT, 1))
    with open(sticky_page, 'w', encoding='utf-8') as f:
        f.write(s.replace('<head>', '<head>' + INJECT + STICKY_INJECT, 1))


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
      var out={
        width:f.clientWidth,
        scrollW:de.scrollWidth,clientW:de.clientWidth,
        overflow:de.scrollWidth-de.clientWidth,
        items:d.querySelectorAll('.item-grid .item').length,
        m7:d.querySelectorAll('.m7-grid .item').length,
        blocks:d.querySelectorAll('.block-card').length,
        calRows:d.querySelectorAll('table.cal tbody tr').length,
        quotes:d.querySelectorAll('.qcard').length,
        special:d.querySelectorAll('.special-item').length,
        evening:txt('.edition-badge').indexOf('晚间版')>=0,
        ribbon:!!d.querySelector('.focus-strip'),
        gold:txt('.qcard .price'),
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
            print('[%d] overflow=%d items=%d m7=%d blocks=%d cal=%d special=%d evening=%s ribbon=%s gold=%s errors=%d'
                  % (obj['width'], obj['overflow'], obj['items'], obj['m7'], obj['blocks'], obj['calRows'],
                     obj['special'], obj['evening'], obj['ribbon'], obj['gold'], len(obj['errors'])))
            for e in obj['errors']:
                print('   ERR', e[:160])

        sticky_dom = dump('file:///' + sticky_page.replace('\\', '/'))
        sm = re.search(r'STICKY_RESULT\s+(\{.*?\})', sticky_dom, re.S)
        sticky = json.loads(html.unescape(sm.group(1))) if sm else {'raw': 'NO_RESULT'}
        print('STICKY', json.dumps(sticky, ensure_ascii=False))

        ok = all(r.get('overflow', 99) <= 1 and r.get('items') == 67 and r.get('m7') == 7
                 and r.get('calRows') == 15 and r.get('special') == 4
                 and r.get('evening') and r.get('ribbon') and not r.get('errors') for r in results)
        ok = ok and sticky.get('stickyWorks') and sticky.get('pageOverflow') == 'visible'
        print('QA_RESULT', 'PASS' if ok else 'CHECK')
        with open(os.path.join(ROOT, 'shots', 'qa_evening_1208.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'results': results, 'sticky': sticky}, f, ensure_ascii=False, indent=2)
    finally:
        for p in (qa_page, wrapper, sticky_page):
            if os.path.exists(p):
                os.remove(p)


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'shots'), exist_ok=True)
    main()
