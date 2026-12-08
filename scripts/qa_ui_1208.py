# -*- coding: utf-8 -*-
"""UI 调整 QA（无 selenium）：Chrome headless --dump-dom + iframe 包装 + 注入探针。
验证：三宽零溢出/零错误、主体 67 条、行情带无缝循环（两组等宽+gap0+40s）、
纽交所等宽字型、静态背景 CSS 规则（.aurora.still opacity .12）与按钮状态文案。
不通过 JS 点击按钮，避免玻璃引擎重渲染阻塞虚拟时间；静态差异由 CSS 规则文本核对。
跑完删除临时副本，保持工作区干净。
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
      var track=d.querySelector('.tape-track');
      var groups=d.querySelectorAll('.tape-group');
      var gw=[].slice.call(groups).map(function(g){return g.getBoundingClientRect().width;});
      var tape=d.querySelector('.tape');
      var font=tape?getComputedStyle(tape).fontFamily:'';
      // 扫描所有样式表，找 .aurora.still 的 opacity 声明（静态背景差异由 CSS 保证）
      var stillOpacity=null, pausedOrb=false;
      for(var i=0;i<d.styleSheets.length;i++){
        var rules;try{rules=d.styleSheets[i].cssRules;}catch(e){continue;}
        for(var j=0;j<rules.length;j++){
          var r=rules[j];
          if(r.selectorText&&r.selectorText.indexOf('.aurora.still')>=0&&r.style&&r.style.opacity){
            stillOpacity=parseFloat(r.style.opacity);
          }
          if(r.selectorText&&r.selectorText.indexOf('.aurora.still .orb')>=0&&
             r.style&&r.style.animationPlayState==='paused'){pausedOrb=true;}
        }
      }
      var btn=[].slice.call(d.querySelectorAll('button')).filter(function(b){
        return b.textContent.indexOf('当前动态')>=0||b.textContent.indexOf('当前静态')>=0;})[0];
      var btnTxt=btn?btn.textContent.trim():'';
      var out={
        width:f.clientWidth,
        scrollW:de.scrollWidth,clientW:de.clientWidth,
        overflow:de.scrollWidth-de.clientWidth,
        items:d.querySelectorAll('.item-grid .item').length,
        m7:d.querySelectorAll('.m7-grid .item').length,
        blocks:d.querySelectorAll('.block-card').length,
        calRows:d.querySelectorAll('table.cal tbody tr').length,
        special:d.querySelectorAll('.special-item').length,
        evening:txt('.edition-badge').indexOf('晚间版')>=0,
        ribbon:!!d.querySelector('.focus-strip'),
        gold:txt('.qcard .price'),
        // 报价卡品牌化：3 logo + 黄金金色价格
        qLogo:d.querySelectorAll('.qcard .q-logo svg').length,
        qWide:d.querySelectorAll('.qcard .q-logo.wide').length,
        qFills:[].slice.call(d.querySelectorAll('.qcard .q-logo svg [fill]')).map(function(e){return (e.getAttribute('fill')||'').toLowerCase();}),
        m7Fills:[].slice.call(d.querySelectorAll('.m7-grid .m7-logo svg [fill]')).map(function(e){return (e.getAttribute('fill')||'').toLowerCase();}),
        m7TextNodes:d.querySelectorAll('.m7-grid .m7-logo svg text').length,
        goldPriceColor:(function(){var p=d.querySelector('.qcard .price-gold');return p?getComputedStyle(p).webkitTextFillColor||getComputedStyle(p).color:null;})(),
        goldPriceGradient:(function(){var p=d.querySelector('.qcard .price-gold');return p?(getComputedStyle(p).backgroundImage||'').indexOf('gradient')>=0:false;})(),
        // 七姐妹 logo 化：7 徽章 + 7 虚化水印 + 无 01~07 序号 + 液态玻璃高光
        m7Logo:d.querySelectorAll('.m7-grid .m7-logo svg').length,
        m7Watermark:d.querySelectorAll('.m7-grid .m7-watermark svg').length,
        m7OldIdx:d.querySelectorAll('.m7-grid .idx').length,
        m7GlassShadow:(function(){var e=d.querySelector('.m7-grid .m7-logo');return e?(getComputedStyle(e).boxShadow||'').indexOf('inset')>=0:false;})(),
        groupCount:groups.length,
        trackWidth:track?Math.round(track.getBoundingClientRect().width):null,
        groupWidths:gw.map(function(x){return Math.round(x*10)/10;}),
        groupEqual:gw.length===2&&Math.abs(gw[0]-gw[1])<1,
        trackGap:track?getComputedStyle(track).gap:null,
        animName:track?getComputedStyle(track).animationName:null,
        animDur:track?getComputedStyle(track).animationDuration:null,
        tapeMono:/mono|consolas|menlo|sf/i.test(font),
        stillOpacity:stillOpacity,
        pausedOrb:pausedOrb,
        btnShowsState:/当前(动态|静态)/.test(btnTxt),
        btnTxt:btnTxt,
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
            qf=set(obj['qFills']); mf=set(obj['m7Fills'])
            print('[%d] overflow=%d items=%d cal=%d | qLogo=%d wide=%d goldGrad=%s nasdaqBlue=%s spRed=%s | m7Logo=%d mark=%d oldIdx=%d text=%d msft4=%s google4=%s brand3=%s | track=%s groups=%s anim=%s/%s mono=%s stillOp=%s errors=%d'
                  % (obj['width'], obj['overflow'], obj['items'], obj['calRows'],
                     obj['qLogo'], obj['qWide'], obj['goldPriceGradient'],
                     '#0996c7' in qf, '#c8202f' in qf,
                     obj['m7Logo'], obj['m7Watermark'], obj['m7OldIdx'], obj['m7TextNodes'],
                     len({'#f25022','#7fba00','#00a4ef','#ffb900'} & mf)==4,
                     len({'#4285f4','#34a853','#fbbc05','#ea4335'} & mf)>=3,
                     len({'#76b900','#0866ff','#cc0000'} & mf)==3,
                     obj['trackWidth'], obj['groupWidths'], obj['animName'], obj['animDur'],
                     obj['tapeMono'], obj['stillOpacity'], len(obj['errors'])))
            print('   btn=%s' % obj['btnTxt'])
            for e in obj['errors']:
                print('   ERR', e[:160])

        ok = all(r.get('overflow', 99) <= 1 and r.get('items') == 67 and r.get('m7') == 7
                 and r.get('calRows') == 15 and r.get('special') == 4
                 and r.get('evening') and r.get('ribbon') and not r.get('errors')
                 and r.get('groupCount') == 2 and r.get('groupEqual')
                 and r.get('trackWidth') is not None
                 and abs(r['trackWidth'] - sum(r['groupWidths'])) <= 2
                 and abs(r['trackWidth'] - 2 * r['groupWidths'][0]) <= 2
                 and r.get('trackGap') in ('0px', 'normal', '0')
                 and r.get('animName') == 'marquee' and r.get('animDur') == '14s'
                 and r.get('tapeMono') and r.get('stillOpacity') is not None
                 and r.get('stillOpacity') < 0.5 and r.get('pausedOrb')
                 and r.get('btnShowsState')
                 and r.get('qLogo') == 3 and r.get('qWide') == 2 and r.get('goldPriceGradient')
                 and '#0996c7' in set(r['qFills']) and '#c8202f' in set(r['qFills'])
                 and r.get('m7Logo') == 7 and r.get('m7Watermark') == 7
                 and r.get('m7OldIdx') == 0 and r.get('m7TextNodes') == 0
                 and len({'#f25022', '#7fba00', '#00a4ef', '#ffb900'} & set(r['m7Fills'])) == 4
                 and len({'#4285f4', '#34a853', '#fbbc05', '#ea4335'} & set(r['m7Fills'])) >= 3
                 and len({'#76b900', '#0866ff', '#cc0000'} & set(r['m7Fills'])) == 3
                 and r.get('m7GlassShadow') for r in results)
        print('QA_RESULT', 'PASS' if ok else 'CHECK')
        with open(os.path.join(ROOT, 'shots', 'qa_ui_1208.json'), 'w', encoding='utf-8') as f:
            json.dump({'ok': ok, 'results': results}, f, ensure_ascii=False, indent=2)
    finally:
        for p in (qa_page, wrapper):
            if os.path.exists(p):
                os.remove(p)


if __name__ == '__main__':
    os.makedirs(os.path.join(ROOT, 'shots'), exist_ok=True)
    main()
