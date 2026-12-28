# Rendimiento: recortes permitidos para llegar a 60 fps

Dicho por el usuario el 08-12-2026 en la sesión de Sea Salt, con el encargo de anotarlo aquí para todas las sesiones:

> "recuerda que podemos hacer recortes en sprites, efectos, partículas para que podamos optimizar al máximo el juego, también ejecuta atajos de lógica para que podamos llegar a los 60FPS"

- Se pueden recortar sprites, efectos y partículas.
- Se pueden usar atajos de lógica.
- La meta es 60 fps.

Las demás reglas de cada proyecto (su `CLAUDE.md`) siguen igual.

## Lo aprendido en Sea Salt (motor GameMaker compartido, medido en la consola)

Los ficheros son de `SeaSaltVita/motor/src`. Otros ports con el mismo motor pueden tener los mismos fallos.

| Problema | Arreglo | Dónde |
|---|---|---|
| Pantalla negra al usar una fuente con caracteres chinos o japoneses: se reservaba una ficha por cada hueco y faltaba memoria | Índice de 2 bytes por carácter y solo las fichas que existen | `fn_draw.cpp`, `ensureDataFonts` |
| Un shader que no compila cierra el juego sin mensaje: la libvitaGL instalada va sin comprobaciones y compila al enlazar | `VGL_MODE_SHADER_PAIR`, `shark_install_log_cb` y no enlazar si falla | `gfx.cpp`, `compilaPareja` |
| `texture` es palabra reservada del compilador de Sony | Se renombra al cargar el shader | `fn_momo.cpp`, `cargaShader` |
| Cada shader tarda 0,4-1,2 s en compilar | Se guardan compilados en la tarjeta (luego, unos 15 ms) | `gfx.cpp`, `gShaderCacheDir` |
| Tirones de 40-100 ms por cada sonido nuevo: se probaba con `fopen` si era `.ogg` | Lista de la carpeta leída una vez al arrancar | `fn_audio.cpp`, `audioInit` |
| Textos fuera de la pantalla o transparentes que se dibujaban igual (el mapa pasó de 29 a 60 fps) | No dibujarlos | `fn_draw.cpp`, `Game::drawText` |
| `mp_potential_step_object` muy caro con muchas criaturas juntas | Recordar los choques por medio píxel, máscaras en filas de 32 bits y descarte por distancia | `fn_gms1.cpp`, `paso`; `runtime.cpp`, `filaBits` |
| Eventos de choque vacíos que se comprobaban igual entre todas las instancias (24 ms con 160 criaturas) | No comprobarlos si no hay objetos sólidos | `runtime.cpp`, `collisionPairs` |
| Miles de baldosas repasadas y dibujadas una a una en cada frame | Bloques de 32 con su caja y sus vértices ya calculados | `fn_draw.cpp`, `tileBloque` |
| Muchas criaturas decidiendo su movimiento en cada frame | Pensar 1 de cada 2-3 frames y repetir el movimiento en los demás | `atajos.cpp` |
| El juego crea superficies y no las libera: cierre tras unas 30 salas (vitaGL aguanta unas 47) | Liberar al cambiar de sala las de instancias que ya no existen | `fn_momo.cpp`, `momoSurfPurga` |
| `position_meeting` y `collision_rectangle` rehacían su rejilla con cualquier movimiento de la sala | Usar la rejilla por objeto | `fn_core.cpp`, `eachTargetNear` |
| Cerrar un ogg terminado con el candado del audio puesto paraba el hilo principal | Cerrarlo fuera del candado | `audio.cpp`, `mix` |
| Sprites sin giro y textos con borde, muy caros por pasar por muchas funciones | Directos al lote; letras guardadas | `fn_draw.cpp`, `spriteDirecto` y `Game::drawText` |
| vitaGL copia el lote de vértices una vez por atributo (tres veces) si se usan punteros del cliente | Copiarlo una vez a búferes de la GPU en rueda | `gfx.cpp`, `flush` |
| Mirar el reloj (`steady_clock`) en cada lote costaba un 3-4 % del frame | Quitarlo | `gfx.cpp`, `flush` |
| Sonidos en bucle de objetos que ya no existen: se acaban los archivos que la Vita deja abrir | Pararlos al cambiar de sala | `fn_audio.cpp`, `audioPurga` |

Para saber qué función del motor gasta el tiempo en la propia Vita: `perfil_vita.cpp` (`-DVS_PERFIL=ON`) y `tools/perfil.py`.

Compilar el código nativo con `-Os` salió un 10 % más lento en Sea Salt.

Con todo esto, la granja con 80 criaturas pasó de 14-19 a 58-60 fps.

Conviene mirar si el juego trae un modo económico propio: Sea Salt tenía `BUDGET_MODE`, de su versión de Switch.

## Aviso de estabilidad para todos los ports: `fopen` desde varios hilos

En el SDK instalado (agosto de 2026), `__sfp_lock_acquire` de newlib está vacío (comprobado en el desensamblado). Si dos hilos abren un archivo a la vez pueden recibir el mismo `FILE` y la memoria se corrompe: cierres raros y poco frecuentes, sobre todo al arrancar o al cargar. Visto en un volcado de Sea Salt.

Arreglo: enlazar con `-Wl,--wrap=__sfp` y poner un candado propio en `__wrap___sfp` (copiar de `SeaSaltVita/motor/src/main_vita.cpp`). `malloc` sí tiene un candado que funciona.

Para leer una caída de la Vita: `SeaSaltVita/tools/volcado.py volcado.psp2dmp elf_con_simbolos`.

Al subir con el agente un fichero de prueba que ya se subió antes, usar un `--transfer-state` nuevo: si no, la herramienta cree que ya está y no lo sube.
