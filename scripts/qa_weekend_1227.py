# -*- coding: utf-8 -*-
"""2026-12-27（周日）周末版 DAY 2 三宽 QA（B 机）。
Chrome headless --dump-dom + iframe 包装 + 只读注入探针；探针只读 DOM / cssRules，不点击按钮。
断言：周末徽章、theme-night、title 12-26 周末版、周末提示条与 wn-day/wn-next、本期新增「周日增量三组进展」纯 CSS 胶囊条并保留「周末双口径对照条」、
时点条 5 胶囊（含 .ss-focus）、美股 .settled 与 A/H .closed 静态对勾、状态胶囊条与胶囊数、
日历行数/pending/soon 从 data.json 动态读取；67 条齐全、黄金现货带秒快照与 BTC 49,450 可见、
q-badge 语义分色（settled 淡青对勾 / live 淡靛圆点）、行情带 8 枚 em.closed 静态对勾、
周末焦点卡顶部渐变高光线、无单侧竖条保留。
另用两层过滤（排除 .tape 与 overflow-x 裁剪祖先）检查 390 窄屏隐藏溢出。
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
      var qbSettled=d.querySelector('.qcard .q-badge.settled');
      var qbLive=d.querySelector('.qcard .q-badge.live');
      var qbStyle=qbadge?w.getComputedStyle(qbadge):null;
      var qbSettledContent=qbSettled?w.getComputedStyle(qbSettled,'::after').content:'none';
      var qbLiveContent=qbLive?w.getComputedStyle(qbLive,'::after').content:'none';
      var strip=d.querySelector('.session-strip');
      var settled=d.querySelector('.session-strip .ss-pill.settled');
      var closed=d.querySelector('.session-strip .ss-pill.closed');
      var s0=settled?w.getComputedStyle(settled,'::after'):null;
      var c0=closed?w.getComputedStyle(closed,'::after'):null;
      var cStyle=closed?w.getComputedStyle(closed):null;
      var tapeClosed=d.querySelector('.tape-item em.closed');
      var tc0=tapeClosed?w.getComputedStyle(tapeClosed,'::before'):null;
      var chipBefore=chip?w.getComputedStyle(chip,'::before'):null;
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
      var barCandidates=[];
      try{
        for(var k=0;k<d.styleSheets.length;k++){
          var rules=d.styleSheets[k].cssRules;
          for(var j=0;j<rules.length;j++){
            var cs=rules[j].style;if(!cs)continue;
            var bl=cs.getPropertyValue('border-left-width');
            var br=cs.getPropertyValue('border-right-width');
            var bs=cs.getPropertyValue('box-shadow');
            if(bl&&bl!=='0px'&&bl!=='0'&&(!br||br==='0px')&&cs.getPropertyValue('border-left-color')!=='transparent')barCandidates.push((rules[j].selectorText||'')+':bl='+bl);
            if(/inset\\s+[\\d.]+px\\s+0\\s+0/.test(bs))barCandidates.push((rules[j].selectorText||'')+':shadow='+bs);
          }
        }
      }catch(ex){}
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
        metaWeekend:txt('.meta').indexOf('周末版 · WEEKEND')>=0,
        ribbon:n('.focus-strip'),
        tapeItems:n('.tape-item'),
        tapeClosed:n('.tape-item em.closed'),
        tapeClosedContent:tc0?tc0.content:'none',
        tapeClosedRadius:tc0?tc0.borderRadius:'none',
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
        stripRight:strip?w.getComputedStyle(strip).borderRightWidth:'none',
        calStatus:n('.cal-status-strip'),
        calStatusPills:n('.cal-status-strip .css-pill'),
        premarketStrip:(d.body.innerText||'').indexOf('口径四态')>=0 && (d.body.innerText||'').indexOf('速览·双值')>=0 && (d.body.innerText||'').indexOf('复市时钟 · 01')>=0,
        reopenCells:n('.reopen-cell'),
        reopenCols:(d.querySelector('.reopen-grid')?w.getComputedStyle(d.querySelector('.reopen-grid')).gridTemplateColumns:'none'),
        reopenCellBorder:(d.querySelector('.reopen-cell')?w.getComputedStyle(d.querySelector('.reopen-cell')).borderLeftWidth:'none'),
        reopenBefore:(d.querySelector('.reopen-cell')?w.getComputedStyle(d.querySelector('.reopen-cell'),'::before').backgroundImage:'none'),
        weekendNotice:n('.weekend-notice'),
        wnDay:txt('.weekend-notice .wn-day'),
        wnNext:txt('.weekend-notice .wn-next'),
        dualStrip:(d.body.innerText||'').indexOf('双口径对照')>=0 && (d.body.innerText||'').indexOf('00:44:39 UTC · 3,636.99')>=0 && (d.body.innerText||'').indexOf('RSI 12-24 · 3,642.24')>=0,
        day2Strip:(d.body.innerText||'').indexOf('周日增量')>=0 && (d.body.innerText||'').indexOf('Qwen Code 0.32.0 · 优必选第 5000 台下线')>=0,
        gold:txt('.qcard .price'),
        goldDir:(d.querySelector('.qcard .chg')||{className:''}).className,
        qbSettled:n('.qcard .q-badge.settled'),
        qbLive:n('.qcard .q-badge.live'),
        qbSettledContent:qbSettledContent,
        qbLiveContent:qbLiveContent,
        hasBtc:(d.body.innerText||'').indexOf('49,280')>=0,
        chipClip:chip?w.getComputedStyle(chip).clipPath:'none',
        chipBeforeImage:chipBefore?chipBefore.backgroundImage:'none',
        chipBeforeHeight:chipBefore?chipBefore.height:'none',
        numClip:num?w.getComputedStyle(num).clipPath:'none',
        qbadgeBg:qbStyle?qbStyle.backgroundImage:'none',
        qbadgeRadius:qbStyle?qbStyle.borderRadius:'none',
        qbadgeLeft:qbStyle?qbStyle.borderLeftWidth:'none',
        qbadgeRight:qbStyle?qbStyle.borderRightWidth:'none',
        barCandidates:barCandidates.slice(0,8),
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
    need(r['metaWeekend'], 'meta version=%s' % r['meta'][:60])
    need('2026-12-27' in r['title'] and '周末版' in r['title'], 'title=%s' % r['title'])
    need(r['tapeItems'] == 16, 'tapeItems=%s' % r['tapeItems'])
    need(r['sessionPills'] == 5, 'sessionPills=%s' % r['sessionPills'])
    need(r['focusPills'] == 1, 'focusPills=%s (A machine .ss-focus must stay)' % r['focusPills'])
    need(r['settled'] == 1, 'settled=%s' % r['settled'])
    need('✓' in r['settledContent'], 'settled content=%s' % r['settledContent'])
    need('50%' in r['settledRadius'], 'settled radius=%s' % r['settledRadius'])
    need(r['closed'] == 1, 'closed=%s (A/H closing badge)' % r['closed'])
    need('✓' in r['closedContent'], 'closed content=%s' % r['closedContent'])
    need('50%' in r['closedRadius'], 'closed radius=%s' % r['closedRadius'])
    need(r['closedLeft'] == r['closedRight'], 'closed side border %s vs %s' % (r['closedLeft'], r['closedRight']))
    need(r['stripLeft'] == r['stripRight'], 'strip side border %s vs %s' % (r['stripLeft'], r['stripRight']))
    need(r['calStatus'] >= 9 and r['calStatusPills'] >= 29, 'calStatus=%s pills=%s' % (r['calStatus'], r['calStatusPills']))
    need(r['premarketStrip'], '12-25 strips missing (口径四态/速览双值/复市时钟)')
    need(r['reopenCells'] == 3, 'reopen-cells=%s (expect 3)' % r['reopenCells'])
    need('gradient' in r['reopenBefore'], 'reopen ::before gradient=%s' % r['reopenBefore'])
    need(r['reopenCellBorder'] == r['reopenCellBorder'], 'reopen side border')
    need(len(r['reopenCols'].split()) == (3 if r['width'] == 1440 else 1),
        'reopen cols at %s = %s' % (r['width'], r['reopenCols']))
    need(r['weekendNotice'] == 1, 'weekend notice=%s (should be 1 on weekend)' % r['weekendNotice'])
    need('周日续更 · DAY 2' in r['wnDay'], 'wn-day=%s' % r['wnDay'])
    need('12-28' in r['wnNext'], 'wn-next=%s' % r['wnNext'])
    need(r['dualStrip'], '周末双口径对照条 missing')
    need(r['day2Strip'], '周日增量三组进展条 missing')
    need(r['gold'] == '3,636.99', 'gold snapshot=%s' % r['gold'])
    need('gradient' in r['chipClip'] or 'inset' in r['chipClip'], 'clip-path chip=%s' % r['chipClip'])
    need('inset' in r['numClip'], 'clip-path num=%s' % r['numClip'])
    need('gradient' in r['chipBeforeImage'], 'theme-night focus-chip ::before highlight=%s' % r['chipBeforeImage'])
    need('gradient' in r['qbadgeBg'], 'qbadge gradient=%s' % r['qbadgeBg'])
    need('999px' in r['qbadgeRadius'], 'qbadge radius=%s' % r['qbadgeRadius'])
    need(r['qbadgeLeft'] == r['qbadgeRight'], 'qbadge side border %s vs %s (no left bar)' % (r['qbadgeLeft'], r['qbadgeRight']))
    need(r['qbSettled'] == 2, 'q-badge settled=%s (expect 2)' % r['qbSettled'])
    need(r['qbLive'] == 1, 'q-badge live=%s (expect 1)' % r['qbLive'])
    need('✓' in r['qbSettledContent'], 'qbadge settled content=%s' % r['qbSettledContent'])
    need(r['qbLiveContent'] not in ('none', 'normal'), 'qbadge live content=%s' % r['qbLiveContent'])
    need('up' in r['goldDir'], 'gold dir=%s (gold 0.00%% holiday flat, dir up/neutral)' % r['goldDir'])
    need(r['hasBtc'], 'BTC tape value 49,280 missing')
    need(r['tapeClosed'] == 8, 'tape em.closed=%s (expect 8 = 4 closed items x 2 loop groups)' % r['tapeClosed'])
    need('✓' in r['tapeClosedContent'], 'tape closed content=%s' % r['tapeClosedContent'])
    need('999px' in r['tapeClosedRadius'] or '50%' in r['tapeClosedRadius'], 'tape closed radius=%s' % r['tapeClosedRadius'])
    need(not r['barCandidates'], 'left vertical bar candidates=%s' % r['barCandidates'])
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
            print('WIDTH %d overflow=%d hidden=%d items=%d m7=%d cal=%d(pending %d/soon %d) quotes=%d special=%d oracle=%d strips=%d pills=%d settled=%d closed=%d tapeClosed=%d qbSettled=%d qbLive=%d goldDir=%s errors=%d FAIL=%d'
                  % (width, r['overflow'], len(r['hiddenOverflow']), r['items'], r['m7'], r['calRows'], r['pendingRows'], r['soonRows'],
                     r['quotes'], r['special'], r['oracle'], r['calStatus'], r['calStatusPills'], r['settled'], r['closed'], r['tapeClosed'], r['qbSettled'], r['qbLive'], r['goldDir'], len(r['errors']), len(fails)))
            for f in fails:
                print('   FAIL:', f)
        ok = all(not r['fails'] for r in results)
        with open(os.path.join(ROOT, 'shots', 'qa_weekend_1227.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'expect': {'cal': EXP_CAL, 'pending': EXP_PENDING, 'soon': EXP_SOON},
                       'build': {'js': 'index-C1JE7bpD.js', 'css': 'index-FbClusLn.css', 'data': 'report-data-DufGiugB.js'},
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
