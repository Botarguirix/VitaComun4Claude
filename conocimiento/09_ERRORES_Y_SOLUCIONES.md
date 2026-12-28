# 09 · Errores vistos y su solución

Buscar aquí el síntoma antes de investigar.

## Compilación y herramientas
| Síntoma | Causa | Solución |
|---|---|---|
| `vita-elf-create` 0xC0000374 | Fallo del SDK según la disposición del binario | Cambiar el relleno (`vs_pad_probe`) u optimización |
| Ejecutable de PC sale sin imprimir (rc 127) | Faltan DLL | PATH con `msys64/ucrt64/bin` |
| Segfault del traductor AOT sin mensaje | No existía la carpeta de salida | `mkdir -p` antes; el programa debe crearla |
| Registro de compilación sin `EXIT` ni error | Proceso cortado (reinicio, suspensión) | PC despierto; relanzar |
| `vita-pack-vpk` se cae (0xC0000005) al empaquetar fuentes | Nombres de archivo con espacios | Copiarlos con `_` ([14](14_FUENTES_EN_MODS.md)) |
| Pruebas que "no cambian" tras editar | La compilación falló y se usó el binario viejo | Comprobar el código de salida |
| `missing terminating " character` tras parchear | `sed`/heredoc convirtió `\n` dentro de una cadena C | Editar con la herramienta de edición o un script Python |
| Recompila todo el AOT | Se tocó una cabecera incluida por el código generado | `extern` en un `.cpp` |
| La conversión falla por una carpeta | No se creaba `vsdata/snd` | Crear las carpetas antes |

## Consola y agente
| Síntoma | Causa | Solución |
|---|---|---|
| El agente responde de otra consola | La configuración apunta a otra IP | Configuración separada por consola; verificar IP |
| `client_error: No such file` en `input submit` | Ruta relativa | Ruta absoluta `/mnt/...` |
| Emparejamiento: *Remote end closed* | No se aceptó en la consola | Ver 07 |
| Subida "completa" pero el archivo no aparece | Ruta reutilizada | Nombre único y `fs move` |
| Partidas desaparecidas | `fs trash` diferido | `fs move` a `pruebas/` |
| Log congelado | Se descargó con el juego abierto | Cerrar y mover el log |
| Subidas con `client_error` / `TLSV1_ALERT_UNKNOWN_CA` | La sesión del agente se descolgó | `session connect` con el mismo lanzador (no vuelve a emparejar) ([22](22_LECCIONES_DEADESTATE.md)) |
| El juego se juega solo al abrirlo el usuario | Quedó `guion.txt` de una prueba automática | Apartarlo (y las opciones guardadas) al terminar cada tanda ([22](22_LECCIONES_DEADESTATE.md)) |
| `screen capture` da siempre `frame_unavailable` (`stage: pool`), también en el menú | El agente se queda sin memoria de captura | Con la consola reservada y nada abierto, `system reboot`: vuelve en unos 50 s y captura (Dead Estate, 25-12-2026) |
| `0x8010113D` al instalar | PNG de LiveArea incorrectas | 8 bits, modo P, paleta de 768 |

## En el juego
| Síntoma | Causa | Solución |
|---|---|---|
| El VPK AOT va lento o el registro dice que interpreta todo | Los datos de la consola no son los usados al compilar | Comparar huellas, poner el archivo admitido y reconvertir; ver 06 |
| Sprites o retratos vacíos | Textura subida a mitad de frame | Re-subirla entre frames |
| Ataques sin animación | Página pedida en mitad del combate; tira > 4096 px | Precargar la familia `anim_<nombre>_*`; partir tiras |
| Cuelgue tras sesión larga (abrir cofre) | Caché de sonidos sin límite; `malloc` sin comprobar | Tope de 16 MB, descartar el menos usado y comprobar `malloc` |
| Tirón de 1,3 s al aparecer un jefe | `audio_sound_length` leía el WAV entero | Leer solo la cabecera y recordarla |
| 22–35 ms por sonido | El mezclador retenía el bloqueo | Copiar voces y mezclar sin bloqueo |
| 10–30 fps con rayos girados | Colisión precisa sobre toda la caja | Preparar una vez por instancia y acotar columnas por fila |
| Juego acelerado con "GFX Low" | El frame sin dibujo no seguía el mismo reloj | Reloj único de 16,667 ms |
| Salir → pantalla colgada | `game_restart()` ignorado | Implementarlo como GMS1 |
| Personaje delante/detrás mal al bajar del tren | El End Step reponía `depth` en el mismo frame | Corrección específica en el port |
| Icono de objeto equivocado | La animación avanzaba después del End Step | Avanzarla al principio del paso |
| Variables perdidas en salas | Código de sala sin `self` | Instancia dummy id 0 |
| Enemigos creados por código se comportan raro | Les falta el código de creación de la instancia colocada | Rellenar valores o ejecutar ese código |
| Cuelgue "cargando" tras compilar con `-Os` | En realidad era el bloqueo del log por el agente | No leer el log en vivo |

