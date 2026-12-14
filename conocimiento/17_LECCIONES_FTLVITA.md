# 17 · Lecciones de FTLVita (FTL: Faster Than Light en Vita, ruta C++ limpia)

Proyecto: `D:\Proyectos\FTLVita`; código en `third_party/ftl-psp`, subido a `Botarguirix/FTLVita`. Hecho del 12 al 14-12-2026.
Estado: ✅ funciona en la Vita (60 fps); queda la partida completa de prueba (la hace el usuario).

## 1. Camino elegido (y por qué)
- Se descartó traducir el juego original (xftl + Clearwing → C++ híbrido). Se usó **ftl-psp** de Monk1mmmmm (reimplementación limpia del motor para PSP, MIT) y se le añadió un **backend de Vita** (`src/platform/vita/`, vitaGL con función fija, pantalla lógica 480×272 dibujada a 960×544).
- Ventaja clave: el motor ya separa todo lo de plataforma en `platform.h`. Un port a Vita de un motor así son ~700 líneas de plataforma, no un runner.
- **Datos**: el usuario convierte su `ftl.dat` en el PC (`tools/convert.py --hd`) y copia `FTLPSP.PAK` + el exe del juego a `ux0:data/FTLPSP/`. El repo y el VPK no llevan nada del juego → mismo patrón que [16](16_CONVERTIDOR_EN_PC.md).
- Dar siempre el crédito del motor original en el README (se hizo).

## 2. Hitos
| Hito | Resultado |
|---|---|
| Backend Vita (vídeo, mando, audio, guardado) | ✅ 60 fps estables en Vita .62, firmware 3.65 |
| Dos vistas: Vita (HD, arte al doble) y PSP (480×272 ×2) | ✅ se elige en Options → Display; el PAK `--hd` trae las dos |
| Menú MODS (Select+Start): fuente, táctil, vista | ✅ ver [14](14_FUENTES_EN_MODS.md) |
| 15 fuentes TTF dentro del VPK + las del usuario | ✅ medido: 2–6 s al cambiar |
| Táctil frontal en combate y menús | ✅ ver [../guias/TOUCH_MENUS_Y_COMBATE.md](../guias/TOUCH_MENUS_Y_COMBATE.md) |
| Pausas al cambiar de escena | 🟡 título 868→313 ms, mapa 1095→294 ms, cargar partida 1554→1010 ms |
| Teclado del sistema (IME) para nombres | ✅ abre; ASCII solo |
| LiveArea + VPK de publicación + guía de instalación | ✅ |

## 3. Lecciones técnicas
- **`vita-elf-create` se cae (0xC0000374) si el código acaba cerca de un límite de 64 KB.** No es un fallo de tu código: aparece al añadir unas líneas y se va al quitarlas. Arreglo en CMake: generar un script de enlace desde `ld --verbose` cambiando `DATA_SEGMENT_ALIGN (0x10000, 0x10000)` por `ALIGN(. + 0x4000, 0x10000)` y pasarlo con `-Wl,-T`. Bisecar por tamaño antes de culpar a la lógica.
- **Lecturas con `fread` en la Vita = una `sceIoRead` por cada ~1 KB** (el búfer de newlib es diminuto): ~8 ms por textura. Cambiar a `fileno` + `lseek` + `read` con una llamada por entrada bajó las pausas un 35–73 %. (Mismo hallazgo que Valdis/Rivals en la tabla de [13](13_COMPARATIVA_DE_PROYECTOS.md).) `fileno` no está declarada con `-std=c++17`: `extern "C" int fileno(FILE*);`.
- **Lectura anticipada de 256 KB: empeoró** (111 → 469 ms) porque las texturas de una escena no están seguidas en el archivo. Medir antes de dejarla.
- **Instrumentar pausas**: registrar cualquier frame >100 ms con texturas leídas, bytes del PAK, ms de archivo y ms de descompresión. En FTLVita la subida a GPU era despreciable; el coste era E/S + inflate.
- **Fuentes TTF con stb_truetype**: rasterizar al doble en un atlas y conservar las métricas de la fuente original (altura de línea, base, avance) para que ningún texto se mueva. Escala por la altura de la «H»; limitar para que la «n» no pase de 1,1× el avance original. Caracteres que falten → la fuente original como respaldo (si no, salen en blanco).
- **Aplicar la fuente al pulsar X o al cerrar el menú, no en cada pulsación**: cambiarla tarda segundos y congelaba el juego.
- **`vita-pack-vpk` falla con espacios en nombres de archivo**: usar `_` y mostrar espacios en el menú.
- **Teclado del sistema**: `sceImeDialogInit` y luego `vglSwapBuffers(GL_TRUE)` cada frame mientras esté abierto (vitaGL dibuja los diálogos comunes); no leer el mando mientras tanto. Con el diálogo abierto `screen capture` devuelve `frame_unavailable`: es normal. Enlazar `SceIme_stub` y `SceCommonDialog_stub`.
- **LiveArea**: todas las PNG de 8 bits con paleta ([../guias/LIVEAREA.md](../guias/LIVEAREA.md)); añadir `pic0.png`. El arte del juego va en `local/` (gitignored) y CMake lo incluye solo si existe.

## 4. Trucos de prueba con vita-agent (FTLVita)
- `env.txt` en `ux0:data/FTLPSP/` acepta variables de prueba (`FTLPSP_PRESS="frame:mask,..."`, `FTLPSP_TOUCH="frame:x:y,..."`, `FTLPSP_HANGAR=1`). **Las coordenadas de FTLPSP_TOUCH son lógicas (480×272), no del panel.**
- Subir sobre un archivo existente no surte efecto: subir con otro nombre y `fs move`. Si el destino ya existe, `move` da `stale`: primero apartar el viejo (`move env.txt env_oldN.txt`). `fs delete` no existe. Comprobar en el log que salen las líneas `env:`.
- Los volcados `psp2core` tras `app close` los provoca el cierre de la herramienta, no el juego.
- Verificado por pantalla: título, hangar, fuentes (4 de 15), táctil en combate y título. Solo por código: tienda, nave, eventos, mapa y fin de partida por toque, IME (abre, sin ver pantalla).
