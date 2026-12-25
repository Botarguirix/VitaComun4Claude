# Logros locales en los ports de PS Vita

Guía común para todos los ports (Dungeon Deathball Vita, Valdis Story PSVITA y los siguientes). Explica cómo se hacen los logros **locales**: se guardan en la propia consola, con aviso en pantalla y lista, sin Steam ni trofeos.

> Por qué locales: un homebrew no puede dar trofeos de PSN, y Steam no existe en la Vita. El juego original ya decide **cuándo** se gana cada logro; el port solo tiene que recibir esa llamada y guardarla.

---

## 1. Idea general

1. **Encontrar dónde el juego da el logro.** Es una función de su plataforma (Steam, Unity, etc.).
2. **Sustituir esa función** por una del port que guarde el logro en un archivo junto a las partidas.
3. **Avisar en pantalla** cuando se desbloquea: un banner con icono y nombre.
4. **Mostrar la lista** en un menú del port: cuántos llevas y cuáles.
5. **No tocar la lógica del juego.** El resto de funciones de la plataforma (nube, tablas de puntuación, capturas) devuelven "sin datos".

---

## 2. Dónde engancharse según el motor

### GameMaker Studio 1.x (Valdis Story)

- El juego solo da logros si cree que Steam está activo. En su `steam_start_script`, `steam_initialised()` y `steam_stats_ready()` deben devolver 1. Entonces pone `global.steam_api = 1`.
- A partir de ahí llama a `steam_get_achievement(id)` / `steam_set_achievement(id)` y a `steam_get_stat_int` / `steam_set_stat_int`.
- En el runner esas funciones integradas se reimplementan (`runner/src/logros.cpp`). Las demás `steam_*` siguen como stubs en `fn_core.cpp`:
  - la nube devuelve 0 (desactivada);
  - las tablas de puntuación devuelven -1;
  - las capturas no hacen nada.
- **Antes de activar "Steam", revisa todos los usos de la bandera** (`grep steam_api` en el GML descompilado). En Valdis solo cambiaban dos cosas: unas flechas en el marcador del título y la llamada a la nube, que sigue desactivada.

### Unity / C# reescrito (Dungeon Deathball)

- El juego tiene su gestor de logros, `AchievementManagerDeathball`, con las comprobaciones (golpes, muertes, fin de stage...).
- En la reescritura, la simulación informa a una interfaz `MetaSink`, y `Meta` (`port/src/app/meta.cpp`) guarda logros, estadísticas y progreso.
- La simulación solo informa cuando `Game::meta` apunta a algo, que es la stage en juego. Las repeticiones y las pruebas no lo tocan, así que el resultado y el RNG no cambian.

### Chowdren / Clickteam con recompilación estática (Environmental Station Alpha) ✅ 21-12-2026

- El juego carga `steam_api64.dll` con `SDL_LoadObject` / `SDL_LoadFunction` y habla con `ISteamUserStats`, `ISteamApps` e
  `ISteamFriends`. El port devuelve un "Steam local" (`runtime/steam_local.c`): `SetAchievement` guarda en
  `ux0:data/esa/save/logros.txt`; lo demás, "sin datos".
- **Menú del port con SELECT** (el juego no usa SELECT; START sigue siendo su pausa): "Logros: N de M" → lista. Mientras está
  abierto, **el juego se congela**: en el `Present` se copia la imagen (`glCopyTexSubImage2D`) y un bucle propio dibuja esa imagen
  + el menú hasta cerrarlo; al salir se espera a soltar los botones para que el juego no reciba la Cruz o el Círculo.
- Fuente de la capa: **Pixelify Sans** (OFL, de `recursos/fuentes`), en un atlas Latin-1 con ¡ ¿ ñ y tildes.
- Trampas vistas: los rectángulos de la capa tomaban el texel (0,0) del atlas de la fuente, que es transparente (cajas y paneles
  invisibles): reservar un texel opaco y no dibujar los espacios. El agente de la Vita **no envía L ni R** al juego: un acorde con
  L/R no se puede probar desde el PC (por eso, mejor SELECT). Archivo de prueba `logrotest_<sufijo>.txt` (el agente no reescribe rutas usadas).
- Código: `EnviromentalStationAlphaVita/runtime/overlay.c`, `steam_local.c`, `tools/make_font_overlay.py`.

---

## 3. Lista de logros: ids, nombres y descripciones

