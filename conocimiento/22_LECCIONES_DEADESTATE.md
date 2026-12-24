# 22 · Lecciones de Dead Estate (GameMaker bytecode 17, runner propio)

Repositorio: `Botarguirix/DeadEstateVita`. Leyenda: ✅ visto en la consola · 🖥️ solo en PC · ⚠️ sin confirmar. Fecha: 24-12-2026.

## Menú MODS con fuentes sin mover ningún texto ✅
- Se conservan los **avances y medidas de la fuente original**; solo se cambia el dibujo de cada letra, ajustado al alto de su «H» y a su hueco. El juego mide y maqueta igual, así que la lógica no cambia.
- Atlas propio por fuente y tamaño (`stb_truetype` o `scePvf`), y **liberar los de las fuentes no elegidas** al pasar por el menú.
- Si el juego guarda textos ya dibujados en superficies con el nombre de la fuente como clave, añadir el número de fuente al nombre para que se rehagan.
- ⚠️ `recursos/fuentes/` tiene nombres **con espacios** y `vita-pack-vpk` se cae al empaquetarlos así: copiarlos con `_` (`Jersey_15.ttf`).
- `scePvf`: pedir un tamaño, medir la «H» y reescalar para que mida lo que la original.
- Dead Estate abre MODS con **L+R+SELECT** (pedido del usuario: SELECT solo ya lo usa el mapa del juego).

## Interruptores solo visuales 🖥️✅
- Ofrecer en MODS apagar partículas, sangre, restos, luces, sombras y polvo: no ejecutar el evento de dibujo, sin tocar la lógica.
- Cuidado con los controladores cuyo dibujo también consume una cola (la sangre): vaciarla o crece sin fin.
- **Demostrarlo**: huella de lógica con todo apagado igual a la de todo encendido (281 de 281).

## Huellas cuando un recorte borra objetos 🖥️
Si el recorte elimina instancias (tope de restos), la huella de lógica cambia siempre. Repetirla **excluyendo ese objeto del cálculo** en las dos versiones: si coinciden, el recorte solo quita decoración.

## vita-agent y turnos ✅
- `TLSV1_ALERT_UNKNOWN_CA` (subidas con `client_error`): `session connect` con el mismo lanzador reconecta lo ya emparejado, **sin volver a emparejar**.
- Las pruebas automáticas dejan `guion.txt` (y opciones guardadas) en la consola: **apartarlos al terminar**, o el juego se juega solo cuando lo abre el usuario.

## Congelamientos que no se reproducen ⚠️
Un hilo vigilante que, si el contador de fotogramas no avanza en 4 s, anota la fase (lógica, dibujo, presentar), la pila de scripts y el estado de cada hilo. Barato (duerme casi siempre). Aquí hubo uno en 8 partidas y no se ha repetido; causa sin conocer.

## Publicar con atajos derivados del juego ✅
Los scripts del juego pasados a C++ viven fuera del repo; el release se compila desde un **clon limpio**, sin ellos, y las notas dicen que va más lento (42-49 fps frente a 58-60 en las primeras salas).

## Rendimiento ✅
- Partículas: tope por sistema y dibujo agrupado por mezcla y página de textura.
- Restos quietos en el suelo: tope de 48 (≈ +3 fps de media en un combate grande, una sola partida por lado).
