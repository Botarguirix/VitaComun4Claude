# 08 · Exportar, publicar y respaldar

Guía completa: [../guias/ESTRUCTURA_REPOS.md](../guias/ESTRUCTURA_REPOS.md). Icono y LiveArea: [../guias/LIVEAREA.md](../guias/LIVEAREA.md).

## Qué VPK se puede compartir
| VPK | Contiene | Compartir |
|---|---|---|
| Público (intérprete / AOT en consola) | Motor, icono y LiveArea (propios o con arte del juego), traducción sin el texto original | Sí |
| Personal (AOT de PC) | Código derivado del juego | **Nunca** |

Antes de entregar un VPK, mirar dentro con `unzip -l`: solo `eboot.bin`, `sce_sys/` y archivos propios.

## Pasos de una release
1. Subir versión en CMake (`VITA_VERSION "00.93"` y la cadena `0.9.3-alpha`) y en el README (ES y EN). **Subirla antes de compilar** la build que se vaya a instalar: el sello de la LiveArea sale de ahí.
2. Compilar el público y anotar tamaño y SHA-256.
3. **Probarlo en la Vita.** Si no se probó, las notas lo dicen claramente.
4. Notas en `docs/PUBLICAR.md`: qué es · hecho con IA · aviso legal y versión de la tienda · novedades · estado medido · problemas conocidos · instalación.
5. Revisar privacidad: líneas añadidas sin IP, rutas de usuario ni correo; autor *noreply*; historial limpio.
6. Rama → commit → `main` → etiqueta anotada → push.
7. **Crear la release en la web con la sesión del usuario** (2FA). La IA no inicia sesión ni extrae credenciales. Sin `gh` autenticado, dar el enlace `releases/new?tag=...&title=...&prerelease=1`, las notas y el VPK.

`git push` por HTTPS funcionó con las credenciales ya guardadas en el equipo.

**Y siempre, al terminar: el zip para otra Vita** (regla del usuario, 25-12-2026), con el VPK publicado, todos los datos y las instrucciones. Se queda en el PC, **no se adjunta a la release**: [25](25_ZIP_PARA_OTRA_VITA.md).

## LiveArea (resumen)
`icon0` 128×128, `pic0` 960×544, `startup` 280×158, `bg` 840×500: **PNG de 8 bits en modo P con paleta de 768 y sin `tRNS`**, o error `0x8010113D`. Sello de versión y tipo de build colocado donde no tape el dibujo. Si hay un script que dibuja arte por defecto, ojo: puede **sobrescribir** las imágenes del usuario.

## Respaldos
- Antes de cada instalación: copiar partidas y ajustes a `build/save_vita_bak_<fecha_hora>/`.
- Respaldo jugable: carpetas ordenadas con los VPK por versión y los archivos necesarios, **sin partidas** si no se piden. Es para uso personal.
- Lo que git no guarda y conviene respaldar aparte: arte personal, `tools/local.env`, configuración del agente.

- **Live Area, comprobado en VaganteVita (18-12-2026):** `icon0` 128×128, `pic0` 960×544, `bg` 840×500 y `startup` 280×158,
  todos PNG de 8 bits con paleta (PIL: `quantize(256)`). Tras reinstalar, la Live Area abierta sigue mostrando lo anterior:
  cerrarla (despegar la esquina) y volver a abrirla; subir `content-rev` en `template.xml`. Con vita-agent se toca con
  `touch swipe --from x y --to x y --duration-ms 80 --coordinate-space screenshot --width 960 --height 544`.
