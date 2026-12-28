# 33 · Traductor directo de x86 a la Vita, y cómo comprobar que calcula lo mismo

Sacado de **Fighties** (27-12-2026), a partir del traductor directo de **RivalsVita** (`tools/directo`, licencia MIT). Estado de todo lo de
aquí: 🖥️ visto en PC y en Vita3K, **nada en una Vita real**. En Vita3K no es más lento que lo compilado con gcc. Complementa a
[04](04_RUNNER_Y_AOT.md), [06](06_PRUEBAS_Y_VERIFICACION.md) y [24](24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md).

## ⚠️ Aviso para RivalsVita (y quien haya copiado su `tools/directo`)

`h_cvtt`, en `dasm.S` (la rutina que pasa un decimal a entero, `cvttsd2si`), **pisa r9**, y `emit.c` (`case O_CVTTS`) guarda justo en r9
los indicadores de la última comparación cuando hacen falta después. Resultado: el salto siguiente (`jae`, `jb`…) decide con basura.

- **Leído en el código de RivalsVita el 27-12-2026:** sigue así. No se ha tocado ni probado allí. Solo afecta donde hay
  `ucomisd` + `cvttsd2si` + salto, en ese orden. No se sabe si explica alguno de sus fallos.
- **Efecto visto en Fighties:** arrancaba, se movía y no daba ningún error, pero en el menú elegía otra opción.
- **Arreglo en Fighties:** no usar r9 dentro de `h_cvtt`. Convertir en `s16` en vez de `s0`, sin guardar nada:

  ```
  vcvt.s32.f64 s16, d16
  vmov r3, s16
  ```

  Vale porque el código traducido no usa d8-d15 y la entrada desde C (`h_entry`) los guarda y los repone. Comprobar las dos cosas antes de copiarlo.

## La idea

En vez de x86 → C → gcc, se escribe directamente el código de la Vita, función a función, sin compilador.

| Fighties (2.364 funciones, 2,4 millones de instrucciones) | Por C y gcc | Directo |
|---|---|---|
| Tiempo de generar la lógica | más de una hora (4 hilos, con el PC compartido) | **1 segundo** |
| Tamaño de la lógica | 31,4 MB | **14,3 MB** |
| `eboot.bin` | 13,9 MB | **7,7 MB** |
| Lógica por paso en combate de 3, Vita3K 🖥️ (mediana, 2 rondas) | 6,4 y 5,8 ms | **5,2 y 4,4 ms** |
| FPS medios en ese combate 🖥️ | 57,6 y 58,4 | 58,4 y 59,0 |

⚠️ Vita3K no imita la caché ni el procesador de la Vita: el orden puede cambiar en la consola. En Rivals salió entre 5 y 45 % más lento, con ruido.

Para qué sirve: un convertidor que no necesite instalar compiladores y, más adelante, que la propia Vita convierta el juego.
Encaja con [16](16_CONVERTIDOR_EN_PC.md) y [30](30_QUE_LLEVA_CADA_RELEASE.md): se reparte el traductor, nunca lo traducido.

## Qué hubo que adaptar para GameMaker YYC (edición de Mac, i386)

- **Memoria «de invitado».** El juego usa direcciones propias dentro de un bloque. La pila x86 (`esp`, `ebp`) se guarda ya convertida en
  puntero de verdad (r7 y r8): casi la mitad de los accesos a memoria son a la pila y salen en una instrucción.
- **`[ebp-x]` → `[esp+y]`.** Si la función reserva su hueco una sola vez al empezar, la distancia es fija y se ahorra código.
- **Variables de instancia virtuales** (bit alto a 1). Se mira el signo de la dirección y el caso raro se resuelve fuera del camino normal.
- **`call siguiente; pop`** (así averigua el código su propia posición) se cambia por una constante.
- **Tablas de `switch`:** hay que reconocerlas antes y pasárselas al traductor.
- **`sp` sigue siendo la pila normal de C.** Más sencillo que cambiarla, y las funciones del motor se llaman tal cual.
- **Atajos nativos** (funciones reescritas a mano): el traductor debe respetarlos, o la comparación de velocidad no es justa.

