# 28 · Checkpoint: que otra sesión pueda seguir donde te quedaste

Regla del usuario (25-12-2026): **cada vez que se vayan a acabar los tokens se hace un checkpoint**, un `.md` para que otras sesiones sepan dónde se quedó el trabajo. Vale para todos los ports.

## Dónde
`docs/CHECKPOINT.md` en cada proyecto, siempre el mismo archivo: se reescribe, no se acumula. Enlazado desde el `CLAUDE.md` del proyecto. Lo terminado va al ROADMAP; aquí solo lo que está a medias.

## Cuándo
El límite puede cortar **de golpe y sin aviso**, y la IA no siempre ve cuánto le queda. Por eso no se deja para el final. Se actualiza:
1. Al avisar de que quedan pocos tokens, o cuando la conversación se hace muy larga: **lo primero, antes de seguir**.
2. Antes de empezar algo largo o de dejar una medida en marcha.
3. Al cerrar cada paso (versión, medida, pieza nueva) y al terminar el turno.

## Qué lleva
- Fecha, hora y sesión.
- Versión buena: carpeta, instalable y última medida.
- Lo que está a medias: por qué se hace, qué archivos toca, en qué estado está y **si está probado o no**.
- Siguientes pasos en orden, con los comandos exactos.
- Tareas en marcha y consolas reservadas.
- Trampas: copias viejas que no hay que usar y errores ya cometidos.
- Nunca contraseñas, claves ni datos personales.

## Al empezar o retomar una sesión
1. Leer el checkpoint **antes de escribir o copiar nada**. Un resumen propio puede ser más viejo que el trabajo real.
2. Comparar fechas y diferencias de las carpetas con lo que dice. Si no cuadran, otra sesión siguió: buscar qué hizo.
3. No tener dos sesiones escribiendo a la vez en los mismos archivos.

## De dónde sale (CrossCodeVita, 25-12-2026)
Una sesión siguió el trabajo desde la r17 hasta la r19 y se quedó sin límite a mitad de una pieza, sin dejar nota. La anterior se retomó horas después creyendo que iba por la r17 y copió un archivo viejo encima del nuevo. Se recuperó porque había una copia idéntica en `src/`; con un checkpoint no habría pasado.
