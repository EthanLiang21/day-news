"""苹果原生玻璃重做版：三宽视觉与交互验证（无头 Edge）。"""
import os, sys, time, json
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'file:///' + os.path.join(ROOT, 'dist', 'index.html').replace('\\', '/')
SHOT = os.path.join(ROOT, 'shots')
os.makedirs(SHOT, exist_ok=True)

opt = Options()
opt.add_argument('--headless=new')
opt.add_argument('--disable-gpu-sandbox')
opt.add_argument('--allow-file-access-from-files')
opt.add_argument('--window-size=1440,1000')
opt.set_capability('ms:loggingPrefs', {'browser': 'ALL'})

driver = webdriver.Edge(options=opt)
results = []
try:
    for w, h, tag in [(1440, 1000, 'desktop'), (820, 1180, 'tablet'), (390, 844, 'mobile')]:
        driver.set_window_rect(0, 0, w, h)
        driver.get(URL)
        time.sleep(2.5)
        # 触发 hover 重绘玻璃
        try:
            card = driver.find_element(By.CSS_SELECTOR, '.item.hoverable')
            webdriver.ActionChains(driver).move_to_element(card).perform()
            time.sleep(0.8)
        except Exception as e:
            print('hover skipped', e)
        metrics = driver.execute_script("""
            var de=document.documentElement;
            var hosts=document.querySelectorAll('[data-glass-host]');
            var ready=document.querySelectorAll('[data-glass-ready]');
            var canvases=[].slice.call(hosts).map(function(h){var c=h.querySelector('canvas');return c&&c.width>0&&c.height>0?1:0}).reduce(function(a,b){return a+b},0);
            return {
              scrollW:de.scrollWidth, clientW:de.clientWidth,
              items:document.querySelectorAll('.item').length,
              blocks:document.querySelectorAll('.block-card').length,
              quotes:document.querySelectorAll('.qcard').length,
              charts:document.querySelectorAll('.chart-card').length,
              calRows:document.querySelectorAll('table.cal tbody tr').length,
              hosts:hosts.length, ready:ready.length, painted:canvases,
              h1:document.querySelector('h1')?document.querySelector('h1').innerText.replace(/\\n/g,' '):''
            };
        """)
        overflow = metrics['scrollW'] - metrics['clientW']
        logs = driver.get_log('browser')
        errors = [l for l in logs if l.get('level') == 'SEVERE']
        driver.save_screenshot(os.path.join(SHOT, f'glass_{tag}.png'))
        results.append({'tag': tag, 'w': w, 'overflow': overflow, 'errors': errors, **metrics})
        print(f"[{tag}] overflow={overflow}px items={metrics['items']} blocks={metrics['blocks']} "
              f"quotes={metrics['quotes']} charts={metrics['charts']} cal={metrics['calRows']} "
              f"hosts={metrics['hosts']} ready={metrics['ready']} painted={metrics['painted']} "
              f"errors={len(errors)}")
        for e in errors[:4]:
            print('  ERR', str(e.get('message'))[:180])

    # 交互检查（desktop）：切表 / 紧凑 / 口径弹窗 / 复制
    driver.set_window_rect(0, 0, 1440, 1000)
    driver.get(URL)
    time.sleep(2)
    inter = {}
    try:
        tabs = driver.find_elements(By.CSS_SELECTOR, '.chart-card [role="tab"]')
        inter['chart_tabs'] = len(tabs)
        if len(tabs) >= 2:
            tabs[1].click(); time.sleep(0.5)
            inter['table_rows_after_click'] = len(driver.find_elements(By.CSS_SELECTOR, '.ct-table tbody tr'))
    except Exception as e:
        inter['chart_tabs_err'] = str(e)[:120]
    try:
        btns = driver.find_elements(By.CSS_SELECTOR, 'button')
        for b in btns:
            if '紧凑' in b.text:
                b.click(); time.sleep(0.3); inter['compact'] = 'compact' in (driver.find_element(By.CSS_SELECTOR, '.page').get_attribute('class') or '')
                break
    except Exception as e:
        inter['compact_err'] = str(e)[:120]
    try:
        for b in driver.find_elements(By.CSS_SELECTOR, 'button'):
            if '口径' in b.text:
                b.click(); time.sleep(0.6)
                inter['dialog_visible'] = len(driver.find_elements(By.CSS_SELECTOR, '[role="dialog"]')) > 0
                break
    except Exception as e:
        inter['dialog_err'] = str(e)[:120]
    print('INTERACTION', json.dumps(inter, ensure_ascii=False))
    driver.save_screenshot(os.path.join(SHOT, 'glass_interaction.png'))

    ok = all(r['overflow'] <= 1 and r['errors'] == [] and r['items'] == 67 for r in results)
    print('RESULT', 'PASS' if ok else 'CHECK')
    with open(os.path.join(SHOT, 'verify_result.json'), 'w', encoding='utf-8') as f:
        json.dump({'results': results, 'interaction': inter, 'ok': ok}, f, ensure_ascii=False, indent=2)
finally:
    driver.quit()
