# 21 · Lecciones de Star of Providence (GameMaker, runner propio)

23-12-2026. Leyenda: ✅ visto en la Vita · 🖥️ solo en PC · ⚠️ sin confirmar.

## Rendimiento
- ✅ **Traducir los scripts a nativo (AOT) no quitó los parones** de salida de piso ni de carga: la lógica media bajó de 5,0 a 4,4 ms y costó ~30 MB de RAM. Antes de gastar horas compilando, mirar si el tiempo malo es de lógica, de disco o de dibujo.
- ✅ **Guardar en segundo plano** (con la lectura viendo lo pendiente) bajó el guardado al salir de piso de 117-141 ms a 17-23 ms.
- ✅ Caídas jugando con **pocas llamadas de dibujo, poca espera de GPU y mucho tiempo de "dibujo"**: el coste está en el código del juego dentro del evento Draw (aquí los láseres mueven, dibujan y chocan en un bucle dentro de Draw). ⚠️ Causa exacta sin medir.

- ✅ El perfilador por script frena tanto que falsea los FPS (60 → 18-23). Medir FPS sin él y usarlo solo para ver el reparto.
- ✅ Manejar el juego con `input submit` + `screen capture` sirve para probar menús sin que el usuario toque la consola. Una captura igual a la anterior puede ser un juego colgado: comprobar en el registro que siguen saliendo líneas de ritmo.

## Empaquetado
- ✅ `vita_create_vpk` puede dejar un `eboot.bin` viejo dentro del VPK si no se regenera `*.vpk.out`: una medida salió falsa. Borrar `*.vpk` y `*.vpk.out` antes de empaquetar y **comparar el eboot del VPK con el compilado**.

## Menús del propio juego (GameMaker)
- 🖥️ Para meter una opción en el menú del juego: enganchar **después** del script que crea los botones, crear una instancia más del mismo objeto botón y reenlazar `up`/`down`. Darle un valor de "sin acción" y abrir la pantalla del port cuando esté activo y se pulse confirmar. No hay que tocar el juego.
- 🖥️ Para quitar "resolución" y "pantalla completa": mismo gancho, destruir esos botones (y sus flechas), subir el resto y dejar `window_set_size` sin efecto.

## Modo vertical (girar 90°)
- 🖥️ Sale barato: sin superficie extra. Solo cuando el destino es la pantalla: ventana lógica 544×960, `glViewport`/`glScissor` transpuestos, `glRotatef(±90)` antes de `glOrtho` y la misma rotación en la matriz de los shaders.
- Girar también la cruceta y los dos sticks, y dejar que los menús propios (hechos para 640 px) se encojan.
- ✅ Probado en la Vita: menús y partida a 60.
- ✅ No cambiar el giro de la cruceta mientras hay una dirección pulsada: la misma pulsación que elige "vertical" contaba como otra y el cursor saltaba.

## Fuentes y textos
- 🖥️ La fuente del juego puede no tener mayúsculas: el texto añadido por el port salía con letras de menos. Pasarlo a minúsculas solo con la fuente original.
- 🖥️ Los logros de Steam (nombre, texto, icono) salen de la página pública de estadísticas; se quedan en el VPK personal.

## vita-agent
- ⚠️ `TLSV1_ALERT_UNKNOWN_CA` en dos consolas que antes respondían: el agente no llega a enviar nada. No volver a emparejar sin preguntar al usuario.
- ✅ Ante `TLSV1_ALERT_UNKNOWN_CA` con un PC ya emparejado, `session connect` (sin volver a emparejar) devolvió la conexión.
- ✅ Si `screen capture` da `frame_unavailable` pero el juego corre, se puede seguir midiendo con `input submit` y el registro.
