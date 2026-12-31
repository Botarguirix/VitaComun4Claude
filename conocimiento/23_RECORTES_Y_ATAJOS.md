# 23 · Recortes y atajos: regla para llegar a los fps

Regla del usuario (25-12-2026): **si un juego no llega a sus fps, se permite recortar partículas y efectos y usar atajos.** Vale para todos los ports.
Reunido de Dead Estate, Touhou Luna Nights, Valdis Story, Momodora y CrossCode. Leyenda: ✅ medido en la Vita · 🖥️ solo en PC · ⚠️ sin medida aislada.

## La regla
1. **Se puede recortar:** partículas, estelas, humo, chispas, niebla, polvo, restos, sangre, luces, sombras, fondos animados, hierba y adornos, y la frecuencia con que se refresca el HUD.
2. **Nunca se recorta:** controles, daño, choques, enemigos, puzles, ritmo ni velocidad del juego. Tampoco los **avisos de ataque** (destello previo, zona marcada, rayo): son efectos, pero el jugador los necesita.
3. Todo recorte **se puede apagar** (variable en PC, archivo u opción en la Vita), para comparar siempre con el original.
4. Los recortes que se noten van en el **menú MODS**, con «Original» disponible.
5. Cada recorte se anota en el ROADMAP del proyecto, en «Cambios respecto al original».

## Orden de trabajo (de menos a más visible)
| Paso | Qué es | ¿Cambia lo que se ve? |
|---|---|---|
| 0 | **Medir en la Vita** qué pesa: lógica, dibujo o GPU. En PC las proporciones engañan | — |
| 1 | No calcular ni dibujar lo que **no se ve** | No |
| 2 | **Atajos exactos**: los trozos caros, rehechos en C++ con el mismo resultado | No |
| 3 | **Refrescar menos veces**: HUD, manchas, textos ondulados, adornos lejanos | Apenas |
| 4 | **Tope de partículas** | Un poco |
| 5 | Simplificar o quitar efectos: una pasada en vez de tres, sombras, polvo | Sí |
| 6 | Dibujar a 30 con la lógica a su ritmo; bajar la resolución de luces o de todo | Sí |

Si manda la lógica [CPU-bound], el paso 6 no ayuda. Si manda la GPU [GPU-bound], los atajos de lógica no ayudan.

## Recetas ya probadas

### 1. Lo que no se ve
| Receta | Proyecto | Resultado |
|---|---|---|
| Saltar dibujos fuera de cámara o con alfa 0 | Momodora ✅ | Salas de 50,5 → 0 % y 49,8 → 9 % de imágenes perdidas (con atajos incluidos) |
| Lo mismo con las superficies y sus lotes | Dead Estate 🖥️ | 322 → 103 lotes por imagen |
| No grabar las partículas de barrera fuera de pantalla | Momodora ✅ | Barreras 2,6 → 1,1 ms y 4,9 → 2,1 ms |
| Saltar un efecto que otro borra entero (entrada del jefe) | Dead Estate ✅ | Jefes de 44–47 a 56–59 fps |
| Hierba a más de 96 px: solo cuenta pasos | Momodora ✅ | Dentro de las salas de arriba |
| Personajes lejanos 1 de cada 3 imágenes y decorado quieto unas 5 veces por segundo, **recibiendo el tiempo acumulado** | CrossCode ✅ | 52,3 → 39,9 ms en el bosque de otoño |
| Lo mismo con plataformas, partículas y efectos continuos | CrossCode ✅ | Ciudad de Rhombus: 41,5 → 35,5 ms, 24 → 28 fps (una pasada, gente al azar) |

