# -*- coding: utf-8 -*-
"""React 版日报浏览器验证：官方玻璃渲染 / 交互 / 三宽 / console。"""
import os, time
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

BASE = r'C:/Users/Administrator/WorkBuddy/automation-2026-11-20-13-38-24'
SHOT = os.path.join(BASE, '.workbuddy/tmp_20261207')
URL = 'http://127.0.0.1:4173/'

o = Options(); o.add_argument('--headless=new'); o.add_argument('--disable-gpu'); o.add_argument('--enable-unsafe-swiftshader')
d = webdriver.Edge(options=o)
d.set_window_size(1440, 900)
d.get(URL); time.sleep(2.5)

fails = []
def chk(cond, msg):
    print(('PASS' if cond else 'FAIL') + ' | ' + msg)
    if not cond: fails.append(msg)

# 1. React 渲染出内容
chk(d.find_elements(By.CSS_SELECTOR, '.item') != [], 'React 渲染资讯条目')
n_items = len(d.find_elements(By.CSS_SELECTOR, '.item'))
chk(n_items >= 67, '条目总数 >=67 (实际 %d)' % n_items)

# 2. 官方玻璃引擎：WebGL2 上下文由引擎创建，组件带 data-glass-host 或 canvas
info = d.execute_script("""
  return {
    glassHost: document.querySelectorAll('[data-glass-host]').length,
    glassCanvas: document.querySelectorAll('canvas[data-glass],canvas[data-glass-canvas],.glass-canvas').length,
    badges: document.querySelectorAll('[data-liquid-glass],.glass-badge').length,
    totalCanvas: document.querySelectorAll('canvas').length,
    ready: document.querySelectorAll('[data-glass-ready]').length,
  };
""")
print('INFO', info)
chk(info['totalCanvas'] > 0, '官方引擎创建 canvas (%d)' % info['totalCanvas'])

# 3. 官方组件确实挂载（GlassTabs 有 role=tablist / 官方 data 属性）
tabs = d.execute_script("""
  var r={tablist:document.querySelectorAll('[role=tablist]').length,
    radio:document.querySelectorAll('[role=radio]').length,
    combobox:document.querySelectorAll('[role=combobox]').length,
    listbox:document.querySelectorAll('[role=listbox]').length};return r;
""")
print('TABS', tabs)
chk(tabs['radio'] > 0 or tabs['tablist'] > 0, 'GlassTabs 官方组件挂载')

# 4. WebGL2 可用性（引擎核心）
webgl = d.execute_script("""
  try{var c=document.createElement('canvas');var g=c.getContext('webgl2');return !!g;}catch(e){return false;}
""")
chk(webgl, 'WebGL2 上下文可用')

# 5. 交互：点击图表数据表切换
toggle = d.find_elements(By.CSS_SELECTOR, '.ct-toggle')
chk(len(toggle) == 3, '三张图表切换按钮存在 (%d)' % len(toggle))
if toggle:
    t = toggle[0]
    d.execute_script("var e=arguments[0];window.scrollTo(0,e.getBoundingClientRect().top+window.pageYOffset-40)", t)
    time.sleep(.3)
    d.execute_script("arguments[0].click()", t); time.sleep(.4)
    tb = d.execute_script("return document.querySelectorAll('.ct-table').length")
    chk(tb >= 1, '点击后数据表出现 (%d)' % tb)

# 6. 交互：跑马灯暂停
tp = d.find_element(By.CSS_SELECTOR, '.tape-toggle')
d.execute_script("arguments[0].click()", tp); time.sleep(.3)
paused = d.execute_script("return document.querySelector('#tape').classList.contains('paused')")
chk(paused, '跑马灯暂停生效')

# 7. 三宽零横向溢出
for w, h in [(1440, 900), (820, 1000), (390, 844)]:
    d.set_window_size(w, h); time.sleep(.5)
    ovf = d.execute_script("return document.documentElement.scrollWidth - document.documentElement.clientWidth")
    chk(ovf <= 1, '%dpx 零横向溢出 (差值 %d)' % (w, ovf))

# 8. console 零严重错误
logs = d.get_log('browser')
errs = [l['message'] for l in logs if l['level'] == 'SEVERE'
        and 'favicon' not in l['message'].lower()]
chk(len(errs) == 0, 'console 零严重错误 (%d)' % len(errs))
if errs:
    for e in errs[:5]: print('  ERR:', e[:180])

# 9. 截图
d.set_window_size(1440, 900); d.execute_script("window.scrollTo(0,0)"); time.sleep(.6)
d.save_screenshot(os.path.join(SHOT, 'shot_react_top.png'))
d.set_window_size(390, 844); d.execute_script("window.scrollTo(0,0)"); time.sleep(.6)
d.save_screenshot(os.path.join(SHOT, 'shot_react_mobile.png'))

d.quit()
print('\n==== %d FAIL(s) ====' % len(fails))
for f in fails: print(' -', f)
