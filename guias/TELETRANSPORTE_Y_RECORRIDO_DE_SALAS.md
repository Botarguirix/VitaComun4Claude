# Teletransporte y recorrido de salas (todas las salas, una por una)

Herramienta de prueba común a Valdis, Momodora, Vagante y Environmental Station Alpha. Sirve para:
- llegar a cualquier sala sin jugar (`warp.txt`);
- **recorrer todas las salas** midiendo carga, fps, peor frame y frames perdidos, con una captura por sala (`tour.txt`);
- encontrar salas que fallan, cargan lento o bajan de 60 fps, y tener el listado ✅/⚠️/❌ por sala en el roadmap.

Leyenda: ✅ visto en la consola · 🖥️ solo en PC · ⚠️ sin confirmar.

## 1. Convención (igual en todos los proyectos)

Archivos de texto en la carpeta de datos o partidas del port; se leen una vez al entrar en el juego:

| Archivo | Formato | Efecto |
|---|---|---|
| `warp.txt` | `DESTINO` (o `SALA FRAMES DESTINO` en Valdis) | Salta a la sala tras unos frames de juego |
| `tour.txt` | `FRAMES n`, `DESDE i`, `todas` o una sala por línea | Visita cada sala, mide `n` frames y escribe una línea `[recorrido]` |

Línea de registro por sala (formato común, para comparar builds y proyectos):

```
[recorrido] 12/254 sala 9-4: carga 77 ms, 60.1 fps, media 16.65 ms, peor 32.48 ms, 1 frames perdidos (>25 ms) [ok]
```

- `DESDE i` permite seguir tras un cierre: el registro dice en qué sala iba.
- Añadir sufijos si el agente no deja recrear una ruta (`warp_0941.txt`), ver [06](../conocimiento/06_PRUEBAS_Y_VERIFICACION.md).
- Tras el recorrido, **vaciar `tour.txt`** en la consola, o el juego vuelve a recorrer al arrancar.

## 2. Cómo encontrar qué dispara el cambio de sala

El objetivo es reproducir exactamente lo que hace el propio juego al cambiar de sala, no inventar un camino nuevo:

1. **Buscar el nombre de los archivos o recursos de sala** (`.arr`, `.room`, `rm_`, `level_`) en el ejecutable y en los datos.
   Si el nombre se arma en tiempo de ejecución, buscar las piezas (`"./Data\"`, `".arr"`, `"-"`): suelen ser cadenas globales
   con un inicializador estático. La función que las concatena es **el cargador**.
2. **Ver de dónde salen los números del nombre**: variables globales, un campo del objeto mundo, un índice de sala.
3. **Ver qué condición protege al cargador**: un flag, un grupo de eventos, un estado "cargando".
4. **Buscar teletransportes del propio juego** (puertas, ascensores, warps de jefe): escriben esas mismas variables y
   activan esa misma condición. Son la receta exacta y se copian tal cual.
5. **Ver qué pone el juego al acabar** (el flag vuelve a 0, cambia el estado): sirve para saber cuándo empezar a medir.
6. **Enganchar una función que se ejecute en cada frame** y reciba el objeto mundo o frame (un evento cualquiera de la lista
   de eventos, el `step` del jugador, el bucle de la sala): allí va la máquina de estados del recorrido.

### Por motor

| Motor | Disparador típico | Ejemplo |
|---|---|---|
| GameMaker (runner propio) | `room_goto(sala)`; esperar al evento Room Start; para salas de juego, pasar antes por una que cree al jugador | Valdis, Momodora ✅ |
| C++ nativo con PDB | La función de carga de nivel, localizada por los nombres del PDB | Vagante ⚠️ (detalle en su proyecto; no revisado aquí) |
| Clickteam Fusion convertido con Chowdren | Valores globales (doubles en `[frame+0x102d8]`) + **grupo de eventos** (un byte del frame) | ESA ✅ (abajo) |

## 3. Máquina de estados (copiar)

