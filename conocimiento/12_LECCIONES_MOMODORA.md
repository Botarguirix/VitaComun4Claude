# 12 · Lecciones de Momodora (GameMaker 1.4 compilado con YYC)

Del 30-11 al 08-12-2026. Cifras de la Vita a 444 MHz salvo que se diga otra cosa. ✅ visto en la consola · 🖥️ solo PC.
Los combates son aleatorios: entre dos pasadas iguales hay varios puntos de diferencia.

## 1. Motor: qué hacer cuando el juego no trae bytecode

| Ruta | Resultado |
|---|---|
| Traducir todo el ejecutable (juego + motor de YoYo) | Estimado ~70 ms por frame: descartada. El 98 % del coste era el motor, no el juego |
| **Ruta mixta (elegida):** runner propio de C++ como motor y solo las funciones `gml_*` traducidas de x86 a C | ✅ 60 fps en casi todas las salas |

- **Mirar todas las builds de Steam.** La de Mac conservaba los nombres de las funciones; las de Windows y Linux no.
- Lo que hay que escribir: capa que imita las estructuras de YYC (valores, cadenas, instancias, `with`) y las funciones integradas que falten.
- Lo primero que dio velocidad ✅: 35 → 12 ms por frame con el puntero de memoria `const`, sin comprobar límites ni copiar registros sin uso.
- **Atajos nativos:** reescribir a mano en C++ los eventos más caros, uno a uno. Derivan del juego: no van al repositorio.
- Publicar: solo herramientas y motor; cada usuario genera su versión desde su copia.

## 2. Método para cada atajo (no saltarse pasos)

1. Medir en la Vita qué objeto pesa. En PC las proporciones cambian.
2. Reescribir **exacto** y comparar en PC: huellas de estado y capturas byte a byte, o las dos versiones llamada a llamada.
3. Dejar una variable de entorno que lo apague, para poder comparar siempre.
4. Solo entonces recortar, con la versión exacta aún disponible.
5. Medir en la Vita varias veces. Si la mejora cabe en el ruido, quitar el atajo.
- Cada atajo declara **índice y nombre** del objeto; si no coinciden, se desactiva y lo anota. Ha atrapado índices cambiados.
- **Comprobar en el registro que el atajo se activó.** «Imágenes idénticas» también sale cuando no se ejecuta.

## 3. Mejoras del motor sin cambiar el juego (valen para otros runners)

| Mejora | Efecto medido en la Vita |
|---|---|
| `vglSetupRenderTargetScenesNum(1, 4)`: más escenas por frame en las superficies | Quitó ~10 ms de espera a la GPU; salas con >1 % de frames perdidos: 27 → 9 (recorrido con otros cambios incluidos) |
| No dibujar lo que cae fuera de cámara o con alfa 0, descarte rápido de choques y Step directo de adornos | Una sala de 50,5 → 0 % perdidos; otra de 49,8 → 9,0 % (con atajos incluidos) |
| Caja de píxeles puestos de cada máscara de colisión; máscara vacía = no choca | 56–411 → 4–28 µs por choque |
| Cargar todas las páginas al arrancar, si caben (aquí 20 MB) | Dibujo máximo en combate: 41–109 → 21 ms |
| Variables compactas por objeto y altas añadidas a las listas, sin rehacerlas | Pico de lógica al crear ~950 instancias: 47,6 → 23–26 ms |
| Grabar los quads repetidos y mandarlos en un VBO una vez por frame | Barreras de jefe: 42 → 4,2 ms |
| Saltar instancias sin el evento, sin leerlas | Alarmas 522 → 384 µs; End Step 184 → 111 µs |
| Step «por lote»: una función recorre todas las instancias de un objeto simple | Parte de la mejora de los jefes; no medida por separado |

Otras: no repetir cambios de mezcla ni uniformes iguales, no crear `std::string` por llamada, guardar seno y coseno por instancia.

## 4. Recortes (el usuario acepta que no sea idéntico)

