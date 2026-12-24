# 06 · Pruebas y verificación

## La regla de oro: huellas deterministas
Con semilla fija, el runner de PC imprime una huella del estado cada N frames (`--det 1234 --hash 10`; 300 huellas en un escenario con partida nueva y entradas programadas). **Toda optimización o función nueva que no deba cambiar el juego normal tiene que dar huellas idénticas.**

Procedimiento: guardar el binario anterior → compilar → ejecutar el mismo escenario con los dos, cada uno con su carpeta de partidas vacía → comparar con `cmp`.
Si un cambio altera la lógica a propósito, se crea una base nueva y se comprueba que intérprete y AOT siguen iguales entre sí.

## Comparar con el juego ORIGINAL frame a frame (Momodora, M4, 01-12-2026) 🖥️
Si existe la build nativa de Linux (aunque sea YYC y sin símbolos), se puede comparar con ella sin compilar nada ni tocar el ejecutable:
un **mini depurador en Python con ptrace** (`os.fork` + `PTRACE_TRACEME` + `execv`, `int3` escrito en `/proc/PID/mem`, `GETREGS`,
paso a paso para volver a poner el `int3`). Con 3–5 puntos de ruptura por frame va casi a la misma velocidad.
- Puntos útiles: el Begin Step del jugador (leer `x`, `y`… de la instancia en `[esp+4]`), un Step de un objeto que exista siempre
  (contar frames e inyectar las teclas del frame siguiente con XTest, con `XAutoRepeatOff`) y `gml_Room_*_Create` (sala actual).
- Las direcciones de las funciones `gml_*` del ELF salen de su tabla nombre → función; los campos de la instancia, de un build con símbolos.
- El mismo guion de teclas en los dos, alineado por un suceso del juego (entrar en la sala sin cinemática), no por frames absolutos.
- Contar frames igual en los dos: un paso cortado por cambio de sala no ejecuta los Step y el trazador no lo cuenta.
- Lo aleatorio no se compara si el juego siembra con la hora (`randomize`): el original tampoco se repite.

## Opciones útiles del runner de PC
`--turbo`, `--frames N`, `--key FRAME TECLA`, `--hold FRAME TECLA DUR`, `--onroom SALA RETRASO TECLA`, `--warp SALA FRAMES DESTINO`, `--setpos FRAME X Y`, `--shot FRAME ruta.bmp`, `--det`, `--hash`, `--noaot`, `--discard-every N`, `--profcode`.
`VS_CHEATSEQ="iter:bits,..."` simula el mando en los menús del port (1 arriba, 2 abajo, 4 izq., 8 der., 16 aceptar, 32 cancelar). **El número es iteración, no frame:** con un menú abierto el juego se pausa y los frames no avanzan, así que las capturas por frame no ven los submenús.

## Herramientas por archivos (en la carpeta de partidas)
`warp.txt`, `tour.txt`, `stress.txt`, `keys.txt`, `bossrush.txt`, `godmode`, `monkey`, `unlockchars`, `monkeypausa`, `nodrawskip`, `proffases`, `profphase`, `sampler`, `perfverbose`, `prof`.
- Admiten sufijo (`godmode_0941`, `warp_0941.txt`): necesario porque el agente no deja recrear una ruta de la que antes se movió un archivo.
- **Diseñarlas desde el principio**: luego son el menú de trucos.
- Añadir una variable de entorno o archivo para **forzar** cada modo nuevo en pruebas (`VS_MQ="3,4,0"`).

## Escenarios que encuentran fallos
- Recorrido de todas las salas con `monkey` + `godmode`, con cada personaje.
- Comparar los **avisos** con y sin el cambio: `grep "\[aviso\]" log | sort -u`. Así se encontró que los enemigos extra no tenían `patrol_range` ni destinos de teletransporte.
- Para ir a una sala por salto, pasar antes por una sala de juego normal que cree al jugador.

## Cómo informar
Separar siempre: **visto en la Vita** · **solo en PC** · **sin probar**. Una cifra de PC no es una cifra de la Vita. Una captura de una sala vacía no demuestra el rendimiento.

