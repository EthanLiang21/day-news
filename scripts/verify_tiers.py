"""三档画质验证：自动/高/中/低的 host 数、CSS 玻璃数、光斑动画、溢出与错误。"""
import os, time, json
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')
SHOT = os.path.join(ROOT, 'shots')
os.makedirs(SHOT, exist_ok=True)
o = Options()
o.add_argument('--headless=new'); o.add_argument('--disable-gpu-sandbox')
o.add_argument('--allow-file-access-from-files'); o.add_argument('--window-size=1440,1000')
d = webdriver.Edge(options=o)
try:
    for mode in ['auto', 'high', 'mid', 'low']:
        d.get(URL)
        # 清理档位记忆并锁定
        d.execute_script("localStorage.removeItem('dr-quality')")
        d.get(URL)
        time.sleep(1.6)
        if mode != 'auto':
            d.execute_script("localStorage.setItem('dr-quality','%s')" % mode)
            d.get(URL)
            time.sleep(1.6)
        m = d.execute_script("""
          var de=document.documentElement;
          var hosts=document.querySelectorAll('[data-glass-host]').length;
          var cssGlass=document.querySelectorAll('.css-glass').length;
          var page=document.querySelector('.page');
          var orb=document.querySelector('.orb');
          return {
            tier:page?Array.from(page.classList).find(function(c){return c.indexOf('tier-')===0}):'?',
            note:document.querySelector('.tier-note')?document.querySelector('.tier-note').textContent:'',
            hosts:hosts, cssGlass:cssGlass, orbs:document.querySelectorAll('.orb').length,
            orbAnim:orb?getComputedStyle(orb).animationName:'?',
            items:document.querySelectorAll('.item').length,
            overflow:de.scrollWidth-de.clientWidth,
            select:document.querySelector('[role=combobox]')?document.querySelector('[role=combobox]').getAttribute('aria-label'):''
          };
        """)
        errs = [l for l in d.get_log('browser') if l.get('level') == 'SEVERE']
        print('[%s] tier=%s hosts=%d cssGlass=%d orbs=%d anim=%s items=%d overflow=%d errors=%d note=%s'
              % (mode, m['tier'], m['hosts'], m['cssGlass'], m['orbs'], m['orbAnim'], m['items'], m['overflow'], len(errs), m['note']))
        for e in errs[:3]: print('  ERR', str(e.get('message'))[:160])
        d.save_screenshot(os.path.join(SHOT, 'tier_%s.png' % mode))

    # 三宽回归（低档最严苛）
    for w, h, tag in [(1440, 1000, 'desktop'), (820, 1180, 'tablet'), (390, 844, 'mobile')]:
        d.set_window_rect(0, 0, w, h)
        d.execute_script("localStorage.setItem('dr-quality','low')")
        d.get(URL); time.sleep(1.4)
        ov = d.execute_script("var de=document.documentElement; return de.scrollWidth-de.clientWidth")
        errs = [l for l in d.get_log('browser') if l.get('level') == 'SEVERE']
        print('[low/%s] overflow=%d errors=%d' % (tag, ov, len(errs)))
        d.save_screenshot(os.path.join(SHOT, 'tier_low_%s.png' % tag))
finally:
    d.quit()
