"""首屏全貌 + 切表/交互 DOM 检查。"""
import os, time, json
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')
SHOT = os.path.join(ROOT, 'shots')
os.makedirs(SHOT, exist_ok=True)
opt = Options()
opt.add_argument('--headless=new'); opt.add_argument('--disable-gpu-sandbox')
opt.add_argument('--allow-file-access-from-files'); opt.add_argument('--window-size=1440,1000')
d = webdriver.Edge(options=opt)
try:
    d.get(URL); time.sleep(2.5)
    d.save_screenshot(os.path.join(SHOT, 'glass_top.png'))
    # 玻璃画布实际是否绘制了像素（读首屏第一个卡片的 canvas）
    px = d.execute_script("""
      var h=document.querySelector('[data-glass-host]'); var c=h&&h.querySelector('canvas');
      if(!c||!c.width) return {w:0,nonzero:0};
      var ctx=c.getContext('2d'); var im=ctx.getImageData(0,0,c.width,c.height).data;
      var n=0; for(var i=3;i<im.length;i+=4*97){ if(im[i]>0) n++; }
      return {w:c.width,h:c.height,sampled:Math.floor(im.length/(4*97)),nonzero:n};
    """)
    print('FIRST CANVAS', json.dumps(px))
    # 切表控件：GlassTabs 的真实 DOM
    info = d.execute_script("""
      var cc=document.querySelector('.chart-card');
      var btns=[].slice.call(cc.querySelectorAll('button')).map(function(b){return (b.textContent||'').trim()});
      return {buttons:btns, tabs:cc.querySelectorAll('[role=tab]').length,
              chartVisible:!!cc.querySelector('svg'), tableVisible:!!cc.querySelector('.ct-table')};
    """)
    print('CHART WIDGET', json.dumps(info, ensure_ascii=False))
    # 点击「数据表」
    clicked = d.execute_script("""
      var cc=document.querySelector('.chart-card');
      var b=[].slice.call(cc.querySelectorAll('button')).find(function(x){return (x.textContent||'').indexOf('数据表')>=0});
      if(b){b.click(); return true} return false;
    """)
    time.sleep(0.7)
    after = d.execute_script("""
      var cc=document.querySelector('.chart-card');
      return {chartVisible:!!cc.querySelector('svg'), tableVisible:!!cc.querySelector('.ct-table'),
              rows:cc.querySelectorAll('.ct-table tbody tr').length};
    """)
    print('AFTER CLICK', clicked, json.dumps(after))
    d.save_screenshot(os.path.join(SHOT, 'glass_table.png'))
finally:
    d.quit()
