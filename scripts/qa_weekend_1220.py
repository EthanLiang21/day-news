# -*- coding: utf-8 -*-
"""2026-12-20 周日版（周末 DAY 2）三宽 QA（B 机）。
Chrome headless --dump-dom + iframe 包装 + 只读注入探针；探针只读 DOM / cssRules，不点击按钮。
断言：三宽零溢出/零脚本错误、67 条齐全、日历从 data.json 动态取值、周末标识与提示条可见、
周日续更 DAY 2 胶囊、下周一恢复交易 wn-next 胶囊、五胶囊时点条（focus/settled/closed 不回退）、
行情带 8 对勾、黄金下跌红（现货金口径修正）。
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
      var strip=d.querySelector('.session-strip');
      var settled=d.querySelector('.session-strip .ss-pill.settled');
      var closed=d.querySelector('.session-strip .ss-pill.closed');
      var s0=settled?w.getComputedStyle(settled,'::after'):null;
      var c0=closed?w.getComputedStyle(closed,'::after'):null;
      var cStyle=closed?w.getComputedStyle(closed):null;
      var notice=d.querySelector('.weekend-notice');
      var noticeStyle=notice?w.getComputedStyle(notice):null;
      var day=d.querySelector('.weekend-notice .wn-day');
      var dayStyle=day?w.getComputedStyle(day):null;
      var next=d.querySelector('.weekend-notice .wn-next');
      var nextStyle=next?w.getComputedStyle(next):null;
      function clipped(e){
        for(var p=e.parentElement;p&&p!==de;p=p.parentElement){
          var ox=w.getComputedStyle(p).overflowX;
          if(ox==='auto'||ox==='hidden'||ox==='scroll'||ox==='clip')return true;
        }
        return false;
      }
      var hidden=[];
      var all=de.querySelectorAll('body *');
      for(var i=0;i<all.length;i++){
        var e=all[i],r=e.getBoundingClientRect();
        if(r.width===0||r.height===0)continue;
        if(e.closest('.tape'))continue;
        if((r.right>de.clientWidth+2||r.left<-2)&&!clipped(e)){
          hidden.push((e.tagName||'').toLowerCase()+'.'+(e.className&&e.className.toString?e.className.toString().split(' ').join('.') : '')+'@'+Math.round(r.left)+'-'+Math.round(r.right));
          if(hidden.length>=6)break;
        }
      }
      var out={
        width:f.clientWidth,
        title:d.title,
        scrollW:de.scrollWidth,clientW:de.clientWidth,
        overflow:de.scrollWidth-de.clientWidth,
        hiddenOverflow:hidden,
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
        metaWeekend:txt('.meta').indexOf('周末版（休市）')>=0,
        ribbon:n('.focus-strip'),
        tapeItems:n('.tape-item'),
        tapeClosed:n('.tape-item em.closed'),
        sessionPills:n('.session-strip .ss-pill'),
        focusPills:n('.session-strip .ss-pill.ss-focus'),
        settled:n('.session-strip .ss-pill.settled'),
        settledContent:s0?s0.content:'none',
        settledRadius:s0?s0.borderRadius:'none',
        closed:n('.session-strip .ss-pill.closed'),
        closedContent:c0?c0.content:'none',
        closedRadius:c0?c0.borderRadius:'none',
        closedLeft:cStyle?cStyle.borderLeftWidth:'none',
        closedRight:cStyle?cStyle.borderRightWidth:'none',
        stripLeft:strip?w.getComputedStyle(strip).borderLeftWidth:'none',
        notice:n('.weekend-notice'),
        noticeText:notice?notice.textContent.slice(0,60):'',
        noticeBg:noticeStyle?noticeStyle.backgroundImage:'none',
        noticeLeft:noticeStyle?noticeStyle.borderLeftWidth:'none',
        noticeRight:noticeStyle?noticeStyle.borderRightWidth:'none',
        day:n('.weekend-notice .wn-day'),
        dayText:day?day.textContent.trim():'',
        dayBg:dayStyle?dayStyle.backgroundImage:'none',
        dayRadius:dayStyle?dayStyle.borderRadius:'none',
        dayLeft:dayStyle?dayStyle.borderLeftWidth:'none',
        dayRight:dayStyle?dayStyle.borderRightWidth:'none',
        next:n('.weekend-notice .wn-next'),
        nextText:next?next.textContent.trim():'',
        nextBg:nextStyle?nextStyle.backgroundImage:'none',
        nextRadius:nextStyle?nextStyle.borderRadius:'none',
        nextLeft:nextStyle?nextStyle.borderLeftWidth:'none',
        nextRight:nextStyle?nextStyle.borderRightWidth:'none',
        gold:txt('.qcard .price'),
        goldDir:(d.querySelector('.qcard .chg')||{className:''}).className,
        chipClip:chip?w.getComputedStyle(chip).clipPath:'none',
        numClip:num?w.getComputedStyle(num).clipPath:'none',
        qbadgeBg:qbStyle?qbStyle.backgroundImage:'none',
        qbadgeRadius:qbStyle?qbStyle.borderRadius:'none',
        qbadgeLeft:qbStyle?qbStyle.borderLeftWidth:'none',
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
    m = re.search(r'QA_RESULT (\{.*\})\s*</pre>|QA_FAIL (.+?)</pre>', p.stdout, re.S)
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
    need(not r['hiddenOverflow'], 'hiddenOverflow=%s' % r['hiddenOverflow'])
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
    need(r['weekend'], 'badge=%s' % r['badge'])
    need(r['metaWeekend'], 'meta=%s' % r['meta'])
    need('2026-12-20' in r['title'], 'title=%s' % r['title'])
    need(r['notice'] == 1 and '周末休市' in r['noticeText'], 'weekend notice=%s' % r['notice'])
    need(r['noticeLeft'] == r['noticeRight'], 'notice side border %s vs %s' % (r['noticeLeft'], r['noticeRight']))
    need(r['day'] == 1 and '周日续更' in r['dayText'] and 'DAY 2' in r['dayText'], 'wn-day=%s %s' % (r['day'], r['dayText']))
    need('gradient' in r['dayBg'], 'wn-day gradient=%s' % r['dayBg'])
    need('999px' in r['dayRadius'], 'wn-day radius=%s' % r['dayRadius'])
    need(r['dayLeft'] == r['dayRight'], 'wn-day side border %s vs %s' % (r['dayLeft'], r['dayRight']))
    need(r['next'] == 1 and '12-21' in r['nextText'] and '恢复交易' in r['nextText'], 'wn-next=%s %s' % (r['next'], r['nextText']))
    need('gradient' in r['nextBg'], 'wn-next gradient=%s' % r['nextBg'])
    need('999px' in r['nextRadius'], 'wn-next radius=%s' % r['nextRadius'])
    need(r['nextLeft'] == r['nextRight'], 'wn-next side border %s vs %s' % (r['nextLeft'], r['nextRight']))
    need(r['tapeItems'] == 16, 'tapeItems=%s' % r['tapeItems'])
    need(r['tapeClosed'] == 8, 'tapeClosed=%s' % r['tapeClosed'])
    need(r['sessionPills'] == 5 and r['focusPills'] == 1, 'session pills=%s focus=%s' % (r['sessionPills'], r['focusPills']))
    need(r['settled'] >= 1 and '✓' in r['settledContent'], 'settled=%s content=%s' % (r['settled'], r['settledContent']))
    need(r['closed'] >= 1 and '✓' in r['closedContent'], 'closed=%s content=%s' % (r['closed'], r['closedContent']))
    need(r['closedLeft'] == r['closedRight'], 'closed side border %s vs %s' % (r['closedLeft'], r['closedRight']))
    need('gradient' in r['chipClip'] or 'inset' in r['chipClip'], 'clip-path chip=%s' % r['chipClip'])
    need('inset' in r['numClip'], 'clip-path num=%s' % r['numClip'])
    need('gradient' in r['qbadgeBg'], 'qbadge gradient=%s' % r['qbadgeBg'])
    need('999px' in r['qbadgeRadius'], 'qbadge radius=%s' % r['qbadgeRadius'])
    need('down' in r['goldDir'], 'gold dir=%s' % r['goldDir'])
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
            print('WIDTH %d overflow=%d hidden=%d items=%d m7=%d cal=%d(pending %d/soon %d) quotes=%d special=%d oracle=%d day=%s next=%s closedBadges=%d errors=%d FAIL=%d'
                  % (width, r['overflow'], len(r['hiddenOverflow']), r['items'], r['m7'], r['calRows'], r['pendingRows'], r['soonRows'],
                     r['quotes'], r['special'], r['oracle'], r['dayText'], r['nextText'], r['tapeClosed'], len(r['errors']), len(fails)))
            for f in fails:
                print('   FAIL:', f)
        ok = all(not r['fails'] for r in results)
        with open(os.path.join(ROOT, 'shots', 'qa_weekend_1220.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'expect': {'cal': EXP_CAL, 'pending': EXP_PENDING, 'soon': EXP_SOON},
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