## Dumps
`psp2core-*.psp2dmp` en `ux0:data`: analizarlos (en Valdis, `tools/vita_core.py`) y que el runner anote en su log los volcados nuevos al arrancar. Los volcados `GPUCRASH` no dan dirección ni causa; ahí ayuda la telemetría propia (memoria cada 15 s y en cada cambio de sala).

## Abierto
- Error de GPU que apaga la consola (⚠️ visto con relojes subidos y VRAM muy baja en menús; sin causa confirmada).
- Un cuelgue suelto al entrar en una sala con un personaje, no reproducido en 27 intentos.

## Traducción de código x86 (Momodora, 30-11-2026)
| Síntoma | Causa | Solución |
|---|---|---|
| Floats distintos del x86 solo en la Vita | La Vita arranca con FPSCR 0x03000000 (FZ + DN) | Quitar FZ/DN en el hilo, `-fno-tree-vectorize` y reglas de NaN de SSE (✅ bit-exacto) |
| `malloc` de 82 MB falla | Heap por defecto pequeño | Leer por bloques |
| Lanzar una app con el agente corta el FTP | Cierra VitaShell | Usar `fs upload/download` del agente |

## Vita: superficie dibujada sobre sí misma (GPU por baldosas) — Momodora, 01-12-2026 ✅
Síntoma: un efecto de pantalla completa (overlay) se acumula frame a frame hasta saturar (todo amarillo/rojo); en PC se ve bien.
Causa: el juego hace `surface_set_target(S); draw_surface(S, …)` con un shader. En la Vita (GXM, por baldosas) el contenido de S no
está en memoria hasta cerrar la escena: leerla a mitad devuelve el frame anterior. Solución: si la textura que se va a dibujar es el
destino actual, copiarla antes a una superficie temporal (cambiar de destino obliga a vitaGL a cerrar la escena y escribir memoria).

## vitaGL y shaders GLSL de GameMaker — Momodora, 01-12-2026 ✅
- `glGetUniformLocation(p, "gm_Matrices[4]")` devuelve -1: usar la ubicación base y subir el array de 5 matrices.
- No fiarse de `glGetFloatv(GL_PROJECTION_MATRIX)`: calcular la matriz (ortho) en el propio motor.
- Colores de vértice `GL_UNSIGNED_BYTE` normalizados salían sin normalizar (saturados): pasar el color en float.
- Las ubicaciones de uniformes son punteros grandes (normal en vitaGL).

## vita-agent: instalar con la app abierta no reemplaza el ejecutable — 01-12-2026 ✅
`app install` responde «installed» pero `ux0:app/<TITLEID>/eboot.bin` sigue siendo el viejo si la app está abierta. Cerrar la app
antes de instalar y comprobar siempre fecha y tamaño de `eboot.bin` con `fs list`. Subir cada VPK con un nombre nuevo.

### Codigo x86 traducido: un evento que "falla" cada frame repite su efecto
- Sintoma: un objeto repite sin parar una accion de una sola vez (p. ej. un cofre suelta dinero cada frame) y los fps caen a 1.
- Causa tipica: una tabla de saltos (`switch`) que el traductor no reconocio. La funcion aborta a mitad y nunca llega a la linea que
  cambia su estado. Revisar los FALLO del registro por nombre de evento.
- Patron que conviene buscar: base PIC **recargada de la pila** justo antes del salto indirecto
  (`add eax,...` + `mov eax,[eax+eax*4+desp]`), no solo la base calculada en el mismo bloque.
- Vita-elf-create que se cae (0xC0000374) con ELF grandes: el limite es el numero de entradas `.ARM.exidx` (~5000). Compilar el runner con
  `-fno-exceptions -fno-unwind-tables -fno-asynchronous-unwind-tables`.

### GameMaker 1.4: numeros de superficie
- `surface_create` da numeros de un contador que solo sube (GR_Surface_Create): un numero liberado no se reutiliza. Si el runner
  reutiliza huecos, un objeto que guarda el numero viejo de una superficie ya liberada puede liberar la de otro (en Momodora: la niebla
  liberaba la del agua y la Vita caia en `glTexImage2D`).

### Volcados psp2dmp: el eboot puede no estar en 0x81000000
- Calcular la base con la entrada del hilo principal (THREAD_INFO) menos el `Entry point` del ELF, y restarla antes de addr2line.
  Si el PC del hilo esta en el kernel (0xe000xxxx), buscar direcciones de retorno del eboot en la pila (registro 13).

### vitaGL: se cuelga tras crear ~47 framebuffers en la sesion (Momodora, 02-12-2026) ✅
- Sintoma: cuelgue de GPU (volcado `GPUCRASH`, consola que no responde) siempre en el mismo punto tras muchas salas, nunca al empezar
  cerca. Causa medida en dos Vitas (PCH-1101 y PCH-1010, fw 3.65): crear y borrar framebuffers (`glGenFramebuffers` /
  `glDeleteFramebuffers`) **agota algo que no se libera al borrarlos**; la creacion n.º ~48 de la sesion cuelga. Engancharles
  texturas nuevas (`glFramebufferTexture2D`) a framebuffers ya creados si es seguro **si se hace en frames distintos** (vitaGL purga
  lo borrado al cambiar de frame; 40 enganches en un mismo frame tambien colgaron).
