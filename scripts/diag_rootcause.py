"""根因验证：设 html.color-scheme=dark 并强制玻璃重绘，看是否复现用户深灰蒙层。"""
import os, time
from selenium import webdriver
from selenium.webdriver.edge.options import Options

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')
SHOT = os.path.join(ROOT, 'shots')
o = Options()
o.add_argument('--headless=new'); o.add_argument('--disable-gpu-sandbox')
o.add_argument('--allow-file-access-from-files'); o.add_argument('--window-size=430,900')
d = webdriver.Edge(options=o)
try:
    d.get(URL); time.sleep(1.8)
    print('BEFORE scheme=', d.execute_script("return getComputedStyle(document.documentElement).colorScheme"))
    # 强制暗色 color-scheme，并触发窗口 resize 让玻璃引擎重绘背景
    d.execute_script("document.documentElement.style.colorScheme='dark'; window.dispatchEvent(new Event('resize'))")
    time.sleep(2.2)
    print('AFTER scheme=', d.execute_script("return getComputedStyle(document.documentElement).colorScheme"))
    print('surfaceColor=', d.execute_script("""
      var el=document.querySelector('.hero-card');
      for(var a=el;a;a=a.parentElement){var c=getComputedStyle(a).backgroundColor; if(c && c!=='transparent' && !/rgba\\(.*,\\s*0\\)$/.test(c)) return a.tagName+' '+c;}
      return 'FALLBACK '+getComputedStyle(document.documentElement).colorScheme;
    """))
    d.save_screenshot(os.path.join(SHOT, 'diag_rootcause.png'))
finally:
    d.quit()
