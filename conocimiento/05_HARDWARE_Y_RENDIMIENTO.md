# 05 · Hardware de la Vita y rendimiento

Especificaciones y cifras base: [../HARDWARE_VITA.md](../HARDWARE_VITA.md).

> **Relojes:** Valdis se midió a **500/222 MHz** (perfil de PSVshell puesto por el usuario). NEO Scavenger observó 333/222 como valores por defecto. Anotar siempre con qué reloj se midió.

**La consola puede mentir sobre su reloj** (leído el 30-12-2026 en los repositorios de [CBOC-Vita-Lab](https://github.com/CBOC-Vita-Lab): Melee HD y Galaxy; ✅ medir y pedir 444 comprobado en CrossCode: 332 → 442 MHz reales; ⚠️ el caso de 500 sin confirmar):
- Con un perfil de PSVshell, `scePowerGetArmClockFrequency()` puede decir 333 o 444 aunque el procesador vaya a 500. El patrón «si dice menos de 444, pedir 444» puede pisar el ajuste del usuario.
- Lo fiable es **medirlo**: un bucle `subs/bne` gasta un ciclo por vuelta, así que vueltas por microsegundo = MHz. Quedarse con la mejor de varias.
- El perfil se aplica 0,25–0,45 s después de arrancar: esperar ~1 s antes de medir y pedir. Al volver del reposo, mirar otra vez.
- Un programa propio que no pide nada va a la velocidad que tenga la consola, que de serie es 333. Ejemplo nuestro: `CrossCodeVita/src/vita/reloj.cpp` (pide 444 solo si mide menos; no toca un 500).
- Sus licencias cambian de un proyecto a otro (GPL-3.0 en Melee HD, Unlicense en Galaxy, sin licencia general en Strikers): tomar ideas y escribir lo nuestro.

## Cómo se usó cada recurso (Valdis, ✅)
| Recurso | Uso | Dato |
|---|---|---|
| Núcleo 0 | Lógica y dibujo | ~45 % (77 % en la sala más pesada) |
| Núcleo 2 | Hilo cargador de texturas y muestreador de perfiles | ~1 % |
| Núcleo 3 (CapUnlocker) | Disponible | ~12 % |
| RAM (DMR) | Heap newlib 108 MB + datos | ~317 de 335 MB |
| VRAM | Reservada por vitaGL; presupuesto de texturas 156 MB (parte pasa a RAM) | En menús la VRAM libre llegó a 4,5 MB |
| Tarjeta | Principal fuente de tirones | Una página ~130 ms; atascos de 1–2 s |

## Optimizaciones que sí sirvieron
| Cambio | Efecto |
|---|---|
| Cargador de texturas en segundo plano | Página nueva en juego: de 70–100 ms a 4–12 ms en el hilo principal |
| Precargar salas vecinas | Entran sin leer ninguna página |
| Rejilla de colisiones e índice de tiles | Entrada a salas grandes: de 650 ms a < 2 frames |
| `setvbuf(_IONBF)` y no leer dos veces el archivo grande | Arranque: de 21,6 a 7,6 s |
| Caché de caja de colisión y llamada directa a funciones | −8 a −13 % |
| Colisión precisa por filas acotadas | Rayos girados: de 100–220 ms por frame a 59–63 fps |
| Un solo reloj de 16,667 ms para frames con y sin dibujo | "GFX Low" iba a ~79 pasos/s; quedó en 59 |
| Salto de dibujo si la lógica pasa de 15,5 ms (nunca dos seguidos) | Con sobrecarga moderada: 43 → 52 pasos/s |
| El mezclador copia las voces y mezcla sin bloqueo (máx. 64) | Quita bloqueos de 22–35 ms |
| Código traducido de otra CPU (memoria del invitado en un `uint8_t *` global): declarar ese puntero `const` en las unidades traducidas | GCC lo recargaba tras cada escritura por aliasing; −15 % de instrucciones ARM. Junto con quitar comprobación de límites y copias de registros no usados: de 35 a 12 ms/frame (Momodora, 01-12-2026) |
| Perfilar en la Vita: no cronometrar llamadas de microsegundos | `sceKernelGetProcessTimeWide` es una llamada al sistema; con miles de llamadas por frame infla la medida. Medir a nivel de evento |
| Heap de 120 a 108 MB y texturas de 140 a 156 MB | Menos esperas. **Efecto secundario:** obligó a poner tope de 16 MB a la caché de efectos (cuelgue en sesión larga) |

## Descartado (no repetir sin motivo)
- `-Os`: 25 % más lento que `-O3`.
- Leer y descomprimir texturas en dos núcleos a la vez: peor (compiten por memoria).
- `HAVE_SHADER_CACHE` de vitaGL: solo para GLSL propio.
- **`vglInit*` lento = reservar RAM, no shaders** (VaganteVita, marcas dentro de vitaGL, 333 MHz): `sceKernelAllocMemBlock`
  cuesta **~17 ms por MiB** (pool RAM de 172 MiB 3,06 s; PHYCONT 26 MiB 0,46 s). `vglInitExtended` reserva por defecto casi
  toda la RAM libre. Medir cuánto se usa (`vglMemFree`) y pedir solo eso con `vglInitWithCustomThreshold` (umbral de RAM =
  libre − lo deseado; umbral de PHYCONT = todo lo libre → sin pool). VaganteVita: 4,1 s → 1,26 s. Cargar `libshacccg` costaba
  solo ~0,4 s (se puede retrasar con un parche: arrancarlo al fallar la caché de shaders).
- **Un hilo de carga que reserva memoria sin parar puede dejar bloqueado al principal** (VaganteVita: el primer dibujo y abrir la
  música esperaban ~1,9 s, exactamente hasta que el hilo del núcleo 1 terminaba, aun con el principal fijo en el núcleo 0;
  causa probable: el cerrojo de `malloc`). Hacer en el hilo principal lo que reserva memoria (calentamiento, música) **antes**
  de lanzar la carga. Y fijar el hilo principal al núcleo 0 (`sceKernelChangeThreadCpuAffinityMask`).
- **Medir los pools de vitaGL** con `vglMemTotal`/`vglMemFree` (`VGL_MEM_VRAM`, `RAM`, `PHYCONT`, `BUDGET`). Con
  `vglInitExtended(0, 960, 544, 16 MiB, …)`: VRAM 96 MiB, RAM 172 MiB, PHYCONT 26 MiB.
- **vitaGL libera la VRAM frames después de `glDeleteTextures`**: para medir, presentar unos frames vacíos (~70 ms).
- **DXT5 al vuelo, cifras de Vagante** (2393 imágenes, 98,3 MiB en RGBA): en RGBA no caben en 96 MiB de VRAM; en DXT5 ocupan
  37 MiB y el pixel art se ve igual, pero comprimir en la consola cuesta 40 s → comprimir una vez y guardar en caché.
- La opción ARM del AOT de consola: funciona pero no aporta.

## Presupuesto de enemigos
- Coste inicial ~0,9–1 ms de lógica por enemigo activo; tras optimizar los scripts comunes, ~0,24–0,32 ms en sewer_11.
- ⚠️ Depende de la sala y del tipo de enemigo: **medir antes de multiplicar enemigos**.
- El PC es ~20–30 veces más rápido que la Vita por enemigo: el rendimiento **se mide en la consola**.

## Cómo medir
- Primero `proffases` (casi gratis) o el muestreador en otro núcleo. Un perfil que cronometra cada llamada infla la lógica 3–4×: sirve para proporciones, no para cifras.
- Recorrido automático de **todas** las salas con una línea de resultado por sala.
- Prueba de estrés: añadir enemigos por tandas hasta caer de 60.
- Sesión larga (≥ 60 min) con botones al azar para fugas: la memoria debe estabilizarse.
- Etiquetar cuellos de botella: `[CPU-bound]`, `[GPU-bound]`, `[VMEM-bound]`, `[RAM-bound]`, `[bandwidth-bound]`.
- Clasificación: ✅ ≥ 58 fps · 🟡 30–58 (solo salas exigentes, con lógica a 60) · ❌ < 30.

## Gráficos: trampas
- Una textura subida **a mitad de frame** puede quedar vacía en la GPU: volver a subirla al empezar el siguiente.
- Máximo 4096 px por lado.
- Cierres por error de GPU vistos con el reloj subido en PSVshell (⚠️ causa sin confirmar; aparcado).
- **Carga en segundo plano sin tirones** (VaganteVita, `ResourceManager`): leer y descodificar en otro núcleo; en el hilo
  principal subir a la GPU ~1 ms por frame y las imágenes grandes por franjas (`glTexSubImage2D`, 32 KiB): una de 1 MiB de
  golpe costaba 8,5 ms y alargaba el frame. Más de ~3 ms extra en el hilo principal ya da frames de 20 ms. Recorrer un índice
  de miles de nombres (~7 ms) también, mejor en el hilo de carga. Leer con `sceIoPread` (sin lseek) para compartir el archivo.
- **DXT5 sin el compresor de vitaGL** (VaganteVita, 18-12): comprimir en un hilo de carga con un compresor propio (por bloque,
  los dos colores más alejados: bien para pixel art) y subir con `glCompressedTexImage2D(GL_COMPRESSED_RGBA_S3TC_DXT5_EXT)`
  en orden estándar de bloques; vitaGL lo reordena. Guardar el resultado por grupo en ux0 y leerlo de una vez: 621 imágenes
  en 0,6 s (5 MiB) en vez de 2,5 s de PNG; VRAM a 2/5. La primera vez cuesta (3,4 s de compresión para 352 imágenes).
- **El recorte (`glScissor`) de vitaGL no es gratis** (Rivals, 21-12, medido en una PCH-1101 a 222 MHz de GPU): cada `glScissor`,
  `glEnable(GL_SCISSOR_TEST)` o `glDisable(GL_SCISSOR_TEST)`, aunque no cambie nada, vuelve a pintar una máscara de pantalla
  completa en el siguiente dibujo: ~60 µs de GPU por dibujo. Guardar el último recorte y llamar solo si cambia (y tratar el
  que abarca toda la superficie como «sin recorte»): de 17,1 a 9,5 ms de GPU por imagen en un menú con muchos recortes.
- **Cada superficie de 960x540 cuesta ~1,35 ms de GPU solo por abrirla y cerrarla** (Rivals, 21-12): no pintar en las que se
  borran antes de usarse y no copiar superficies enteras que nadie lee después ahorró 3 ms por imagen.
- **Tres vías que no hay que volver a probar a ciegas** (CrossCode, 24-12): `-mthumb` ya es lo que usa por defecto el compilador
  de vitasdk; `scePerf` (contadores del procesador) no carga en consolas comerciales (`0x805a1000`); pedir memoria por adelantado
  (`__builtin_prefetch`) en recorridos de cientos de objetos dio solo un 0,4 %. Para diferencias pequeñas, alternar con y sin la
  mejora por bloques de imágenes en la misma partida: dos pasadas sueltas no bastan.
- **Medidor por muestras en consola comercial** (CrossCode, 24-12): `sceKernelSuspendThreadForVM`, `sceKernelGetThreadContextForVM` y
  `sceKernelResumeThreadForVM` (`-lSceKernelThreadMgr_stub`) sí funcionan sin permisos especiales. El primer dato de cada ficha es su
  tamaño: 88 (registros) y 264 (coma flotante); con otro valor da `0x8002000B`. Posiciones: 1 estado, 2–14 r0–r12, 15 sp, 16 lr, 17 pc.
  Con el hilo parado no reservar memoria ni escribir, y comprobar con `sceKernelFindMemBlockByAddr` todo puntero que se siga: sin eso
  se bloqueó el juego. Frena alrededor de un 5 %.
- **Medir recorridos largos**: el peor tramo de CrossCode (enemigos huyendo) empezaba después de donde acababan las pruebas cortas.
- Si el control de la consola da `unknown ca` de repente, probar `session connect` antes de volver a emparejar.

## Música OGG a mitad de coste (WonderLabyrinthVita, 30-12)
Medido en una PCH a 444 MHz, música estéreo de 44,1 kHz a 128 kb/s: de 1,36 a 0,82 ms por imagen, en el núcleo del sonido.
- La `libvorbis` del VitaSDK no usa NEON, y `ov_read` llama a `rint()` en cada muestra. Con `ov_read_float` se suma directo a la mezcla (los picos
  que pasan de 1 ya no se recortan antes de aplicar el volumen).
- Su transformada (`mdct_backward`) se cambia sin recompilar la biblioteca: `-Wl,--wrap=mdct_backward` y una propia de 4 en 4:
  `WonderLabyrinthVita/motor/src/mdct_rapida.cpp` (error relativo 3e-7 frente a la original, en el PC y en la Vita).
- Ese archivo necesita `-ffast-math`: sin él, GCC no usa NEON con decimales en ARMv7. Comprobarlo con `objdump` (`vmul.f32 q…`).