- Arreglo: no borrar nunca los framebuffers. Superficie liberada -> guardarla entera para reutilizarla si se pide el mismo tamano;
  si no, quedarse con su framebuffer sin textura y engancharle la de la siguiente superficie.
- **Medido aparte en CarrionVita (15-12-2026, .61):** sin borrar ninguno, 108 framebuffers de 256x256 creados de golpe: la creacion
  pasa; cae al **dibujar en el n.º 48 distinto** (glClear con tijera -> `vglSetUniformData`, `sceGxmReserveVertexDefaultUniformBuffer`
  sin comprobar), con 46 MiB de VRAM libre, y tambien si se cierra el frame cada 32. Con **un solo framebuffer** y
  `glFramebufferTexture2D` de la textura de cada cuadro antes de dibujar, pasan los 108 en un mismo frame (3 frames seguidos) y la
  VRAM no baja. Cada framebuffer distinto usado gasta ademas ~256 KiB de VRAM que no vuelven.
- Como se localizo: un modo diagnostico que, en las salas elegidas, escribe en el acto (fopen/fclose, no el hilo de registro) una
  etiqueta antes y "ok" despues de un `glFinish` en cada fase (cambio de sala, Create, cada creacion de superficie, fondos, tiles,
  cada dibujo). La ultima etiqueta sin "ok" es la culpable. Despues, una prueba aislada al arrancar (crear/borrar N superficies)
  para medir el limite sin el juego.
- Aviso: tras un cuelgue, la captura de pantalla del agente puede mostrar un frame viejo (salia una sala anterior congelada).

**Ampliado el 08-12-2026 (Momodora) ✅:** GXM admite 48 render targets vivos; crear el 49 falla con `0x805b0027`, vitaGL no mira el error y cae
en el siguiente `glClear`. Probablemente es el mismo limite de arriba. Vigilar tambien las superficies que el juego pierde al cambiar de sala.
Detalle: [12_LECCIONES_MOMODORA.md](12_LECCIONES_MOMODORA.md), apartado 6.

### Clearwing (Java/Kotlin → C++) en 32 bits: cierre en la inicialización estática (FTL Vita, 09-12-2026) ✅ causa
- Síntoma: el VPK se cierra antes de `main` (sin ventana ni log); volcado en `registerClass` o `getArrayClass`, con
  `_GLOBAL__sub_I_*` y `__libc_init_array` en la pila.
- Causa: Clearwing guarda punteros en campos `jlong`. En ARM de 32 bits, `(intptr_t)&x` ampliado a 64 bits **no es una
  constante de enlace**: GCC rellena esas estructuras con código de arranque, en orden indefinido entre archivos, y el
  registro de clases lee estructuras aún vacías. En 64 bits (Switch, PC) no ocurre.
- Arreglo: `__attribute__((init_priority(150)))` en las definiciones `Class` y `MethodMetadata` generadas y construir las
  cachés de clase en `initVM`. Script: `D:\Proyectos\FTLVita\port\vita\tools\patch_generated.py`.
- Para leer volcados con este formato (notas `THREAD_INFO` 0x1003, base real del eboot, pila):
  `D:\Proyectos\FTLVita\port\vita\tools\core_threads.py <volcado> <elf>`.

### Demasiados objetos del kernel: GXM y libshacccg fallan antes de dibujar (FTL Vita, 13-12-2026) ✅ causa
- Síntomas: `vglInit` cae en `sceGxmGetPrecomputedVertexStateSize` (programa interno nulo) o se cuelga; libshacccg
  para en un `BKPT` de SceLibKernel en su `module_start` (hilo `SceShaccCg EntryCall`); todo funciona en una prueba
  mínima con las mismas librerías.
- Diagnóstico: envolver con `-Wl,--wrap=` `sceGxmVshInitialize`, `sceGxmMapMemory` y
  `sceGxmShaderPatcherCreateVertexProgram` (vitaGL no mira sus errores). Aquí `sceGxmVshInitialize` = **`0x8002450D`
  (`SCE_KERNEL_ERROR_UID_RL_OVERFLOW`)**. Contar objetos en el volcado (nota `SEMAPHORE_INFO`): había **2032 semáforos**.
- Causa: con pthread-embedded (VitaSDK) cada `std::mutex` usado, `std::recursive_mutex` y `std::condition_variable` es un
  semáforo del kernel, y el proceso tiene un cupo de unos 2000. Clearwing crea uno por objeto Java (`ObjectMonitor`).
- Regla: en la Vita, nada de primitivas de `std::` por objeto; usar atómicos en espacio de usuario y un punto de espera
  compartido (`vitamon` en `D:\Proyectos\FTLVita\port\vita\tools\patch_generated.py`).

