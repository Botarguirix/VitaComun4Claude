# 36 · Cada release: VPK público, herramienta del VPK personal y README al día

Regla del usuario (28-12-2026), **para todos los ports y todas las sesiones.** En sus palabras: «que todas las sesiones actualicen su readme y los release con el vpk público y con herramientas para sacar su vpk personal».
Une y amplía [30](30_QUE_LLEVA_CADA_RELEASE.md) y [35](35_HERRAMIENTA_DEL_VPK_PERSONAL.md).

## Qué hace cada sesión
1. **README** al día con la versión publicada: cómo conseguir el VPK, cómo sacar el personal, qué lleva cada uno, versión del juego admitida (SHA-256) y qué se ha visto en la Vita.
2. **Release** nuevo o actualizado con las dos cosas:
   - el **VPK público**, sin nada del juego;
   - la **herramienta** con la que cada persona saca su **VPK personal** desde su copia (adjunta, no solo en el repositorio).
3. Anotarlo en el ROADMAP, con lo no probado.

## Imágenes de LiveArea e icono (regla del usuario, 28-12-2026)
**Para todos los ports.** El VPK público **puede llevar icono y LiveArea con arte distinto del original del juego**: imágenes
hechas aparte, que no salen de sus archivos. En palabras del usuario: «el arte del juego difiere al actual, se puede subir».
Lo que sigue sin subirse es lo sacado de la copia del juego (sus imágenes, sprites, fondos, logos extraídos o capturas
usadas como arte). Si las imágenes muestran el nombre o los personajes del juego, el README dice que son de sus autores.

## Si el VPK no puede ser público
Si el VPK necesita lógica traducida, código o datos del juego para funcionar, **no se publica ese VPK**: la release lleva solo la herramienta y lo dice en las notas y en el README. Esta regla no permite subir nada del juego.
No adjuntar un VPK que no sirva solo (por ejemplo, un motor con el hueco vacío) como si fuera jugable.

## La herramienta
Lo de [35](35_HERRAMIENTA_DEL_VPK_PERSONAL.md): comprueba la versión, admite imágenes propias para la LiveArea y **dice qué lleva el VPK** (por ejemplo, si entraron o no los atajos privados).

## Permisos
Cada sesión sigue pidiendo permiso antes de commit, push o release si sus reglas lo exigen.

## Ejemplo de herramienta sin instalar nada
[FightiesVita](https://github.com/Botarguirix/FightiesVita/releases): `FightiesConversor.exe` (arrastrar la copia del juego encima; imágenes propias en una carpeta `imagenes`). Imágenes para la Vita en PNG de 8 bits con paleta de 256 (`tools/conversor/imagenes.cpp`). Ojo: en Windows `con` es un nombre reservado y no vale como carpeta de salida.