### 2. Atajos exactos
| Receta | Proyecto | Resultado |
|---|---|---|
| Que cada objeto no repase **todos** los demás: lista solo con lo que busca | Luna ✅ | Cuchillos: de 38 a 46 pasos/s en el pico |
| Choques rehechos en C++ y descarte de los tipos que nunca se tocan | Luna ✅ | Lógica de 10,5 a 8,1 ms; cuchillos de 11,2 a 7,4 ms |
| Guardar la caja de choque y usar una rejilla | Valdis ✅ | −8 a −13 %; entrar en salas grandes, 650 ms → menos de 2 imágenes |
| Caja de píxeles de cada máscara | Momodora ✅ | 56–411 → 4–28 µs por choque |
| Muchas piezas iguales en un solo envío | Momodora ✅ | Barreras 42 → 4,2 ms |
| No leer píxeles de la GPU: tabla hecha de antemano | Dead Estate ✅ | Quita ~38 ms por sala |
| No repetir lecturas de texto, condiciones o fuentes: recordarlas | CrossCode 🖥️, Dead Estate ✅ | Golpe en CrossCode, la mitad de coste; textos de Dead Estate, dibujo de 13 a 10 ms |
| Mandar el dibujo desde otro núcleo | Dead Estate, CrossCode ✅ | Alivia el hilo del juego; si luego manda la GPU, los fps no suben |
| Compilar con lo aprendido de una partida (PGO) | CrossCode ✅ | −22 a −30 % por imagen |

### 3 a 5. Recortes que se notan
| Receta | Proyecto | Resultado |
|---|---|---|
| **Tope de partículas por sistema:** más de 32, nace 1 de cada 2; más de 64, 1 de cada 4; nunca más de 96 | Dead Estate | ⚠️ |
| **Tope según las que hay a la vista** (24: la mitad; 48: 1 de cada 4; 96: 1 de cada 8), con estelas y ambiente a la mitad | CrossCode ✅ | Explosión: 34,2 → 27,8 ms, peor imagen 108 → 46; ciudad: 32,8 → 30,3 ms (misma partida) |
| Una partícula por celda en vez de cinco | Momodora ✅ | 2,2 → 0,27 ms |
| Estelas de fuego: 1 de cada 4, y ninguna con más de 20 fuegos | Momodora ✅ | 51,5 → 1,7–8,2 % de imágenes perdidas |
| Humo: una pieza por nube en vez de 2 o 3 | Momodora ✅ | 10,7 → 0–0,9 % |
| Fondo animado: uno de cada dos haces | Luna ✅ | stage06 a 60 en sus 17 puntos |
| Tope de 48 restos quietos en el suelo | Dead Estate ✅ | ~+3 fps |
| HUD a 30 por segundo (la mirilla, siempre completa) | Dead Estate | ⚠️ |
| Capa de sangre, 1 de cada 4 imágenes | Dead Estate | ⚠️ |
| Polvo apagado | Dead Estate ✅ | +2–5 fps |
| Si una imagen se pasa de tiempo, no dibujar la siguiente; **nunca dos seguidas** y con la lógica entera | Valdis ✅ | 43 → 52 pasos/s |

### Tirones y carga
- **Buscar tirones que se repiten** (CrossCode): con la partida grabada, si el tirón sale siempre en la misma imagen, se reproduce en el PC y se muestrea **solo esa imagen**. Así apareció el buscador de caminos de los enemigos: una sola búsqueda ocupaba unos 65 ms en la Vita. Rehecho en C++ y comparado búsqueda a búsqueda con el original (4.519, 0 distintas 🖥️). En la Vita, a 444 MHz, la peor imagen de la huida bajó de 97 a 36 ms (una pasada).
- Leer texturas en otro núcleo y precargar salas vecinas (Valdis ✅: página de 70–100 a 4–12 ms). Si caben todas, cargarlas al arrancar (Momodora ✅).
- Compilar los shaders al arrancar y precargar las páginas de cada piso (Dead Estate ✅: entrar al piso 2, de 736 a 156 ms).
- Máximo 48 destinos de dibujo vivos ([12](12_LECCIONES_MOMODORA.md)).