## ⭐ Hito: juegos que pasan del límite de framebuffers y de VRAM con vitaGL — CarrionVita, 15-12-2026 ✅
Medido en la .61 con un nivel que en PC usa ~69 framebuffers y ~103 MiB de texturas RGBA8: antes caía; después corre estable
(240–300 s sin caer, imagen correcta en captura). Dos técnicas genéricas, en la capa GL del port (sin tocar el juego):
1. **Framebuffers virtuales.** vitaGL cae al dibujar en el framebuffer **distinto** n.º ~48 de la sesión (ver la nota de Momodora
   arriba; no es la tabla, que admite 256, ni la VRAM). El juego recibe sus propios números de framebuffer; por debajo hay **uno real
   por combinación tamaño + profundidad**, y al enlazar uno virtual se le engancha su textura (`glFramebufferTexture2D`) y su
   profundidad. Probado: 108 cuadros 256x256 dibujados en un mismo frame sin caer; el nivel quedó en 9 framebuffers reales.
   Detalles: guardar ancho/alto de cada textura en `glTexImage2D`; `glCheckFramebufferStatus` de uno sin textura -> COMPLETE;
   al borrar una textura, desengancharla del real; `GL_FRAMEBUFFER_BINDING` devuelve el número virtual. Cada framebuffer distinto
   usado gastaba además ~256 KiB de VRAM que no vuelven: con uno real por tamaño, ese gasto desaparece.
2. **DXT5 al vuelo con el compresor de vitaGL.** `glTexImage2D(..., GL_COMPRESSED_RGBA_S3TC_DXT5_EXT, w, h, 0, GL_RGBA,
   GL_UNSIGNED_BYTE, datos)` hace que vitaGL comprima él mismo (`dxt_compress`): 4 veces menos VRAM, sin herramienta en PC.
   Aplicarlo solo a texturas RGBA8 con datos, lados múltiplos de 4 y que **no** sean destino de dibujo. Muchos motores (MonoGame/FNA)
   crean la textura vacía y la rellenan con `glTexSubImage2D` del rectángulo entero: ahí también se re-especifica en DXT5. Una
   actualización parcial posterior de una textura comprimida: volver a RGBA8 antes de aplicarla. Interruptor para comparar
   (`CARRION_SINDXT`). En Carrion: VRAM libre en juego de 0,2 MiB a ~25 MiB; a simple vista, el arte pixelado no cambia.
- Además: el pool de VRAM de `vglInitWithCustomSizes` subido de 96 a 106 MiB sin problemas.
- Cómo se encontró: volcado (escritura en 0x4500 = máscara de glClear, en `vglSetUniformData` porque
  `sceGxmReserveVertexDefaultUniformBuffer` falla sin comprobarse) -> traza de GL en el arnés de PC (creaciones, tamaños, qué
  destino se dibuja en cada frame) -> prueba aislada en la Vita con marcas en disco antes y después de cada paso.
- Código de referencia: `CarrionVita/vita/nativas.c` (`vfb_real`, `g_TexImage2D`, `g_TexSubImage2D`).


## Hilos en C++: `std::mutex` que no bloquea y `fopen` desde varios hilos — CrossCodeVita, 24-12-2026 (visto en Vita3K; en consola sin comprobar)
- Síntoma: cierres al azar, unas veces al cargar y otras en pleno combate, siempre con lecturas en direcciones casi nulas (0x4, 0xc, 0x2e).
- **`std::mutex` no bloqueaba nada.** Al enlazar, `__gthread_active_p()` quedó en 0 (símbolo débil sin resolver) y `lock()` se salta
  la llamada. Cómo verlo: `arm-vita-eabi-objdump -d` de una función que use el cerrojo: antes de `pthread_mutex_lock` hay
  `movw r7,#0 / movt r7,#0 / cbz r7`. Arreglo: `pthread_mutex_t` y `pthread_mutex_lock` directos (que el salto desaparezca del código).
- `std::condition_variable::wait_for` también se cerraba: sustituido por una espera corta (`usleep(5000)`) en el hilo de carga.
- `fopen`/`fseek` desde varios hilos a la vez: cierre en `_lseek_r` (el descriptor llega nulo). Con `sceIoOpen`/`sceIoLseek`/`sceIoRead`
  no ha vuelto a pasar. Causa exacta dentro de newlib sin confirmar.
- Vita3K sale en negro en las capturas de ventana: antes de tocar el juego, probar una ventana OpenGL propia en el PC. Si tampoco sale,
  es el PC (aquí `nvidia-smi --query-gpu=display_active` decía `Disabled`). Sirven las fotos que saca el propio juego con `glReadPixels`.

## quickjs-ng 0.18.0: `splice` deja las listas lentas para siempre — CrossCodeVita, 24-12-2026 (medido en PC; en consola sin medir)
- `Array.prototype.splice` borra el final con *delete*, y eso convierte la lista rápida (`fast_array`) en una tabla de propiedades.
  No vuelve a ser rápida. Un juego que quita objetos de sus listas con `splice` acaba con casi todas sus listas lentas.
- Cómo verlo: un aviso en `convert_fast_array_to_array` que diga qué función la llama.
- Arreglo: en `js_array_slice`, si es `splice` y la lista es rápida, mover los valores en memoria y ajustar la cuenta, sin *delete*.
- Comprobar siempre que el estado del juego (posiciones, vidas, azar) sigue idéntico con y sin el arreglo.

## quickjs-ng: una lista con huecos deja de ser rápida y el código nativo la ve vacía — CrossCodeVita, 24-12-2026 (visto en PC)
- `a[5] = x` con `a` más corta la convierte en tabla de propiedades. Si un reemplazo en C solo mira `fast_array`, la da por vacía
  sin avisar (aquí se perdían empujones entre enemigos).
