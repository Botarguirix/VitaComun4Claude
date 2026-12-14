# 16 · Convertidor en PC: publicar sin repartir nada del juego

Pedido del usuario (8-12-2026): que quien quiera jugar **traduzca desde sus propios archivos originales**. Vale para proyectos nuevos
y actuales cuyo VPK lleve código o datos derivados del juego.

## Cuándo hace falta

| El VPK lleva… | Se puede compartir | Qué publicar |
|---|---|---|
| Solo el runner; el juego se lee o se traduce en la consola | Sí, revisando lo que va dentro | VPK + guía para copiar los datos |
| Lógica traducida en el PC (AOT de PC, YYC traducido) | **No** | Código del port + convertidor |
| Arte del juego (icono, LiveArea, fichas) | **No** | Que el convertidor lo genere, o dejarlo sin arte |

Antes de decidir, mirar dentro con `unzip -l`. Quitar las imágenes no arregla un `eboot.bin` con lógica traducida.
No somos abogados: esto evita repartir archivos del juego; el permiso de los dueños es otra cosa y solo lo dan ellos.

## Ejemplo probado

[../herramientas/convertidor/ejemplo_momodora/](../herramientas/convertidor/ejemplo_momodora/): `CONVERTIR.bat` (doble clic) y
`convertir.sh` (MSYS2 UCRT64). En el repo van en la raíz y en `tools/convertir/`.

🖥️ 8-12-2026: en un clon limpio completó los seis pasos; datos idénticos a los de trabajo (`game.vsd`, rutas, texturas, sonidos,
shaders). ⚠️ Sin probar: el VPK resultante en la Vita, un PC sin las herramientas ya instaladas y la instalación de paquetes
respondiendo a la pregunta.

Es un ejemplo, **no una plantilla genérica**: para otro juego hay que cambiar las partes de abajo y probarlo otra vez.

## Los seis pasos

| Paso | Qué hace | Cambiar en otro proyecto |
|---|---|---|
| 1. Herramientas | Busca gcc, cmake, ninja, zlib y Python; pregunta antes de instalar | La lista de paquetes |
| 2. VitaSDK | Comprueba compilador y librerías | La lista de librerías que enlaza el port |
| 3. Copia del juego | La busca en Steam o la pide; comprueba SHA-256 | App ID, depot, archivos que la identifican y hash |
| 4. Traducir | Genera la lógica; si se cortó, la repite | El comando del traductor |
| 5. VPK | `cmake` para la Vita con avance visible | Carpeta del CMake |
| 6. Datos | Convierte y deja todo en `work/para_la_vita/` con un `LEEME.txt` | Conversores y archivos a copiar |

## Reglas
- No descarga el juego ni envía nada. No instala sin preguntar.
- Una sola versión admitida, comprobada por hash, con mensaje claro si no coincide.
- Los errores dicen qué hacer y dejan un registro completo (`work/convertir.log`).
- Se puede ejecutar dos veces: aprovecha lo ya hecho.
- Todo lo generado va en carpetas ignoradas por git (`work/`, `build/`).
- Los atajos que reescriben eventos del juego **no se publican**: decir en el README que el build público irá más lento.

## Trampas vistas
- Python puede ser el de Windows y no el de MSYS2: aceptar los dos.
- `.gitattributes`: `*.bat text eol=crlf` si el repo fuerza `eol=lf`, y `*.ttf binary`.
- Desde Git Bash, `cmd.exe //c CONVERTIR.bat` no lo encontraba: usar `cmd.exe //c '.\CONVERTIR.bat'`.
- Probar siempre en un **clon limpio**: en la carpeta de trabajo hay archivos que el público no tiene.

## Lista antes de publicar
1. Clon limpio → convertidor → comparar los datos con los que ya funcionan.
2. Instalar ese VPK en la Vita (o decir en las notas que no se probó).
3. Ningún archivo del juego, atajo ni arte en el repo; revisión de privacidad ([08](08_EXPORTAR_Y_PUBLICAR.md)).
4. README: forma rápida, requisitos, versión exacta del juego y "solo uso personal".
5. Menú del port sin ventajas si así lo pide el usuario (en Momodora: MENU MODS sin modo dios ni ir a sala) y fuentes
   ([14](14_FUENTES_EN_MODS.md)).

## Proyectos actuales
⚠️ Orientación a partir de [13](13_COMPARATIVA_DE_PROYECTOS.md), sin revisar sus carpetas ni sus VPK. Cada sesión decide lo suyo.

| Proyecto | Camino según 13 | Qué mirar |
|---|---|---|
| Momodora | Lógica YYC traducida en PC | Convertidor hecho |
| Valdis Story | AOT en la consola | Su VPK público no lo necesita; el personal con AOT de PC no se comparte |
| Rivals of Aether | Ejecutable traducido en PC | Necesita convertidor |
| NEO Scavenger | AS3 traducido a C++ en PC | Necesita convertidor |
| Aquatic, Sea Salt | Runner + código nativo | Si el código nativo deriva del juego, convertidor |
| Estudios (12 is Better Than 6, Dead Estate, Touhou LN…) | Sin empezar | Decidirlo al elegir camino |
