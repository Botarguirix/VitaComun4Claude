# Icono y LiveArea de un port a PS Vita (guía base)

Base común para todos los ports (Touhou123Vita, DDVita, ValdisStoryVita…). Copia este archivo y los scripts (`tools/make_livearea.py`, `tools/make_livearea_personal.py`, `tools/extract_exe_icon.py`) al proyecto nuevo y cambia solo el dibujo y las coordenadas.

## 1. Archivos y formato exacto

| Archivo en el VPK | Tamaño | Qué es |
|---|---|---|
| `sce_sys/icon0.png` | **128×128** | La burbuja del menú |
| `sce_sys/pic0.png` | **960×544** | Imagen que se ve mientras arranca el juego (opcional, recomendada) |
| `sce_sys/livearea/contents/bg.png` | **840×500** | Fondo de la LiveArea |
| `sce_sys/livearea/contents/startup.png` | **280×158** | Botón "Iniciar" (la puerta) |
| `sce_sys/livearea/contents/template.xml` | — | Dice qué imagen es cada cosa |

**Todas las PNG deben ser de 8 bits con paleta (modo `P`).** Con color verdadero, o si Pillow guarda con menos bits porque hay pocos colores, la instalación falla con el error **0x8010113D**. La forma segura (Pillow):

```python
q = img.convert('RGB').quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
pal = q.getpalette()[:768]
q.putpalette(pal + [0] * (768 - len(pal)))   # paleta completa de 256 entradas -> siempre 8 bits por píxel
q.save(path, optimize=True)
```

Comprobación rápida: `Image.open(p).mode == 'P'` y `len(getpalette()) == 768`. Los iconos del propio sistema (`vs0:app/NPXS*`) siguen ese formato.

`template.xml` mínimo (estilo `a1`: fondo + puerta):

```xml
<?xml version="1.0" encoding="utf-8"?>
<livearea style="a1" format-ver="01.00" content-rev="1">
  <livearea-background>
    <image>bg.png</image>
  </livearea-background>
  <gate>
    <startup-image>startup.png</startup-image>
  </gate>
</livearea>
```

