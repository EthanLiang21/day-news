import os, time
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

ROOT = os.getcwd()
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')

WIDTHS = (1440, 820, 390)
for w in WIDTHS:
    o = Options()
    o.add_argument('--headless=new'); o.add_argument('--disable-gpu-sandbox')
    o.add_argument('--allow-file-access-from-files'); o.add_argument(f'--window-size={w},1000')
    d = webdriver.Edge(options=o)
    errs = []
    try:
        d.get(URL); time.sleep(1.6)
        res = d.execute_script("""
          const q=s=>document.querySelector(s);
          const cp=[...document.querySelectorAll('button')].find(b=>b.textContent.includes('复制要点')||b.textContent.includes('已复制'));
          const top=q('.topnav'), matrix=q('.matrix-glass'), glass=q('.glass-card');
          const clipped=cp ? (cp.scrollWidth>cp.clientWidth+2) : null;
          return {
            copyText: cp?cp.textContent.trim():null,
            copyClipped: clipped,
            topExists: !!top,
            topSticky: top?getComputedStyle(top).position:null,
            matrixExists: !!matrix,
            matrixRadius: matrix?getComputedStyle(matrix).borderTopLeftRadius:null,
            orbs: document.querySelectorAll('.orb').length,
            items: document.querySelectorAll('.item').length,
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          }
        """)
        # 顶部导航跳转
        d.execute_script("window.scrollTo(0,0)"); time.sleep(0.3)
        tabs = d.find_elements(By.CSS_SELECTOR, '.topnav-links button')
        jumped = False
        for b in tabs:
            if '七姐妹' in b.text:
                b.click(); time.sleep(1.0)
                y = d.execute_script("return document.getElementById('m7').getBoundingClientRect().top")
                jumped = abs(y) < 220
                break
        # 静态背景切换（先回到顶部，按钮在 dock 内）
        static_ok = False
        d.execute_script("window.scrollTo(0,0)"); time.sleep(0.5)
        for b in d.find_elements(By.CSS_SELECTOR, 'button'):
            if '静态背景' in b.text:
                d.execute_script("arguments[0].click()", b); time.sleep(0.4)
                static_ok = d.execute_script("return document.querySelector('.aurora').classList.contains('still')")
                break
        print(f'W{w}: copy={res["copyText"]!r} clipped={res["copyClipped"]} top={res["topExists"]}/{res["topSticky"]} '
              f'matrix={res["matrixExists"]} radius={res["matrixRadius"]} jump={jumped} static={static_ok} '
              f'items={res["items"]} overflow={res["overflow"]}')
    finally:
        d.quit()

# 截图（1440 顶部 + 窄屏）
for w, name in ((1440,'v3_top'), (480,'v3_dock')):
    o = Options()
    o.add_argument('--headless=new'); o.add_argument('--disable-gpu-sandbox')
    o.add_argument('--allow-file-access-from-files'); o.add_argument(f'--window-size={w},1000')
    d = webdriver.Edge(options=o)
    try:
        d.get(URL); time.sleep(1.6)
        d.save_screenshot(os.path.join(ROOT,'shots',name+'.png'))
        d.execute_script("document.querySelector('.matrix-card').scrollIntoView({block:'center'})")
        time.sleep(0.6)
        d.save_screenshot(os.path.join(ROOT,'shots',name+'_matrix.png'))
        print('saved', name)
    finally:
        d.quit()
