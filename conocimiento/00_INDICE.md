# Conocimiento de ports a PS Vita — índice

Todo lo aprendido, separado por categorías para **leer solo lo que haga falta**. Origen principal: Valdis Story PSVITA (GameMaker Studio 1.x → runner propio en C++), 11 al 25 de noviembre de 2026.

| Si necesitas… | Lee |
|---|---|
| **Reglas básicas de todo port (leer primero)** | [20_REGLAS_BASICAS.md](20_REGLAS_BASICAS.md) |
| **Dejar un checkpoint antes de quedarse sin tokens, y retomar el trabajo de otra sesión (regla)** | [28_CHECKPOINT.md](28_CHECKPOINT.md) |
| **Prompt para empezar un proyecto nuevo** | [../guias/PROMPT_PROYECTO_NUEVO.md](../guias/PROMPT_PROYECTO_NUEVO.md) |
| Arrancar un proyecto nuevo: viabilidad, ruta, reglas, forma de trabajar | [01_ARRANQUE_DE_PROYECTO.md](01_ARRANQUE_DE_PROYECTO.md) |
| Elegir qué se podrá publicar (decidirlo al empezar) | [16_CONVERTIDOR_EN_PC.md](16_CONVERTIDOR_EN_PC.md) |
| **Qué puede convertir la Vita y qué se hace en el PC (regla para todo port)** | [24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md](24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md) |
| **Pantalla de carga con imagen y versión, y pantalla inicial solo con volumen e idioma (estándar)** | [26_PANTALLA_DE_CARGA_E_INICIAL.md](26_PANTALLA_DE_CARGA_E_INICIAL.md) |
| **Qué imagen va en el botón Iniciar, el fondo, `pic0` y la carga (regla del usuario)** | [../guias/LIVEAREA.md, sección 7](../guias/LIVEAREA.md) |
| Preparar o recuperar un PC y compilar | [02_SETUP_PC_Y_COMPILAR.md](02_SETUP_PC_Y_COMPILAR.md) |
| Decompilar, analizar y convertir los datos del juego | [03_DECOMPILACION_Y_DATOS.md](03_DECOMPILACION_Y_DATOS.md) |
| Diseñar el runner o el traductor a código nativo (AOT) | [04_RUNNER_Y_AOT.md](04_RUNNER_Y_AOT.md) |
| **No llega a los fps: qué se puede recortar y qué atajos usar (regla)** | [23_RECORTES_Y_ATAJOS.md](23_RECORTES_Y_ATAJOS.md) |
| Usar bien el hardware y optimizar | [05_HARDWARE_Y_RENDIMIENTO.md](05_HARDWARE_Y_RENDIMIENTO.md) |
| Probar en PC y demostrar que nada se rompió | [06_PRUEBAS_Y_VERIFICACION.md](06_PRUEBAS_Y_VERIFICACION.md) |
| Probar con Vita3K (un estado por proyecto) | [06_PRUEBAS_Y_VERIFICACION.md](06_PRUEBAS_Y_VERIFICACION.md) |
| **Instalar y usar vita-agent** (manejar la Vita desde el PC) | [../guias/VITA_AGENT.md](../guias/VITA_AGENT.md) |
| **Conectarte a la Vita con vita-agent y trabajar rápido** | [07_VITA_AGENT_RAPIDO.md](07_VITA_AGENT_RAPIDO.md) |
| Empaquetar, publicar, respaldar | [08_EXPORTAR_Y_PUBLICAR.md](08_EXPORTAR_Y_PUBLICAR.md) |
| Resolver un error ya visto | [09_ERRORES_Y_SOLUCIONES.md](09_ERRORES_Y_SOLUCIONES.md) |
| **Turnos de Vitas entre sesiones y cuentas (VitaTurnos): pedir, reservar, soltar y avisar** | [../guias/TURNOS_DE_VITAS.md](../guias/TURNOS_DE_VITAS.md) |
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
| Star of Providence: AOT que no ayuda, opciones dentro del menú del juego, modo vertical | [21_LECCIONES_STAROFPROVIDENCE.md](21_LECCIONES_STAROFPROVIDENCE.md) |
| Dead Estate: fuentes en MODS sin mover textos, interruptores visuales, huellas al borrar objetos, `session connect` ante UNKNOWN_CA | [22_LECCIONES_DEADESTATE.md](22_LECCIONES_DEADESTATE.md) |
| The friends of Ringo Ishikawa: tirones al entrar y al guardar, freno del motor, fallos que solo salen en la Vita, pruebas que se cortan, correo en el historial | [31_LECCIONES_RINGO_ISHIKAWA.md](31_LECCIONES_RINGO_ISHIKAWA.md) |
| Menús como los del original, y cómo probarlos (lecciones de Vagante) | [24_LECCIONES_VAGANTE.md](24_LECCIONES_VAGANTE.md) |
| Táctil en juegos de mando (zonas, doble toque, MODS) | [../guias/TOUCH_MENUS_Y_COMBATE.md](../guias/TOUCH_MENUS_Y_COMBATE.md) |
| **En cada release: zip con todo para jugar en otra Vita** (regla del usuario; uso personal) | [25_ZIP_PARA_OTRA_VITA.md](25_ZIP_PARA_OTRA_VITA.md) |
| **Dos VPK en cada compilación: el de jugar (usuario) y el de pruebas (IA)** (regla del usuario) | [29_DOS_VPK_JUGAR_Y_PRUEBAS.md](29_DOS_VPK_JUGAR_Y_PRUEBAS.md) |
| **Jugar en red local de 2 a 4, una consola por jugador** (y cómo probarlo con cuatro Vita3K) | [27_JUGAR_EN_RED_LOCAL.md](27_JUGAR_EN_RED_LOCAL.md) |
| **Revivir el modo en línea original de un juego de Steam, por Wi-Fi** (Fighties; con notas para Rivals of Aether) | [32_REVIVIR_EL_ONLINE_DE_STEAM.md](32_REVIVIR_EL_ONLINE_DE_STEAM.md) |
| **Traductor directo de x86 a la Vita (sin compilador) y cómo comprobar que calcula lo mismo con un ARM simulado** (Fighties; **aviso de fallo para Rivals**) | [33_TRADUCTOR_DIRECTO_X86_A_VITA.md](33_TRADUCTOR_DIRECTO_X86_A_VITA.md) |
| Arrest of a stone Buddha: GameMaker 1.4 sobre el motor de Ringo, 60 imágenes con lógica a 30, jugar entero con un piloto automático, trampas de Vita3K (aún sin probar en consola) | [34_LECCIONES_ARREST_OF_A_STONE_BUDDHA.md](34_LECCIONES_ARREST_OF_A_STONE_BUDDHA.md) |
| **Qué se adjunta en cada release: solo las herramientas para usar los originales, o el VPK que las incluya** (regla del usuario) | [30_QUE_LLEVA_CADA_RELEASE.md](30_QUE_LLEVA_CADA_RELEASE.md) |
| **Cada port sube su herramienta para hacer el VPK personal** (regla del usuario) | [35_HERRAMIENTA_DEL_VPK_PERSONAL.md](35_HERRAMIENTA_DEL_VPK_PERSONAL.md) |
| **Cada release: VPK público (si no lleva nada del juego) + herramienta del VPK personal + README al día** (regla del usuario, todas las sesiones) | [36_RELEASE_VPK_PUBLICO_HERRAMIENTA_Y_README.md](36_RELEASE_VPK_PUBLICO_HERRAMIENTA_Y_README.md) |
| CrossCode: núcleos al arrancar, mezclador de sonido, memoria gráfica llena y cómo medir sin engañarse | [37_LECCIONES_CROSSCODE.md](37_LECCIONES_CROSSCODE.md) |
| **Pantalla fija sin opciones, controles y avisos con los botones de la Vita (imágenes rehechas, ni rastro de otros mandos), y un ajuste para encender o apagar el táctil delantero, el trasero y el giro** (regla del usuario, todo proyecto nuevo) | [38_PANTALLA_FIJA_CONTROLES_Y_BOTONES.md](38_PANTALLA_FIJA_CONTROLES_Y_BOTONES.md) |
| **GameMaker de 64 bits (YYC) a 60 fps: funciones directas comprobadas con huellas, láminas por adelantado, menú de ajustes** (DRAINUS) | [39_LECCIONES_DRAINUS.md](39_LECCIONES_DRAINUS.md) |
| **Herramienta del VPK personal: fallos que solo salen en copia limpia, tiempos de compilar el código traducido y un compilador de Vita que corre en el navegador** (Joylancer) | [40_HERRAMIENTA_VPK_PERSONAL_Y_COMPILADOR_WEB.md](40_HERRAMIENTA_VPK_PERSONAL_Y_COMPILADOR_WEB.md) |
| **Empezar un port: prompt de arranque, plantilla y script** | [../PROMPT_INICIO.md](../PROMPT_INICIO.md) |
| **Cambiar VitaComun desde cualquier PC o proyecto: los cambios se SUMAN, nunca se pisan** (git pull antes, `sincronizar_repo.py` mezcla) | [../PROMPT_INICIO.md#trabajar-en-varios-pc](../PROMPT_INICIO.md#trabajar-en-varios-pc) |
| **Teletransporte a cualquier sala y recorrido de todas las salas** (`warp.txt`, `tour.txt`, capturas por sala; listado `docs/SALAS.md` con `herramientas/salas/salas_md.py`) | [../guias/TELETRANSPORTE_Y_RECORRIDO_DE_SALAS.md](../guias/TELETRANSPORTE_Y_RECORRIDO_DE_SALAS.md) |
| Logros locales (sin Steam ni trofeos) | [../guias/LOGROS_LOCALES.md](../guias/LOGROS_LOCALES.md) |
| Llegar a 60 fps: guía común | [../guias/RENDIMIENTO_60FPS.md](../guias/RENDIMIENTO_60FPS.md) |
| Traducir un `.exe` de Windows de 64 bits a C | [../herramientas/recomp_x64/LEEME.md](../herramientas/recomp_x64/LEEME.md) |
| Preparar la ficha JSON de un port para la tienda PSVitaAlive (campos, reglas, validador) | [20_PSVITAALIVE_CATALOGO.md](20_PSVITAALIVE_CATALOGO.md) |

Documentos que ya existían: [../HARDWARE_VITA.md](../HARDWARE_VITA.md), [../ENTORNO.md](../ENTORNO.md), [../guias/LIVEAREA.md](../guias/LIVEAREA.md), [../guias/ESTRUCTURA_REPOS.md](../guias/ESTRUCTURA_REPOS.md).
(archivo local, no publicado).

**Antes de conectarte a una Vita:** (archivo local, no publicado) (reservas compartidas).

Leyenda: ✅ visto en la consola · 🖥️ solo en PC · ⚠️ estimación o sin confirmar.

Cómo pedirlo en una sesión nueva: *"Lee `D:\Proyectos\_VitaComun\conocimiento\00_INDICE.md` y las guías que apliquen antes de empezar."*
