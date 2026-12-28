# 34 · Lecciones de Arrest of a stone Buddha (GameMaker Studio 1.4, bytecode 16, motor de Ringo adaptado)

28-12-2026. Leyenda: ✅ visto en la consola · 🖥️ solo en PC (se indica si es Vita3K) · ⚠️ sin confirmar.
**Nada de esto se ha probado todavía en una Vita.** Punto de partida: [31_LECCIONES_RINGO_ISHIKAWA](31_LECCIONES_RINGO_ISHIKAWA.md).

## Pasar un motor de GameMaker 2.3 a 1.4 🖥️
- El `.exe` de Steam puede ser un autoextraíble con el `data.win` dentro. La Vita lo abre sola con `cab_lzx`: no hace falta convertir nada en el PC.
- `real("")` vale 0 en 1.4 y hay juegos que dependen de ello.
- Las letras del juego pueden no traer acentos: el menú del port necesita su propia letra (aquí VT323, licencia OFL).
- Si el juego comprueba Steam antes de dar un logro (`steam_stats_ready`, `steam_initialised`), hay que responder que sí o los logros locales no saltan nunca.

## 60 imágenes en un juego de 30 pasos por segundo 🖥️
- Se graba lo que dibuja cada paso y se repinta a medio camino entre la posición anterior y la nueva. La lógica no cambia.
- Un salto de más de 28 puntos en un paso no se suaviza: es un cambio de sitio.
- Si el personaje anda a 1 punto por paso, el medio punto no cabe en 320×180: hay que pintar la escena a más tamaño (960×540).
- La misma grabación sirve de fondo para el menú del port: repintarla en cada imagen.

## Trampas de Vita3K 🖥️ Vita3K
- `glCopyTexSubImage2D` desde la pantalla devuelve **negro** en Vita3K. No demuestra un fallo en la consola, pero repintar evita la duda.
- La captura hecha desde el propio juego también sale negra: fotografiar la ventana del emulador.
- Al cerrar el emulador, esperar a que el proceso termine antes de abrir otro.
- «lto-wrapper failed» sin más explicación puede ser solo un límite de tiempo: la compilación optimizada tarda 4-5 min.

## Probar un juego entero sin jugarlo 🖥️
- **Jugador automático** dentro del motor (`--piloto`): termina la historia en 20 s en PC y en 47 min en Vita3K. Con ayuda de vida y balas; no demuestra que la dificultad esté bien.
- **Rutas escritas** (`--ruta`): ir a un lugar, andar hasta un punto, pulsar, esperar y anotar el estado. Cubre lo opcional, que el jugador automático no pisa.
- **Huella del estado** cada 100 pasos con el azar y el reloj fijos, contra un programa de referencia: demuestra que un cambio no toca la lógica.
- Los logros pueden darse más tarde de lo esperado (aquí, al volver a la portada): mirar el código antes de creer que fallan.

## En la Vita de verdad (28-12-2026, PCH-2000) ✅
- **Las páginas en 8 bits con paleta cuestan GPU, no solo memoria.** Con el reloj normal (333 MHz, GPU a 111) la escena a 960×540 iba a 16-20 imágenes por segundo con el procesador al 25 %. Vita3K no lo enseña. Lo que lo arregló, midiendo cada paso:
  1. Calcular la celda de la paleta en los **vértices** y no en cada punto: partir cada pieza por celdas de 64×64 (`gfx.cpp`, `parte()`). Imagen idéntica. De ~400 imágenes perdidas de cada 600 a 4-183.
  2. Pintar la escena a **×2** en vez de ×3: basta para el medio punto que piden las imágenes intermedias. Llega a 60 en casi todo.
  3. No pintar las celdas vacías y pintar **sin mezcla** las macizas: la GPU de la Vita se ahorra sola lo que queda tapado detrás.
  4. Si en el paso no se ha movido nada, volver a enseñar la escena ya pintada.
