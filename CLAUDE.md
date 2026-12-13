# FireGBA — notas para desarrollar

Proyecto personal de Eddy: emulador GBA en HTML/JS para móvil, pensado para Fire Emblem: The Sacred Stones (FE8). Todo en español (interfaz, comentarios, commits).

## Flujo

- Editar `src/app.html` (nunca `dist/` a mano) y ejecutar `python3 tools/build.py`.
- Web app: `web/` (manifiesto, iconos, `sw.js` con `__BUILD__` que `build.py` sustituye por un hash). Se publica en GitHub Pages (https://eddy970728.github.io/firegba/) desde la rama `gh-pages`, que `.github/workflows/pages.yml` regenera en cada push a `main`.
- `dist/index.html` también se publica como artifact de claude.ai «FireGBA» (slug `413cd5ba-ad43-4777-a8e6-dfae5a610eab`); ahí no hay service worker ni instalación (la vista de Claude los bloquea).
- El repositorio es público: **nunca** subir ROMs ni partidas (`.gitignore` los excluye).
- Probar con la ROM real (ver README, `tests/`): los toques se simulan con el ratón sobre el canvas, igual que en el móvil.

## Datos del juego (FE8, versión europea BE8P; mismas direcciones que la US)

- `gBmSt` 0x0202BCB0: cámara px +0x0C/+0x0E, cursor (casillas) +0x14/+0x16, cursor en px +0x20/+0x22.
- `gPlaySt` 0x0202BCF0: oro +0x08 (u32), capítulo +0x0E, fase +0x0F (0 jugador, 0x40 aliados, 0x80 enemigo), turno +0x10.
- Tamaño del mapa 0x0202E4D4 (s16 ancho, alto).
- Unidades: tabla en 0x0202BE4C, 0x48 bytes cada una (azules 0–61, rojas desde 62): x +0x10, y +0x11, PV máx +0x12, PV +0x13, estado +0x0C.
- Sprites: tile 2 = esquinas del cursor del mapa (visible solo cuando el mapa acepta órdenes); tile 36 = cursor de elegir objetivo/intercambio; tile 0 = mano de los menús del juego (el dedo apunta a hand.y + altura/2); tile 92 = adornos del menú del título (+27 px).
- Guardado en el cartucho: SRAM (`SRAM_F_V103`).
- Sonido (motor m4a): `gSoundSt` 0x02024E5C, ID de la canción +0x04 (u16), sonando +0x06. Reproductores de música `gMPlayInfo_BGM1` 0x03006440 y `_BGM2` 0x03006650 en la USA; **0x03006450 y 0x03006660 en la europea** (FireGBA los busca solo: `findBgmPlayers`) (identificador 0x68736D53 en +0x34, pistas en +0x2C, nº de pistas +0x08; cada pista 0x50 bytes: flags +0x00, volX +0x13). Silenciar = volX 0 + flags |= 0x03. La mezcla del juego va a 13379 Hz.
- Lista de canciones (ID → nombre) en `SONGS` de `src/app.html`, sacada de `include/constants/songs.h` de fireemblem8u.
- Mapa completo de memoria, fórmulas e IDs: ver `docs/memoria-fe8.md`.

## Núcleo (GBA.js) — cuidado

- Sus `freeze/defrost` estaban incompletos: el guardado rápido propio está en `snapState/restoreState` de `src/app.html`.
- Al restaurar un estado hay que reprogramar los tiempos del sonido al ciclo actual; si no, `audio.updateTimers` entra en recursión y el emulador se cuelga.
- GBA.js añade propiedades enumerables a `Object.prototype`: no usar `for…in` sobre objetos (usar `Object.keys`).
- El sonido mejorado sustituye `audio.audioProcess` (interpolación + control de búfer) y redirige `jsAudio.connect` a un filtro paso bajo; la música remasterizada usa el mismo `AudioContext`, así que se pausa sola con el juego y el avance rápido.
- Las pistas remasterizadas se guardan en IndexedDB (`music-index` y `music-<audio>`), nunca en el repositorio (son de otra persona y el repo es público). Varias canciones pueden compartir un audio (`audio`); se cargan sueltas o en un .zip con `firegba-musica.json` (ver `docs/musica.md` y `data/firegba-musica.json`). El bucle se hace con dos fuentes y un fundido cruzado de 0,6 s (`scheduleLoop`).
- La pila de toques vive en `autoStep()` (fases `move`, `target`, `probe`, `menu`, `press`) y se ejecuta fotograma a fotograma.