## Lo más reutilizable: comprobar sin consola ni emulador

`FightiesVita/tools/directo/banco.sh` (con `simula.c` y `armsim.c`). Se monta el juego de PC normal, pero cada función de la lógica se
ejecuta en su versión ARM **dentro de un procesador ARM simulado**. Se juega la misma partida dos veces, con el mismo azar y los
mismos botones, y se compara un resumen de todo el estado cada 25 fotogramas.

- **No depende de la velocidad.** Funcionó con el PC al 100 %, cuando Vita3K iba a 1-3 fotogramas por segundo y no servía para nada.
- **Es exacto:** o coincide bit a bit, o dice en qué fotograma se separa.
- **Truco clave:** después de cada llamada, el simulador llena de basura los registros que esa rutina tiene permiso para pisar. Así salta
  enseguida cualquier código que confíe en ellos. **Copiar en el simulador lo que hace de verdad cada rutina de ensamblador**: si el
  simulador es más amable que la realidad, el fallo no se ve.
- **Lo que NO cubre:** las rutinas de `dasm.S` (se imitan en C), la alineación en todos los casos, la caché y la velocidad. Eso, en Vita3K y en la Vita.

### Cómo se encontró el fallo (receta)
1. Resumen del estado cada 25 fotogramas → iguales hasta el 1.000, distintos en el 1.025, justo tras el primer botón.
2. En ese tramo, registrar en las dos versiones todo lo que la lógica pide al motor (`YYC_LOGTODO`, `YYC_LOGFR`) y buscar la primera
   línea distinta con `diff` → la función.
3. En el simulador, registrar los saltos (`SIM_TRAZA`) → el salto equivocado.
4. Poner el x86 original junto al ARM de ese trozo (`DIRECTO_MAPA`) → la causa a simple vista.

### Resultado
Dos partidas (Versus y Arcade) de 4.000 fotogramas, 160 comparaciones cada una: **idénticas de principio a fin** tras el arreglo.
Antes se separaban las dos hacia el 1.000. No cubre lo que esas partidas no recorren (jugar en línea, aventura, otros modos).
Dos partidas (Versus y Arcade), con 100 comparaciones cada una hasta el fotograma 2.500: **sin ninguna diferencia** tras el arreglo.
Antes del arreglo se separaban las dos hacia el 1.000. La prueba completa llega a 4.000 y seguía en marcha al escribir esto.

## Lecciones para cualquier proyecto

- **«Arranca y se mueve» no demuestra nada.** La versión con el fallo cargaba, animaba los menús y no registraba ningún error.
- **Una comparación solo vale para lo que ha recorrido.** Los primeros 1.000 fotogramas eran idénticos porque nadie había pulsado un botón.
  Al dar un resultado, decir hasta dónde llegó.
- **Si dos versiones acaban en pantallas distintas con los mismos botones, es un fallo hasta que se demuestre lo contrario.** No achacarlo a la prueba.
- **Código copiado de otro proyecto trae también sus fallos.** Al encontrar uno, mirar el original y avisar, sin tocarlo.
- **No medir velocidad con el PC cargado.** Mirar antes qué más está compilando. No cerrar procesos de otros proyectos.
- **Separar «correcto» de «rápido»:** primero que calcule lo mismo, luego medir.
- En Windows, un archivo escrito por Python lleva `\r` al final de línea: `read` de bash lo mete en la última variable y estropea el
  número sin avisar. Leer con `tr -d '\r'`.

## Al comparar en Vita3K
- Las dos versiones a la vez, con el mismo guion, y una segunda ronda **cambiándolas de sitio**. Mediana, no media: los primeros
  segundos de combate tienen parones de hasta 400 ms del propio emulador.
- Allí el estado no se repite ni comparando una versión consigo misma: para «calcula lo mismo» vale solo el banco del PC.

## Pendiente
- Verlo en una Vita.
- Si se aleja de los 60 fps, el convertidor seguirá usando el camino por C.