- Arreglo: si no es rápida, leer con `JS_GetPropertyUint32`. Las fotos salían iguales: lo cazó comparar posiciones con el juego original.

## Agente de la Vita: `fs upload` no sobrescribe un archivo que ya existe — CrossCodeVita, 24-12-2026 (visto en la 76)
- Síntoma: «Upload refused (stale, code -5)», también al repetir la orden. La consola conserva el archivo anterior: si el lanzador no lo comprueba,
  se repite la prueba vieja y parece que el cambio no hace nada.
- Arreglo: `fs trash --yes <ruta>` y después subir. Bajar el archivo y compararlo antes de abrir el programa.
- No tocar el archivo de origen mientras se sube (ni crearle un enlace duro): al final puede salir «Upload source changed; commit was withheld» (causa probable, sin confirmar). Repetir la orden lo cerró.

## Traducir el C# de Unity (Mono) a C++: trampas del traductor — AlinaoftheArenaVita, 24-12-2026 (visto en PC y Vita3K)
- Excepciones con `setjmp`: quitar el punto de captura de la lista **antes** de saltar. Si no, volver a lanzar desde un `catch`/`finally` salta a sí mismo para siempre.
- `s ? *(int32_t*)p : *(uint32_t*)p` da siempre un valor sin signo: los negativos se guardaban como 4294967295. Convertir cada rama a `int64_t`.
- `ByReference<T>` de mscorlib lanza «not supported» si se traduce tal cual (lo resuelve el JIT): rompe `Span` y `StringBuilder.AppendFormat`. Darle cuerpo propio.
- Los números de Unity 2021 (Mono) salen con 7 cifras (`float`) y 15 (`double`); .NET moderno da otras. Comparar con `G7`/`G15`.
- `AnimationCurve` en 2021.3: cada punto son 4 decimales + entero + 2 decimales (28 bytes).
- Comprobación que lo cazó: ejecutar las clases originales con .NET en el PC, guardar el resultado y exigir el mismo texto al código traducido.

## Vita3K: un archivo abierto con `freopen`/`printf` queda vacío si se cierra el emulador — AlinaoftheArenaVita, 24-12-2026 (visto en Vita3K)
- Arreglo: por cada línea, `sceIoOpen` con `SCE_O_APPEND`, escribir y cerrar.

## GameMaker 1.4.1657 (YYC, Mac i386) por la ruta mixta: diferencias con versiones posteriores — FightiesVita, 24-12-2026 (visto en PC y Vita3K)
- La lógica lee las variables directamente en `[instancia+0] + 16 × casilla`: con 2215 variables son 35 KB por objeto. Arreglo: esa tabla es
  una dirección virtual (bit alto) y cada objeto guarda solo las casillas que usa. De ~110 MB a 1,2 MB con 3700 objetos.
- Los textos son `char*` sin contador (copiar = duplicar) y `YYGML_CallLegacyFunction` **libera el resultado anterior** al empezar: si no se
  hace, la memoria sube en cada fotograma.
- Al enlazar faltaban 54 funciones y ninguna herramienta avisó: comparar siempre las declaradas con las traducidas.
- El código x86 (`__text`) no se lee nunca: su hueco sirve de montón y pila. Memoria del invitado: 20 MiB en vez de 34.
- Al copiar un motor de otro juego, buscar lo que escribe en variables globales por número de casilla: aquí los mandos de Momodora
  pisaban variables de Fighties y el juego no respondía a los botones.
- Vita3K: `glReadPixels` da negro con `disable-surface-sync: true`; con `false`, las fotos salen bien.
- Vita3K: parones de 0,2–2 s la primera vez que se entra en cada pantalla, hasta en funciones triviales: parece el emulador traduciendo el
  código ARM. Para distinguirlo de un parón propio, repetir la acción en la misma partida: lo que quede la segunda vez es del juego.

## quickjs-ng con accesos recordados (inline caches) propios: tres fallos que no se ven — CrossCodeVita, 24-12-2026 (medido en PC; en consola sin medir)
- Si se añade un bit propio a `JSObject`, hay que ponerlo a 0 en `JS_NewObjectFromShape`: la memoria reutilizada trae el del objeto anterior.
  Aquí invalidaba todos los accesos ~130 veces por imagen; el juego iba bien, solo más lento.
- Los objetos con forma no compartida (`is_hashed == 0`: `Math`, espacios de nombres grandes) no se pueden recordar por forma. Arreglo:
  recordar la posición y comprobar que en ella sigue el mismo nombre.
- Al pasar una función a nativo, usar los **mismos** objetos de usar y tirar del juego: uno guardaba un dato de un choque para el siguiente.
  La diferencia salió a los 1100 fotogramas de una pelea; con pruebas cortas no se veía.
- El comando de prueba que pide `Math.random()` cambia la partida: para comparar dos versiones, el guion tiene que ser idéntico.

## GameMaker YYC desde la edición de Mac: tras guardar, el mando deja de responder (Fighties, 24-12-2026) 🖥️

