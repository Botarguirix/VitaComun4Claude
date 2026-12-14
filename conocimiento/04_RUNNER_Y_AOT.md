# 04 · Runner propio y AOT

## Piezas de un runner de GameMaker 1.x (Valdis)
| Parte | Notas |
|---|---|
| Lector del formato propio | Evita parsear `data.win` en cada arranque |
| Intérprete de bytecode | Pila, variables, `with`, arrays 2D de GMS1 |
| Instancias y eventos | Herencia, salas persistentes, `game_restart` real |
| Variables por objeto (`varstore`) | Tabla por objeto y vector denso por instancia |
| Colisiones | Rejilla por objeto y caja cacheada por instancia |
| Dibujo | vitaGL en Vita, SDL2 en PC; **la misma lógica en ambos** |
| Audio | Mezclador por software; WAV en memoria con caché y tope; OGG en streaming |
| E/S | Guardados y log en un hilo aparte: el autoguardado por sala bloqueaba 1–2 s |

**Clave:** mantener un runner de PC idéntico en lógica desde el principio. Casi todo se depura ahí.

## Tres niveles de velocidad
| Versión | Qué es | Se puede publicar | Velocidad (✅ Vita) |
|---|---|---|---|
| Intérprete | Solo el motor | Sí | Azudor 57–59 fps; sewer_11 ~34 fps |
| AOT de PC (`vsaot`) | Bytecode → C++ compilado dentro del VPK | **No** (código derivado) | 60 fps en casi todo; 2–2,5× en lógica |
| AOT en la consola (`vaot`) | La Vita traduce cada script a una lista de operaciones la primera vez que lo ejecuta | Sí (no lleva nada del juego) | El Manawar: lógica 14,6 → 6,5 ms con superinstrucciones |

**La tercera vía es la gran lección:** casi toda la ganancia del AOT sin distribuir código derivado y sin que el usuario necesite un PC.

Detalles que funcionaron: pila y locales en ranuras fijas, constantes incrustadas, fusionar comparar+saltar, atajo cuando se colisiona contra un tipo sin instancias (ni se evalúan argumentos), leer en línea `x/y/object_index`, superinstrucciones para las secuencias más frecuentes (contarlas antes de elegirlas).

## Seguridad del AOT
- Huella del código: si los datos no coinciden con el AOT compilado, **interpretar todo** y decirlo en el log.
- Intérprete, AOT de PC y AOT de consola deben dar **huellas de estado idénticas** (ver 06).
- `vsaot` debe crear su carpeta de salida (antes se caía con segfault).

## Disciplina
- Corregir en el runner un bug del juego original solo si está identificado, y comentarlo (ej.: tren con profundidad 9).
- Antes de decir "es fallo del runner", comprobar si GMS1 haría lo mismo.
