# 14 · Fuentes en el menú MODS (obligatorio en los siguientes ports)

Pedido del usuario (8-12-2026): todo port nuevo ofrece estas letras en MODS.

## Qué debe tener el menú
`Fuente / Font: < … >` con, en este orden:
1. **Original** del juego.
2. Cuatro del sistema de la Vita (scePvf, sin repartir archivos): negrita, normal, estrecha, con remates.
3. Una por cada `.ttf` de `ux0:data/<juego>/fuentes/` (por orden de nombre, hasta 2 MB cada una).

## Las 15 del paquete
Copia en `D:\Proyectos\_VitaComun\recursos\fuentes\`: Audiowide, Bitcount Double, Handjet, Jersey 10, Jersey 15, Micro 5, Orbitron, Pixelify Sans, Press Start 2P, Quantico, Share Tech Mono, Silkscreen, Tiny5, VT323, Workbench.

Licencia: las 15 declaran **SIL OFL 1.1** en sus metadatos (8-12-2026). Se pueden repartir junto al port incluyendo sus avisos de copyright y el texto de la OFL: ver `recursos/fuentes/LICENCIAS.md`.

## Cómo se implementa (runner tipo Valdis / Aquatic)
- `third_party/stb_truetype.h`, con `STB_TRUETYPE_IMPLEMENTATION` en **una sola** unidad (en Valdis ya estaba en `main_pc.cpp`: dio «multiple definition»).
- `fn_draw.cpp`: `letrasTtf()`, `letraTotal()`, `letraNombre()`, `ttfOpen()`, `ttfGlyph()`; el resto reutiliza el atlas de la fuente del sistema.
- `mods.ini` guarda `font=N` (aceptar 0–99; si el índice ya no existe, usar la original).
- Las `.ttf` propias no se guardan en caché de atlas: la carpeta puede cambiar.
- La altura se ajusta por el alto de mayúsculas y el ancho de la «n», para que las letras anchas no se salgan.
- N depende de los archivos presentes: añadir o quitar fuentes cambia qué letra es cada número.
- ⚠️ Las copias de `recursos/fuentes/` llevan **espacios** en el nombre y `vita-pack-vpk` se cae con ellos: en el proyecto usar `_` (`Jersey_15.ttf`) y enseñarlos como espacios.
- En un runner: conservar avances y medidas de la fuente original y cambiar solo el dibujo de cada letra; así no se mueve ningún texto ni cambia la lógica. Liberar los atlas de las fuentes no elegidas ([22](22_LECCIONES_DEADESTATE.md)).

## Comprobar
- Ver cada letra en los menús, con acentos, ñ, ¿ y ¡ (no todas traen todos los signos).
- Aquatic: las 5 + 15 vistas en la Vita en su menú; «Estrecha» sale igual que «Normal». Falta leerlas jugando.
- Valdis: portado el 8-12-2026; ver su roadmap para lo verificado.
- FTLVita (14-12-2026): solo las 15 TTF + la original (sin las del sistema), empaquetadas en el VPK como `fuentes/*.ttf` sin espacios en el nombre. Se conservan las métricas de la original y las letras que falten salen de ella. Cambiar tarda 2–6 s: aplicar al pulsar X o cerrar el menú. Ver [17](17_LECCIONES_FTLVITA.md).
- RivalsVita (22-12-2026, GameMaker YYC con páginas de 8 bits): las fuentes de data.win (FONT) son letras blancas sin suavizar; en vez de otro atlas se redibuja cada letra con la TTF dentro de su propio hueco de la página al cargarla (alto de la «H» original, ancho de la «n» como tope), así medidas y avances siguen siendo los del juego y no hay que tocar el dibujo de texto. Las fuentes finas (Audiowide, Orbitron) se leen mal a 7–8 px; las de píxel (Press Start 2P, Jersey, Silkscreen) quedan bien.
- AlinaoftheArenaVita (25-12-2026, Unity con TextMeshPro): las letras son un atlas de distancias (SDF). Se redibuja cada letra en su hueco del atlas con un programa de PC (≈0,4 MiB por fuente) y se aplica al cargar la imagen: cambio inmediato, sin tocar medidas. Vistas las 15 en español en PC; falta en la Vita.
