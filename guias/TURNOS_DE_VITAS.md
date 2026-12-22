# Turnos rotativos de Vitas entre ports

Regla del usuario (22-12-2026): las consolas se comparten **por turnos** entre las sesiones de ports.

1. **Pedir**: mira `herramientas/vita/vita_reserva.sh estado` y `~/VITAS_RESERVADAS.txt` (WSL), y pregunta a las demás sesiones de
   ports cuál está libre y quién espera. **Pide permiso al usuario** diciendo qué consola quieres. Otra sesión no puede darlo.
2. **Reservar** antes de conectar: `vita_reserva.sh tomar <numero> "<Proyecto>" "nota"` y una línea en `VITAS_RESERVADAS.txt`.
   Si ya está reservada, no se toca aunque el usuario te la haya nombrado: avisa al dueño y que el usuario decida quién va primero.
3. **Comprobar**: `system snapshot` (la IP es la esperada y `foreground` no muestra otra app). Las IP cambian: el número de la
   reserva puede no coincidir con la IP de hoy; anótalo en la nota.
4. **Usar** un solo cliente del agente por consola.
5. **Soltar** al terminar: cerrar la app, `vita_reserva.sh soltar`, borrar tu línea de `VITAS_RESERVADAS.txt`.
6. **Avisar a todas las sesiones de ports** que terminaste y qué consola queda libre; primero a la que la esté esperando.

Si la consola era prestada (la soltó otro para que la uses), se le devuelve a ese al terminar.
`vita_reserva.sh` solo acepta los números de `reservas_local/consolas.txt` o de la variable `VITA_CONSOLAS`.
