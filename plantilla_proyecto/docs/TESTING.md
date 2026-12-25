# Pruebas de @@JUEGO@@

Herramientas de prueba (no se tiran: acaban en el menú de trucos). Ver `../_VitaComun/conocimiento/06_PRUEBAS_Y_VERIFICACION.md`.

| Herramienta | Cómo se activa | Para qué |
|---|---|---|

## Ciclo en la Vita
1. `tools/va.sh system snapshot` → IP y `foreground`.
2. `tools/deploy.sh` → sube con nombre único, instala, lanza.
3. `bash ../_VitaComun/herramientas/vita/vita_pasos.sh . w20 cap:inicio CROSS w5 cap:menu`.
4. Cerrar la app y bajar el log (nunca leerlo con el juego abierto).
