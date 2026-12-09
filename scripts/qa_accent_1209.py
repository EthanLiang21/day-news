# -*- coding: utf-8 -*-
"""针对性核验晚间主题：focus 色条、月星天体、徽章文案均在 iframe 内的真实文档读取。"""
import os, re, subprocess, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
INDEX = os.path.join(ROOT, 'dist', 'index.html')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
OUT = os.path.join(ROOT, 'dist', 'accent-qa.html')

SCR = """<script>
window.addEventListener('load',function(){setTimeout(function(){
 var d=document;var cs=getComputedStyle(d.documentElement);
 var chip=d.querySelector('.focus-chip');var before=chip?getComputedStyle(chip,'::before'):null;
 var badge=d.querySelector('.edition-badge');
 var out={theme:[].slice.call(d.documentElement.classList).join(','),
  focusAccent:cs.getPropertyValue('--focus-accent').trim(),
  chipBeforeW:before?before.width:null,
  chipBeforeBg:before?before.backgroundColor:null,
  moon:d.querySelectorAll('.celestial-moon').length,
  stars:d.querySelectorAll('.star').length,
  badge:badge?badge.textContent.trim():''};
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
    print(html.unescape(m.group(1)) if m else 'NO_RESULT')
finally:
    if os.path.exists(OUT):
        os.remove(OUT)