- **Síntoma:** el primer arranque va bien; con partida guardada, la portada ignora el mando.
- **Causa:** la partida guarda la opción de «joystick» antiguo a 1 y en el ejecutable de Mac esa ruta está vacía.
- **Arreglo:** fijar esa global a 0 en cada frame.
- **Lección:** probar siempre el **segundo arranque**, con la partida que escribió el propio juego, y con mando (simulado en PC), no solo con teclado.

## Vita3K se queda en el logo de vitaGL aunque el juego corre — AlinaoftheArenaVita, 24-12-2026 🖥️
- **Síntoma:** el registro marca frames y órdenes de dibujo normales, pero pantalla y `glReadPixels` siguen en el logo a medio apagar.
- **Causa probable (vista en Vita3K 4713):** crear los sombreadores antes del primer `glClear`, con el logo de vitaGL (otro hilo y otro contexto gráfico) todavía activo.
- **Arreglo que funcionó:** justo tras `vglInit*`, tres veces `glClear` + `glViewport` + `vglSwapBuffers`; después, los sombreadores. No comprobado en consola.

## Unity (TextMeshPro): cuadrados en vez de tildes, ñ, ruso o japonés — AlinaoftheArenaVita, 24-12-2026 🖥️
- **Causa:** fuente con `m_AtlasPopulationMode = 1`: Unity dibuja en marcha las letras que faltan en la imagen.
- **Arreglo:** dibujarlas en el PC con la fuente del juego y añadirlas a la imagen y a sus tablas (`AlinaoftheArenaVita/tools/datos/letras.py`). Así no se carga la fuente (16 MB) en la Vita.

## `ninja` recompila todo cada vez — AlinaoftheArenaVita, 24-12-2026 🖥️
- `ninja -n -d explain` decía «premature end of file»: índice `.ninja_deps` dañado. Arreglo: `builddir` propio para cada versión (PC y Vita).

## Juego 2D lento por la gráfica: capas invisibles y oscurecido de bordes — AlinaoftheArenaVita, 25-12-2026 🎮 (Vita real)
- **Síntoma:** 42 fps con el procesador libre; la gráfica (333/111) no daba abasto.
- **Causa:** (1) rectángulos totalmente transparentes del juego original que cubrían hasta 2 pantallas; (2) «viñeta» calculada con `pow` en cada píxel de la pantalla.
- **Arreglo:** no mandar triángulos con alfa 0 en los tres vértices (salvo si escriben en el stencil) y guardar la viñeta en una imagen de 128x72 que solo se rehace si cambia.
- **Medido en el mismo combate:** 42,0 → 58,8 fps (solo viñeta 51,5; solo invisibles 46,7).
- **Para encontrarlo:** volcar un cuadro anotando cuántas pantallas cubre cada orden de dibujo.

## Unity: la escena se sigue pintando debajo de una pantalla opaca — AlinaoftheArenaVita, 25-12-2026 🎮 (Vita real)
- **Síntoma:** un menú o mapa 2D sencillo iba a 40 fps.
- **Causa:** la cámara principal seguía pintando la arena (unas 6 pantallas) bajo el fondo opaco del mapa, que está en otra cámara que no borra color.
- **Arreglo:** antes de pintar, comprobar si ese fondo (por nombre, alfa 1 y cubriendo la pantalla) está activo; si lo está, saltar las cámaras anteriores. 40 → 60 fps.
- **Comprobar:** fotos con y sin el salto, iguales píxel a píxel. Un sombreador sin el multiplicador de tinte dio además 58 → 60 en combate.

## Limpieza de memoria propia: cierre que solo pasa a veces, al recorrer la pila — AlinaoftheArenaVita, 25-12-2026 🖥️
- **Síntoma:** cierre (`c0000005`) una vez de cada muchas, siempre dentro de la función que busca objetos vivos en la pila.
- **Causa:** el final de la pila se calculaba como «dirección de una variable local de `main` + 64». Según cómo coloque el compilador las variables, eso ya cae fuera de la pila.
- **Arreglo:** usar la dirección de la variable sin sumar nada, y no guardar objetos del juego en la función que la declara.
- **Comprobar:** arrancar varias veces forzando la limpieza en cada cuadro.

## Cierre al cargar, 1 de cada ~10 arranques: vitaGL guarda copias de las texturas subidas en el mismo fotograma — FightiesVita, 25-12-2026 🖥️
- **Síntoma:** cierre suelto mientras un hilo carga las láminas; el fallo parece ser del hilo cargador (`operator new` sin memoria).
- **Causa (medida en Vita3K):** 32 láminas (65 MB) subidas en un solo fotograma. La copia temporal de cada una sigue ocupando el heap hasta
  fotogramas después: pico de 104–123 MB con un heap de 130. Limitar solo lo que el cargador tiene pendiente no bastó.
- **Arreglo:** subir como mucho ~8 MB por fotograma, salvo la lámina que se necesita ya. Pico: 46,3 MB en todos los arranques.
- **Cómo encontrarlo:** sustituir `operator new` por uno que, al fallar, escriba bytes pedidos, hilo y `mallinfo()`
  (`FightiesVita/runner/src/sin_memoria.cpp`).

