# 15 · Lecciones de Valdis, de la 0.9.4 a la 1.0.1 (30-11 a 8-12-2026)

## Modos nuevos y menús
- Los modos extra van dentro de **Nueva partida**, no en el menú principal. Una página propia que devuelve «pausar el juego» lo deja congelado para siempre: la página debe dejar avanzar la lógica.
- Orden de dibujo: para que un aviso quede delante de un panel, cambiar la **profundidad** del objeto; reducir el panel no arregla nada.
- Subir un tope de nivel que el juego corta en su Step: envolver el Step, deshacer el recorte y repetir la subida (puntos, estadísticas, aviso).
- Curva de experiencia: la fórmula del juego extrapolada (35·n²) era injugable. El usuario terminó eligiendo plana (12 600 por nivel desde el 20). Enseñar la tabla de opciones antes de compilar.
- Textos del juego que se sustituyen: contemplar **todos los idiomas** («MAX» y «MÁX»). Probar en PC en español, no solo en inglés.
- Archivos de guardado propios por líneas: leer **línea a línea**; `sscanf` sobre todo el texto tomó datos de la línea siguiente.
- Menús nuevos: escribirlos desde el principio en español e inglés.
- No quitar el menú de TRUCOS hasta la última revisión (sirve para probar).

## Compilar y versionar
- La versión del VPK se fija al configurar: subirla **antes** de lanzar la AOT (puede tardar más de una hora) y comprobar `param.sfo` al final.
- Parar una AOT en segundo plano deja procesos `ninja`/`g++` huérfanos.

## Consola y agente
- Con DHCP cambia la IP: identificar la consola por modelo. Cambiar de IP: editar solo la IP en `config.json` y `pc/{credentials,pairing}.json` (con copia), apartar `pc/state.json` y `session connect`.
- Varias consolas y sesiones: usar las reservas de (archivo local, no publicado).
- Consola nueva sin el juego: 424 MB en 132 archivos tardan bastante por el agente; la verificación de un archivo de 260 MB tarda unos 4 minutos más.
- Guardar la salida completa de cada subida e instalación: un primer fallo de VPK y `data.win` quedó sin causa conocida porque el script solo filtraba el «ok». Reintentando, ambos funcionaron.
- Antes de instalar una versión nueva, copiar las partidas.

## Publicar
- **Subir archivos desde la web de GitHub firma el commit con el correo personal** si no está activado «Keep my email addresses private».
- Arreglarlo exige reescribir y forzar el push, y el commit antiguo sigue accesible por su identificador hasta que GitHub Support lo purgue.
- Antes de cada push, `git fetch`: puede haber commits hechos desde la web.
- Revisar metadatos de imágenes antes de publicarlas (las generadas con IA llevan firma de procedencia).