## Medir instrucciones por frame de un juego de PC con callgrind (Momodora, 30-11-2026) 🖥️
- Arrancar con `--instr-atstart=no` para que la carga, el logo y los menús pasen rápido, y contar solo en la partida con
  `callgrind_control -z PID; -i on PID; sleep N; -d PID; -i off PID`. Frames del tramo = llamadas a `glXSwapBuffers` del hilo principal.
  Con `--dump-before=glXSwapBuffers` desde el inicio, a ~4 s por frame, no se llegaba a la partida en 90 min.
- valgrind ejecuta los hilos de uno en uno: un hilo que gira en bucle deja al principal casi sin avanzar. Sin dispositivo de audio
  (WSL/Xvfb), los hilos de música reintentaban OpenAL sin parar. Arreglo: OpenAL Soft con `drivers=wave` y `file=/dev/null` (`ALSOFT_CONF`).
- Comprobar el tamaño real de la ventana del juego: si es mayor que la pantalla de Xvfb, las capturas solo ven un trozo.
  Para verla entera, mover la ventana por trozos con `XMoveWindow` y unir las capturas.

## Comprobar que el código nativo está activo (Valdis Story, 08-12-2026) ✅

Un VPK con código traducido puede **interpretarlo todo sin avisar en pantalla** si los datos de la consola no son los usados al compilar. El juego arranca y se juega igual.

- Visto: una consola de pruebas tenía un `data.win` del mismo tamaño pero distinto en 7 bytes al de Steam admitido. Las pruebas "con AOT" de ese día fueron en realidad con el intérprete.
- Tras cada prueba, buscar en el registro la línea que confirma el código nativo (en Valdis: `[aot] codigo nativo activo: 6072 de 6072 scripts`). Sin esa línea, no decir que se probó el AOT ni medir rendimiento.
- No suponer que los datos de una consola son los de tu copia: comparar la huella SHA-256 (el tamaño igual no basta).
- Al diseñar un runner o convertidor: dejar siempre en el registro si el código nativo se usa o no, y exigir la huella exacta de los datos al convertir.

## Vita3K: un estado por proyecto (FTLVita, 22-12-2026) ✅

**Regla del usuario: siempre separar los estados de Vita3K.** Cada proyecto lleva su propia carpeta con `emu` (el ejecutable y sus DLL), `fs` (el `pref-path`) y `config.yml`. No se reutiliza ni se modifica la copia de otro proyecto; de ella solo se copia lo imprescindible (p. ej. `libshacccg.suprx` a `fs/ur0/data/`).

- Crear: copiar `emu`, poner en `config.yml` un `pref-path:` propio (`...\build\vita3k\fs\`), y dejar los datos del juego en `fs/ux0/data/<carpeta>/`.
- Lanzar con `--frontend sdl` (ventana simple; con el Qt por defecto la ventana puede quedar a 0×0 sin verse). Instalar el VPK pasándolo como argumento; luego `-r <TITLEID>`.
- El firmware se instala desde `PSVUPDAT.PUP` (el emulador lo toma de Descargas); tarda minutos.
- Detener solo los PID que se lanzaron. Si hay otro Vita3K abierto (otro proyecto), no tocarlo.
- Las herramientas de control de pantalla asocian «Vita3K.exe» a la primera copia que encuentran (la de otro proyecto): no sirven para ver tu ventana; que el usuario la mire.
- Truco de diagnóstico: Vita3K registra cada `sceIoOpen`; un build con una marca (archivo vacío por línea de registro) permite seguir el avance del juego en su registro.
- Visto en FTLVita: con vitaGL el juego se queda parado en la primera orden gráfica (`glClear`) en Vita3K, con la CPU a cero; en la consola real va a 60 fps. Un emulador que no arranca no prueba nada: la verificación final es la consola.
- **Solución al bloqueo (FTLVita):** con Vita3K continuous 4713 y `backend-renderer: OpenGL` el juego arranca, se ve el menú y corre; la 4190 se colgaba en `glClear`.

## Recortes que borran objetos y congelamientos (Dead Estate, 24-12-2026)
- Si un recorte elimina instancias, repetir la huella **sin ese objeto** en las dos versiones: si coinciden, solo quita decoración. 🖥️
- Congelamiento que no se reproduce: hilo vigilante que a los 4 s sin avanzar anota fase, pila de scripts y estado de los hilos. ⚠️ (instalado; no ha vuelto a ocurrir).
