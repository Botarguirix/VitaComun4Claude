# Táctil frontal en un port de juego de mandos (patrón de FTLVita)

Complementa [PATRON_CONTROLES_RATON_A_VITA.md](PATRON_CONTROLES_RATON_A_VITA.md) (ese es para juegos de ratón; este, para juegos pensados para mando: menús y combate con cursor).

## Principio
El táctil **no añade lógica nueva**: un toque se convierte en lo mismo que haría el mando (mover el cursor y pulsar X). Así solo hay un camino de código y nada se desincroniza.

## Captura
- `sceTouchSetSamplingState(SCE_TOUCH_PORT_FRONT, SCE_TOUCH_SAMPLING_STATE_START)` y `sceTouchPeek` cada frame.
- El panel frontal da 1920×1088 unidades: **dividir entre 2 da píxeles de pantalla (960×544); entre 4, píxeles lógicos si el juego es 480×272**.
- Estado: `touchHeld`, `touchPressed` (este frame), `touchReleased`, `tx/ty` en coordenadas lógicas.
- Variable de prueba `FTLPSP_TOUCH="frame:x:y,..."` simula toques sin tocar la consola.

## Zonas registradas al dibujar
- Módulo `ui::touch`: cada pantalla, **mientras dibuja**, registra rectángulos (`add(x,y,w,h,&seleccion,valor,botón)`). En el bucle principal `touch::apply(in)` mira si el toque cae en una zona **del frame anterior** y, si cae, pone la selección y pulsa el botón. `touch::clear()` antes de dibujar el frame siguiente.
- Ventaja: la zona siempre coincide con lo dibujado, sin tablas de coordenadas aparte.

## Reglas de uso (todas probadas)
- **Menús con lista**: un toque elige la fila y pulsa X. En opciones con `< >`, mitad izquierda = Izquierda, mitad derecha = Derecha.
- **Pantallas con riesgo (tienda, mapa, hangar, fin de partida)**: «el primer toque selecciona, el segundo actúa» para no comprar o saltar sin querer.
- **Línea de ayuda de abajo** (los iconos de botón) = Atrás.
- **Combate**: sala/tripulante/puerta/sala enemiga = cursor + X; arma = alternar; icono de sistema = subir energía, barras = bajarla; resto de pantalla = el cursor salta y el toque actúa como X.
- **Interruptor en MODS** (`touch=0/1`, guardado en `mods.ini`): quien juega con mando puede apagarlo para no activar nada con el pulgar.
- Un toque que abre un diálogo del sistema (teclado) no debe pasar al juego: no leer táctil mientras esté abierto.

## Combinaciones que no chocan
- Abrir MODS con **Select+Start** (el botón PS cierra la app en la Vita). Al soltar Select, cancelar su toque corto para que no abra también la pausa.
- Mantener atajos de desarrollo (cambiar de nave) **apagados en la Vita**: sobrescriben la partida guardada.
