# 27 · Jugar en red local de 2 a 4 (una consola por jugador)

Reúne lo aprendido en Rivals of Aether, SamuraiGunn y Fighties. Leyenda: ✅ visto en la consola · 🖥️ solo en PC o Vita3K · ⬜ sin probar.

| Port | Estado (25-12-2026) |
|---|---|
| RivalsVita | ✅ dos Vitas por Wi-Fi, encontrándose solas, y ✅ tres jugadores (dos Vitas y Vita3K). 🖥️ cuatro en PC. Ad hoc, 🖥️ |
| FightiesVita | 🖥️ cuatro copias de Vita3K en un combate de 4: huellas iguales y 0 píxeles distintos entre las cuatro en 4 fotos. 🖥️ Emparejar cuatro desde el menú, con botones. ✅ Dos Vitas por Wi-Fi: se encuentran solas desde el menú, combate a 59 pasos/s, huellas iguales y 0 píxeles distintos en 5 fotos (guion automático). Tres y cuatro Vitas, ⬜ |

## La idea: solo viajan los botones

Cada consola ejecuta el juego entero desde el primer paso. Por la red van solo los 6 bytes del mando de cada jugador (16 botones y
4 ejes), con unos pasos de retardo (3 o más, según el ping). El juego cree que tiene cuatro mandos conectados: **si ya trae
multijugador local, no se toca su lógica**. Se descartó corregir hacia atrás (rollback): obliga a guardar el estado y repetir pasos, y
el procesador de la Vita no tiene margen.

## Archivos para copiar

| Archivo | Qué es |
|---|---|
| `FightiesVita/runner/src/red.cpp`, `red.h` | La red completa, independiente del juego. Es la versión más nueva: añade el relevo (ver abajo) |
| `FightiesVita/runner/src/main_vita.cpp` (`redMenu`, `redArranque`) | Pregunta cuántas consolas, reabre el juego y busca a las demás |
| `FightiesVita/tools/red_pc.py`, `tools/red_v3k.py` | Pruebas con N copias en PC y en Vita3K |
| `RivalsVita/tools/red.c`, `tools/vita_run/red_vita.c`, `tools/adhoc_pc.py` | El original y lo de ad hoc |

Uso, una vez por paso del juego: leer mi mando → `red_step(mando, huella)` (manda y espera a todos) → `red_pad(k)` da el de cada jugador.

## Lo que tiene que ser igual en todas

La partida se separa si algo que decide la lógica cambia de una consola a otra:

- **Azar:** la semilla la reparte la consola que organiza. `randomize` no hace nada en red.
- **Reloj y fecha:** salen del número de paso, no del reloj.
- **Sonido:** «¿sigue sonando?» y los identificadores salen del número de paso; cada consola mezcla a su ritmo.
- **Partida guardada:** carpeta aparte y vacía (`save_red`). Así todas empiezan igual y la del jugador no se toca. Consecuencia: lo
  desbloqueado no cuenta en red.
- **Direcciones de memoria:** nada que dependa de una puede decidir qué se ejecuta (separaba a Rivals en la selección).
- **Empezar desde el primer paso:** por eso el juego se vuelve a abrir (`sceAppMgrLoadExec`) en vez de entrar en red a mitad.
- **Menús propios, táctil y trucos:** desactivados en red. Solo cuentan los botones.
- **Saltar dibujos:** solo si los eventos de dibujo se ejecutan igualmente. Si se saltan enteros y gastan azar, las copias se separan
  (pasó en los menús de Rivals). En Fighties se ejecutan siempre y solo se descarta lo que iría a la gráfica.

## Cómo se protege

- **Huella del estado cada 60 pasos.** Si no coincide, el registro dice en qué paso. Es la prueba de que funciona: sin ella, una
  partida separada parece normal un buen rato.
- **Cada paquete repite todo lo que el otro no ha confirmado:** perder uno no cuesta un viaje de ida y vuelta.
- **Jugador que se va:** a los 10 s de silencio su mando se desconecta y los demás siguen.
- **Relevo:** mientras uno calla, los demás se pasan lo último que tienen de él. Así todos lo dan por perdido en el mismo paso. En
  Rivals esto era un riesgo conocido sin arreglar.
- **Firma en los mensajes** con la versión y el número de jugadores: una sala de 4 no se junta con una de 2, ni dos compilaciones distintas.

## Probar cuatro consolas en un solo PC con Vita3K

1. Una carpeta por copia (`build/vita3k`, `copia2`, `copia3`, `copia4`), cada una con su `config.yml` y su `pref-path`.
2. Cada copia con su puerto y las direcciones de las otras: `red.txt` con
   `wifi 4 28201 127.0.0.1:28202,127.0.0.1:28203,127.0.0.1:28204 0 1` (jugadores, puerto, las demás, retardo, orden).
   En el mismo PC no se encuentran solas; entre consolas reales sí (`wifi 4`).
3. **Orden fijo** (último número): normalmente quién es el jugador 1 sale al azar y las pruebas no se pueden repetir.
4. Botones desde un guion por copia. Vita3K solo acepta teclas con su ventana delante, así que no sirven para cuatro.
5. Comparar las huellas del registro y las fotos del mismo paso, píxel a píxel. El paso que se fotografía no puede ser uno de los que
   se saltan el dibujo.
6. Mirar antes la carga del PC: cuatro emuladores con otro proyecto compilando dan cortes de más de 10 s y parecen fallos de red.

Antes de Vita3K, lo mismo en PC es más rápido: `red_pc.py`, con botones al azar, 5 % de paquetes perdidos y un jugador que se va a mitad.

## En las consolas

- Todas en el mismo Wi-Fi y con **la misma compilación**. Manda la más lenta: poner los mismos relojes.
- Reservar todas las consolas a la vez ([turnos](../guias/TURNOS_DE_VITAS.md)). Primero dos, luego tres y luego cuatro.
- Ad hoc (sin router): sockets P2P, puerto 3658 y puerto virtual. **Si el programa muere sin apagarlo, la Vita se queda sin Wi-Fi y
  sin agente hasta reiniciarla a mano:** probarlo solo con alguien junto a las consolas.
- **Palancas desviadas:** una Vita marcaba 87 en reposo en vez de 128 (un 32 %) y movía sola el cursor de su jugador. Vita3K no lo enseña.
  Arreglo ✅: tomar como centro el punto donde la palanca lleva 0,5 s quieta a menos de 60 del 128 (`FightiesVita/runner/src/main_vita.cpp`,
  `axis`). En pruebas con guion, apuntar en el registro el valor real de las palancas.
- El recuadro de PSVshell tapa los avisos de arriba a la izquierda.
