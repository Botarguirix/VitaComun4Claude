# 32 · Revivir el modo en línea original de un juego de Steam, por Wi-Fi

Sacado de Fighties (27-12-2026) y pensado para reutilizarlo en **Rivals of Aether**. Visto ✅ entre dos Vitas (27-12)
y 🖥️ con 3 y 4 jugadores. Complementa a [27_JUGAR_EN_RED_LOCAL.md](27_JUGAR_EN_RED_LOCAL.md), que explica la otra forma (solo viajan los botones).

## La idea

El juego ya trae menús de crear sala, lista, unirse, selección y combate en línea. Solo le falta Steam. En vez de hacer menús propios, se
escriben de nuevo las funciones con las que habla con Steam, con los mismos nombres y las mismas respuestas, pero por el Wi-Fi local.
El juego no se entera y no hace falta reabrirlo. No se toca Steam ni su protección: se sustituye la extensión, no se usa.

## Cuál de las dos formas

| | Solo botones (27) | En línea original (esta) |
|---|---|---|
| Menús | propios | los del juego |
| Si las copias se separan | se acabó la partida | no puede pasar si el anfitrión manda el estado |
| Cálculo | todas las consolas, todo | el anfitrión, todo **más los envíos**; el invitado, menos |
| Datos | muy pocos | Fighties, 4 jugadores: 125-180 KB/s de subida en el anfitrión |
| Si se pierde un mensaje | se repite | lo tapa el siguiente estado |
| Trabajo | el juego debe ser repetible paso a paso | entender los mensajes del juego |

## Pasos

1. **Encontrar el puente.** Es la extensión del juego que envuelve Steam (en Fighties, `libsteambridge.dylib` de la edición de Mac).
   Comprobar antes que no está protegida (en Mac, sin `LC_ENCRYPTION_INFO`). Si lo está, parar y decírselo al usuario.
2. **Apuntar qué devuelve cada función**, sobre todo el texto exacto y qué devuelve cuando no hay nada. En Fighties: lista de salas
   `total:amigos:` y por sala `id:nombre:tipo:vidas:equipos:clase:jugadores:`; miembros `n:id:id:`; leer mensaje sin nada, `-1`.
3. **Mirar quién manda.** ¿El anfitrión envía el estado o viajan solo los botones? Se ve registrando los mensajes. Fighties: el
   anfitrión simula todo y envía textos; el invitado solo envía sus botones.
4. **Escribir el sustituto.** `FightiesVita/runner/src/lobby.cpp` es independiente del juego salvo los textos de respuesta: anuncio de la sala cada
   250 ms, caducidad a 3 s, miembro perdido a 8 s, mensajes con y sin garantía, trozos de 1100 octetos.
5. **Probar** con `tools/sala_pc.py` (varias copias en PC, con % de pérdida) y luego `tools/sala_v3k.py` (2 a 4 Vita3K).

## Tropiezos que costaron tiempo

- **Llamadas que van a otra función (YYC).** `YYGML_CallExtensionFunction` recibe el índice que el *runner* dio en `g_FUNC_*`, no el número
  de la extensión en los datos. Con el equivocado, «crear sala» llamaba a «medir ping».
- **El invitado no se movía.** El juego leía bien el mando en los menús, pero en el combate en línea usaba el teclado y los `joystick_*`
  antiguos, que el motor propio deja vacíos. Arreglo: sumar el mando al mensaje de botones justo antes de enviarlo. Hacer que `joystick_*`
  respondan habría cambiado los menús. **Mirar siempre qué funciones de mando usa cada modo.**
- **Muchos mensajes pequeños.** Con 3 jugadores, el anfitrión hacía unos 840 envíos por segundo (14 por paso). Juntando los de un mismo paso para cada jugador
  quedan unos 160. No mirar la red en cada envío: basta una vez por paso y al leer.
- **Identificadores.** Los de Steam no caben en un número con decimales; aquí son de 9-10 cifras para que el juego los maneje sin perder nada.
- **La red es de fuera:** comprobar tamaños, aceptar solo a miembros de la sala y poner tope a la memoria.
- **Cuatro Vita3K en un PC de 4 núcleos lo saturan:** sirven para ver que funciona, no para medir FPS.
- **Las pruebas automáticas también fallan:** si no se mueve *nadie*, ni el anfitrión, sospechar del guion de botones.

## Para Rivals of Aether

Rivals ya empareja por Wi-Fi desde su menú «En línea», con el método 27 (sus notas: `RivalsVita/docs/ROADMAP.md`, 10.3). **Eso no hay que tirarlo.** Lo que
puede aprovechar, sin comprobar todavía en Rivals:

1. Si se quieren las salas originales (lista, amigos, espectador), sustituir solo esa parte y dejar que el combate siga con lo ya hecho.
2. Averiguar primero el paso 3: si su combate en línea original ya envía solo botones, el sustituto encaja sin enviar estado. ⚠️ Es lo que
   cabe esperar de un juego de lucha, pero hay que verlo.
3. Revisar el índice de extensiones y qué funciones de mando usa el combate en línea.
4. Copiar de `lobby.cpp` el anuncio de salas, el agrupado de envíos y la salida limpia de un jugador.

## Qué se ha visto en Fighties 🖥️

- PC: 2, 3 y 4 copias en el mismo combate, moviéndose y golpeándose, con las mismas vidas en pantalla. Con 5 y 10 % de pérdida, sigue.
- SURVIVAL en línea con 2 copias. Se va un invitado: el combate acaba en resultados. Se va el anfitrión: «CONNECTION ERROR» y vuelta al menú.
- Vita3K: 2 y 4 copias en el mismo combate.
- ✅ Dos Vitas (444/222 MHz): se encuentran solas y juegan. Anfitrión 59-61 FPS; invitado 60, con dos segundos a 46. El invitado gasta más en dibujar (10 ms
  frente a 5): lee los mensajes ahí. El anfitrión no nota los envíos (unos 70 por segundo, 25-32 KB/s).
- Falta: 3 y 4 Vitas, y el aviso sin Wi-Fi.

## Al probar en la consola

- Con la pantalla apagada el juego se congela pero el sonido sigue: parece un cuelgue. Mandar `screen on` cada 7 s.
- Subir cada VPK con un nombre nuevo: si se reutiliza uno mandado a la papelera, la instalación falla con `0x80010002`.
- Guardar una foto baja ese segundo a 47-51 FPS: medir sin fotos.
