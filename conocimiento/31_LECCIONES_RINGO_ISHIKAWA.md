# 31 · Lecciones de The friends of Ringo Ishikawa (GameMaker 2.3+, bytecode 17, runner propio)

Repositorio: `Botarguirix/TFORIVita` (0.1.3). Del 23 al 27-12-2026. Leyenda: ✅ visto en la consola · 🖥️ solo en PC · ⚠️ sin confirmar.
Medido en una PCH-1001, firmware 3.65, a 444/222 MHz.

## Resultado
- ✅ El VPK solo lleva el motor y lee el `data.win` de Steam tal cual. El primer arranque prepara las imágenes (~55 s); los siguientes, ~15 s.
- ✅ ~60 fps en los 33 lugares de la ciudad, las 16 escenas de la historia y las peleas. 39 MiB de montón + 36 de vitaGL; 77 de 96 MiB de VRAM; sonido 0,1-0,9 ms por cada 21 ms de audio.
- ⚠️ Todo con mandos automáticos: nadie lo ha jugado entero de seguido. Queda un tirón suelto de 64-76 ms sin causa demostrada.

## Fallos que el PC y Vita3K no enseñan ✅
- **Una instancia distinta de sí misma.** El valor de la VM guarda 8 bytes y en la Vita un puntero ocupa 4: los otros 4 quedaban con basura y la comparación mira los 8. Los rivales no atacaban, solo en la consola. Poner a cero el valor entero en cada constructor.
- **El stick real nunca marca cero.** Si el juego toma cualquier valor distinto de 0 como dirección, el menú deja de responder. Hacer caso a `gamepad_set_axis_deadzone`.
- **Falta una fila de píxeles.** `glViewport` de vitaGL parte la altura entre dos con enteros: una superficie de 135 filas dibuja 134. Usar una vista par y compensarlo en la matriz. Afecta a toda superficie de lado impar.
- **Letras con columnas comidas.** Posiciones acabadas en ,5 sobre un atlas de 4096: ajustar al píxel las piezas sin escalar.
- **Cierre al visitar muchas salas.** Es el límite de ~48 framebuffers de vitaGL ([09](09_ERRORES_Y_SOLUCIONES.md)). La ciudad pide superficies de 112 tamaños: bastó un grupo fijo de 8 framebuffers reutilizados.

## Tirones: qué los causaba y cuánto bajaron ✅
| Causa | Arreglo | Antes → después |
|---|---|---|
| Cada código se preparaba la primera vez que se usaba | Prepararlos todos al arrancar (1079 códigos: 2,6 s y 16 MiB) | Entrar en la ciudad 196 → 78 ms; empezar una pelea 92 → 0 ms de preparación |
| Crear superficies al entrar (~6 ms cada una) | Calcular en CPU lo que se dibujaba en ellas | Máximo 161 → 68 ms |
| El juego convierte una tabla entera (240 KB de texto) para leer un dato | Atajo que lee o cambia solo esa casilla del texto | Media 62 → 46 ms |
| Búsquedas fila a fila en tablas grandes | La VM reconoce ese bucle y salta a la fila buena | Media 46 → 37 ms (con el relleno por filas de las zonas inclinadas) |
| **El freno del propio motor** (abajo) | Dejar que frene la cola de la pantalla | Peor entrada 46 → ~31 ms |
| El registro escribía en la tarjeta cada 5 s | Escribir desde otro hilo | Quitó un tirón de 45 ms |
| `sceIoMkdir` espera a que acabe la escritura anterior | Crear cada carpeta una sola vez | 271 → 91 ms en dos guardados seguidos |

**Buscar primero crear superficies y `ds_grid_read` en scripts que leen un solo valor**: son de juegos GameMaker en general, no solo de este.

### El freno del motor dormía en el peor fotograma
- **Pista:** lógica + dibujo + espera no sumaban el tiempo total del fotograma. Faltaban ~14 ms.
- **Causa:** al cambiar de sala el motor medía medio fotograma, se creía adelantado y se dormía justo en el más pesado.
- **Arreglo:** con vsync (`vglWaitVblankStart(GL_TRUE)`), `vglSwapBuffers` espera cuando su cola está llena (aquí, 2 imágenes: 33 ms). No dormir además por cuenta propia: esa reserva tapa los fotogramas largos. Saltarse un dibujo solo si se debe más de un fotograma (20 ms, no 4). Si la pantalla ha hecho esperar, la deuda vuelve a cero.
- **Resultado:** en 5 escenas, fotogramas de más de 25 ms: 17 → 2.
- No contradice la nota de [HARDWARE_VITA](../HARDWARE_VITA.md) de que `vglSwapBuffers` no bloquea: solo espera con vsync y la cola llena.

