# Prueba FireGBA en Chrome sin pantalla: carga la ROM (FIREGBA_ROM) y simula toques. Lo usa tests/server.py.
import base64, json, time, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'tests', 'out')
ROM = os.environ.get('FIREGBA_ROM', '')
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
from playwright.sync_api import sync_playwright

class T:
    def __init__(s):
        s.pw = sync_playwright().start()
        s.b = s.pw.chromium.launch(executable_path=CHROME, args=['--autoplay-policy=no-user-gesture-required'])
        s.ctx = s.b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1, has_touch=True)
        s.p = s.ctx.new_page()
        s.logs = []
        s.p.on('console', lambda m: s.logs.append(m.type + ': ' + m.text))
        s.p.on('pageerror', lambda e: s.logs.append('PAGEERROR: ' + str(e)))
        os.makedirs(OUT, exist_ok=True)
        s.p.goto('file://' + os.path.join(ROOT, 'dist', 'index.html'))
    def boot(s):
        assert ROM, 'Define FIREGBA_ROM con la ruta de tu ROM'
        s.p.set_input_files('#romFile', ROM)
        s.p.wait_for_function('window.FireGBA && FireGBA.running', timeout=60000)
    def ev(s, js):
        return s.p.evaluate(js)
    def wait(s, sec):
        s.p.wait_for_timeout(int(sec * 1000))
    def shot(s, name):
        d = s.ev("document.getElementById('screen').toDataURL()")
        open(os.path.join(OUT, name + '.png'), 'wb').write(base64.b64decode(d.split(',')[1]))
    def box(s):
        return s.p.locator('#screen').bounding_box()
    def pt(s, gx, gy):
        b = s.box()
        return b['x'] + gx / 240 * b['width'], b['y'] + gy / 160 * b['height']
    def tap(s, gx, gy):
        x, y = s.pt(gx, gy)
        s.p.mouse.move(x, y); s.p.mouse.down(); s.wait(0.05); s.p.mouse.up()
    def dtap(s, gx, gy):
        s.tap(gx, gy); s.wait(0.08); s.tap(gx, gy)
    def hold(s, gx, gy, sec=0.6):
        x, y = s.pt(gx, gy)
        s.p.mouse.move(x, y); s.p.mouse.down(); s.wait(sec); s.p.mouse.up()
    def drag(s, path, step=0.05, end_wait=0.0):
        x, y = s.pt(*path[0]); s.p.mouse.move(x, y); s.p.mouse.down()
        for gx, gy in path[1:]:
            x, y = s.pt(gx, gy); s.p.mouse.move(x, y, steps=4); s.wait(step)
        s.wait(end_wait); s.p.mouse.up()
    def btn(s, sel, sec=0.1):
        b = s.p.locator(sel).first.bounding_box()
        x, y = b['x'] + b['width'] / 2, b['y'] + b['height'] / 2
        s.p.mouse.move(x, y); s.p.mouse.down(); s.wait(sec); s.p.mouse.up()
    def state(s):
        return s.ev("(()=>{const m=FireGBA.mem(),q=FireGBA.play(),a=FireGBA.auto;return {m,q,auto:a&&a.phase,hand:FireGBA.hand}})()")
