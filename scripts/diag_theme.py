"""复现用户深色截图：对比默认与 data-theme=dark 两种环境。"""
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
    # 1) 默认
    d.get(URL); time.sleep(2.2)
    print('DEFAULT theme=', d.execute_script("return document.documentElement.getAttribute('data-theme')"),
          'scheme=', d.execute_script("return matchMedia('(prefers-color-scheme: dark)').matches"))
    d.save_screenshot(os.path.join(SHOT, 'diag_default.png'))

    # 2) 注入 data-theme=dark（模拟宿主预览面板）
    d.execute_script("document.documentElement.setAttribute('data-theme','dark')")
    time.sleep(1.5)
    d.save_screenshot(os.path.join(SHOT, 'diag_dark.png'))
    print('DARK injected; hero bg=', d.execute_script("return getComputedStyle(document.querySelector('.hero-card')).backgroundColor"))
    print('DARK tone=', d.execute_script("return document.querySelector('.hero-card').getAttribute('data-glass-tone')"))
finally:
    d.quit()