### Medir lo que ve el jugador
**Imágenes repetidas** = refrescos (`sceDisplayGetVcount`) menos imágenes presentadas. Un fotograma de 30 ms con 0 repetidas no se nota. La primera medida incluye la carga. Mirar el framebuffer desde otro hilo dio falsos avisos.

## Guardar la partida ✅
- El juego reescribe archivos de 240 KB. Guardarlos en memoria y escribirlos desde otro hilo: 190 → 50-60 ms.
- Después, sin cambiar un byte del resultado: buscar los saltos de línea con `memchr` (36 → 4 ms), pasar a hexadecimal con una tabla de dos letras y no copiar el archivo entero. Queda en **24-27 ms**.
- El límite de la memoria por archivo tiene que cubrir la partida con **todas las ranuras usadas** (~960 KB); con 512 KB la primera lectura tardaba 280 ms.
- **Nunca escribir encima de la partida anterior**: escribir en `.tmp`, sustituir al final y arreglar los restos al arrancar. Probado cerrando el juego a mitad de una escritura.

## Fidelidad con GameMaker (revisar en otros runners)
- Tras `room_goto` se acaba la fase en curso, **no se dibuja la sala vieja** y la nueva da su primer paso en el mismo fotograma.
- `path_position` acaba **justo en 1**: hay juegos que comparan `== 1`, y si se pasa, la escena no termina nunca.
- Un sprite de un solo cuadro también dispara «fin de animación».
- Una instancia usada como número se compara por su número (`enemigo > 0`).
- Faltaban `path_positionprevious`, `view_xview`/`view_yview` y la fecha (`current_day`…): sin fecha fallaba el guardado automático.

## Texturas ✅
200 MiB en RGBA no caben. Páginas de 8 bits con una paleta por celda de 64×64: 63 MiB, casi todo exacto (59 celdas aproximadas de 8192 en las dos páginas afectadas). Descomprimir una página de 4096×4096 **por tiras**: entera agotaba la memoria.

## Probar en la consola ✅
- **Si una prueba se corta sin error ni volcado, mirar la pantalla.** Los botones simulados dentro del motor no cuentan como botones: la consola apaga la pantalla y el juego se congela, pero sigue abierto. Mandar `screen on` de vita-agent cada 6 s, y comprobar que el registro llega a su línea final. El 27-12 cortó 3 de 4 pruebas y parecía un cuelgue. `sceKernelPowerTick` en la compilación de pruebas debería evitarlo ⚠️ (sin probar aquí).
- **La partida del usuario no se toca:** copiarla al PC con su SHA-256, **mover** su carpeta a otro nombre, probar con una partida propia, devolverla y comparar las sumas. Hacerlo con un guion que se pare al primer error.
- **Reintentar solo subidas y bajadas.** Una subida falló por un corte pasajero y a la segunda fue bien. Un `move` no se repite a ciegas: puede haberse hecho.
- **Archivo de prueba idéntico a uno ya subido:** el agente lo da por hecho y queda el anterior. Añadirle la hora.
- **Instalar el mismo VPK que se publica**, no el de la carpeta de compilación: el archivo era otro aunque el motor fuera el mismo.
- Una consola que deja de responder no autoriza a decir «probado»: publicar explicando qué falta y probarlo después.

## Demostrar que un atajo no cambia el juego 🖥️
Misma ruta de botones con y sin atajo; comparar huellas del estado, capturas y partidas byte a byte (aquí, 5.905 huellas en 59.000 pasos). Cada atajo se apaga con una variable de entorno. La Vita y el PC se comparan además decisión a decisión: así salió el fallo de los punteros.

Órdenes de prueba que más ahorraron: visitar todos los lugares seguidos, llamar a un script del juego en un paso dado, colocar al personaje en una actividad y anotar los cambios de una variable. Con ellas se llega a días y escenas avanzadas sin jugarlos. No equivalen a una partida real.

## Publicar: el correo se cuela por la web ✅
- El «Initial commit» creado **desde la web de GitHub** llevó el correo personal aunque el repo local usaba el *noreply*. Antes del primer push: `git log --all --format='%ae|%ce' | sort | uniq -c`.
- Evitarlo en GitHub → Settings → Emails: «Keep my email addresses private» y «Block command line pushes that expose my email».
- **Si ya es público, aún se puede quitar del historial**, con permiso del usuario porque obliga a forzar la subida: copia con `git bundle`; reescribir en un clon aparte con `git filter-branch --env-filter … --tag-name-filter cat -- --branches --tags`; comprobar que los árboles de cada versión son iguales; subir `main` y las etiquetas con `--atomic` y `--force-with-lease`. Los releases y sus VPK se conservan.
- **No lo borra del todo:** GitHub sigue enseñando el commit antiguo a quien tenga su enlace. Hay que pedir a su soporte que lo elimine.