- Comparar siempre contra la imagen anterior: 79 capturas de toda la historia, cero diferencias en 1 y 3.
- **Un salto en una música (retomar partida) no debe hacerse con el cerrojo del mezclador:** leer la tarjeta paró todo el sonido 44 ms. Callar solo esa voz y saltar sin cerrojo.
- `sceDisplayGetVcount` es de 16 bits: al dar la vuelta, las restas salen negativas. Recortar con `& 0xffff`.
- La primera preparación tarda 3 min 9 s con el reloj normal (138 s sacar los archivos del `.exe`, 36 s las imágenes). Copiar el `.exe` de 110 MB por WiFi, 2-9 min.
- **LiveArea medida en la consola (estilo a1):** el botón tapa del fondo x 280-560, y 136-303; los accesos de arriba llegan hasta y 65. El título va mejor abajo. Para verla nueva: despegar la esquina con `touch swipe --panel front` y tocar el icono (un `swipe` de 1 punto hace de toque).

## Herramienta del VPK personal sin instalar nada ✅
Si el VPK es solo el motor, basta un `.bat` con PowerShell 5.1 (viene en Windows): `tools/personal/` de [ABuddhaVita](https://github.com/Botarguirix/ABuddhaVita). Busca la copia en Steam, comprueba el SHA-256, cambia las imágenes del VPK (PNG de 8 bits hecho a mano) y deja la carpeta para la consola. Su VPK se instaló y arrancó en la Vita. El `.ps1` necesita BOM para los acentos y el `.bat`, CRLF.
Antes de publicar, compilar desde una copia limpia (`git archive`): aquí salió el mismo `eboot.bin`, byte a byte.

## Letras .ttf grandes (japonés, chino) y pruebas repetidas ✅
- FreeType leyendo un `.ttf` de 10 MB desde la tarjeta daba 0,15-0,2 s por texto y hasta 1,4 s en el menú. Leerlo entero a memoria (`FT_New_Memory_Face`) y subir a la textura todas las letras de un texto de una vez lo quita. Leer con `setvbuf(f,nullptr,_IONBF,0)`: 0,8 s en vez de 3,4.
- `vita-agent fs upload` del mismo archivo a la misma ruta responde `verified: true` **sin volver a copiarlo**, aunque la carpeta se haya movido. Subir con un nombre nuevo y moverlo después.
- Hacer fotos no quita imágenes por segundo de forma apreciable: antes de culparlas, repetir la prueba sin ellas.

## Imágenes que se saltan por muy poco (28-12-2026, PCH-2000, 333/222) ✅
- **Una imagen perdida cada 3 s, siempre al mismo ritmo, es la GPU pasándose un 0,5 %**, no un tirón. Señal: el «dibujo» de la CPU se bloquea justo un refresco. Se confirma repintando a menor resolución: si deja de perder, es la GPU.
- **Recortar las celdas mixtas de 64×64 por bloques de 16×16** (vacíos fuera, macizos sin mezcla) bajó el dibujo del parque de 17,5 a unos 10 ms. Imagen idéntica.
- **Piezas escaladas (paredes hechas de tiras de 1 punto):** también se pueden partir por celdas de paleta, con dos cuidados: el corte va al borde de píxel que deja cada centro en su celda, y si el corte cae casi en un centro, la textura se mete 0,04 puntos. Sin lo segundo salían puntos sueltos de otro color **en la Vita**, que en PC casi no se ven: ampliar una foto de la consola.
- **Al quitar trabajo a la GPU puede asomar la CPU.** Partir las tiras empeoró el giro (35 → 41 perdidas) hasta abaratarlo: camino propio para tiras, cortes compartidos, nada fuera de pantalla, sin `floorf`/`ceilf`/`memcmp`. Medir por paso, no la media: solo la segunda mitad del giro se pasaba (17,5 ms de 16,7).
- **Intérprete:** juntar «número + conversión», «variable local + cuenta» y «número + cuenta» en una orden, dejando las originales en su sitio para los saltos (`vm.cpp`, `junta()`). La lógica sale idéntica con la huella del estado.