## Cómo demostrar que no se rompió nada
- **Recorte apagado:** partida idéntica al original (huellas).
- **Recorte solo visual encendido:** la huella de la lógica tiene que ser la misma. Si el recorte borra objetos, repetirla sin contar esos objetos.
- **Que el recorte no cambie el azar** (CrossCode ✅): al quitar una partícula, gastar los mismos números al azar y el mismo número de objeto que habría usado. Así la partida es idéntica con y sin recortes, y se puede medir una contra otra. Sin eso, cada versión jugaba un combate distinto y las cifras no servían.
- Si no se puede evitar, comparar medias de varias semillas: cuántos objetos hay, si se acumulan y dónde están.
- **PC y Vita pueden diferir en el último decimal** (CrossCode, visto en Vita3K): el seno y el coseno redondean distinto, y una partícula de adorno cambia la huella sin que cambie la partida. Antes de darlo por fallo, comparar objeto por objeto, y también el azar, la vida y la posición.
- Mirar que el atajo **de verdad se activa** (contador en el registro) y las imágenes, no solo las huellas.
- Medir en la Vita con el mismo recorrido y reloj: media, **imágenes que se pasan de tiempo** y peor imagen.

## Lo que no sirvió
- Bajar la calidad gráfica del juego cuando manda la lógica (Momodora).
- Rehacer en C++ partículas ya baratas: dentro del ruido (Momodora). Rehacer algo que ya estaba hecho: mirar antes el registro (CrossCode).
- Fiarse del PC: allí borrar un lienzo o un teñido puede pesar mucho y en la Vita nada (CrossCode).

## Si la media cabe y solo fallan los picos: una imagen de adelanto (CrossCodeVita, 25-12-2026)

- **Cuándo sirve:** la media de cálculo está por debajo de 33,3 ms (30 fps) pero un 10–30 % de las imágenes se pasa por poco. No arregla una media alta ni tirones largos.
- **Cómo:** el juego calcula en un núcleo y otro hilo pinta. El juego puede dejar **una** imagen pendiente; el hilo que pinta espera a que pasen 2 refrescos desde la anterior (`sceDisplayGetVcount` + `sceDisplayWaitVblankStart`) y entonces la enseña. El reloj del juego avanza en pasos iguales de 1/30 y solo se pone en hora si se aleja más de imagen y media.
- **Antes de hacerlo:** simularlo con los ms por imagen ya medidos en la consola; lo simulado y lo medido coincidieron.
- **Resultado en la Vita a 444/222:** ciudad de Rhombus, con 10–30 % de imágenes de más de 33 ms, 1 mostrada tarde de 400.
- **Medir lo que se ve:** contar los refrescos entre imágenes mostradas, no solo los ms de cálculo.
- **Coste:** hasta una imagen más de retraso en los botones (~33 ms).

## Cuatro cosas que bajan tirones sin recortar nada (CrossCodeVita, 27-12-2026)

Medido en una Vita a 444/222, misma partida, 0 errores.
- **Almacén de efectos ya construidos:** si el juego reutiliza partículas pero vacía esa reserva en cada mapa, el primer golpe fuerte las construye todas de cero. Construirlas (sin datos) con la pantalla en negro: golpe fuerte de 71 a 59 ms; cuesta 53 ms por mapa. Restaurar el contador de objetos para que la partida no cambie.
- **Limpieza de memoria del motor de scripts:** en la Vita puede parar el juego 1 s y salta cuando quiere. Subir su umbral y lanzarla solo al estrenar mapa, si la memoria ha crecido.
- **Rehacer el perfil del compilador (PGO)** después de cambiar bastante código: un 4–6 % menos por imagen y la mitad de imágenes de más de 33 ms, sin tocar el código.
- **Que la prueba no mienta:** al recorrer mapas, comprobar que el reloj del juego corre. Si un mapa para el juego, los siguientes parecen buenos. Y un tirón justo después de una orden del guion suele ser de la propia prueba.

## Qué ayudó y qué no al apurar el último tramo (CrossCodeVita, 28-12-2026)

