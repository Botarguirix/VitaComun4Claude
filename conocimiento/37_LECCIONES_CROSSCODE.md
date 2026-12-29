# 37 — Lecciones de CrossCode (JavaScript traducido a C++, medido el 28-12-2026)

Medidas en la Vita 76 a 444/222 MHz. Leyenda del [índice](00_INDICE.md): ✅ consola · 🖥️ PC · ⚠️ sin confirmar.

## Rendimiento
- ✅ **Mira la carga de los cuatro núcleos desde el arranque.** Un núcleo «auxiliar» iba al 95 % durante unos 40–60 s: se descomprimían ~650 sonidos pedidos al arrancar aunque solo cabían 20 MB. Se tiraban unos para meter otros. Al adelantar solo lo que cabe, y a medio ritmo, bajó a 5–16 % y el hilo del juego ganó hasta un 5 % (la memoria se comparte entre núcleos).
- ✅ **Mezclador de sonido:** posición en coma fija 32.32 y de 4 en 4 con NEON: de 1,29 a 0,61 ms por imagen con 10 voces. Compáralo con una versión sencilla al arrancar y escribe la diferencia en el registro (aquí, 0,23 de 32767).
- ✅ **Perfil del compilador (PGO):** cambiar una función le quita su perfil sin avisar. Mide otra vez las zonas que no tocaste.
- 🖥️ **Decorado que se estira o se repite:** se recalculaba entero en cada imagen. Escribir solo lo que cambia, y hacerlo en los núcleos libres, quitó un 8 % en las plazas llenas.
- ✅ **Memoria gráfica llena:** las texturas con paleta (8 bits) se leen bien desde la memoria normal reservada para la gráfica. Mandarlas ahí con `vglAlloc(n, VGL_MEM_RAM)` cuando queda poco sitio deja hueco a los lienzos.
- ✅ **Limpieza de memoria en motores de JavaScript (quickjs):** cada limpieza repasa todo lo vivo, también lo que nunca se va a soltar. Tres pasos: (1) hacerla solo al estrenar mapa, nunca en mitad del juego; (2) solo si creció bastante; (3) al llegar al título, apartar lo vivo en una lista que ya no se repasa. El tercero quitó un 30–47 % de la pausa (1,9 → 1,2 s en la peor carga). Cuidado: comprobar que las cuentas de referencias y la memoria salen iguales con y sin el cambio.
- ✅ **Efectos de sonido sin adelantar:** hacerlos sonar con el primer trozo mientras se descomprime el resto bajó el retraso medio de ~230 a ~40 ms, y el peor de 1,6 s a 0,1–0,2 s.

- ✅ **¿Qué pasa si se llena la memoria gráfica?** Compruébalo ocupándola a propósito desde una orden de prueba (`vglAlloc` de 1 MiB en 1 MiB, `VGL_MEM_VRAM`). Aquí, con 0 MiB libres, vitaGL siguió con la otra memoria gráfica: mismas fotos y mismo ritmo. En Vita3K no sirve: `vglMemFree` da 0 siempre.

## Medir sin engañarse
- **Coordenadas fijas.** Una prueba que busca «el sitio más cargado» sobre la marcha cambia de sitio entre versiones y da mejoras falsas.
- **La misma zona al principio y pasado un minuto.** Si difiere, hay trabajo de arranque estorbando.
- **El registro, en otro hilo.** Escribir en la tarjeta desde el hilo del juego provocaba esperas de hasta 550 ms que parecían del juego.
- **Partida nueva en cada medida.** Con una ya usada, el recorrido cambia.
- **Comparar fotos byte a byte** entre la versión vieja y la nueva en PC, además del estado de la partida: pilla errores de dibujo que el estado no ve.
- **Censo de mapas en PC** antes de elegir qué medir: las zonas pesadas no eran las que parecían.

## Herramienta del VPK personal
- ✅ **Mide en la Vita el VPK que sale de la herramienta, no solo el tuyo.** Aquí funciona sin errores, pero sin las piezas escritas a mano (que no se pueden publicar) va a 4–13 fps en vez de 30. Decide pronto qué se queda privado: es lo que decide si la versión de los demás se puede jugar.
- Pruébala en una **copia limpia** del proyecto: aparecieron dos fallos (funciones que solo existían en archivos privados e imágenes que nadie generaba) que en la carpeta de trabajo no se veían.

## Añadido el 29-12-2026 (r45 a r47, Vita a 444/222)
- **Sirvió: que el traductor recuerde lo ya leído.** Si genera código que vuelve a buscar `a.b.c` en cada uso, guardar el valor en una variable hasta que algo pueda cambiarlo (una llamada, una escritura en ese campo, una etiqueta a la que se salta hacia atrás). Quitó un 15 % de los accesos y, con las condiciones encadenadas y un perfil del compilador nuevo, bajó de 34–43 a 19–25 las imágenes de cada 100 que pasan de 33 ms en la escena más cargada. Al ser general, no toca ninguna función del juego.
- **No sirvió: un núcleo libre leyendo por delante** los objetos que el principal va a recorrer (1.000 objetos, 13–16 ms de recorrido). Comprobado que actuaba; alternado cada 10 imágenes en la misma partida, 99,6–100,2 %. Aquí el freno es el cálculo, no la memoria.
- **No sirvió: que los ayudantes dejen copiados los datos de cada dibujo** para que el principal no los relea al pintar: sin diferencia medible.
- **Un perfil del compilador se puede repartir con la herramienta** si el código generado sale idéntico en todos los PC (mismas listas, mismo juego, mismo compilador): en una copia limpia el objeto salió igual byte a byte.
