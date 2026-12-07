import os, time
from selenium import webdriver
from selenium.webdriver.edge.options import Options

ROOT = os.getcwd()
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')

for w in (1440, 480):
    o = Options()
    o.add_argument('--headless=new'); o.add_argument('--disable-gpu-sandbox')
    o.add_argument('--allow-file-access-from-files'); o.add_argument(f'--window-size={w},900')
    d = webdriver.Edge(options=o)
    try:
        d.get(URL); time.sleep(1.5)
        # 滚动到 dock 并截取按钮区域特写
        d.execute_script("document.querySelector('.dock').scrollIntoView({block:'start'})")
        time.sleep(0.6)
        el = d.find_element('css selector', '.dock')
        el.screenshot(os.path.join(ROOT, 'shots', f'dock_{w}.png'))
        print('saved dock', w)
    finally:
        d.quit()