Medido en una Vita a 444/222, código JS traducido a C, unos 8 MB de instalable, 0 errores.
- **Atajos de lectura que se quedan viejos:** si el atajo recuerda solo la primera forma de objeto que vio, puede fallar siempre. Que se ponga al día de vez en cuando (1 de cada 16 fallos): 21.400 → 6.300 lecturas lentas por imagen. Con el perfil rehecho, un 6 % menos por imagen.
- **Tocar una función le hace perder su perfil (PGO) sin avisar:** aquí el cambio salía un 1 % más lento hasta rehacerlo. Se ve compilando con `-Wcoverage-mismatch`.
- **Programa más pequeño** (sin copias de bucles ni de funciones): igual de rápido y 640 KB menos.
- **No sirvieron aquí:** LTO (3 % más lento y más grande) y páginas grandes para la memoria (igual).
- **Partida nueva en cada medida:** repetir con una partida ya usada cambia el recorrido, y parece un fallo de la versión que se mide.

## GameMaker traducido (Deedlit, 29-12-2026, medido en la Vita a 444 MHz)
- Un evento Draw caro y puro (cadenas de una reja, letreros de ayuda) se puede rehacer uno de cada tres fotogramas y repetir los cuadros grabados entre medias: rejas de 2,7 a 1,1 ms; la media de la zona pasó de 48 a 57 fps. No tocar así enemigos ni nada que marque el momento de golpear.
- Antes de dar por hecho que «la lógica compilada en el PC con gcc irá más rápida», medirlo: aquí `gcc -marm -O2` fue un 35-40 % **más lenta** que el traductor x86→Thumb-2 en la consola.
- Un Step que lee dónde está el personaje nunca se puede reutilizar mientras se mueve. Si la vez anterior no cambió nada del juego y el objeto está a más de 200 puntos de la pantalla (puertas de piedra), mirarlo solo cada 15 fotogramas: de 1,5 a 0,24 ms.
- **Fundidos:** si solo cambia la transparencia, grabar los cuadros con opacidad 1 y repetirlos multiplicados: el letrero deja de rehacerse en cada fotograma, con la misma imagen.
- **Lo que va en pantalla no depende de la cámara:** no invalidarlo cuando la cámara se mueve.
- **Trabajo grande que no corre prisa** (rehacer el minimapa entero, 51 ms): aplazarlo a cuando el personaje lleve 45 fotogramas quieto o se abra la pausa. Con 8 no basta: atacar también deja quieto.
- **Bucles que buscan una letra creando un texto por vuelta:** saltar el contador a la vuelta que acierta. Diálogos de 19 a menos de 2 ms.
- **Primer uso de un modo de dibujo** (el blanco de un enemigo tocado): 12-19 ms en plena pelea. Estrenarlo transparente al arrancar.
- **No sirvió aquí:** PGO del motor (59,6 frente a 59,7), porque el tiempo está en la lógica traducida.
- **Al medir:** las capturas durante la prueba meten parones de segundos, y conviene apuntar en cada fotograma largo cuál fue el evento más caro.

## GameMaker traducido, todas las zonas (Deedlit, 30-12-2026, Vita a 444/222)
- **Medir todas las zonas, no solo la primera:** la primera iba a 59,6 y la cuarta perdía el 60 % de los fotogramas. Un recorrido que salta de punto en punto con el personaje corriendo hacia un lado lo enseña en 7 minutos.
- **Medir con los poderes puestos:** el espíritu añadía estela y luces, unos 3-4 ms en todas las zonas. Sin él, la medida engaña.
- **Primero los guiones que usan todos los objetos.** Escribir a mano solo el caso normal y dejar el resto al código del juego: «¿hay pausa?», seno y coseno en grados, correr una lista una casilla, buscar qué toca un punto o un círculo. El personaje pasó de 1,8 a 0,8 ms en el PC, con la partida idéntica.
- **Antes de saltar el dibujo de un enemigo, mirar qué variables cambia.** Dos calculaban al dibujarse dónde estaban sus manos y su cola, y con eso golpeaban. Los que no cambian nada se pueden rehacer uno de cada dos fotogramas, corriendo la copia con el enemigo.
- **Objetos fijos y largos** (cadenas, ascensores): grabarlos enteros, no solo lo visible; si no, mover la cámara obliga a rehacerlos.
- **Estelas que se componen en una imagen propia:** repetir solo el resultado, pero nunca saltarse sus primeros dibujos, que es cuando se compone. El fallo solo se vio al salir de la pausa.
- **Comprobar siempre dos cosas:** la huella de todas las variables en cada fotograma y la imagen con y sin atajos. La huella no ve un dibujo que desaparece.

