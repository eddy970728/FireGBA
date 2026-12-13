# FireGBA

Emulador de Game Boy Advance para el navegador del móvil, hecho a medida para **Fire Emblem: The Sacred Stones**. Se juega tocando la pantalla: FireGBA lee la memoria del juego y convierte cada toque en las pulsaciones de botones que haría un jugador.

La ROM no se incluye. Cada persona carga su propia copia desde el teléfono y nunca sale de su navegador.

## Funciones

- Cruceta, A, B, L, R, Start y Select táctiles (multitáctil, se puede deslizar entre botones), en vertical y horizontal.
- **Toque en el mapa:** tocar una casilla lleva el cursor y pulsa A; arrastrar mueve cursor y cámara; mantener pulsado abre la ficha (R).
- **Toque en menús:** tocar una opción la marca; tocarla de nuevo (o tocar la ya marcada) la elige. Funciona en listas de dos columnas (intercambio) y en filas con valores (Configuración).
- **Elegir objetivo:** tocar un enemigo al alcance lo ataca; uno fuera de alcance no hace nada.
- **Doble toque** = B. En diálogos, un toque avanza el texto.
- Avance rápido x2/x3/x4 y avance rápido automático en la fase enemiga (opcional).
- Panel de turno, fase y oro.
- Modo pantalla grande.
- Guardado de la partida automático (localStorage + IndexedDB), importar `.sav` y copiar/pegar la partida como texto.
- Guardado rápido en 3 ranuras (estado completo de la consola).
- **Sonido mejorado:** interpolación entre muestras, búfer sin cortes y filtro suave contra el siseo (se puede volver al original).
- **Música remasterizada:** carga tus propios audios desde el teléfono y suenan en lugar de la canción original; las demás siguen con la música del juego. Ver `docs/musica.md`.

## Usarlo como app en el móvil

FireGBA se publica en **https://eddy970728.github.io/firegba/** (GitHub Pages desde la rama `gh-pages`, que el workflow actualiza con cada cambio en `main`).

- **iPhone:** ábrelo en Safari → Compartir → «Añadir a pantalla de inicio». Desde ese icono se abre a pantalla completa.
- **Android:** en Chrome aparece el botón «Instalar FireGBA» (o menú ⋮ → «Instalar aplicación»).
- Una vez abierto, funciona sin conexión. En el iPhone la app instalada tiene su propio almacenamiento: la ROM, las partidas y la música hay que cargarlas una vez dentro de la app.

## Estructura

```
src/app.html          interfaz y lógica de FireGBA (toques, menús, guardados…)
vendor/gbajs/         núcleo GBA.js (BSD de 2 cláusulas, ver COPYING) y su BIOS libre
web/                  web app: manifiesto, iconos y service worker (sin conexión)
tools/build.py        une todo en dist/ (index.html en un solo archivo + archivos de web/)
dist/                 la web lista para abrir o publicar
.github/workflows/    publica dist/ en GitHub Pages
tests/                navegador de pruebas con la ROM real (Playwright)
docs/                 datos del juego (memoria, fórmulas, IDs) y guía de la música
```

## Compilar

```
python3 tools/build.py
```

Abre `dist/index.html` en el navegador y carga tu ROM.

## Pruebas con la ROM real

Necesita Python con Playwright y Chrome.

```
export FIREGBA_ROM=/ruta/a/tu/rom.gba
python3 tests/server.py &          # abre Chrome sin pantalla con FireGBA y la ROM
echo 't.boot(); t.wait(12); t.shot("inicio")' | tests/run.sh
```

`tests/run.sh` envía código Python al navegador abierto (objeto `t`, ver `tests/pt.py`); `tests/tgt.py` tiene ayudas como `tapt(x, y)`, `attack(...)`, `save(n)` y `load(n)`. Las capturas quedan en `tests/out/`.

## Créditos

- Núcleo: [GBA.js](https://github.com/endrift/gbajs) de Jeffrey Pfau, licencia BSD de 2 cláusulas.
- Direcciones de memoria del juego: proyecto de descompilación de la comunidad (fireemblem8u), comprobadas en la versión europea.
