# -*- coding: utf-8 -*-
"""2027-01-02 12:15 周末版（元旦假期·周六）三宽 QA（B 机）。
Chrome headless --dump-dom + iframe 包装 + 只读注入探针；探针只读 DOM / cssRules，不点击按钮。
断言：周末徽章、theme-night、title 2027-01-02 周末版、时点条 5 胶囊（含 .ss-focus）、
美股 .settled 与 A/H .closed 静态对勾、行情带 8 枚 em.closed、67 条齐全、
晚间焦点卡顶部渐变高光线、时点条收盘定稿顶部状态高光线、周末休市条顶部状态高光线、周末午间增量四列等分栅格 .weekend-delta（1440 四列 / 820 两列 / 390 单列）与顶部状态高光线、晚间四态条由 label 门控隐藏、
A 机 12-29/12-30 五项修订与主轴优先四列保护（.legend 仅一处、.oracle-tbl fixed、.reopen-grid 四格、七姐妹股价催化标签、
特辑来源可点击链接）、无左侧竖条、周末休市条 1 枚、日历行数/pending/soon 从 data.json 动态读取。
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
      var settledLine=settled?w.getComputedStyle(settled,'::before').backgroundImage:'none';
      var closedLine=closed?w.getComputedStyle(closed,'::before').backgroundImage:'none';
      var tapeClosed=d.querySelector('.tape-item em.closed');
      var tc0=tapeClosed?w.getComputedStyle(tapeClosed,'::before'):null;
      var chipBefore=chip?w.getComputedStyle(chip,'::before'):null;
      var ev=d.querySelector('.cal-status-strip.evening-status');
      var evStyle=ev?w.getComputedStyle(ev):null;
      var evPills=ev?ev.querySelectorAll('.css-pill').length:0;
      var evCols=evStyle?evStyle.gridTemplateColumns.split(' ').length:0;
      var evDone=ev?ev.querySelector('.css-pill.done'):null;
      var evWait=ev?ev.querySelector('.css-pill.wait'):null;
      var evDoneLine=evDone?w.getComputedStyle(evDone,'::before').backgroundImage:'none';
      var wd=d.querySelector('.cal-status-strip.weekend-delta');
      var wdStyle=wd?w.getComputedStyle(wd):null;
      var wdCols=wdStyle?wdStyle.gridTemplateColumns.split(' ').length:0;
      var wdDone=wd?wd.querySelector('.css-pill.done'):null;
      var wdWait=wd?wd.querySelector('.css-pill.wait'):null;
      var wdDoneLine=wdDone?w.getComputedStyle(wdDone,'::before').backgroundImage:'none';
      var wdWaitLine=wdWait?w.getComputedStyle(wdWait,'::before').backgroundImage:'none';
      var evWaitLine=evWait?w.getComputedStyle(evWait,'::before').backgroundImage:'none';
      var wnEl=d.querySelector('.weekend-notice');
      var wnLine=wnEl?w.getComputedStyle(wnEl,'::before').backgroundImage:'none';
      var wnTxt=wnEl?wnEl.querySelector('.wn-txt'):null;
      var wnTxtGrow=wnTxt?w.getComputedStyle(wnTxt).flexGrow:'0';
      var oracleTbl=d.querySelector('.oracle-tbl');
      var otStyle=oracleTbl?w.getComputedStyle(oracleTbl):null;
      var reopen=d.querySelector('.reopen-grid');
      var rgStyle=reopen?w.getComputedStyle(reopen):null;
      var mainEl=d.querySelector('main');
      var legendAfterMarket=mainEl?mainEl.querySelectorAll(':scope > .legend').length:0;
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
      var bodyText=d.body.innerText||'';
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
        specialLinks:n('.special-item a[href^="https://"]'),
        oracle:n('.oracle-report'),
        theme:n('html.theme-night')>0,
        badge:badge,
        weekendBadge:badge.indexOf('周末版')>=0 && badge.indexOf('WEEKEND')>=0,
        meta:txt('.meta'),
        metaWeekend:txt('.meta').indexOf('周末版 · WEEKEND（元旦假期·周六）')>=0,
        oldVersionResidue:(bodyText.indexOf('早间版 · MORNING')>=0 || bodyText.indexOf('行情更新 08:45')>=0 || bodyText.indexOf('晚间版 · EVENING（元旦假期·周末）')>=0),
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
        settledLine:settledLine,
        closedLine:closedLine,
        closedLeft:cStyle?cStyle.borderLeftWidth:'none',
        closedRight:cStyle?cStyle.borderRightWidth:'none',
        stripLeft:strip?w.getComputedStyle(strip).borderLeftWidth:'none',
        stripRight:strip?w.getComputedStyle(strip).borderRightWidth:'none',
        calStatus:n('.cal-status-strip'),
        calStatusPills:n('.cal-status-strip .css-pill'),
        eveningStatus:n('.cal-status-strip.evening-status'),
        eveningStatusPills:evPills,
        eveningCols:evCols,
        weekendDelta:n('.cal-status-strip.weekend-delta'),
        weekendDeltaPills:wd?wd.querySelectorAll('.css-pill').length:0,
        weekendDeltaCols:wdCols,
        wdDoneLine:wdDoneLine,
        wdWaitLine:wdWaitLine,
        evDoneLine:evDoneLine,
        evWaitLine:evWaitLine,
        wnLine:wnLine,
        wnTxtGrow:wnTxtGrow,
        m7Wind:(bodyText.indexOf('12-31 一涨六跌')>=0 && bodyText.indexOf('特斯拉 +0.63%% 唯一收涨')>=0),
        weekendNotice:n('.weekend-notice'),
        gold:txt('.qcard .price'),
        goldDir:(d.querySelector('.qcard .chg')||{className:''}).className,
        qbSettled:n('.qcard .q-badge.settled'),
        qbLive:n('.qcard .q-badge.live'),
        qbSettledContent:qbSettledContent,
        qbLiveContent:qbLiveContent,
        hasBtc:(bodyText.indexOf('47,150')>=0),
        hasGoldChg:(bodyText.indexOf('+1.44%%')>=0),
        hasEveningGold:(txt('.qcard .price').indexOf('3,577.03')>=0),
        legendAfterMarket:legendAfterMarket,
        oracleLayout:otStyle?otStyle.tableLayout:'none',
        reopenCells:reopen?reopen.querySelectorAll('.reopen-cell').length:0,
        reopenCols:rgStyle?rgStyle.gridTemplateColumns.split(' ').length:0,
        m7Catalyst:(bodyText.indexOf('股价催化')>=0),
        chipClip:chip?w.getComputedStyle(chip).clipPath:'none',
        chipBeforeImage:chipBefore?chipBefore.backgroundImage:'none',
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
    w = r['width']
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
    need(r['special'] == 4 and r['specialLinks'] >= 4, 'special=%s links=%s (active tab cards)' % (r['special'], r['specialLinks']))
    need(r['oracle'] == 3, 'oracle=%s' % r['oracle'])
    need(r['theme'], 'theme-night missing')
    need(r['weekendBadge'], 'badge=%s' % r['badge'])
    need(r['metaWeekend'], 'meta version=%s' % r['meta'][:60])
    need(not r['oldVersionResidue'], 'old version residue found')
    need('2027-01-02' in r['title'] and '周末版' in r['title'], 'title=%s' % r['title'])
    need(r['tapeItems'] == 16, 'tapeItems=%s' % r['tapeItems'])
    need(r['tapeClosed'] == 8, 'tape em.closed=%s (expect 8)' % r['tapeClosed'])
    need('✓' in r['tapeClosedContent'], 'tape closed content=%s' % r['tapeClosedContent'])
    need('999px' in r['tapeClosedRadius'] or '50%' in r['tapeClosedRadius'], 'tape closed radius=%s' % r['tapeClosedRadius'])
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
    need(r['calStatus'] == 7 and r['calStatusPills'] == 23, 'calStatus=%s pills=%s' % (r['calStatus'], r['calStatusPills']))
    need(r['eveningStatus'] == 0, 'evening-status should be hidden on weekend label, got %s' % r['eveningStatus'])
    need(r['weekendDelta'] == 1 and r['weekendDeltaPills'] == 4, 'weekend-delta=%s pills=%s' % (r['weekendDelta'], r['weekendDeltaPills']))
    exp_cols = 4 if w >= 1000 else (2 if w >= 500 else 1)
    need(r['weekendDeltaCols'] == exp_cols, 'weekend-delta grid cols=%s exp=%s at iframe %s' % (r['weekendDeltaCols'], exp_cols, w))
    need('gradient' in r['wdDoneLine'] and 'gradient' in r['wdWaitLine'], 'weekend-delta pill top highlight missing: done=%s wait=%s' % (r['wdDoneLine'], r['wdWaitLine']))
    need(r['m7Wind'], 'm7 wind strip missing')
    need(r['weekendNotice'] == 1, 'weekend notice=%s (should be 1 on holiday weekend evening)' % r['weekendNotice'])
    need('gradient' in r['chipClip'] or 'inset' in r['chipClip'], 'clip-path chip=%s' % r['chipClip'])
    need('inset' in r['numClip'], 'clip-path num=%s' % r['numClip'])
    need('gradient' in r['chipBeforeImage'], 'theme-night focus-chip ::before highlight=%s' % r['chipBeforeImage'])
    need('gradient' in r['settledLine'] and 'gradient' in r['closedLine'], 'session-strip settled/closed top highlight missing: settled=%s closed=%s' % (r['settledLine'], r['closedLine']))
    need('gradient' in r['wnLine'], 'weekend-notice top highlight missing: %s' % r['wnLine'])
    need(float(r['wnTxtGrow']) >= 1, 'weekend-notice wn-txt flexGrow=%s (expect >=1)' % r['wnTxtGrow'])
    need('gradient' in r['qbadgeBg'], 'qbadge gradient=%s' % r['qbadgeBg'])
    need('999px' in r['qbadgeRadius'], 'qbadge radius=%s' % r['qbadgeRadius'])
    need(r['qbadgeLeft'] == r['qbadgeRight'], 'qbadge side border %s vs %s (no left bar)' % (r['qbadgeLeft'], r['qbadgeRight']))
    need(r['qbSettled'] == 2 and r['qbLive'] == 1, 'q-badge settled=%s live=%s' % (r['qbSettled'], r['qbLive']))
    need('✓' in r['qbSettledContent'], 'qbadge settled content=%s' % r['qbSettledContent'])
    need(r['qbLiveContent'] not in ('none', 'normal'), 'qbadge live content=%s' % r['qbLiveContent'])
    need('up' in r['goldDir'], 'gold dir=%s (gold rose +1.44%%, should be up/green)' % r['goldDir'])
    need(r['hasEveningGold'], 'holiday gold price 3,577.03 missing')
    need(r['hasBtc'], 'BTC tape value 47,150 missing')
    need(r['hasGoldChg'], 'gold chg +1.44% missing')
    need(r['legendAfterMarket'] == 1, 'A machine unified legend count=%s (expect 1)' % r['legendAfterMarket'])
    need(r['oracleLayout'] == 'fixed', 'oracle-tbl layout=%s (expect fixed)' % r['oracleLayout'])
    exp_reopen = 4 if w >= 1000 else 1
    need(r['reopenCells'] == 4 and r['reopenCols'] == exp_reopen, 'reopen-grid cells=%s cols=%s exp=%s' % (r['reopenCells'], r['reopenCols'], exp_reopen))
    need(r['m7Catalyst'], 'm7 股价催化 label missing')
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
            print('WIDTH %d(client %d) overflow=%d hidden=%d items=%d m7=%d cal=%d(pending %d/soon %d) strips=%d pills=%d wdCols=%d tapeClosed=%d qbSettled=%d qbLive=%d goldDir=%s errors=%d FAIL=%d'
                  % (width, r['width'], r['overflow'], len(r['hiddenOverflow']), r['items'], r['m7'], r['calRows'], r['pendingRows'], r['soonRows'],
                     r['calStatus'], r['calStatusPills'], r['weekendDeltaCols'], r['tapeClosed'], r['qbSettled'], r['qbLive'], r['goldDir'], len(r['errors']), len(fails)))
            for f in fails:
                print('   FAIL:', f)
        ok = all(not r['fails'] for r in results)
        with open(os.path.join(ROOT, 'shots', 'qa_weekend_0102_1215.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'expect': {'cal': EXP_CAL, 'pending': EXP_PENDING, 'soon': EXP_SOON}, 'results': results}, f, ensure_ascii=False, indent=2)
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
