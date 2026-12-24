# 10 · Mejoras, mods y modos nuevos

Principio: **apagados, el juego es idéntico** (comprobarlo con huellas).

## Menús del port
- **MODS** (SELECT): ajustes legítimos (idioma, fuente, tamaño de texto, iconos de botones, panel trasero, HUD 50–100 %). Se guardan en `save/mods.ini`.
- **TRUCOS** (SELECT + L + R): modo dios, maná, nivel, ir a sala, desbloqueos, contador de rendimiento. Reutiliza las herramientas de prueba. Las acciones destructivas piden confirmación.

**Ports nuevos:** el menú MODS lleva las fuentes de [14_FUENTES_EN_MODS.md](14_FUENTES_EN_MODS.md).

## Controles y texto
- L/R físicos → gatillos; panel trasero → hombros, con dos zonas arriba y hueco central para evitar pulsaciones al sujetar.
- Cambiar los nombres de botones de Xbox por iconos de la Vita **solo al dibujar**.
- Fuentes del sistema con scePvf (no se distribuye ninguna fuente).
- HUD: encoger lo que dibujan los scripts del HUD anclando cada llamada a su esquina.

## Traducción
- Archivo original→español aplicado al cargar cadenas; si se publica, sin el texto original (usar huella como clave).
- **Español latino** (ustedes; sin "coger", "vale" ni "tío").
- Revisión del usuario con un Excel por secciones y personajes.
- Cuidado: textos que el juego **compara** o usa como sección del guardado → traducir solo al dibujar. Textos que la partida guarda → pasarlos al idioma activo al cargar. Comprobar comillas simples en el extractor (se escapaban diálogos).

## Logros locales
Hacer que las funciones de Steam respondan "activo" y guardar en un `.ini`. Los iconos se descargan en la máquina del usuario y no van al repo. Ojo: cambia lo que ve el juego → base de huellas nueva.

## Modos de juego nuevos (patrón de Valdis)
1. **Entrada en el menú principal** dibujada por el runner, desbloqueada con la misma bandera que los modos extra del juego (`global.unlock_char`). Si no cabe abajo, ponerla **encima** de la primera opción, teniendo en cuenta que esa opción cambia (aparece "Reintentar").
2. Submenú propio que pausa el juego.
3. Para empezar partida, **inyectar la pulsación "Nueva partida"** y dejar el flujo normal (dificultad, personaje, ranura).
4. Marcar la **ranura** en un archivo (`save/<modo>.txt`) al empezar; leerlo al cargar; una partida normal en esa ranura quita la marca.
5. Aplicar las reglas cada paso o en cada carga de sala. Para dar objetos: asegurar un mínimo, no sumar, para no duplicar.
6. Gancho de pruebas (`VS_MQ`, `save/mq_auto`).

### Boss Rush
Cada jefe en **su propia sala**. Estado fiel copiando la instantánea que el juego guarda antes de cada jefe; guardados aislados en memoria; volver al título por dentro entre jefes. No meter jefes en una sala llena de NPC (bajaba el rendimiento).

### Modo Nivel 1
Experiencia congelada (toda pasa por un script), armas con su hechizo base, doble salto, las 16 armaduras (nivel base) y 3 Master Scroll (`item_64`, sumando también a `sheath_max`).

### Masterquest (multiplicar enemigos)
- Contador de cargas de sala en el runtime; en cada carga nueva (no en salas persistentes restauradas) se puebla **una vez**.
- Lista explícita de enemigos normales; **excluir** salas con jefe, rivales, NPC y enemigos de escenas finales.
- Copias: solo de los colocados que siguen vivos, ejecutando su código de creación.
- Extras: en posiciones donde ya había un enemigo (suelo válido); tipos de la zona (prefijo de la sala) o cualquiera; rellenar las variables que faltan.
- Opciones: x1–x3 y 0–6 extras.
- 🖥️ 11 salas con x3+6 sin cuelgues ni avisos nuevos. ✅ Menú y activación en la Vita. ⚠️ Rendimiento en la Vita sin medir.

### Pendientes comunes
Randomizer y editor de inventario (antes hay que mapear las variables del juego y respetar sus límites).

## Interruptores solo visuales (Dead Estate, 24-12-2026) 🖥️✅
En MODS: apagar partículas, sangre, restos, luces, sombras y polvo (no ejecutar su dibujo). Demostrar con huellas que la lógica es igual con todo apagado. La combinación que abre MODS la decide el usuario por port (en Dead Estate, L+R+SELECT). Detalle en [22](22_LECCIONES_DEADESTATE.md).