> **Qué imagen va en cada sitio: ver la [sección 7](#7-reparto-de-las-imágenes-regla-del-usuario-29-12-2026)** (regla del usuario, 29-12-2026).

Composición: el sistema dibuja la puerta (`startup.png`) en el centro del fondo, así que el logo o el título del fondo deben ir hacia un lado (o arriba) para que no lo tape.

## 2. Dos versiones: original y personal

> **Regla del usuario, 27-12-2026:** el arte del juego puede ir en el repositorio y en el VPK público. Ya no hacen falta dos versiones; lo que sigue vale para quien quiera mantenerlas.

| | Original | Personal |
|---|---|---|
| Arte | Dibujado por script, **sin nada del juego** | Arte de la copia del usuario (pantalla de título, logo) |
| Script | `tools/make_livearea.py` | `tools/make_livearea_personal.py <origen>` |
| Carpeta | `<motor>/vita/sce_sys/` (en git) | `<motor>/vita/sce_sys_personal/` (en git o ignorada) |
| Va en | El VPK público (Release) | El personal o el público |

Ejemplo de Valdis, donde el público lleva el original y el personal usa `sce_sys_personal/` si existe. En Valdis:

```cmake
set(SCE_ART ${CMAKE_SOURCE_DIR}/vita/sce_sys)
if(VS_AOT AND EXISTS ${CMAKE_SOURCE_DIR}/vita/sce_sys_personal/icon0.png)
    set(SCE_ART ${CMAKE_SOURCE_DIR}/vita/sce_sys_personal)
endif()
vita_create_vpk(... FILE ${SCE_ART}/icon0.png sce_sys/icon0.png
                    FILE ${SCE_ART}/pic0.png sce_sys/pic0.png
                    FILE ${SCE_ART}/livearea/contents/bg.png sce_sys/livearea/contents/bg.png
                    FILE ${SCE_ART}/livearea/contents/startup.png sce_sys/livearea/contents/startup.png
                    FILE ${CMAKE_SOURCE_DIR}/vita/sce_sys/livearea/contents/template.xml sce_sys/livearea/contents/template.xml)
```

## 3. De dónde sacar el arte personal

En orden de calidad:
1. **Las texturas del propio juego** (pantalla de título y logo), exportadas de la copia del usuario. Valdis: página 65, `ui_splash` (fondo del título) y `ui_logo`; las coordenadas salen de `vsdinfo game.vsd bg <n>`. Para encontrar qué imagen usa una pantalla: `vsdinfo roombgs <sala>`, o una hoja de contacto de todas las páginas.
2. **La caché de Steam** del usuario: `Steam/appcache/librarycache/<AppID>/` trae `library_hero.jpg`, `library_600x900.jpg`, `header.jpg` y a veces `logo.png` (DDVita usa `library_hero` y `logo`). Suelen ser de menos resolución o capturas de juego.
3. **El icono del `.exe`** del juego: es el mejor candidato para la burbuja (`icon0.png`) y para el botón Iniciar (`startup.png`), porque ya está diseñado para verse pequeño. `tools/extract_exe_icon.py <juego.exe> <salida.png>` lo saca sin herramientas externas (lee los recursos `RT_GROUP_ICON`/`RT_ICON` del formato PE y elige el más grande; sirve para cualquier `.exe` de Windows, también los de GameMaker). En Valdis sale un emblema "VS" de 128×128 que va tal cual en `icon0.png` y, a 130 px, a la izquierda de `startup.png` junto al logo. `make_livearea_personal.py <pagina_65.png> <juego.exe>` lo hace todo.

Si el icono del `.exe` es más pequeño que 128 px, se escala con `LANCZOS`; si tiene transparencia, se pone sobre un color de fondo sólido antes de cuantizar (la paleta no guarda alfa).

Pueden subirse al repo e ir en el VPK del Release (regla del usuario, 27-12-2026).

## 4. Comprobar en la consola

1. Instalar el VPK (si el juego ya estaba instalado, la LiveArea se actualiza al reinstalar).
2. Ver la burbuja en el menú y abrir la LiveArea tocándola (el agente no puede pulsar el botón PS: esto lo hace el usuario).
3. `pic0.png` aparece un instante al lanzar el juego; después sale la animación de vitaGL si el motor la usa.

## 5. Lista para un proyecto nuevo

- [ ] Copiar `tools/make_livearea.py`, cambiar colores, título y dibujo.
- [ ] Copiar `tools/make_livearea_personal.py`, cambiar el origen del arte y las coordenadas.
- [ ] `template.xml` con el estilo `a1`.
- [ ] CMake con `SCE_ART` y `pic0.png`.
- [ ] `.gitignore` con `vita/sce_sys_personal/`.
- [ ] Comprobar modo `P` y paleta de 768 en las cuatro PNG.
- [ ] Instalar y mirar la burbuja y la LiveArea en la Vita.

## 6. Lecciones de TransistorVita (15-12-2026)

- Al reinstalar el mismo Title ID, la consola sigue enseñando la LiveArea anterior hasta **reiniciar** (`system reboot` del agente); en el disco ya está la nueva. Con un Title ID nuevo sale la propia.
- Zona útil del fondo 840×500: la puerta tapa el centro (x ≈ 280–560, y ≈ 139–297) y los botones de la consola la franja de arriba desde x ≈ 270. En la puerta (280×158), el botón «Iniciar» tapa el bajo (y ≈ 121–153).
- Más detalle en [../conocimiento/19_LECCIONES_TRANSISTORVITA.md](../conocimiento/19_LECCIONES_TRANSISTORVITA.md).

## 7. Reparto de las imágenes (regla del usuario, 29-12-2026)

Para todos los ports, cuando el usuario da las imágenes:

| Sitio | Archivo | Qué lleva |
|---|---|---|
| Botón Iniciar | `startup.png` 280×158 | **El logo limpio**, sin escena ni personajes |
| Fondo de la LiveArea | `bg.png` 840×500 | La escena, **sin el logo** (ya está en el botón) |
| Al tocar Iniciar | `pic0.png` 960×544 | La ilustración principal, con el logo |
| Carga del juego | `carga.png` 960×544 | Otra ilustración con el logo. **Sustituye al logo de vitaGL** y es la misma que se ve mientras se convierten los archivos |
| Burbuja del menú | `icon0.png` 128×128 | El icono |

El orden que ve el jugador: burbuja → fondo con el logo en el botón → `pic0` → `carga` → título del juego.

Cómo hacerlo (caso de VaganteVita; icono, fondo, botón y carga vistos en la consola ✅, tras `system reboot`; `pic0` sin fotografiar, el agente no captura durante el arranque):

- **Botón:** la paleta no guarda transparencia. Pegar el logo sobre el trozo de `bg.png` que tapa el botón (x 280–560, y 139–297): parece
  suelto sobre el fondo. Dejar el logo por encima de y ≈ 120, porque debajo escribe la consola «Iniciar».
- **Fondo:** los personajes, fuera del centro. Al pasar de 960×544 a 840×500 sobran unos 42 px de ancho: recortar por el lado sin personajes.
- **Quitar el logo de vitaGL:** compilar vitaGL con `NO_SPLASHSCREEN=1`. Si solo se quita, queda la pantalla en negro: dibujar `carga.png`
  (va en el VPK, `app0:carga.png`) justo después de `vglInit*`.
- **Encima de la carga**, el texto que pide [26](../conocimiento/26_PANTALLA_DE_CARGA_E_INICIAL.md): versión del juego siempre; paso, barra y porcentaje solo si se
  están convirtiendo archivos. No alargar la carga para que se vea la imagen.
- **Probar en Vita3K:** la primera lectura de pantalla (`glReadPixels`) puede salir negra aunque se vea bien. Repetir el dibujo unos frames y
  quedarse con la segunda captura.
