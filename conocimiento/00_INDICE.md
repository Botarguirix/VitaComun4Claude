# Conocimiento de ports a PS Vita — índice

Todo lo aprendido, separado por categorías para **leer solo lo que haga falta**. Origen principal: Valdis Story PSVITA (GameMaker Studio 1.x → runner propio en C++), 11 al 25 de noviembre de 2026.

| Si necesitas… | Lee |
|---|---|
| **Empezar un port: prompt de arranque, plantilla y script** | [../PROMPT_INICIO.md](../PROMPT_INICIO.md) |
| **Cambiar VitaComun desde cualquier PC o proyecto: los cambios se SUMAN, nunca se pisan** (git pull antes, `sincronizar_repo.py` mezcla) | [../PROMPT_INICIO.md#trabajar-en-varios-pc](../PROMPT_INICIO.md#trabajar-en-varios-pc) |
| Arrancar un proyecto nuevo: viabilidad, ruta, reglas, forma de trabajar | [01_ARRANQUE_DE_PROYECTO.md](01_ARRANQUE_DE_PROYECTO.md) |
| **Regla: convertir archivos lo hace el VPK o la Vita con los originales (nunca un conversor de PC)** · elegir qué se podrá publicar | [16_CONVERTIDOR_EN_PC.md](16_CONVERTIDOR_EN_PC.md) |
| Preparar o recuperar un PC y compilar | [02_SETUP_PC_Y_COMPILAR.md](02_SETUP_PC_Y_COMPILAR.md) |
| Decompilar, analizar y convertir los datos del juego | [03_DECOMPILACION_Y_DATOS.md](03_DECOMPILACION_Y_DATOS.md) |
| Diseñar el runner o el traductor a código nativo (AOT) | [04_RUNNER_Y_AOT.md](04_RUNNER_Y_AOT.md) |
| Usar bien el hardware y optimizar | [05_HARDWARE_Y_RENDIMIENTO.md](05_HARDWARE_Y_RENDIMIENTO.md) |
| Probar en PC y demostrar que nada se rompió | [06_PRUEBAS_Y_VERIFICACION.md](06_PRUEBAS_Y_VERIFICACION.md) |
| **Conectarte a la Vita con vita-agent y trabajar rápido** | [07_VITA_AGENT_RAPIDO.md](07_VITA_AGENT_RAPIDO.md) |
| Empaquetar, publicar, respaldar | [08_EXPORTAR_Y_PUBLICAR.md](08_EXPORTAR_Y_PUBLICAR.md) |
| Resolver un error ya visto | [09_ERRORES_Y_SOLUCIONES.md](09_ERRORES_Y_SOLUCIONES.md) |
| Añadir mejoras: trucos, mods, idioma, modos de juego nuevos | [10_MEJORAS_Y_MODOS.md](10_MEJORAS_Y_MODOS.md) |
| Historia y cronología de Valdis | [11_HISTORIA_VALDIS.md](11_HISTORIA_VALDIS.md) |
| Juegos YYC, atajos nativos, recortes de efectos (Momodora) | [12_LECCIONES_MOMODORA.md](12_LECCIONES_MOMODORA.md) |
| Comparar motores, mejoras y recortes de todos los proyectos | [13_COMPARATIVA_DE_PROYECTOS.md](13_COMPARATIVA_DE_PROYECTOS.md) |
| **Fuentes en el menú MODS (obligatorio en ports nuevos)** | [14_FUENTES_EN_MODS.md](14_FUENTES_EN_MODS.md) |
| Lecciones de Valdis 1.0: modos, versiones, consolas, publicar | [15_LECCIONES_VALDIS_1.0.md](15_LECCIONES_VALDIS_1.0.md) |
| **Publicar sin repartir nada del juego: convertidor en PC** | [16_CONVERTIDOR_EN_PC.md](16_CONVERTIDOR_EN_PC.md) |
| Motor limpio ya hecho (ftl-psp) + backend Vita, táctil, fuentes TTF, E/S del PAK, IME | [17_LECCIONES_FTLVITA.md](17_LECCIONES_FTLVITA.md) |
| Runtime con mods, instalador de zips, publicar público vs privado (ShotgunK) | [18_LECCIONES_SHOTGUNK_1.0.md](18_LECCIONES_SHOTGUNK_1.0.md) |
| Port con motor propio por datos (XNA/C# → C++): derechos al publicar, dos VPK, LiveArea y su caché, git y releases | [19_LECCIONES_TRANSISTORVITA.md](19_LECCIONES_TRANSISTORVITA.md) |
| **Teletransporte a cualquier sala y recorrido de todas las salas** (`warp.txt`, `tour.txt`, capturas por sala; listado `docs/SALAS.md` con `herramientas/salas/salas_md.py`) | [../guias/TELETRANSPORTE_Y_RECORRIDO_DE_SALAS.md](../guias/TELETRANSPORTE_Y_RECORRIDO_DE_SALAS.md) |
| Logros locales (sin Steam ni trofeos) | [../guias/LOGROS_LOCALES.md](../guias/LOGROS_LOCALES.md) |
| Llegar a 60 fps: guía común | [../guias/RENDIMIENTO_60FPS.md](../guias/RENDIMIENTO_60FPS.md) |
| Traducir un `.exe` de Windows de 64 bits a C | [../herramientas/recomp_x64/LEEME.md](../herramientas/recomp_x64/LEEME.md) |
| Táctil en juegos de mando (zonas, doble toque, MODS) | [../guias/TOUCH_MENUS_Y_COMBATE.md](../guias/TOUCH_MENUS_Y_COMBATE.md) |

Documentos que ya existían: [../HARDWARE_VITA.md](../HARDWARE_VITA.md), [../ENTORNO.md](../ENTORNO.md), [../guias/LIVEAREA.md](../guias/LIVEAREA.md), [../guias/ESTRUCTURA_REPOS.md](../guias/ESTRUCTURA_REPOS.md).
(archivo local, no publicado).

**Antes de conectarte a una Vita:** (archivo local, no publicado) (reservas compartidas).

Leyenda: ✅ visto en la consola · 🖥️ solo en PC · ⚠️ estimación o sin confirmar.

Cómo pedirlo en una sesión nueva: *"Lee `../_VitaComun/PROMPT_INICIO.md` y `../_VitaComun/conocimiento/00_INDICE.md` y las guías que apliquen antes de empezar."* (`_VitaComun` vive junto a los proyectos, en la misma carpeta).
