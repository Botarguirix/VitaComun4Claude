# 18 · Lecciones de ShotgunK Vita 1.0 (runtime C + Lua/LuaJIT, juego con mods)

Proyecto: `D:\Proyectos\ShotKVita`, release pública v1.0 (VPK sin datos del juego; el usuario copia `data.sgr`).

## Mods
- Un runtime que implementa bien la API de mods no necesita tocar cada mod: instalador que renombra por `info.lua`, convierte PNG y acepta `.zip` en `mods_in/`.
- Proteger la carga: un mod sin `script.lua` ni `modes/` tumba el juego; apartarlo a `mods_in/rejected/`. Validar nombres del zip (`..`, rutas absolutas, `\`, `:`) y limitar el tamaño por entrada.
- Los mods pueden cambiar la paleta del juego: un efecto visual sutil (contornos del mismo color que el fondo) apareció solo con mods. Arreglarlo en el runtime (público), no con parches Lua privados.

## Diagnóstico
- Reproducir en PC exige los mismos datos y el mismo guardado; una descarga parcial del mod ocultó el fallo.
- Separar causas comparando: PC, captura de la Vita y Vita sin mods (presentador vs mod vs juego).
- No afirmar mejora de FPS ni arreglo en consola sin prueba en consola.

## Publicar
- Dos builds: público (0 parches) y privado (con parches de Lua, ~+5 fps, nunca se sube). Marcar `publishable` en el manifiesto y subir solo el VPK.
- Para quitar una variante antigua: `git grep`, borrar documentos y herramientas obsoletas, limpiar CMake/CI, y reconstruir y pasar la regresión después.

## Vita-agent
- `app install` puede fallar (0x80010002) tras borrar el mismo nombre: usar un nombre nuevo. Verificar cada subida con `cmp`. Reservar la consola y un solo cliente.
- No hay inyección de stick analógico: solo botones.

## Errores propios (evitar)
- No meter `\r\n` literales en heredocs de edición; revisar el diff después.