```
ESPERA   120 frames de juego (que el jugador y la sala existan)
SALTA    escribir destino + activar el disparador del juego; apuntar hora
CARGA    esperar a que el juego baje el flag (o 600 frames: aviso "no termino de cargar")
MIDE     descartar 10 frames; medir n frames: media, peor, perdidos (>25 ms); escribir [recorrido]; siguiente sala
FIN      "[recorrido] fin"
```

Lecciones:
- **Umbral de frame perdido: >25 ms, no >16,7 ni >17,5.** Medido desde un gancho de la lógica, el intervalo entre frames
  oscila alrededor de 16,7 ms con vsync. Con 17,5 ms una sala perfecta a 60,1 fps marcaba 66 "frames lentos" (ESA).
- Descartar los primeros frames tras la carga: el primer frame de la sala nueva arrastra el tiempo de carga.
- Medir **la carga aparte** (el intervalo mayor entre el salto y el fin del flag): es la cifra que nota el jugador.
- Sala lenta si baja de 58 fps o pierde más del 2 % de frames; etiquetar la causa (`[CPU-bound]`, `[GPU-bound]`...).
- El jugador aparece donde estaba en la sala anterior: puede caer en pinchos o dentro de una pared. Para medir carga y
  rendimiento basta; para probar jugabilidad, usar el punto de entrada de la sala o `godmode`.
- **Muertes y menús paran el recorrido**: el GAME OVER suele ser otro frame/sala donde el gancho no corre. El script del PC
  debe detectar "sin sala nueva en N s" y pulsar para volver a la partida; el recorrido sigue solo (ESA: 10 muertes en 254 salas).
- **No medir con el agente ocupado**: descargar el registro cada 3 s y hacer capturas bajó la mediana de 60 a 57,5 fps
  (ESA ✅). Hacer dos pasadas: una **solo de medida** (mirar el registro una vez por minuto) y otra **de capturas**.
- **Archivos de control con sufijo** (`tour_<hora>.txt`) y el runtime coge el de nombre mayor: el agente no vuelve a
  escribir una ruta ya usada, y vaciar `tour.txt` al final dejó la siguiente pasada leyendo un archivo vacío (0 salas).
- **Eventos de escena por sala**: muchos eventos comparan la sala actual y un contador de fase/tiempo de la sala. Al llegar
  por teletransporte saltan solos (ESA: el diálogo final de la IA en 6-23 con contador 80) y pueden dejar la partida en un
  estado raro (cuadro de diálogo fijo, vida a 0) para las salas siguientes. Sacar la lista de esos eventos del código
  (buscar el patrón `sala == X && sala == Y`) y probar esas salas aparte, o reiniciar la partida antes de ellas.
- **Una rareza vista tras un teletransporte puede no ser un fallo del port**: el estado de la partida queda forzado. En ESA
  el título del GAME OVER salía boca abajo en las muertes del recorrido, pero con una muerte normal (partida guardada, vida
  a 0) salía derecho: el juego tiene las dos imágenes y elige por estado. Antes de arreglar nada, **reproducir el caso por
  el camino normal** (cargar partida y morir/avanzar de verdad) y compararlo con una captura del juego real.
- **Original contra traducido en el PC** (arnés híbrido): si una imagen, un cálculo o un sonido salen mal, volcar el mismo
  dato ejecutando el código original de x86-64 y el traducido y comparar con `cmp`. Si son idénticos, el traductor es fiel
  y el fallo está en los datos, en el estado de la partida o en la capa de Windows/D3D9 emulada.
- **El modo dios y los volcados olvidados falsean las pruebas**: un `dios.txt` que se queda en la consola repone la vida en
  todas las pruebas siguientes y una muerte nunca llega. `recorrido.sh` aparta ya los archivos de control de depuración, y
  `deploy.sh` debe **parar con aviso** si la subida o la instalación fallan (si no, se mide la versión anterior sin saberlo).

