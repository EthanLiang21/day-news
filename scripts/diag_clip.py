import os, time
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

ROOT = os.getcwd()
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')

for w in (1440, 820, 600, 480, 390):
    o = Options()
    o.add_argument('--headless=new'); o.add_argument('--disable-gpu-sandbox')
    o.add_argument('--allow-file-access-from-files'); o.add_argument(f'--window-size={w},1000')
    d = webdriver.Edge(options=o)
    try:
        d.get(URL); time.sleep(1.2)
        print(f'=== width {w} ===')
        info = d.execute_script("""
          const out=[];
          document.querySelectorAll('button, .tier-note, .tape-label, .dock-card, .dock-row, .glass-card, h1, h2, .sub, th, td').forEach(el=>{
            const t=(el.innerText||'').trim();
            if(!t) return;
            const cs=getComputedStyle(el);
            const clipped = el.scrollWidth>el.clientWidth+2 || el.scrollHeight>el.clientHeight+2;
            if(t.includes('要') || clipped){
              out.push({tag:el.tagName, cls:(el.className&&el.className.toString?el.className.toString():'').slice(0,60),
                text:t.slice(0,40), sw:el.scrollWidth, cw:el.clientWidth, sh:el.scrollHeight, ch:el.clientHeight,
                ov:cs.overflow, clip:clipped});
            }
          });
          return out;
        """)
        for x in info:
            print(' ', x)
    finally:
        d.quit()
