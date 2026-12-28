# 13 · Comparativa de proyectos: motores, mejoras y recortes

Reunido el 08-12-2026 leyendo los documentos de cada proyecto, sin volver a probar nada. Cada sesión manda sobre lo suyo: si algo no
cuadra, vale el ROADMAP del proyecto.

## Motores y camino elegido

| Juego | Motor | Camino | Estado |
|---|---|---|---|
| Valdis Story | GMS 1.x, bytecode | Runner propio + AOT en la consola | ✅ 1.0 publicada, campaña completa |
| Momodora RUtM | GMS 1.4, YYC | Ruta mixta: runner + `gml_*` traducidas | ✅ jugable, casi todo a 60 |
| Aquatic Adventure | GMS 1.4, bytecode 15 | Runner propio + código nativo | ✅ jefes a ~60 con recortes; error de GPU sin resolver |
| Rivals of Aether | GMS 2.2, YYC | Ejecutable entero traducido + runtime nativo | 🔶 combate de 4: 13–31 imágenes/s (444 MHz, dibujando siempre) |
| NEO Scavenger | Flash (AS3) | Traductor AS3 → C++ | ✅ 59,9 fps en menú y mapa; tirones del recolector |
| FTL: Faster Than Light | C++ (ftl-psp, motor limpio de PSP) | Backend Vita sobre el motor existente | ✅ 60 fps; falta partida completa ([17](17_LECCIONES_FTLVITA.md)) |
| Sea Salt | GMS 2, bytecode 17 | Runner propio + código nativo | 🖥️ en PC; en la Vita se quedó en negro en el menú |
| The friends of Ringo Ishikawa | GMS 2.3+, bytecode 17 | Runner propio + atajos nativos | ✅ 0.1.3 publicada, ~60 fps con mandos automáticos; falta una partida entera ([31](31_LECCIONES_RINGO_ISHIKAWA.md)) |
| Vagante | C++ propio (SFML + OpenGL + OpenAL), x86 con PDB completo | Estudio (14-12): traducir el `.exe` como Rivals, con 12× menos código | Viable, riesgo medio; 60 probable en 1 jugador ⚠️ |
| 12 is Better Than 6 | GMS 1.4, bytecode 16 | Estudio | Buen candidato; riesgo: 90 pasos/s |
| Dead Estate | GameMaker moderno, bytecode 17 | Estudio | Posible, difícil |
| Touhou Luna Nights | GMS 2, YYC (9 MiB) | Estudio | Posible, difícil |
| Deedlit | GMS 2, YYC (38 MiB) | Estudio | No recomendado por ahora |
| Death's Gambit | YYC (172 MiB) | Estudio | No viable |

## Cómo decidir el camino

1. **¿Trae bytecode?** Sí: runner propio. Es lo más barato y lo que mejor ha salido.
2. **¿YYC con nombres en alguna build?** Ruta mixta (Momodora).
3. **¿YYC sin nombres?** Traducirlo entero (Rivals): mucho más trabajo y CPU muy justa.
4. **Medir el tamaño del código antes de empezar.** Rivals: 81 MiB de x86 dieron 92 MiB de ARM al principio y 62,9 tras aligerar el traductor.
5. Mirar también texturas por sala en DXT5 (<112 MiB), pasos por segundo y shaders.

## Mejoras que se pueden compartir

| Mejora | Dónde | Efecto | Quién podría probarla |
|---|---|---|---|
| Enviar el dibujo desde otro núcleo | Rivals ✅ | ~5 → ~0,5 ms en el hilo del juego | Momodora, Aquatic, Sea Salt |
| Más escenas por frame en las superficies de vitaGL | Momodora ✅ | −10 ms de espera a la GPU | Todo juego que use superficies |
| Tope y contador de render targets (48 vivos) | Momodora ✅ | Quitó un cuelgue | Aquatic: ⚠️ descartarlo como causa de su error de GPU |
| No liberar superficies en las que la GPU aún dibuja | Rivals ✅ | Quitó cierres al empezar partida | Aquatic ⚠️ |
| Tope de partículas y agrupar por textura | Aquatic ✅ | Jefes de 46–55 a ~60 (con luces reducidas) | Momodora |
| Luces a un cuarto de resolución | Aquatic ✅ | Incluido arriba; ⚠️ sospechosa del error de GPU | Con cuidado |
| Caja de píxeles puestos de las máscaras | Momodora ✅ | Choques hasta 10 veces más baratos o más | Todos los runners GameMaker |
| Rejilla de colisiones y caja cacheada | Valdis ✅ | Entrar en salas grandes: 650 ms → <2 frames | Todos |
| Texturas en paquete LZ4 y zona fija de VRAM | Rivals ✅ | Dejó de releer la tarjeta sin parar | Juegos con muchas texturas |
| `fread` sin búfer o `sceIo` en bloques grandes | Valdis, Rivals ✅ | Parte de 21,6 → 7,6 s de arranque; página de 4 MB 1,4 → 0,4 s | Todos |
| `read()` directo con una llamada por entrada del PAK | FTLVita ✅ | Pausas de escena −35 a −73 % | Todo motor con `fread` |
| Precargar todo si cabe | Momodora ✅ | Sin tirones de textura en combate | Juegos pequeños |
| Paleta de color en CPU, no por píxel | Rivals ✅ | Alivia la GPU | Momodora (`pal_swap`) ⚠️ |
| Limpiar FZ del FPSCR en cada hilo | Momodora, Rivals ✅ | Coma flotante igual al x86 (salvo el signo de un NaN) | Todo código traducido |

## Recortes aceptados por el usuario

- No hace falta el 100 % idéntico: se pueden quitar o simplificar **efectos** para ganar fluidez (dicho para Momodora; en otro proyecto, confirmarlo).
- Ya hechos: partículas, estelas, humo, hierba lejana, luces a menos resolución, barreras, dibujo a 30 con lógica a 60 (Valdis).
- No recortar: controles, daño, choques, velocidad del juego.

## Trampas repetidas en varios proyectos

- **La causa aparente del cuelgue suele ser falsa** (NEO, Momodora): confirmarla repitiendo antes y después.
- Los volcados necesitan la base real del módulo: la consola lo reubica (NEO, Momodora).
- **Medir lo que de verdad avanza:** en Rivals los «pasos» eran del motor, no de la partida.
- Anotar el reloj de cada medida (333, 444 o 500 MHz): sin él las cifras no se comparan.
- `-O1`, `-O2`, `-Os` u `-O3`: depende del código. Valdis perdió un 25 % con `-Os`; Rivals usa `-Os` en la lógica. Medir.
