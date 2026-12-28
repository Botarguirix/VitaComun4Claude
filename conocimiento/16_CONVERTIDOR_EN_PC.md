# 16 · Convertidor en PC: publicar sin repartir nada del juego

**Antes de hacer un convertidor de PC:** ver en [24](24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md) qué puede convertir la propia Vita.

Pedido del usuario (8-12-2026): que quien quiera jugar **traduzca desde sus propios archivos originales**. Vale para proyectos nuevos
y actuales cuyo VPK lleve código o datos derivados del juego.

## Cuándo hace falta

| El VPK lleva… | Se puede compartir | Qué publicar |
|---|---|---|
| Solo el runner; el juego se lee o se traduce en la consola | Sí, revisando lo que va dentro | VPK + guía para copiar los datos |
| Lógica traducida en el PC (AOT de PC, YYC traducido) | **No** | Código del port + convertidor |
| Arte del juego (icono, LiveArea, fichas) | Sí (regla del usuario, 27-12-2026) | También puede generarlo el convertidor |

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
3. Ningún archivo del juego ni atajo en el repo (las imágenes del port sí); revisión de privacidad ([08](08_EXPORTAR_Y_PUBLICAR.md)).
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
| Touhou Luna Nights | Lógica YYC traducida en PC | Convertidor para la lógica; los datos los prepara la Vita ([24](24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md)) |
| Estudios (12 is Better Than 6, Dead Estate…) | Sin empezar | Decidirlo al elegir camino |

## Segunda forma: la Vita convierte al primer arranque

Hito de diciembre de 2026: el usuario solo copia a la consola el archivo original del juego, sin PC de por medio. El VPK
público sigue sin llevar nada del juego, y la conversión es **el mismo código C++** que la del PC, compilado también para la Vita.

| Proyecto | Qué copia el usuario | Resultado |
|---|---|---|
| FTLVita (14-12, q8) | Sus archivos de FTL | ✅ 21 min en la consola; PAK idéntico byte a byte al del PC ([17](17_LECCIONES_FTLVITA.md)) |
| Momodora 1.2.0 (14-12) | `game.ios` de Mac y `Resources` | ✅ Hasta el título; partidas y sonido sin comprobar en la Vita |
| Aquatic 1.1 (15-12) | **El `.exe` de Steam tal cual** | ✅ Del `.exe` al título en 5 min 8 s (extraer ~2 min, convertir ~3 min); 364 archivos del mismo tamaño que en PC, `game.vsd` idéntico byte a byte |

**Aquatic: el `.exe` lleva los datos dentro.** El instalador de GameMaker mete `data.win` y los `.ogg` en un CAB de Windows
comprimido con **LZX** (ventana de 2 MB) dentro del `.exe`. En el PC se sacaba con `expand.exe`; en la Vita no hay nada parecido,
así que se escribió un descompresor propio a partir de la especificación pública (MS-CAB y LZXD):
[../herramientas/convertidor/cab_lzx/](../herramientas/convertidor/cab_lzx/) (`cab.cpp` + `cab.h`, unas 300 líneas, sin
dependencias). Sirve para cualquier juego GameMaker de Windows que se instale así: buscar `MSCF` en el `.exe` y mirar el tipo
de compresión de la carpeta (`3` = LZX, `1` = MSZIP).

Detalles de LZX que hay que respetar (si no, salen bytes distintos al final de algunos bloques):
- Bits en palabras de 16 bits little-endian, del bit alto al bajo; cargar palabras solo cuando faltan bits.
- Tras cada marco de 32 768 bytes, descartar los bits sueltos hasta la palabra siguiente. Una copia puede pasarse del final
  del marco: esos bytes son del marco siguiente.
- Bloque sin comprimir: relleno de 1 a 16 bits (si ya está alineado, se salta una palabra entera), luego R0-R2 y los bytes;
  si el largo es impar, un byte de relleno.
- Las longitudes de los árboles se leen como diferencia con las del bloque anterior (empiezan a 0).
- Traducción E8 solo si el flujo la declara y algún bloque tiene el literal `0xE8`.
- Comprobarlo siempre contra la herramienta de Windows, archivo por archivo (`cmp`), no solo que "arranca".

**Patrón en la consola** (Aquatic, `main_vita.cpp`, `prepararDatos`): si falta `vsdata/game.vsd` o quedó la marca
`convirtiendo`, se busca el `.exe` en `ux0:data/<juego>/`; se extrae con una marca `extrayendo` (para repetirlo si se corta),
se convierte con la barra de progreso del sistema y se borra el `data.win` intermedio (124 MB) porque se puede volver a sacar
del `.exe`. Mensajes de error que dicen qué copiar y dónde.

⚠️ La barra de progreso del sistema (`sceMsgDialog`) corta el texto a unas 4 líneas y pone «...»: título de 2 líneas como mucho
para que se vea la línea de detalle (archivo, porcentaje).

## Historia: la regla del 20-12-2026

> **Vigente desde el 25-12-2026:** manda la regla de [24](24_QUE_CONVIERTE_LA_VITA_Y_QUE_EL_PC.md): la Vita convierte siempre que pueda y el convertidor de PC se permite para lo que ella no puede hacer. Esto es lo que decía la anterior, más estricta.

> ## Regla (20-12-2026, pedida por el usuario): **la conversión de archivos la hace el VPK o la propia Vita, con los archivos originales**
> - Todo archivo del juego que haya que convertir (texturas, sonido, mapas, fuentes, vídeo, tablas…) lo
>   convierte **el propio VPK o la propia Vita**, al primer arranque o al cargarlo, **a partir de los archivos originales** que la
>   persona copia **tal cual** a la consola.
> - **Prohibido:** un conversor de PC cuyo resultado se copie a la Vita o se meta en el VPK (carpetas tipo `para_la_vita/`,
>   `.gxt`/`.pak` generados en el PC), y repartir archivos convertidos.
> - **Cómo cumplirla:** el runner convierte con una **caché** en `ux0:data/<juego>/cache/` (se regenera si falta o si cambia el
>   hash del original), con progreso en pantalla; la caché es de cada persona y no se comparte.
> - **Única excepción reconocida: el código ejecutable.** Traducir o recompilar la lógica (AOT, recompilación estática) necesita
>   el compilador en el PC y no cabe en la Vita. Ese VPK lleva código derivado del juego: **uso personal, nunca se publica** (tabla de
>   abajo). Aun así, el traductor lee el ejecutable original de cada persona y no se reparte nada traducido.
> - Si un formato no se puede convertir en la Vita en un tiempo razonable, **preguntar al usuario antes de decidir** otra cosa.
>
> Esto **sustituye** al paso 6 de la lista de abajo ("Datos: convierte y deja todo en `work/para_la_vita/`"): ese paso pasa a ser
> "copiar los originales tal cual". Lo demás de este documento (traducir el código en el PC, hash de la versión, clon limpio) sigue igual.
