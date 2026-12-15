# Lecciones de TransistorVita (Transistor, XNA/C# → C++ con vitaGL y Lua 5.1)

Primera zona (Welcome01) completa y publicada como prealpha el 15-12-2026. Repositorio: `Botarguirix/TransistorVita`. Leyenda: ✅ visto en la Vita · 🖥️ solo en PC · ⚠️ sin confirmar.

## 1. Cómo se planteó

- **Motor propio por datos.** Los comportamientos (IA, armas, efectos) se escriben a partir de los XML del juego, convertidos en el PC a texto plano (`ia.py`, `fx.py`, `hud.py`…). Cada enemigo nuevo es leer parámetros, no escribir código nuevo. Sirvió con el Speeder, el Popper y el Demolisher.
- **Misma lógica en PC y en Vita.** `vitapc.h` imita con SDL2 las ~30 funciones de la Vita que usa el port. El PC recorre todo el mapa en unos 11 s con un piloto automático y da los mismos resultados que la consola (EnemyO 18,3 s frente a 18,2). ✅ Se depura en el PC y la consola solo confirma.
  - ⚠️ Con un paso de tiempo muy pequeño y el reloj real, hay lógica que depende del tamaño del paso: usar paso fijo (1/60) en el PC.
- **«Funciona» solo si se vio en la Vita.** Cada prueba lanza un piloto (un botón del mando) que juega solo, capturas cada 3 s y un registro por fotograma con enemigos, vida, errores de guion y fotogramas lentos.
- **Un hito = un criterio medible.** Con una tabla de piezas por hito (`HITOn.md`) y un `ROADMAP.md` vivo se pudo reanudar tras cada corte de contexto sin perder el hilo.

## 2. Derechos y publicación (lo más importante)

- Si se decompila el juego para entenderlo, **no se traduce ni se publica ese código**. Se consulta en local y el comportamiento se escribe de cero a partir de los datos.
- **Antes de publicar, auditar lo que se escribió con el decompilado delante.** En TransistorVita se rehicieron tres piezas que seguían de cerca el original (`choque.h`, el cargador de mapas y el núcleo de Turn()), con otro diseño (por ejemplo, pasos de 8 con salidas acotadas en vez de 16 con empuje recortado; el plan como lista de pasos). Se quitaron de los comentarios los nombres de clases y métodos del original.
- Comprobación que se repitió antes de cada subida:
  - `git ls-files` sin `.ogg`, `.vta`, `.bin`, `.bik`, `.xnb`, `.lub`, `.vpk`, `decomp/`, `datos/`, `work/`;
  - `git grep` sin rutas del usuario, correos ni direcciones IP;
  - `unzip -l` del VPK: solo ejecutable, `sce_sys/`, fuentes libres y su licencia.
- El VPK público no lleva nada del juego. El jugador convierte **su** copia con un doble clic (`CONVERTIR.bat` → `convertir.sh`): busca la copia de Steam, comprueba huellas SHA-256 de la versión probada (avisa y sigue si no coinciden), no descarga ni instala nada, se puede repetir y escribe en `work/` (en `.gitignore`).
- El arte del usuario (burbuja y LiveArea) que muestra personajes o el título del juego sigue siendo de los autores del juego aunque el usuario lo llame «libre». Dejar un icono genérico propio de reserva y decirlo en el README.

## 3. Git y releases

- La identidad de git se pone **por repositorio**, con el correo `noreply` de GitHub (`<id>+<usuario>@users.noreply.github.com`; el id sale de `gh api user -q .id`). Nunca el correo personal.
- `.gitattributes`: `*.sh text eol=lf`, `*.bat text eol=crlf`, `*.ttf` y `*.png` binarios. Con CRLF un `.sh` no corre en WSL.
- Los `.cpp` del proyecto mezclan CRLF y LF: los scripts que los editan deben probar las dos formas.
- Para la release: `gh release create <etiqueta> <vpk> --verify-tag --prerelease --notes-file …` con el SHA-256 del VPK en las notas. **Si luego se cambia el VPK, la etiqueta se queda en el commit viejo** y el «Source code» de la release no coincide: mover la etiqueta o avisarlo.
- Las notas de una prealpha deben decir lo que no se ha probado (aquí: nadie la jugó entera a mano; el convertidor solo en un PC).

## 4. CMake y VPK