## Añadido desde RivalsVita, 28-12-2026: visto en una Vita real ✅ (PCH-1101)

El aviso de arriba era cierto: en Rivals el fallo se veía como **textos centrados corridos** (el ancho de la frase se cortaba en la primera letra).

- ⚠️ **Quitar r9 de `h_cvtt` no bastó en Rivals.** Los saltos intermedios que escribe `directo.c` («isla») cargan `r9` antes de entrar en cualquier rutina de ayuda.
  Arreglo: guardar los indicadores en **r8** en `emit.c` (`case O_CVTTS`). Si tu copia usa islas, compruébalo.
- **Decimales en direcciones impares.** `vldr`/`vstr` exigen múltiplo de 4: la Vita cierra el juego (parada 0x30004) y **Vita3K no lo enseña**. Usarlos solo con la pila y
  variables globales; para lo demás, `vld1`/`vst1` sin indicar alineación (el código creció un 2 %). Los `ldr`/`str` normales no dan problema.
- **La pila del juego debe estar dentro de la del hilo.** Con `sp` en otra memoria, el sistema cierra el programa (parada 0x10006). Tampoco se ve en Vita3K.
- **Un programa que se convierte a sí mismo** no puede escribir en `ux0:app/<ID>` con `app0:` montado: antes, `sceAppMgrUmount("app0:")`.
- **Cerrar el juego:** la biblioteca de C de Windows mira `fs:[0x30]` (PEB) al salir. Con un cero ahí, «Salir» acaba en fallo.
- **Velocidad en la consola, combate de 4:** el código directo gasta 25-49 ms de lógica por fotograma; el de gcc, 12-22. Vita3K no lo dejaba ver tan claro.

## Añadido desde FightiesVita, 28-12-2026: medido en una Vita real ✅ (73, PCH-1001, 444/222 MHz)

Al revés que en Rivals, aquí el código directo **va más rápido** que el de gcc. Combate de 4, mismas teclas y semilla; la foto del fotograma 4000 es igual en cada pareja:

| Combate | FPS medio directo / gcc | Segundos por debajo de 58 | Lógica (mediana) |
|---|---|---|---|
| A (42-43 s) | **59,8** / 59,3 | 1 / 5 | 6,9 / 8,7 ms |
| B (26-28 s) | **59,3** / 55,0 | 1 / 15 | 9,2 / 11,8 ms |

- **Mide en tu juego: el resultado no se hereda.** Una causa posible, sin comprobar, es que la lógica de Fighties en C sea mucho mayor (31 MB contra 14).
- **El mismo guion no da siempre el mismo combate.** Compara solo partidas cuya foto a mitad de combate coincida; si no, mides combates distintos.
- **`vldr` en direcciones impares:** `armsim.c` los cuenta («acceso que la Vita rechazaria»). En Fighties, cero en 8.000 fotogramas de Versus y Arcade.
- **Agente de la Vita:** tras `fs trash` de un VPK, subir otro con el mismo nombre dijo «verified», pero instalarlo falló (0x80010002) y seguía la versión vieja.
  Con otro nombre funcionó. Comprueba siempre qué versión mides, por ejemplo por el tamaño de `ux0:app/<ID>/eboot.bin`.
- Sin probar: online, los demás modos y sesiones largas.
- **Convertidor de Windows en un solo archivo (28-12, visto en la 73 ✅).** Lleva el motor ya enlazado con un hueco a cero; lee los símbolos del ejecutable de Mac,
  traduce y rellena. 10 s en vez de más de una hora, sin instalar nada. Para poder repartirlo: los saltos al motor van en una isla fija antes del hueco, y la
  tabla de funciones (`XL_*`) se llena al arrancar desde el propio hueco. Código: `FightiesVita/tools/conversor`; explicación: su `docs/CONVERTIDOR.md`.
- **El fallo de reutilizar nombres del agente afecta a cualquier archivo**, no solo a los VPK. Arreglo: subir con un nombre nuevo y luego `fs move`.
- **La foto de una prueba cuesta ~190 ms** y parece un tirón del juego. Quita ese segundo de la medida.
