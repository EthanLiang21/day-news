"""复制反馈 + 搜索面板验证。"""
import os, time
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')
o = Options()
o.add_argument('--headless=new'); o.add_argument('--disable-gpu-sandbox')
o.add_argument('--allow-file-access-from-files'); o.add_argument('--window-size=1440,1000')
d = webdriver.Edge(options=o)
try:
    d.get(URL); time.sleep(2)
    for b in d.find_elements(By.CSS_SELECTOR, 'button'):
        if '复制要点' in b.text:
            b.click(); time.sleep(0.9)
            print('COPY BTN AFTER:', b.text.strip())
            break
    inp = d.find_elements(By.CSS_SELECTOR, 'input')
    print('INPUTS', len(inp))
    if inp:
        inp[0].click(); time.sleep(0.4)
        inp[0].send_keys('鸿蒙'); time.sleep(1.3)
        txt = d.execute_script('return document.body.innerText')
        print('HAS 鸿蒙 RESULT:', '鸿蒙' in txt, '| PANEL TAIL:', txt[-420:].replace('\n', ' / '))
    d.save_screenshot(os.path.join(ROOT, 'shots', 'glass_search.png'))
finally:
    d.quit()