- **`vita_create_vpk` acumula opciones entre llamadas** (`VITA_PACK_VPK_FLAGS`, `VITA_MKSFOEX_FLAGS`). El segundo VPK del mismo `CMakeLists` repite los archivos del primero y falla con «failed to add additional file». Antes del segundo, vaciar las dos variables:
  ```cmake
  set(VITA_PACK_VPK_FLAGS "")
  set(VITA_MKSFOEX_FLAGS "-d ATTRIBUTE2=12")
  ```
  Con eso salen dos VPK del mismo ejecutable (uno de pruebas, otro de publicación con otro Title ID, nombre y versión) y solo cambia `param.sfo`.
- Usar un Title ID distinto para publicar y dejar el de pruebas libre. Los dos pueden compartir la carpeta de datos de `ux0:data/`.
- Mismo hallazgo que FTLVita: `vita-elf-create` se cae con ciertos tamaños de código; en TransistorVita bastó `-ffunction-sections -fdata-sections -Wl,--gc-sections` más un hueco al final del código (`relleno`).

## 5. LiveArea (añade a [../guias/LIVEAREA.md](../guias/LIVEAREA.md))

- ✅ Con un Title ID nuevo sale la LiveArea propia. **Al reinstalar el mismo Title ID, el menú de la consola sigue enseñando la anterior hasta reiniciar la consola**; subir `content-rev` no lo cambia. En el disco (`ur0:appmeta/<ID>/livearea/contents/`) ya está la nueva: se comprobó por tamaño. `system reboot` del agente basta (la consola vuelve en menos de un minuto con el agente cargado).
- **Zona útil del fondo (840×500):** la puerta «Iniciar» tapa el centro (aprox. x 280–560, y 139–297) y los botones de la consola tapan la franja de arriba desde x ≈ 270. Un título a la izquierda y arriba tiene que acabar antes de x ≈ 270 (se achicó al 78 %).
- La puerta (280×158): el botón azul «Iniciar» tapa el bajo (aprox. y 121–153). Poner el dibujo arriba.
- Arte con transparencia: aplanar sobre blanco antes de cuantizar. PNG: `quantize(colors=255, …)`, completar la paleta a 768 y `save(bits=8)` (ya en la guía).
- `pic0.png` (arranque) ⚠️ no se vio en la consola: con vitaGL, el logo aparece casi de inmediato.

## 6. Menú MODS con fuentes

- ✅ Mismo método que [14](14_FUENTES_EN_MODS.md) (stb_truetype, métricas de la fuente original, escala por la «H»), con 15 fuentes OFL en el VPK. En la Vita el cambio de fuente se ve entre dos capturas separadas 2 s; en el PC tarda ~7 ms.
- Opciones: fuente, subtítulos sí/no, tamaño (100/125/150 %), vista (cercana/original), volver, salir. Se guarda en un `.ini` de una línea por opción. START abre y cierra; con el menú abierto se para el juego.
- ⚠️ Las fuentes de estilo píxel (Bitcount, Handjet) se ven menos nítidas con letra pequeña en las capturas; sin medirlo mejor.

## 7. Trabajar con vita-agent (añade a [07](07_VITA_AGENT_RAPIDO.md))

- **La consola no sobrescribe archivos:** cada versión de datos va con nombre nuevo (`IA4.txt`, `Sonidos11.txt`…) y el código pide el actual. Anotar los nombres vigentes en el checkpoint del proyecto.
- ⚠️ **Subida de ~20 MB que se corta siempre en el mismo punto**, devolviendo una orden de «repetir el mismo comando»; cambiar el nombre no ayudó, y después la consola dejó de responder en la red («No route to host»). El usuario sospechó un volcado de GPU. Antes de insistir: comprobar que la consola responde, reiniciarla y, si sigue, partir el archivo en trozos menores de 20 MB.
- `fs upload --skip-hash` comprueba solo el tamaño (más rápido para archivos grandes).
- `system reboot` funciona y devuelve la consola con Ensō y el agente. Útil para refrescar la LiveArea.
- Para probar menús sin piloto: `input submit <json>` con un botón por archivo (START, DERECHA, ARRIBA, X…) y `screen capture` después de cada uno.
- Tras instalar, al lanzar puede salir el aviso de cerrar VitaShell: aceptarlo con X, DERECHA, X (el script de pruebas ya lo hace).
- No editar el script de pruebas mientras corre: bash lo lee sobre la marcha.

## 8. Coste real

- Welcome01 (una zona; el juego tiene 24 mapas de historia y 7 de Sandbox) costó unas 90 pruebas en la Vita. Con esa cifra, estimar el juego completo en meses, no semanas, aunque cada mapa nuevo debe costar menos porque reutiliza el motor.
- Riesgo técnico mayor: memoria. Welcome01 usa unos 70 MB de 112 MB de montón y 66 MB de VRAM; los mapas finales son más grandes.
