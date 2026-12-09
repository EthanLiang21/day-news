# -*- coding: utf-8 -*-
"""针对性核验晚间主题：focus 三卡差异化配色、色条、月星天体、徽章文案均在真实文档读取。"""
import os, re, subprocess, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
INDEX = os.path.join(ROOT, 'dist', 'index.html')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
OUT = os.path.join(ROOT, 'dist', 'accent-qa.html')

SCR = """<script>
window.addEventListener('load',function(){setTimeout(function(){
 var d=document;var cs=getComputedStyle(d.documentElement);
 var chips=[].slice.call(d.querySelectorAll('.focus-chip'));
 var before=chips.length?getComputedStyle(chips[0],'::before'):null;
 var badge=d.querySelector('.edition-badge');
 var out={theme:[].slice.call(d.documentElement.classList).join(','),
  focusAccent:cs.getPropertyValue('--focus-accent').trim(),
  c1:cs.getPropertyValue('--focus-c1').trim(),
  c2:cs.getPropertyValue('--focus-c2').trim(),
  c3:cs.getPropertyValue('--focus-c3').trim(),
  /* 【漏色根治 QA】焦点卡色条并入 background 第一层；::before 已空，改测首层渐变是否三卡互异 */
  chipBeforeContent:before?before.content:null,
  chipBgs:chips.map(function(c){return getComputedStyle(c).backgroundImage}),
  /* 【漏色根治 v2 QA】backdrop-filter 合成层下必须靠 clip-path 强制裁切色条，断言两处半径同步 */
  chipClip:(chips[0]?getComputedStyle(chips[0]).clipPath:null),
  numClip:(function(){var e=d.querySelector('.block-num');return e?getComputedStyle(e).clipPath:null})(),
  tagColors:chips.map(function(c){var t=c.querySelector('.focus-tag');return t?getComputedStyle(t).color:null}),
  moon:d.querySelectorAll('.celestial-moon').length,
  stars:d.querySelectorAll('.star').length,
  badge:badge?badge.textContent.trim():'',
  calBadge:(d.querySelector('#cal .badge-cn')||{}).textContent,
  calLayout:(function(){var t=d.querySelector('table.cal');return t?getComputedStyle(t).tableLayout:null})(),
  actualAlign:(function(){var t=d.querySelector('table.cal td:nth-child(5)');return t?getComputedStyle(t).textAlign:null})(),
  probPill:(function(){var p=d.querySelector('.oracle-prob td.oprob>span');return p?getComputedStyle(p).borderRadius:null})(),
  /* 【二次玻璃 QA】数量 pill/序号方块的 backdrop-filter、面板模糊、科技底纹光晕均需实际渲染 */
  calBadgeGlass:(function(){var e=d.querySelector('#cal .badge-cn');return e?getComputedStyle(e).backdropFilter:null})(),
  calBadgeText:(function(){var e=d.querySelector('#cal .badge-cn');return e?e.textContent.trim():null})(),
  blockNumGlass:(function(){var e=d.querySelector('.block-num');return e?getComputedStyle(e).backdropFilter:null})(),
  panelBlur:(function(){var e=d.querySelector('.css-panel');return e?getComputedStyle(e).backdropFilter:null})(),
  panelHighlights:(function(){var e=d.querySelector('.css-panel');var s=e?getComputedStyle(e).boxShadow:'';return (s.match(/inset/g)||[]).length})(),
  bodyRadials:(function(){var s=getComputedStyle(d.body).backgroundImage;return (s.match(/radial-gradient/g)||[]).length})(),
  /* 【徽章分色 + hover 玻璃互动 QA】各板块渐变色互异、色条与高光扫过层存在 */
  badgeGrads:(function(){var ids=['special','market','ai','tech','fin','geo','m7','oracle','cal'];
   return ids.map(function(id){var e=d.querySelector('#'+id+' .badge-cn');
    return e?getComputedStyle(e).getPropertyValue('--badge-g1').trim():null})})(),
  badgeBg:(function(){var e=d.querySelector('#cal .badge-cn');return e?getComputedStyle(e).backgroundImage:null})(),
  /* 【漏色根治 QA】色条并入背景第一层（90deg 渐变），伪元素 ::before 不再承载色条 */
  numBgLayers:(function(){var e=d.querySelector('#cal .block-num');if(!e)return 0;
   return (getComputedStyle(e).backgroundImage.match(/linear-gradient/g)||[]).length})(),
  numBefore:(function(){var e=d.querySelector('#cal .block-num');return e?getComputedStyle(e,'::before').content:null})(),
  chipBgLayers:(function(){var e=d.querySelector('.focus-chip');if(!e)return 0;
   return (getComputedStyle(e).backgroundImage.match(/linear-gradient/g)||[]).length})(),
  chipBefore:(function(){var e=d.querySelector('.focus-chip');return e?getComputedStyle(e,'::before').content:null})(),
  badgeAfter:(function(){var e=d.querySelector('#cal .badge-cn');return e?getComputedStyle(e,'::after').backgroundImage:null})(),
  badgeTransition:(function(){var e=d.querySelector('#cal .badge-cn');return e?getComputedStyle(e).transitionProperty:null})()};
 var p=document.createElement('pre');p.id='R';p.textContent='R '+JSON.stringify(out);document.body.appendChild(p);
},1500)});
</script>"""

