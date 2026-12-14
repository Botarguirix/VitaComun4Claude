# NEO Scavenger PS Vita — Controles (táctil, panel trasero y mando)

Estado: **especificación de diseño (23-11-2026)**. En PC la entrada de ratón ya llega al juego como en Flash (`MOUSE_MOVE`, `MOUSE_DOWN/UP`, `CLICK`, clic derecho, rueda, teclas): un clic simulado en «NEW GAME» entra en la partida. **El táctil, el panel trasero, el mando y el menú contextual aún no están implementados ni probados en la Vita** (hito 4.2 del [ROADMAP](../ROADMAP.md)).

## Principios
1. **Lo más cercano al original.** NEO Scavenger se juega con ratón (clic, arrastrar y soltar, clic derecho, rueda). El port no cambia reglas ni pantallas: cada control de la Vita produce las mismas acciones de ratón/teclado que el original, o llama a la misma función del juego que el gesto equivalente.
2. **Pantalla limpia.** Sin botones fijos superpuestos ni barras. Lo añadido (cursor, anillo de pulsación larga, menú contextual) es pequeño, aparece solo al usarse y desaparece.
3. **Toque directo.** Lo que tocas es lo que recibe el clic.

## Pantalla táctil frontal
| Gesto | Equivale a | Uso |
|---|---|---|
| **Toque** | Clic izquierdo en ese punto | Botones, elegir hexágono de destino, seleccionar objeto, diálogos |
| **Mantener y arrastrar** | Arrastrar con el botón pulsado | Mover objetos entre inventario, manos, cuerpo, suelo y contenedores |
| **Pulsación larga (0,5 s) quieto** | Abre el **menú contextual** (ver abajo) | Acciones del objeto o hexágono tocado |
| **Toque con dos dedos** | Clic derecho en el punto medio | Igual que en el original |
| **Deslizar con dos dedos** | Rueda del ratón | Listas largas: registro, recetas, comercio |

Tooltips: el «ratón» se queda donde tocaste por última vez, así que la información emergente aparece tras un toque y desaparece al tocar en otro sitio.

## Panel táctil trasero
La Vita tiene un panel trasero del mismo tamaño que la pantalla (con menos resolución). Se usa para lo que la mano no puede hacer en la pantalla sin taparla. **Activado por defecto con zona muerta en los bordes** (donde se apoyan los dedos al sujetar la consola); se puede desactivar en Opciones.

| Gesto trasero | Acción | Por qué |
|---|---|---|
| **Arrastrar un dedo** | **Mover el mapa** (desplazar la vista del mapa hexagonal) | Explorar el mapa sin tapar los hexágonos con el dedo |
| **Arrastrar dos dedos** | **Mover el cursor** con precisión (como un panel de portátil) | Apuntar a hexágonos u objetos pequeños |
| **Toque con dos dedos** | Clic izquierdo donde está el cursor | Confirmar sin mover la mano a la pantalla |
| **Mantener un dedo (0,5 s)** | Mostrar el tooltip bajo el cursor | Consultar sin activar nada |
| **Doble toque** | Centrar el mapa en el personaje | Volver rápido tras explorar |

Zonas: el 15 % exterior del panel se ignora para evitar pulsaciones al sujetar la consola.

## Mando
| Control | Acción |
|---|---|
| **Stick izquierdo** | **Mover el cursor del ratón** (velocidad proporcional; el cursor aparece al usarlo y se oculta al volver al táctil) |
| **Stick derecho** | **Mover el mapa** en la partida; en listas y ventanas con desplazamiento, **desplazar** (rueda) |
| **Cruceta** | Cursor paso a paso (ajuste fino de 1 px; mantener = repetir); en menús del port, navegar opciones |
| **✕** | **Seleccionar / clic izquierdo** (mantener = arrastrar el objeto bajo el cursor) |
| **○** | **Cancelar / cerrar** ventana o menú contextual (equivale a Esc en ventanas; clic derecho si no hay nada que cerrar) |
| **△** | **Menú contextual** del objeto u hexágono bajo el cursor |
| **□** | **Acción rápida** del objeto bajo el cursor: la acción principal que el juego permite (p. ej. consumir comida/bebida, equipar si va al cuerpo, usar si es herramienta) |
| **L** | Abrir/cerrar el inventario o cambiar de panel |
| **R** | Esperar/descansar o terminar turno (la acción del botón equivalente del juego) |
| **START** | Esc (menú de pausa del juego) |
| **SELECT** | Mostrar u ocultar esta ayuda de controles (superpuesta solo mientras se mantiene) |

