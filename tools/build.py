#!/usr/bin/env python3
"""Genera dist/index.html: une la app (src/app.html), el núcleo GBA.js y la BIOS en un solo archivo."""
import base64, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = ['util', 'core', 'arm', 'thumb', 'mmu', 'io', 'audio', 'video', 'video/proxy', 'video/software',
        'irq', 'keypad', 'sio', 'savedata', 'gpio', 'gba']

def main():
    core = '<script>\n/* Núcleo: GBA.js — Copyright (c) 2012-2013 Jeffrey Pfau. Licencia BSD de 2 cláusulas (ver vendor/gbajs/COPYING). */\n'
    for name in CORE:
        src = open(os.path.join(ROOT, 'vendor/gbajs/js', name + '.js'), encoding='utf-8').read()
        assert '</script' not in src.lower()
        core += '\n// ---- js/' + name + '.js ----\n' + src + '\n'
    core += '</script>'
    bios = base64.b64encode(open(os.path.join(ROOT, 'vendor/gbajs/bios.bin'), 'rb').read()).decode()
    app = open(os.path.join(ROOT, 'src/app.html'), encoding='utf-8').read()
    assert '<!--CORE-->' in app and '<!--BIOS-->' in app
    out = app.replace('<!--CORE-->', core).replace('<!--BIOS-->', bios)
    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
    path = os.path.join(ROOT, 'dist/index.html')
    open(path, 'w', encoding='utf-8').write(out)
    print('dist/index.html', len(out), 'bytes')

if __name__ == '__main__':
    main()