## newlib del VitaSDK: abrir archivos desde dos hilos no está protegido — FightiesVita, 25-12-2026 (visto en el código máquina)
- `sys/lock.h` son «dummy lock routines» y `__sfp_lock_acquire` está vacía: dos `fopen` a la vez podrían recibir el mismo `FILE`. `malloc`
  sí está protegido. No se ha visto fallar aquí; es prevención.
- **Arreglo:** `-Wl,--wrap=fopen,--wrap=fclose,--wrap=fdopen,--wrap=freopen` y un mutex (`FightiesVita/runner/src/archivos_hilos.cpp`).

## Unity en motor propio: un botón se ve pero no responde la segunda vez — AlinaoftheArenaVita, 25-12-2026 🖥️
- **Causa:** estaba oculto cuando su `CanvasGroup` volvió a ser pulsable, y nadie le avisó al mostrarse.
- **Arreglo:** al activar un objeto, después de `OnEnable`, enviar `OnCanvasGroupChanged`.

## Unity: el primer toque en la pantalla se pierde si se venía usando el mando — AlinaoftheArenaVita, 25-12-2026 🖥️
- **Causa:** con mando el juego pone `Cursor.lockState = Locked` y Unity coloca entonces el puntero fuera de la pantalla.
- **Arreglo:** en la consola, devolver siempre `None` en `Cursor.lockState`.

## Sonido por encima de 1 ms por frame: el hilo de audio lee el ogg de la tarjeta y mezcla muestra a muestra — FightiesVita, 27-12-2026 🖥️
- **Arreglo:** el hilo cargador lee el ogg entero a memoria (≤ 4 MB; `ov_open_callbacks` sobre un puntero) y lo que suena a la misma
  frecuencia, sin cambio de tono ni de volumen, se suma por bloques (`FightiesVita/runner/src/audio.cpp`, `mixTramo`).
- **NEON:** en ARMv7 gcc no vectoriza `float` sin `-funsafe-math-optimizations`; se activa solo en ese archivo.
- **Medido en Vita3K, mismo combate:** 0,44-1,00 → 0,28-0,42 ms por frame. En consola, sin medir.
- **Comprobación:** mezclar un guion fijo con las dos versiones y comparar el PCM byte a byte (`tools/prueba_audio.sh`).

## Parón de ~1 s al entrar en combate y tirones al guardar — AlinaoftheArenaVita, 27-12-2026 🖥️
- **Causa:** cada imagen se leía de la tarjeta la primera vez que se dibujaba (~14 MB de golpe), y guardar (`sceIoSyncByFd` + renombrar) iba en el hilo principal: 125–225 ms en Vita3K.
- **Arreglo:** anotar qué imágenes se suben tras varias partidas, leerlas antes en otro hilo y subir una por fotograma en el menú. Guardar en otro hilo, en orden; leer y buscar responden con lo que está en cola (si esperan, el tirón vuelve: el juego comprueba el archivo justo después de guardar); borrar y salir esperan.
- **Cómo encontrarlo:** anotar los cuadros de más de 20 ms con su reparto (imágenes, objetos creados, guardar, limpieza de memoria).
- **Ojo:** tras subir una imagen fuera del dibujo hay que olvidar la «textura puesta» que se recuerda. En consola, sin medir.

## Pantalla entera de un color plano (franjas) en ciertas zonas: efecto de distorsión sin emular · ESA (Chowdren, D3D9), 18-12-2026 ✅
- **Síntoma:** en algunas salas (agua, pantano) toda la pantalla sale de un color plano con franjas (verde oliva en ESA).
- **Causa:** el juego dibuja la sala en un destino, la copia con `StretchRect` a una "textura de fondo" y dibuja encima un
  rectángulo con un sombreador de píxeles que desplaza ese fondo según un mapa (`_texture` = mapa de distorsión,
  `_background_texture` = fondo). Con `StretchRect` vacío y los sombreadores ignorados se ve el mapa.
- **Cómo verlo:** traza de las llamadas D3D9 de un solo frame (archivo de control) y volcado del código de cada
  `CreatePixelShader`. El bytecode de HLSL trae la tabla de constantes con nombres (`CTAB`): basta un desensamblador mínimo
  de `ps_3_0` para traducirlo a GLSL instrucción a instrucción (ojo: `dp2add a.x, b.z, 0` = 2·a·b).
- **Arreglo:** `StretchRect` con `glCopyTexSubImage2D` desde el FBO de origen; reconocer cada sombreador por los nombres de
  su `CTAB` y su tamaño, y usar el programa GLSL solo para ese; los demás, camino fijo, y dejar en el registro los desconocidos.
- Código de referencia: `EnviromentalStationAlphaVita/runtime/render_vgl.c` (`r_stretch`, `dibuja_distorsion`) y `d3d9.c` (`trazad3d`).

## Sonido a trozos y "distorsionado" con XAudio2 emulado · ESA (Chowdren), 18-12-2026 ✅
- **Síntoma:** el sonido se oye distorsionado y con chasquidos, sin muestras recortadas y con la mezcla muy por debajo de 1 ms.
- **Causa:** el juego (Chowdren) mezcla todo él mismo y lo manda por **una sola voz** de XAudio2 (44 100 Hz float, buffers
  de 1024 muestras, 2 en cola) que rellena en `OnBufferEnd`. En `IXAudio2VoiceCallback` (sin IUnknown) los huecos son:
  **0** OnVoiceProcessingPassStart, **1** PassEnd, **2** OnStreamEnd, **3** OnBufferStart, **4** OnBufferEnd, **5** OnLoopEnd,
  **6** OnVoiceError. El runtime llamaba al 3 (vacío en el juego): el juego solo rellenaba desde su bucle, una vez por frame,
  y el 77 % de las muestras salía en silencio.
