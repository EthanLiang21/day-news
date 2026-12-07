"""模拟宿主暗色 color-scheme，复现用户截图中的玻璃变黑。"""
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
    d.get(URL); time.sleep(1.6)
    cdp = d.capabilities.get('goog:chromeOptions', {})
    print('BEFORE colorScheme=', d.execute_script("return getComputedStyle(document.documentElement).colorScheme"))
    d.execute_cdp_cmd('Emulation.setEmulatedMedia', {
        'features': [{'name': 'color-scheme', 'value': 'dark'}]
    })
    time.sleep(1.6)
    print('AFTER colorScheme=', d.execute_script("return getComputedStyle(document.documentElement).colorScheme"))
    print('body bg=', d.execute_script("return getComputedStyle(document.body).backgroundColor"))
    print('html bg=', d.execute_script("return getComputedStyle(document.documentElement).backgroundColor"))
    print('glass tone=', d.execute_script("return document.querySelector('.hero-card').getAttribute('data-glass-tone')"))
    d.save_screenshot(os.path.join(SHOT, 'diag_color_scheme_dark.png'))
finally:
    d.quit()
