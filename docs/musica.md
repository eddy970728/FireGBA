# Música remasterizada

FireGBA puede tocar tus propios audios en lugar de la música original de Fire Emblem: The Sacred Stones. Las canciones que no tengas siguen sonando con la música del juego y el sonido mejorado.

## Cómo cargar las pistas

1. Abre el menú (☰) → **Música remasterizada** → **Añadir pistas**.
2. Elige el paquete `.zip` o uno o varios archivos de audio (mp3, m4a/aac, ogg, opus, wav, flac).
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

## Paquete «Fire Emblem 8 Remastered»

Eddy tiene 29 remasters de las canciones más importantes del juego (Sound Room 2 a 28, más dos versiones extra). El audio **no está en este repositorio** porque el repositorio es público y esas pistas son obra de otra persona: se cargan en el teléfono desde el paquete `FireGBA-musica.zip` (menú → Música remasterizada → Añadir pistas o .zip).

Lo que sí está aquí es la ficha del paquete, [`data/firegba-musica.json`](../data/firegba-musica.json), que va dentro del .zip y le dice a FireGBA qué canción es cada audio, dónde está el bucle y cuánto bajarle el volumen.

### Formato de `firegba-musica.json`

```json
{"version": 1, "tracks": [
  {"file": "0x02 Main Theme.m4a", "title": "Main Theme", "ids": [2, 67], "loop": {"start": 0.6, "end": 173.6}, "gain": 0.631}
]}
```

- `ids`: canciones del juego (decimal) que usan ese audio. Una lista vacía deja la pista sin asignar.
- `loop`: segundos. Al llegar a `end`, la música vuelve a `start` con un fundido cruzado de 0,6 s.
- `gain`: volumen relativo. Todas las pistas se igualaron a −16 LUFS (sonaban entre −8 y −13).

### Pistas del paquete

| ID del juego | Canción | Archivo original | Bucle | Volumen |
| --- | --- | --- | --- | --- |
| 0x02, 0x43 | Main Theme | 2 Main Theme.m4a | 0.6–173.6 s | 0.63 |
| 0x03 | Prologue | 3 Prologue.m4a | 11.6–69.2 s | 0.62 |
| 0x04 | The Beginning | 4 In The Beginning.m4a | 3.0–114.1 s | 0.60 |
| 0x05 | Treasured Memories | 5 Treasured Memories.m4a | 20.0–133.2 s | 0.65 |
| 0x06 | Grim Journey | 6 Grim Journey.m4a | 3.0–73.7 s | 0.57 |
| 0x07 | Ties of Friendship | 7 Ties of Friendship.m4a | 2.7–64.5 s | 0.57 |
| 0x08 | Ray of Hope | 8 Ray of Hope.m4a | 13.5–65.9 s | 0.39 |
| 0x09 | Distant Roads | 9 Distant Roads.m4a | 3.2–107.2 s | 0.59 |
| 0x0A | Rise Above | 10 Rise Above.m4a | 2.9–91.4 s | 0.56 |
| 0x0B | Follow Me | 11 Follow Me.m4a | 2.5–86.5 s | 0.60 |
| 0x0C | Determination | 12 Determination.m4a | 2.7–77.7 s | 0.49 |
| 0x0D | Truth, Despair and Hope | 13 Truth Despair and Hope.m4a | 3.0–98.2 s | 0.46 |
| 0x0E | Land of Promise | 14 Land of Promise.m4a | 4.5–75.4 s | 0.65 |
| 0x0F | Binding Vow | 15 Binding Vow.m4a | 2.9–65.0 s | 0.43 |
| 0x10 | Grasp at Victory | 16 Grasp at Victory.m4a | 3.0–42.4 s | 0.64 |
| 0x12 | Confront the Past | 17 Confront the Past.m4a | 2.7–83.0 s | 0.63 |
| 0x11 | Shadows Approach | 18 Shadows Approach.m4a | 2.9–95.5 s | 0.62 |
| 0x13 | Shadow of the Enemy | 19 Shadow of the Enemy.m4a | 3.0–94.6 s | 0.48 |
| 0x14 | Assault | 20 Assault.m4a | 11.4–79.3 s | 0.53 |
| 0x15 | From the Darkness | 21 From the Darkness.m4a | 9.7–70.9 s | 0.40 |
| 0x16 | Twisted Shadows (A) | 22 Twisted Shadows A.m4a | 2.9–74.9 s | 0.48 |
| 0x17 | Twisted Shadows (B) | 23 Twisted Shadows B.m4a | 2.9–75.2 s | 0.72 |
| 0x18 | Envoy from the Dark | 24 Envoy of the Darkness.m4a | 2.7–84.1 s | 0.56 |
| 0x19 | Attack | 25 Attack.m4a | 2.9–26.3 s | 0.57 |
| 0x1A | Defense | 26 Defense.m4a | 2.7–29.4 s | 0.54 |
| 0x1B | The Battle Must Be Won | 27 Battle Must Be Won.m4a | 6.1–28.3 s | 0.56 |
| 0x1C | Powerful Foe | 28 Powerful Foe.m4a | 3.4–25.7 s | 0.40 |
| — | The Battle Must Be Won II (extra) | 27 Battle Must Be Won II.m4a | 6.2–28.5 s | 0.52 |
| — | Powerful Foe Finale (extra) | 28 Powerful Foe (Finale).m4a | 3.2–25.4 s | 0.39 |

Notas:

- El remaster numera las pistas con el orden del Sound Room, que no siempre coincide con el ID: *Confront the Past* es la 17 del Sound Room pero la canción 0x12, y *Shadows Approach* es la 18 pero la 0x11.
- *Main Theme* suena en las dos canciones de la pantalla de título (0x02 y 0x43) y se repite entera.
- «Prologue (1)» era el mismo audio que «Prologue» y no se incluyó.
- *The Battle Must Be Won II* y *Powerful Foe (Finale)* no tienen una canción propia en el juego: van sin asignar por si quieres usarlas en lugar de las normales.
- Los bucles se detectaron analizando dónde se repite la música. Si alguno salta en un mal momento, se puede corregir el `loop` de esa pista en el .json y volver a cargar el paquete.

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
