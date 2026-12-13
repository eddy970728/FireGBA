# Memoria de Fire Emblem: The Sacred Stones (FE8)

Referencia rápida para FireGBA. Direcciones de la descompilación [fireemblem8u](https://github.com/FireEmblemUniverse/fireemblem8u) (versión USA), comprobadas en la europea (BE8P) para las que usa FireGBA. Las que aún no se han probado en la europea están marcadas con *(sin probar en BE8P)*.

La versión completa y comentada (fórmulas, ideas de interfaz, mejoras) está en el documento «FireGBA: lectura de RAM de Fire Emblem Sacred Stones» de claude.ai.

## Direcciones principales

| Dirección | Nombre | Contenido |
| --- | --- | --- |
| 0x0202BCB0 | gBmSt | Cámara px +0x0C, cursor casillas +0x14, cursor px +0x20, cámara máx +0x28 |
| 0x0202BCF0 | gPlaySt | Oro +0x08, niebla +0x0D, capítulo +0x0E, fase +0x0F, turno +0x10, bits +0x14 (0x10 preparación, 0x40 difícil), clima +0x15, ruta +0x1B |
| 0x0202BE44 | gActiveUnitId | Unidad seleccionada *(sin probar en BE8P)* |
| 0x0202BE4C | gUnitArrayBlue | 62 unidades propias (0x48 bytes) |
| 0x0202CFBC | gUnitArrayRed | 50 enemigos |
| 0x0202DDCC | gUnitArrayGreen | 20 aliados |
| 0x0202E4D4 | gBmMapSize | Ancho, alto (s16) |
| 0x0202E4D8–0x0202E4F0 | gBmMap* | Punteros a filas: unidad, terreno, movimiento, alcance, niebla, oculto, otro *(sin probar en BE8P)* |
| 0x0203A4EC / 0x0203A56C | gBattleActor / gBattleTarget | BattleUnit de 0x80 bytes *(sin probar en BE8P)* |
| 0x0203A5EC | gBattleHitArray | Golpes del combate (u32) *(sin probar en BE8P)* |
| 0x0203A614 | sTrapPool | 64 trampas de 8 bytes *(sin probar en BE8P)* |
| 0x0203A81C | gConvoyItemArray | 100 objetos *(sin probar en BE8P)* |
| 0x0203A958 | gActionData | Última acción (tipo en +0x11) *(sin probar en BE8P)* |
| 0x02024E5C | gSoundSt | Canción +0x04 (u16), sonando +0x06 |
| 0x02024E68 | sProcArray | 64 procesos de 0x6C bytes; nombre (puntero a ASCII) en +0x10 *(sin probar en BE8P)* |
| 0x03004E50 | gActiveUnit | Puntero a la unidad activa *(sin probar en BE8P)* |
| 0x03005250 / 0x03005270 | Banderas | Permanentes (101+) / del capítulo (1–100) *(sin probar en BE8P)* |
| 0x03005280 | gGMData | Mapa del mundo *(sin probar en BE8P)* |
| 0x03006440 / 0x03006650 | gMPlayInfo_BGM1 / BGM2 | Reproductores de música m4a |

## Unidad (0x48 bytes)

| Offset | Campo | Offset | Campo |
| --- | --- | --- | --- |
| +0x00 | Puntero a personaje (ID en su +0x04) | +0x14 | Fue/Mag |
| +0x04 | Puntero a clase (ID en su +0x04) | +0x15 | Habilidad |
| +0x08 | Nivel | +0x16 | Velocidad |
| +0x09 | Experiencia | +0x17 | Defensa |
| +0x0B | Índice (facción en bits 6–7) | +0x18 | Resistencia |
| +0x0C | Estado (u32) | +0x19 | Suerte |
| +0x10 / +0x11 | X / Y | +0x1E | 5 objetos (byte bajo ID, alto usos) |
| +0x12 / +0x13 | PV máx / PV | +0x28 | Experiencia de armas (8) |
| +0x30 | Estado alterado (bits 0–3) y turnos | +0x32 | Apoyos (7) |

Bits de estado: 0x1 oculta, 0x2 ya actuó, 0x4 muerta, 0x8 no desplegada, 0x10 rescatando, 0x20 rescatada, 0x40 ya se movió (Canto), 0x800 en balista.

## Fórmulas de combate

| Valor | Fórmula |
| --- | --- |
| Velocidad de ataque | Vel − máx(0, Peso − Con) |
| Golpe | Hab × 2 + Precisión + Sue / 2 (+15/−15 triángulo) |
| Evasión | Vel. de ataque × 2 + Sue + terreno |
| Crítico | Crítico del arma + Hab / 2 (+15 clases con bonus) |
| Daño | (Poder ± 1 de triángulo) × 3 si es eficaz, + Fue/Mag, − Def/Res − terreno; crítico ×3 |
| Golpe doble | Diferencia de velocidad de ataque ≥ 4 |

El golpe usa la media de dos números aleatorios 0–99; el crítico, uno solo.