## Sonido y cambio de mapa (CrossCode, 30-12-2026; ✅ medido en la Vita: sonido 1,03 → 0,85 ms; el tirón pasa a la zona casi en negro)
- **Contar las voces que no se oyen.** En una pelea con 18 sonidos a la vez, 5 eran ríos lejanos en bucle con volumen casi cero, y cada voz cuesta ~0,05 ms (✅ medido). No mezclar un bucle por debajo de 0,004 y retomarlo por encima de 0,006.
- **Leer el mapa nuevo cuando la pantalla ya está casi en negro,** no al empezar el fundido: el tiempo es el mismo, pero no se congela una imagen a la vista (150–285 ms, ✅ medido).
- **Dormir algo que ya se actualizaba de tarde en tarde:** primero hay que darle el tiempo que se le debe; si no, su animación vuelve atrasada.

## Dibujo en otro núcleo y sonido por bloques (Deedlit, 30-12-2026, medido en la Vita a 444/222)
- **Mandar las órdenes gráficas desde otro núcleo.** El juego apunta sus órdenes de dibujo en una cola y un hilo del núcleo 1 las ejecuta, con un fotograma de adelanto como mucho. Los picos sueltos de 20-30 ms del juego dejan de verse. Las órdenes que devuelven algo (crear o borrar texturas, leer, preguntar) esperan a que la cola se vacíe.
- **Contar en el PC qué llamadas obligan a esperar.** Preguntar la memoria gráfica libre una vez por fotograma vaciaba la cola cada vez y quitaba parte de la ventaja. Ahora la mide el hilo gráfico y el juego lee el último valor.
- **Probar la cola en el PC sin hilo:** mismas imágenes, píxel a píxel, en 12 salas.
- **El sonido no debe compartir núcleo con los gráficos.** Un efecto que sonaba en cada fotograma juntaba decenas de voces: 11,5 ms por imagen, y el dibujo se quedaba sin núcleo. Mezclar por bloques (NEON si no cambia el tono) lo dejó en 2,8 ms, con el sonido idéntico. El sonido pasó al núcleo 2.
- **Con cola, «fotogramas largos» deja de servir como medida.** Contar imágenes entregadas también engaña, porque las que esperan tapan huecos. Lo fiable: un hilo de pruebas que mira a mitad de cada refresco si la pantalla enseña una imagen nueva.
- **Medir con muchos detalles estorba:** el medidor por eventos añadía unos 2 ms y él solo perdía fotogramas. La medida buena se hace sin él.
- **Las teclas grabadas también ensucian:** si abren la pausa, los puntos que caen en ese momento no valen.
- **Enemigos con muchas piezas giradas:** calcular a mano sus vueltas y brazos (4 plantas y tentáculos) quitó de 3 a 4 ms en la peor sala, con todas las variables idénticas.
- **No recortar un fondo sin mirar la imagen en movimiento.** El fondo suele ser lo que borra la imagen anterior: sin él quedó un rastro en varias zonas. Aquí, con los gráficos en otro núcleo, volvieron todos los efectos y siguió a 60.
- **Un recorrido automático puede guardar partida.** Que escriba en otro archivo, y comprobar que la copia de seguridad incluye el nombre de partida de este juego (aquí `game0.sav`, no `slot*.sav`).

