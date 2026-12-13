# Mantiene abierto el navegador de prueba y ejecuta los comandos que aparecen en cmd.py
import os, time, traceback, io, contextlib, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pt import T
t = T()
G = {'t': t}
CMD = os.path.join(HERE, 'cmd.py'); OUT = os.path.join(HERE, 'out.txt')
open(OUT, 'w').write('ready\n')
while True:
    if os.path.exists(CMD):
        code = open(CMD).read(); os.remove(CMD)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                exec(code, G)
        except Exception:
            buf.write(traceback.format_exc())
        if t.logs:
            buf.write('\n[console] ' + '\n[console] '.join(t.logs[-15:])); t.logs.clear()
        open(OUT + '.tmp', 'w').write(buf.getvalue() + '\n__done__\n'); os.replace(OUT + '.tmp', OUT)
    time.sleep(0.1)
