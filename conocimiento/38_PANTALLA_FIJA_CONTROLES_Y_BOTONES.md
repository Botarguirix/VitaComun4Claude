# 38 · Pantalla fija, controles de la Vita y botones con su nombre correcto

Regla del usuario (28-12-2026), **para todos los proyectos nuevos y todas las sesiones.** En sus palabras: «la resolución y opciones de pantalla deben de eliminarse por completo y dejar la resolución fija desde siempre […] deja los controles adaptados a las limitaciones de la PS Vita, también que los prompts del juego indiquen el control correcto (cuadro en lugar de X, etc.) y dependiendo el juego, generar funcionalidades con el touch trasero/delantero/giro».
Ampliada el 29-12-2026: «hacer que cada juego elimine las referencias a otros controles diferentes a la vita, y que se rehagan las imágenes para adecuarlas a los controles de la psvita además de usar solamente los controles limitados de la misma, así como las funciones especiales de ser necesario y agregar un ajuste de encendido y apagado de éstas funciones especiales como touch delantero y trasero».
Amplía [26](26_PANTALLA_DE_CARGA_E_INICIAL.md), que ya lo pedía para la pantalla inicial: ahora vale para **todos los menús del juego**.

## 1. Pantalla: fija y sin opciones
- Fuera de todos los menús: resolución, proporción (4:3, 16:9), ventana, pantalla completa, sin bordes, monitor, vsync y el botón «Aplicar» que solo servía para eso. No se dejan en gris: **no aparecen**.
- La resolución se fija en el código desde el primer arranque. Si el archivo de opciones trae otra (copiado del PC o de una versión anterior), **se ignora**.
- Quitar la entrada del menú, no solo esconder el texto: la selección con la cruceta no puede pasar por filas invisibles.
- Fuera también lo que la Vita no puede hacer: **vibración**, elegir mando, «Player 1 / Player 2», cuentas y juego en red que el port no tenga. Igual: no en gris, sino fuera.
- Se quedan volumen, idioma, botones y lo que cambie de verdad la partida.

## 2. Controles adaptados a la Vita
- La Vita tiene cruceta, dos palancas, ✕ ○ □ △, L, R, START y SELECT. **No tiene L2, R2, L3 ni R3**, ni ratón, ni teclado: ninguna acción puede depender de ellos.
- Lo que falte se reparte entre combinaciones con L o R, táctil o acciones según la situación. Toda acción necesaria debe poder hacerse también con botones, salvo en juegos de ratón.
- Fuera las opciones de teclado y ratón. Si se pueden cambiar los botones, el menú solo enseña los de la Vita, lee los guardados y no permite dejar una acción sin botón.

## 3. Los avisos del juego dicen el botón correcto
| Mando de PC | En la Vita |
|---|---|
| A | ✕ |
| B | ○ |
| X | **□** |
| Y | △ |
| LB / RB | L / R |
| LT / RT, L3 / R3 | el botón, combinación o zona táctil que se le haya dado |
| Start / Back | START / SELECT |

- El aviso sale de la **asignación real**: si el usuario cambia un botón, el texto y el icono cambian también.
- **Ninguna referencia a otro mando**: ni teclado, ni ratón, ni Xbox, ni DualShock, ni «gamepad», en textos, imágenes, iconos, animaciones, créditos de ayuda ni manual. Vale también para el dibujo de un mando entero: se cambia por el de una Vita o se quita.
- Revisar los cuatro sitios donde se esconden: textos, textos dentro de imágenes, iconos y animaciones del tutorial. Buscar también «press any key», «click», «mouse» y teclas (E, Espacio, Esc).
- Si la letra del juego no tiene ✕ ○ □ △, usar iconos propios (lo preferido) o el nombre escrito (CROSS, CIRCLE, SQUARE, TRIANGLE, o en el idioma del juego).

### Rehacer las imágenes
- Toda imagen del juego con botones o teclas se **rehace** con los de la Vita: ✕ ○ □ △, L, R, START, SELECT, cruceta, palancas y, si se usan, los dos táctiles. No basta con tapar o recortar la vieja.
- Mismo tamaño, paleta y estilo que el original (si es pixel art, pixel art), y nada de dibujos sacados de otro juego.
- Las hechas por nosotros pueden ir en el repositorio y en el VPK público. Si para rehacerlas hay que partir de una imagen del juego, se cambian en la consola o al convertir los datos; la modificada no se publica.
- Lo más limpio, si el port dibuja su propio texto: que el botón sea **una letra más de la fuente**. Así sale en cualquier frase, con su contorno y a cualquier tamaño, y sigue la asignación real. Hecho en VaganteVita: zona privada de Unicode (U+E000 a E007 los botones; U+E010 a E012 «el de saltar», «el de atacar» y «el de la habilidad»), con dibujos de 7×7 puntos.

## 4. Táctil delantero, trasero y giro, según el juego
Al empezar se decide para qué sirve cada uno y se anota en el ROADMAP, también si la respuesta es «para nada, porque…».

| Función de la Vita | Encaja bien en | Cuidado con |
|---|---|---|
| Táctil delantero | menús, inventario, mapa, elegir arma u objeto, puntería en juegos de ratón | no tapar la acción; mejor en los bordes |
| Panel trasero | sustituir L2/R2/L3/R3, mover el mapa o la cámara | toques al sujetarla: zonas grandes arriba y hueco en el centro; se puede apagar |
| Giro | afinar la puntería, cámara, conducción, puzles de inclinar | nunca obligatorio; se puede apagar, ajustar y centrar |

- **Cada función especial que se use lleva su propio ajuste de encendido y apagado en el menú de opciones**: uno para el táctil delantero, otro para el trasero y otro para el giro. No vale uno para todo, ni solo una línea en un archivo.
  - Se guarda con las demás opciones y se aplica al momento, sin reiniciar.
  - Apagada, no hace **nada** (ni se lee), y el juego se completa igual con botones.
  - Al empezar: el delantero puede ir encendido; el **trasero y el giro, apagados**, porque se activan sin querer.
  - Si el juego no usa una de ellas, no se pone su ajuste.
- Se añaden si **mejoran** la partida, sin quitar los botones. Nada de esto puede dar ventaja o cambiar daño, ritmo o puzles sin avisar.
- Ejemplos: [táctil en juegos de mando](../guias/TOUCH_MENUS_Y_COMBATE.md) · [de ratón a Vita](../guias/PATRON_CONTROLES_RATON_A_VITA.md) · panel trasero en [10](10_MEJORAS_Y_MODOS.md).

## Lista de comprobación
- [ ] Ningún menú enseña opciones de pantalla, teclado, ratón, vibración u otro mando.
- [ ] Con un archivo de opciones de PC, la imagen sale igual.
- [ ] El juego se completa sin L2, R2, L3 ni R3.
- [ ] Todos los avisos (texto, imagen, icono y animación) nombran botones de la Vita, también tras cambiarlos.
- [ ] Buscado en textos **e imágenes**: no queda ninguna referencia a otro mando, y las imágenes con botones están rehechas.
- [ ] Cada función especial usada (delantero, trasero, giro) tiene su ajuste, se guarda y, apagada, no hace nada.
- [ ] Decidido y anotado el uso de táctil delantero, trasero y giro.
- [ ] Trasero y giro probados **en la consola**, sujetándola de forma normal: ni el PC ni Vita3K enseñan los toques sin querer.