- **Cómo verlo:** registrar las rva de los 7 huecos del callback al crear la voz (los vacíos apuntan todos a la misma función),
  el tamaño de cada `SubmitSourceBuffer` y un contador de "voz en marcha con la cola vacía" por intervalo.
- **También:** mezclar a la frecuencia de los sonidos del juego (44 100 Hz) en vez de remuestrear a 48 000 con la muestra más
  cercana; dar a la salida margen para los picos de la mezcla del juego (en ESA, bloque de 1024 muestras, 23 ms).
- Código de referencia: `EnviromentalStationAlphaVita/runtime/xaudio2.c` y `audio_out_vita.c`.

## Código traducido que arranca bien pero elige otra opción del menú: un decimal a entero borra la comparación — FightiesVita, 27-12-2026 🖥️
- **Síntoma:** ningún error en el registro; con los mismos botones, la versión nueva acaba en otra pantalla.
- **Causa:** `h_cvtt` (traductor directo de RivalsVita, copiado) pisa r9, donde se guardaba el resultado de la comparación anterior.
- **Arreglo y forma de encontrarlo:** [33_TRADUCTOR_DIRECTO_X86_A_VITA.md](33_TRADUCTOR_DIRECTO_X86_A_VITA.md). **RivalsVita tenía el mismo código ese día.**

## Lienzos (surfaces) de alto impar, y fundidos que parpadean al interpolar — FadingAfternoonVita, 28-12-2026 (visto en Vita3K; en consola sin comprobar)
- Lienzo de 240x135 con vitaGL: la última fila no se pinta (sale a cero al leerla o al copiarla). Arreglo: reservar la textura con alto y ancho pares,
  mantener el tamaño lógico y ajustar las coordenadas justo al pintar. Al leer, pedir el tamaño par entero y recortar: pedir 135 de 136 desplaza una fila.
- Si el juego de GameMaker pinta él mismo `application_surface` con la mezcla puesta, los fundidos dejan transparencia en el lienzo y se ven más oscuros.
  Un repintado directo a pantalla (imágenes intermedias) debe multiplicar al final por ese alfa (`GL_ZERO, GL_DST_ALPHA`). En PC, pedir `SDL_GL_ALPHA_SIZE 8`.
- Para hallar un cierre sin mensaje: apuntar cada evento con registro inmediato. Aquí señaló el dibujo exacto tras descartar sonido y archivos.

## Fading Afternoon: imágenes intermedias y pruebas por órdenes (28-12-2026, PC y Vita3K)
- **Letras o piezas que saltan un instante en las imágenes intermedias.** Causa: emparejar por orden las piezas de dos pasos; si cambia cuántas hay, se cruzan. Arreglo: emparejar por dueño y dibujo; si el número cambia, la más cercana; y la que no tiene pareja sigue a su dueño. El texto necesita identidad propia (cadena + letra).
- **Órdenes en vivo.** Una carpeta con un archivo `orden` que el juego lee, ejecuta y contesta con `listo` permite jugar por tramos sin reiniciar: botones, leer o cambiar variables y llamar a funciones del juego. Sirve igual en Vita3K, porque la carpeta `ux0:data` se ve desde el PC. Solo en el VPK de pruebas.
- **Botones al azar con semilla.** Encuentra escenas raras y se puede repetir exactamente. Antes de arreglar lo raro, mirar si lo manda el código del juego: puede ser un fallo del original.
- **Lentitud repentina.** Mirar la carga del PC antes de buscarla en el port: con otras sesiones trabajando, pintar pasó de 1 ms a más de 1 s.
- **`vglMemFree` no sirve en Vita3K.** Contesta el mismo espacio libre para todos los depósitos (a veces negativo), porque no distingue por `mspace`. Para medir allí: envolver `sceClibMspaceCreate/Malloc/Calloc/Memalign/Realloc/Free` con `-Wl,--wrap` y llevar la cuenta por depósito. Código: `FadingAfternoonVita/comun/mem_vita.cpp`. En consola, sin comparar.
- **Los logros de Steam pueden abrir contenido.** Fading Afternoon solo enseña el modo Rumble si `steam_get_achievement` dice que sí, y suma derribos con `steam_set_stat_int`. Contestar siempre «no» esconde partes del juego: guardar logros y cuentas en un archivo propio y buscar en la lógica quién los lee.

## La LiveArea no cambia al instalar encima (FadingAfternoonVita, 28-12-2026)
Tras instalar un VPK con imagenes nuevas, `ur0:appmeta/<ID>/` ya tenia los archivos nuevos pero la pantalla seguia mostrando los antiguos, aun subiendo `content-rev` en template.xml. Comprobar los archivos antes de rehacer el VPK; se espera que se refresque al reiniciar (no comprobado).