### Zonas muertas de los sticks
Los sticks de la Vita no vuelven exactamente al centro y tienen algo de ruido, así que sin zona muerta el cursor o el mapa se desplazan solos.
- **Zona muerta radial del 20 %** en cada stick (valores 0–255 con centro 128: se ignora todo lo que esté a menos de ~26 unidades del centro). Radial, no por eje, para que las diagonales no se "enganchen" a los ejes.
- **Reescalado tras la zona muerta:** el recorrido útil (20 %–100 %) se lleva a 0–1, de modo que el movimiento arranca suave justo al salir de la zona muerta, sin salto.
- **Curva de respuesta cuadrática** para el cursor del stick izquierdo: precisión al inclinar poco y velocidad al inclinar del todo. El stick derecho (mapa/desplazamiento) usa respuesta lineal.
- **Zona exterior del 95 %:** por encima se considera inclinación máxima, para que todos los sticks lleguen a la velocidad tope aunque estén algo gastados.
- Ajustable en Opciones del port (10 %–35 %), por si una consola tiene los sticks más desgastados.

Las asignaciones de **L, R y □** se confirmarán contra los botones reales del juego al revisarlo en marcha; si el original no tiene una acción equivalente, el botón no hace nada (no se inventan reglas).

## Menú contextual (△, pulsación larga o clic derecho)
Ventana pequeña junto al objeto, con el estilo visual del juego (mismas fuentes y marcos de la interfaz), que se cierra con ○ o tocando fuera.

**Qué opciones muestra.** Solo las acciones que el **propio juego** permite con ese objeto en ese momento, calculadas con sus datos y comprobaciones (no con una lista inventada):
- **Consumir / Comer / Beber / Fumar…**: si el objeto tiene condiciones de uso (`m_aUseConditions`) — ejecuta la misma acción que en el original.
- **Equipar en…** (manos, cabeza, torso, piernas, pies, espalda…): una opción por cada ranura del cuerpo que el juego acepte para el objeto — equivale a arrastrarlo a esa ranura.
- **Desequipar / Al suelo / Al contenedor…**: mover a otra ubicación válida.
- **Abrir / Vaciar**: contenedores (bolsas, botellas).
- **Combinar / Fabricar…**: abre la ventana de fabricación con el objeto ya puesto, si forma parte de alguna receta.
- **Examinar**: muestra su descripción (el tooltip del original).

Cada opción llama a la misma función del juego que el gesto equivalente (arrastrar, soltar en una ranura, pulsar el botón), así que el resultado es el del original.

## Coordenadas y escala (técnico)
- El juego dibuja a **1360×768** (su `FlxGame`). En la Vita (960×544) la imagen ocupa 960×540 con 2 px de margen arriba y abajo; el diseño de interfaz definitivo se decide en el hito 9.
- Toque frontal (tx, ty) en 0–1919 × 0–1087 → juego: `gx = (tx/2) × 1360/960`, `gy = (ty/2 − 2) × 768/540`.
- El runtime entrega la entrada como Flash: `injectMouseMove(stage, gx, gy)` (actualiza `mouseX/mouseY` en cada objeto), `injectMouseButton(stage, abajo/arriba, derecho)` (`MOUSE_DOWN/UP`, `CLICK` y sus versiones de clic derecho), `injectWheel` y `injectKey`.

## Pendiente de verificar en la Vita
- [ ] Toque, arrastre y pulsación larga en inventario, mapa, combate y comercio.
- [ ] Panel trasero: mover el mapa y el cursor sin pulsaciones accidentales; ajustar la zona muerta.
- [ ] Sticks: velocidad de cursor y de desplazamiento del mapa; que con la zona muerta del 20 % no haya deriva con los sticks en reposo.
- [ ] Menú contextual: que liste exactamente las acciones que el juego permite para cada tipo de objeto.
- [ ] Asignación final de L, R y □ según los botones del original.
- [ ] Tamaño mínimo cómodo de los objetivos (≥ 44 px reales) con la escala elegida.
