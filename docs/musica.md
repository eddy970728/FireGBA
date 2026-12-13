# Música remasterizada

FireGBA puede tocar tus propios audios en lugar de la música original de Fire Emblem: The Sacred Stones. Las canciones que no tengas siguen sonando con la música del juego y el sonido mejorado.

## Cómo cargar las pistas

1. Abre el menú (☰) → **Música remasterizada** → **Añadir pistas**.
2. Elige uno o varios archivos de audio (mp3, m4a/aac, ogg, opus, wav, flac).
3. FireGBA asigna cada archivo a una canción por su nombre. Revisa la lista y corrige la canción con el desplegable si hace falta.

Las pistas se guardan en el navegador del teléfono, igual que la ROM. No se suben a ningún sitio y **no deben subirse a este repositorio** (es público).

## Nombres de archivo

El nombre tiene que contener el título de la canción tal como aparece en el Sound Room del juego. Mayúsculas, acentos, signos y números de pista no importan: `01 - Lyon (Remastered).mp3` se reconoce como *Lyon*.

- Si dos títulos encajan, gana el más largo: `Lyon (Organ Arrangement).mp3` no se confunde con `Lyon`.
- Para forzar una canción, empieza el nombre con su ID en hexadecimal: `0x2C cualquier nombre.mp3`.
- Las canciones con dos versiones usan (A) y (B): `Victory Song (B).mp3`. Sin letra se asigna la (A).

### Bucle

Por defecto la pista entera se repite. Si tu remaster tiene una introducción que no debe repetirse, añade los segundos del bucle al nombre:

```
Lyon [loop 12.5-98.2].mp3
```

La pista empieza en 0, llega a 98,2 s y vuelve a 12,5 s.

## Canciones del juego

| ID | Canción | ID | Canción |
| --- | --- | --- | --- |
| 0x01 | The Valiant | 0x24 | Advance |
| 0x02 | Main Theme (Extended) | 0x25 | Tension |
| 0x03 | Prologue | 0x26 | Raid |
| 0x04 | The Beginning | 0x27 | Reunion |
| 0x05 | Treasured Memories | 0x28 | Indignation |
| 0x06 | Grim Journey | 0x29 | Sorrow |
| 0x07 | Ties of Friendship | 0x2A | Laughter |
| 0x08 | Ray of Hope | 0x2B | Legacy |
| 0x09 | Distant Roads | 0x2C | Lyon |
| 0x0A | Rise Above | 0x2D | Lost Heart |
| 0x0B | Follow Me | 0x2E | Solve the Riddle |
| 0x0C | Determination | 0x2F | Lights in the Dark |
| 0x0D | Truth, Despair and Hope | 0x30 | Comrades |
| 0x0E | Land of Promise | 0x31 | Victory |
| 0x0F | Binding Vow | 0x32 | Into the Shadow of Victory |
| 0x10 | Grasp at Victory | 0x33 | Main Theme (Reprise) |
| 0x11 | Shadows Approach | 0x34 | Combat Preparation |
| 0x12 | Confront the Past | 0x35 | Shops |
| 0x13 | Shadow of the Enemy | 0x36 | Armories |
| 0x14 | Assault | 0x37 | Bonds |
| 0x15 | From the Darkness | 0x38 | Colosseum Entrance |
| 0x16 | Twisted Shadows (A) | 0x39 | In the Colosseum |
| 0x17 | Twisted Shadows (B) | 0x3A | Colosseum Victory |
| 0x18 | Envoy from the Dark | 0x3B | Colosseum Defeat |
| 0x19 | Attack | 0x3C | Victory Song (A) |
| 0x1A | Defense | 0x3D | Victory Song (B) |
| 0x1B | The Battle Must Be Won | 0x3E | Game Over |
| 0x1C | Powerful Foe | 0x3F | In Sorrow's Shroud |
| 0x1D | The Prince's Despair | 0x40 | Records |
| 0x1E | Return of the Demon King | 0x41 | Victory and the Future |
| 0x1F | Sacred Strength | 0x42 | Fly with the Breeze |
| 0x20 | Tethys | 0x43 | Main Theme |
| 0x21 | Healing | 0x44 | Lyon (Organ Arrangement) |
| 0x22 | Curing | 0x45 | The Final Battle |
| 0x23 | To a Higher Place | 0x46 | Epilogue |

Los nombres salen de `include/constants/songs.h` del proyecto de descompilación [fireemblem8u](https://github.com/FireEmblemUniverse/fireemblem8u). Los IDs a partir de 0x47 son efectos de sonido y jingles cortos.

## Cómo funciona

- En cada fotograma se lee la canción que pidió el juego (`gSoundSt`, 0x02024E5C: ID en +0x04, «sonando» en +0x06).
- Si hay un remaster de esa canción, se baja a 0 el volumen de las pistas de los dos reproductores de música del motor m4a (0x03006440 y 0x03006650). La secuencia sigue corriendo, así que el juego no nota nada, y los efectos de sonido siguen saliendo normalmente.
- El remaster suena por Web Audio con un fundido corto al entrar y al salir.
- Si un reproductor no tiene el identificador del motor m4a (0x68736D53 en +0x34), FireGBA no escribe nada en él.
- Para comprobarlo en el juego: menú → **Ver datos de memoria** muestra la canción actual y si suena un remaster.
