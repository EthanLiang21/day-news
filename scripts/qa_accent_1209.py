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
  chipBeforeW:before?before.width:null,
  chipBgs:chips.map(function(c){return getComputedStyle(c,'::before').backgroundColor}),
  tagColors:chips.map(function(c){var t=c.querySelector('.focus-tag');return t?getComputedStyle(t).color:null}),
  moon:d.querySelectorAll('.celestial-moon').length,
  stars:d.querySelectorAll('.star').length,
  badge:badge?badge.textContent.trim():'',
  calBadge:(d.querySelector('#cal .badge-cn')||{}).textContent,
  calLayout:(function(){var t=d.querySelector('table.cal');return t?getComputedStyle(t).tableLayout:null})(),
  actualAlign:(function(){var t=d.querySelector('table.cal td:nth-child(5)');return t?getComputedStyle(t).textAlign:null})(),
  probPill:(function(){var p=d.querySelector('.oracle-prob td.oprob>span');return p?getComputedStyle(p).borderRadius:null})()};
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
              and d['chipBeforeW'] == '4px' and len(set(d['chipBgs'])) == 3
              and len(set(d['tagColors'])) >= 2 and d['moon'] == 1 and d['stars'] == 6
              and d['badge'] == '晚间版 · EVENING' and d['calBadge'] == '16 项'
              and d['calLayout'] == 'fixed' and d['actualAlign'] == 'right'
              and d['probPill'] == '999px')
        print('ACCENT_QA ' + ('PASS' if ok else 'FAIL'))
finally:
    if os.path.exists(OUT):
        os.remove(OUT)