| Recorte | Efecto en la Vita |
|---|---|
| Barreras de jefe: 1 partícula por celda en vez de 5 | 2,2 → 0,27 ms; jefe Moka de 18–24 a 2,8 % perdidos (una pasada) |
| Hojas al golpear: 4 en vez de 9 (cada una ~0,33 ms) | No medido en conjunto |
| Hierba lejana (>96 px de la vista): solo cuenta pasos | Incluido en las salas de arriba |
| Estelas de fuego: 1 de cada 4, y ninguna con más de 20 fuegos | Con dibujo directo: 51,5 → 1,7–8,2 % perdidos |
| Humo: 1 quad por nube en vez de 2 o 3 (y su Step por lote) | Jefe Arsonist de 10,7 a 0–0,9 % perdidos; casi no se nota a la vista |
| Tope de hojas y chispas si ya hay muchas vivas | En PC, animadores en el peor momento: 456 → 72. Vita: no medido aparte |

**Orden que funcionó:** quitar lo invisible → abaratar lo exacto → reducir partículas → simplificar efectos. No tocar daño, choques ni ritmo.
Los recortes visibles, como opción en el menú con «Original» disponible.

**No sirvió:** bajar la calidad gráfica del propio juego (pesaba la lógica) y reescribir partículas baratas (dentro del ruido).

## 5. Fallos de fidelidad del runner que conviene revisar en otros juegos

| Síntoma | Causa |
|---|---|
| Escaleras que frenan, paredes atravesables | La colisión precisa perdía la última columna y fila de la máscara |
| Un jefe que no se mueve | Faltaban los *paths* de GameMaker |
| Objetos que no guardan | `event_inherited` en eventos de colisión |
| Personajes «manchados» | Shader de paleta con umbral muy fino compilado en `mediump`: usar `highp` **solo ahí** |
| Estela del fondo | Salas sin fondo: hay que decidir bien si se borra la pantalla |
| Lentitud al volver del reposo | El sistema restaura los relojes: comprobarlos cada segundo |

## 6. Cuelgue por exceso de render targets ✅

GXM admite **48 render targets vivos**; el 49.º falla (`0x805b0027`), vitaGL no mira el error y cae después, en un `glClear`.
Aquí, un objeto perdía dos superficies por cambio de sala. Arreglo: liberar las superficies sin dueño de salas anteriores, tope de 44 y
**contador de framebuffers en el registro**. Prueba: repetir 60 veces lo que fallaba a las ~20.
Aviso: el cuelgue aparece lejos de la causa; la primera explicación (el personaje saliendo de la sala) era falsa.

## 7. Pruebas en la consola

- Recorrido de salas y jefes automático, con una línea por sala: fps, frames perdidos, media y máximo de lógica y dibujo.
- Mirar **frames perdidos y peor frame**, no solo fps medios.
- Respaldar partidas, ajustes **y logros** antes, y comparar después. Una prueba con modo dios desbloqueó un logro de verdad.
- El perfilador infla: unos 9 µs por instancia en el dibujo. Repartir con él; medir sin él.
- El modo de botones al azar saca al personaje de la sala: detectarlo y repetir esa medida.
- **Revisar que la prueba se parece a jugar.** Al crear un jefe a mano, la sala lanzaba además su presentación y un segundo jefe: se perdía
  tiempo optimizando algo que no pasa. Quitar el disparador y contar cuántos jefes hay.
- Reabrir el juego entre repeticiones: un jefe ya vencido da un 0 % falso.
- Confirmar que la versión nueva se instaló antes de creer una medida (un fallo de WSL dejó la vieja).
- No editar un script mientras una pasada lo ejecuta: rompió la restauración de partidas. Trabajar con copias.
- Recrear un archivo con el mismo nombre puede no escribirse: nombre único y comprobar con `fs list`.
- `vita-elf-create` 0xC0000374: una causa vista es que sus datos no caben entre código y datos. `-Wl,--defsym=__sce_headroom=0x2000`. Visto también en CrossCode: el código acababa a 2,5 KB del bloque de datos (`readelf -lW`, líneas LOAD).