- **Si el juego trae los textos de los logros** (DDVita: tablas de localización "Achievements" en 8 idiomas), se exportan de **tu copia** al instalar: `tools/export_achievements.py` → `achievements.json`, con nombre, descripción, si están ocultos y el objetivo de los de progreso. No se suben al repositorio.
- **Si no los trae** (Valdis: los nombres estaban en Steam, no en el `data.win`), se sacan los **ids** del código (`grep -oh 'steam_set_achievement("[^"]*")'`) y el port pone **nombres propios descriptivos** en español latino ("Vencer a Azudor", "Combo de 50", "Final de Reina").
- Español **latino**: ustedes; nada de coger, vale ni tío.

---

## 4. Guardado

- Un archivo junto a las partidas:
  - Valdis: `ux0:data/valdis/save/logros.ini`
    ```
    vsac_ach_azu=1
    stat.vsac_stat_retry=3
    ```
  - DDVita: `meta.json` (logros, estadísticas, progreso por equipo, récords).
- Se escribe con la **capa de guardado del port**, en segundo plano. En Valdis es `bgio::write`, para no bloquear el frame con la tarjeta.
- **Modos aislados:** si el port tiene un modo que no debe tocar las partidas (el Boss Rush de Valdis usa `bgio::setSandbox`), el logro se ve pero no se escribe en la tarjeta.
- Se carga de forma perezosa, la primera vez que se consulta.

---

## 5. Aviso "¡Logro desbloqueado!"

- **Posición y duración:** arriba al centro, unos **4 s** (240 frames), con fundido de entrada y salida.
- **Cola:** si se desbloquean varios seguidos, se muestran uno tras otro.
- **Icono a la izquierda** (cuadro de 46 px):
  - logros de jefe o de personaje: **el sprite del propio juego**, buscado por nombre al mostrarlo (`anim_<nombre>_idle`, `<nombre>_idle` o el sprite del objeto) y escalado para caber. No se copia ningún gráfico al repositorio.
  - si no hay icono: un **trofeo dibujado** por el port con rectángulos (copa, asas, pie y base en dorado).
- Se dibuja en la capa propia del runner, por encima del juego y fuera de su lógica.
- En DDVita: aviso "Achievement Unlocked" en `app/screens_meta.cpp`.

---

## 6. Lista de logros

- Valdis: menú **MODS → "Logros: N de M"**. Al pulsar ✕ se abre la lista ([X] conseguido / [ ] pendiente), que se recorre con arriba y abajo.
- DDVita: pantalla "Stats & Achievements" con una cuadrícula de 12 columnas, la ficha de cada logro y una pestaña de estadísticas (L en la Vita, Tab en PC).

---

## 7. Pruebas

| Qué | Cómo |
|---|---|
| Ver avisos e iconos sin jugar | `VS_LOGROTEST=vsac_ach_azu,vsac_ach_end_reina,vsac_ach_combo10` (Valdis, PC): encola esos avisos sin desbloquear nada |
| Comparar con el juego sin "Steam" | `VS_NOSTEAM=1` (Valdis): `steam_initialised` vuelve a devolver 0 |
| Que la lógica no cambie de forma inesperada | Prueba de huellas: el código nativo (AOT) y el intérprete deben dar las mismas 300 huellas. Al activar los logros cambia el estado (el juego ve Steam): se guarda una base nueva y se compara contra ella |
| Que se guarde | Jugar hasta un logro o una estadística y mirar el archivo (`logros.ini` / `meta.json`) |
| Que el modo aislado no escriba | Desbloquear dentro del Boss Rush: aviso sí, archivo no |

---

## 8. Lista de comprobación para un port nuevo

- [ ] Localizar la API de logros del juego (Steam, Unity, propia) y todos los sitios que la llaman.
- [ ] Revisar qué más se activa con la bandera de "plataforma presente" y dejarlo desactivado o en "sin datos".
- [ ] Lista de ids. Nombres y descripciones exportados de la copia del usuario o escritos en español latino.
- [ ] Guardado en la carpeta de partidas, en segundo plano y respetando los modos aislados.
- [ ] Aviso con icono (sprite del juego buscado en tiempo de ejecución o icono dibujado) y cola.
- [ ] Lista en un menú del port con el contador N de M.
- [ ] Variable de prueba para ver los avisos y prueba de determinismo con la base nueva.
- [ ] Documentarlo en el README del port y en el roadmap.

## Archivos de referencia

- Valdis Story PSVITA: `runner/src/logros.cpp` (todo el sistema), `runner/src/debugtour.cpp` (menú MODS y lista), `docs/ROADMAP.md` punto 9.10.
- Dungeon Deathball Vita: `port/src/app/meta.cpp`, `port/src/app/screens_meta.cpp`, `port/src/sim/meta.*`, `tools/export_achievements.py`, README sección "Logros y estadísticas".
- Environmental Station Alpha Vita: `runtime/steam_local.c` (Steam local), `runtime/overlay.c` (aviso, menú del port con SELECT y lista, juego congelado).