## Pantalla en negro al cargar un mapa (CrossCode, 30-12-2026; ✅ medido en la Vita: ocho cargas, 20,3 → 14,8 s en pantalla)
- **No esperar a cada dibujo.** Si carga otro núcleo y el juego se queda parado, leer solo el tamaño (cabecera) y seguir; el dibujo se pide en la misma cola que las órdenes de pintar, así llega antes de usarse.
- **Pasos de carga seguidos.** Si cada paso espera a la imagen siguiente, se paga además la espera al pintor. Mientras la pantalla está en negro, darlos todos seguidos.
- **Mirar por qué salta la limpieza de memoria.** Aquí no era el margen, sino un tope de montón demasiado justo con RAM de sobra. Ojo: menos limpiezas, pero cada una más larga.
- **Muestrear dentro de la carga.** El muestreador debe cubrir esas imágenes; las muestras fuera del programa (esperas) son tan importantes como el cálculo.
- **Añadir piezas sin mover el resto:** cambiar la función en la tabla, no en el motor, y enlazar lo nuevo al final. Comprobar con `nm` antes y después.

## Jefes a 60 (Wonder Labyrinth, 30-12-2026; ✅ medido en la Vita a 444/222 MHz)
- **Un solo tirón cuesta segundos.** Si la pelea va justa (15-16 ms de 16,7), una carga de 100 ms deja al juego con retraso y pierde imágenes 2 o 3 segundos más. Parece lentitud general y es una carga: mirar primero qué pasó justo antes.
- **Los dibujos de un jefe creado en plena pelea** no los pide la sala, porque aún no existe. Apuntar los que llegaron tarde en cada sala y pedirlos por detrás la próxima vez que se entre.
- **Medir en la consola, no solo en el PC.** Una estela de humo que en las pruebas del PC no aparecía costaba más que los propios jefes.
- **Preguntas repetidas a las paredes.** El humo miraba 8 puntos por trozo, 4 de ellos repetidos. Contestar «aire» o «pared» sin llamar al juego, y dejarle los casos raros (cuestas, objetos).
- **Varios efectos iguales, dibujados uno de cada dos fotogramas:** alternarlos, unos en los pares y otros en los impares. Si no, coinciden todos en la misma imagen y no se gana nada.
- **Comprobar con la huella de todas las variables**, fotograma a fotograma, con y sin el atajo, y asegurarse de que la prueba llegó al jefe: dos listas vacías también salen «iguales».
- **Mirar también el motor, no solo el juego.** En la explosión de un jefe, 3 ms eran de limpiar objetos: rehacer enteras las listas por tipo cada vez que algo desaparecía y vaciar 50 KB por chispa. Quitar de la lista solo a los que se van.
- **Pasos cortos repetidos cientos de veces** (chispas, gotas, proyectiles): lo caro es entrar y salir del código del juego, no la cuenta. Hacerlos de una vez y, ante cualquier dato raro, no tocar nada y dejar que corra el original.
- **Limpieza de memoria (quickjs):** pedir por adelantado los objetos siguientes (`__builtin_prefetch`) la bajó un 24 % (1,94 → 1,48 s) sin cambiar el resultado.
- **Lecturas diminutas:** hacen cola en la tarjeta detrás de las grandes. Los datos que no cambian (tamaño de cada dibujo), en una tabla dentro del paquete.
- **Medir en refrescos de pantalla, no solo el cálculo del juego:** un cambio que parecía ahorrar 0,4 s solo movía la espera al otro núcleo.
- **Dibujos comprimidos con LZ4 en la tarjeta:** los de paleta (8 bits) encogen unas 7 veces y abrirlos cuesta bastante menos que leerlos enteros. CrossCode: 782 → 430 ms de carga en la jungla. Solo se nota en pantalla mientras el juego espere a los dibujos: medir antes quién espera a quién.
