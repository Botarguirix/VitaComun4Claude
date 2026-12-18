# PS Vita — hardware, presupuestos y mediciones reales

Leyenda: ✅ medido en consola (proyecto y fecha) · 📄 dato de documentación/especificación.

## Especificaciones
| Pieza | Dato |
|---|---|
| CPU | ARM Cortex-A9 MPCore, 4 núcleos (3 para apps; el 4.º con CapUnlocker), NEON, 32 bits 📄 |
| GPU | PowerVR SGX543MP4+ (TBDR: dibujo por teselas; evitar pases extra que vacíen teselas) 📄 |
| API gráfica | sceGxm nativo; vitaGL (OpenGL fijo/GLSL sobre sceGxm); vkvita (Vulkan 1.0, GPL-3.0, sin compute) 📄 |
| RAM | 512 MB totales; para la app ~256 MB, hasta ~381 MiB con DMR 📄 |
| VRAM (CDRAM) | 128 MB; ~112 MiB utilizables 📄 |
| Pantalla | 960×544, 5"; táctil frontal 1920×1088 (mitad de resolución en píxeles) y panel trasero 📄 |
| Relojes | Por defecto 333 MHz CPU / 222 MHz GPU (bus 222); hasta 444 / 500 MHz CPU con PSVshell 📄 |

## Mediciones reales
| Qué | Resultado | Fuente |
|---|---|---|
| Relojes por defecto observados | 333 / 222 / bus 222 MHz | ✅ NEO Scavenger, 20-11-2026 |
| 30 fps bloqueados | **30,0 fps**, frame máx. 33,4 ms, 0 lentos. `vglSwapBuffers` **no bloquea**: limitar con `sceDisplayGetVcount()` esperando 2 vblanks | ✅ NEO 20-11 |
| 60 fps con lógica AOT (GameMaker) | 60 fps en salas pesadas, 0,32 % frames perdidos en 245 salas | ✅ Valdis 19-11 |
| Mayor bloque `USER_RW` reservable (sin vitaGL, heap newlib 64 MB ya tomado) | ~176 MB | ✅ NEO 20-11 |
| Memoria que toma `vglInitExtended(0, 960, 544, 24 MB, ...)` | ~117 MB RAM + ~81 MB VRAM | ✅ NEO 20-11 |
| RAM usada por un juego completo con DMR | 317 de 335 MB | ✅ Valdis 19-11 |
| Lectura de `ux0:` con `fread` de newlib | **~3 MB/s** (4 MB en 1,37 s) → usar `sceIoRead` con bloques grandes | ✅ NEO 20-11 |
| Subida de textura a GPU (RGBA, hasta 4 MB) | 7,5–17,8 ms → repartir entre frames | ✅ NEO 20-11 |
| Decodificar PNG en la consola | ~12,9 ms por imagen → decodificar en PC/instalación (paquete propio) | ✅ port antiguo de NEO |
| Coste por enemigo activo (lógica GameMaker AOT) | ~0,9 ms | ✅ Valdis |
| Afinidad de hilo al núcleo 2 | máscara `0x40000` (`0x10000`, `0x20000`, `0x40000` = núcleos 0, 1, 2) | ✅ NEO 20-11 |

## Presupuestos por defecto para un port
- **Frame:** 33,3 ms (30 fps) o 16,7 ms (60 fps), bloqueado por vcount.
- **RAM:** < 381 MiB con DMR (medir con una sonda al arrancar; informar en cada build). **VRAM:** < 112 MiB.
- **Audio:** < 1 ms por frame (mezclador sin bloqueos; streaming para música).
- **Texturas:** el máximo es 4096 px por lado; partir tiras más largas. Para muchas imágenes: DXT5 + LZ4 y carga por escena.
- **Núcleos:** hilo principal + cargador (núcleo 2) + audio; el 4.º núcleo solo con CapUnlocker.

## Lecciones (evitan horas)
- `vita-elf-create.exe` (Windows) a veces se cae con **0xC0000374** según la disposición del binario: cambiar optimización (`-O2` en vez de `-O3`) o añadir relleno.
  - Causa vista en VaganteVita (build 103): el segmento de código justo por debajo de 1 MiB (0xff8fc); los datos que añade la herramienta lo pasan por encima del segmento siguiente (0x81100000). Mirar con `vita-elf-create -v` el tamaño del segmento 0; arreglo: un relleno que se use de verdad (leído con `volatile`, si no el compilador lo quita) para pasar de 1 MiB.
- Plugins del agente: hace falta `make` de MSYS2 en el PATH, el fuente de Mbed TLS 3.6.7 y `libk` (vdpm).
- `vdpm` hay que lanzarlo dentro de MSYS2 (`C:/msys64/usr/bin/bash -lc ...`).
- En Git Bash los ejecutables de VitaSDK pueden salir con 127 por DLL: lanzarlos desde `cmd`/PowerShell o con el PATH de MSYS2.
- La Vita y el PC deben estar en la **misma subred**; un segundo router (192.168.3.x frente a 192.168.1.x) impide el agente.
- LiveArea: PNG de 8 bits con paleta o error 0x8010113D.