s = open(INDEX, encoding='utf-8').read().replace('<head>', '<head>' + SCR, 1)
open(OUT, 'w', encoding='utf-8').write(s)
try:
    r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--disable-webgl', '--disable-3d-apis',
                        '--allow-file-access-from-files', '--no-first-run', '--virtual-time-budget=9000',
                        '--dump-dom', 'file:///' + OUT.replace('\\', '/')], capture_output=True, timeout=60)
    dom = r.stdout.decode('utf-8', 'replace')
    m = re.search(r'R\s+(\{.*?\})', dom, re.S)
    if not m:
        print('NO_RESULT')
    else:
        out = html.unescape(m.group(1))
        print(out)
        # 断言：晚间主题 + 4px 色条 + 三卡颜色互不相同 + 月星齐全 + 徽章文案
        import json
        d = json.loads(out)
        ok = (d['theme'] == 'theme-night' and d['focusAccent'] == '#6366f1'
              and d['chipBeforeContent'] in (None,'none','normal')
              and len(set(d['chipBgs'])) == 3 and all('gradient' in (b or '') for b in d['chipBgs'])
              and len(set(d['tagColors'])) >= 2 and d['moon'] == 1 and d['stars'] == 6
              and d['badge'] == '晚间版 · EVENING' and d['calBadge'] == '16 项'
              and d['calLayout'] == 'fixed' and d['actualAlign'] == 'right'
              and d['probPill'] == '999px' and 'blur' in (d['calBadgeGlass'] or '')
              and d['calBadgeText'] == '16 项' and 'blur' in (d['blockNumGlass'] or '')
              and 'blur(18px)' in (d['panelBlur'] or '') and d['panelHighlights'] >= 4
              and d['bodyRadials'] >= 2 and len(set(d['badgeGrads'])) == 9
              and 'gradient' in (d['badgeBg'] or '')
              and d['numBgLayers'] >= 2 and d['numBefore'] in (None,'none','normal')
              and d['chipBgLayers'] >= 2 and d['chipBefore'] in (None,'none','normal')
              and '14px' in (d['chipClip'] or '') and '12px' in (d['numClip'] or '')
              and 'gradient' in (d['badgeAfter'] or '') and 'transform' in (d['badgeTransition'] or ''))
        print('ACCENT_QA ' + ('PASS' if ok else 'FAIL'))
finally:
    if os.path.exists(OUT):
        os.remove(OUT)