## 4. Capturas por sala desde el PC (vita-agent)

Un script en el PC lee el registro cada ~3 s y, cuando aparece `[recorrido] entra ... sala X`, espera 2 s y hace
`screen capture --output capturas/vita/salas/X.jpg`. Así queda una imagen por sala para revisar a ojo (salas negras,
texturas que faltan, objetos fuera de sitio). Ejemplo: `EnviromentalStationAlphaVita/tools/recorrido.sh`.

Un mosaico de miniaturas (PIL, 320×181 por sala) permite revisar 250 salas en pocas imágenes.

## 5. Listado de salas

Generarlo de los datos del juego (nombres de archivo o tabla de salas del ejecutable), nunca a mano, y guardarlo en
`docs/SALAS.md` del proyecto con una fila por sala: estado, carga, fps, peor frame y notas. Las salas que existen en los
datos pero que ningún código carga (restos del desarrollo) van aparte, explicando por qué no se recorren.

Formato común (plantilla `plantilla_proyecto/docs/SALAS.md`, ya incluida en los proyectos nuevos):

1. Cabecera: de dónde sale el listado y **cómo se carga una sala** (variable, grupo o función que dispara el cambio).
2. Leyenda ✅ visto en la Vita (carga y 60 fps) · ⚠️ carga pero baja de 60 fps · ❌ falla · ⬜ sin probar.
3. Mapa en cuadrícula si los nombres son `X-Y` (`#` existe, `·` vacío): se ve de un vistazo qué zona falta.
4. Tabla `| # | Sala | Estado | Carga | fps | Peor frame | Notas |`, una fila por sala.
5. Salas que no se recorren, y **salas especiales** (diálogos, jefes, secretos, teletransportes del juego): saltar a
   una de estas por teletransporte dispara su escena fuera de orden.

Generarla y rellenarla con `herramientas/salas/salas_md.py` (sin dependencias):

```bash
ls Data/*.arr > work/salas.txt                     # o la tabla de salas sacada del ejecutable
python ../_VitaComun/herramientas/salas/salas_md.py crear work/salas.txt docs/SALAS.md --juego "Mi juego" --excluir 'x.*'
python ../_VitaComun/herramientas/salas/salas_md.py rellenar docs/SALAS.md capturas/vita/recorrido_*.txt
```

`rellenar` lee las líneas `[recorrido] i/n sala NOMBRE: carga … ms, … fps, … peor … ms, … [ok]` (formato del §3);
`[ok]` → ✅, otra etiqueta (`[CPU-bound]`…) → ⚠️ con la etiqueta en Notas, `sala NOMBRE: FALLA motivo` → ❌. Gana el
último log y la columna Notas no se pisa. Ejemplo real: `EnviromentalStationAlphaVita/docs/SALAS.md`.

## 6. Ejemplo completo: Environmental Station Alpha (Clickteam + Chowdren, recompilado x86-64 → C) ✅ 18-12-2026

- Todo el mapa es **un solo frame** de Clickteam; cada sala es `Data/X-Y.arr` (254 salas en una cuadrícula de 32×25).
- Cargador (rva `0x137310`): `"./Data\" + global[0] + "-" + global[1] + ".arr"`; solo corre si el byte del grupo de
  eventos `[frame+0x105be]` está activo, y al terminar lo pone a 0 (rva `0x14c1e8`).
- Teletransporte del propio juego (rva `0x2b3680`): `global[0]=18; global[1]=9; activar [frame+0x105be]`.
- Ese mismo evento se llama en cada frame desde la lista de eventos con `rcx = frame`: se engancha (`hooks.tsv`) y la
  máquina de estados vive en `runtime/trucos.c`.
- Lo encontrado de paso: el perfilador señaló que cada cambio de sala tardaba 9–12 s por un `ReadFile` sin búfer
  (Chowdren lee los `.arr` en trozos de pocos bytes); con búfer de 64 KB, 0,08–0,5 s.
