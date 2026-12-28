# 20 · PSVitaAlive: la ficha JSON de un port (catálogo de apps)

Cómo preparar la ficha `apps/<id>.json` de un port para **PSVitaAlive**, la tienda comunitaria de homebrew
(<https://vegettosan.github.io/PSVitaAlive/>). Hecha con Sea Salt (16-12-2026). Las reglas salen de leer el código del propio
generador (`tools/app-generator/app-generator.js`), no de documentación: si el sitio cambia, volver a leerlo.

Leyenda: ✅ comprobado · 🖥️ solo en PC · ⚠️ sin confirmar.

## Qué es y qué NO hace
- La herramienta **App Generator** (`/tools/app-generator/index.html`) es un formulario que valida y genera el JSON. ✅
- **No edita el catálogo.** Dice «never edits the catalog directly»: la ficha hay que añadirla al repositorio del sitio
  (`VegettoSan/PSVitaAlive`, carpeta `apps/`), lo normal es con un *pull request*. ⚠️ Sea Salt todavía no lo ha enviado: confirmar el
  flujo en el README de ese repositorio antes.
- Lee tres catálogos de `https://raw.githubusercontent.com/VegettoSan/PSVitaAlive/main/`: `catalog.json` (1.652 apps el 16-12),
  `authors.json` (876 autores) y `categories.json` (15 categorías).

## Trampa 1: el catálogo viene en formato compacto («V2»)
`catalog.json`, `authors.json` y `categories.json` usan claves cortas (`tid`, `n`, `aids`, `cid`, `sids`, `l`…). El generador las
pasa a las largas con `js/catalog-schema-v2.js`; **la ficha que se escribe y se entrega usa las claves largas** (`title_id`, `name`,
`author_ids`…). Si lees el catálogo con un script, convierte antes: la tabla completa está en `herramientas/psvitaalive/validar_app.py`
(`ALIAS`; `sources`, `title_ids` y `overview` son mapas cuyas claves no se traducen).

## Campos (los que valida el generador)
| Campo | Regla |
|---|---|
| `id` * | `[a-z0-9_-]+`, único en el catálogo. El archivo se llama `<id>.json`. En el formulario sale del nombre y no se edita |
| `title_id` * | El `TITLE_ID` del `param.sfo` (9 caracteres, ej. `SEAS00001`). **Único** en el catálogo (en modo crear) |
| `name` * | Nombre mostrado; el oficial si lo hay |
| `description` * | Texto corto de tarjetas; mejor por debajo de ~200 caracteres |
| `long_description` * | Página de detalle; varios párrafos, los saltos de línea se conservan |
| `author_ids` * | Al menos uno, y cada uno con perfil en `authors.json` (o creado en el generador) |
| `category_id` * | Una de las 15: `games ports emulators plugins utilities system media networking customization modding development demos education accessibility preservation` |
| `subcategory_ids` * | Al menos una, **de esa categoría**. `ports`: `action adventure arcade fps platformer puzzle racing rpg shooter simulation strategy engine-port source-port game-engine fighting sports horror rhythm visual-novel survival card board casual tower-defense music trivia roguelike roguelite sandbox open-world metroidvania game-collection other`. `games` y `demos` tienen otras listas |
| `version` *, `version_date` * | La versión publicada y su fecha `AAAA-MM-DD` |
| `requirements` * | Texto, una línea por requisito con «- » delante (`- No Data` si no hay) |
| `size` * | Bytes del VPK, entero > 0 |
| `status` * | `Verified`, `Legacy` o `Archive` |
| `links` * | Al menos uno (abajo) |
| `allow_prereleases` | Solo si se marca. **Hace falta si las versiones son *pre-release* de GitHub**: por defecto la tienda solo mira las estables |
| `dr` | Revisión de Game/Data Files, entero 1–65535; exige un enlace Game Files o Data Files |
| `icon`, `screenshots[]` | URL de imágenes |
| `release_page`, `changelog`, `source_name`, `source_id`, `source_url`, `data_url`, `updated_at`, `downloads`, `data_size`, `score` | Opcionales: no poner el campo en vez de dejarlo vacío |

### Enlaces (`links[]`)
- Cada uno lleva `type`, `name` y `url` (http/https). Tipos: `Download, PKG, DLC, Update, Patch, Mod, Mod Pack, Data Files, Game Files,
  Mirror, Repository, Official Website, Documentation, Issues, Community, Plugin, Other`.
- `size` (bytes, > 0) opcional en los que descargan algo. `recommended: true` marca el principal.
- `extract_path` para Game Files, Data Files y Plugin (por defecto `ux0:data/`; plugins `ur0:tai/`).
- `installed_paths`: hasta 16 rutas relativas, seguras y sin repetir, en Game/Data Files que no son de la propia app.
- `required` (booleano) **solo** en enlaces Plugin.

## Cómo se hace (y se comprueba)
1. **Comprobar que no está**: `id`, `title_id` y nombre contra `catalog.json` (convertido a claves largas).
2. **Datos exactos del release**: versión y fecha del release ya publicado; `size` = bytes del archivo **tal como lo sirve GitHub**
   (descargarlo y medirlo) y repetido en el enlace Download. URL de descarga:
   `https://github.com/<usuario>/<repo>/releases/download/<etiqueta>/<archivo>.vpk`.
3. **Imágenes**: sirven las del repositorio en `https://raw.githubusercontent.com/<usuario>/<repo>/main/<ruta>.png` (icono 128×128 de
   `sce_sys/icon0.png`). Mejor una captura real del juego que el arte.
4. **Validar**: `python herramientas/psvitaalive/validar_app.py ficha.json --online --urls`
   (reglas del generador + duplicados, autores y categorías reales + que cada URL responda; `--editar` si la ficha ya existe).
5. **Privacidad** antes de entregar: sin rutas de tu PC, direcciones ni correos.
6. Guardar como `apps/<id>.json` y enviarla al repositorio del sitio. ⚠️

Ejemplo completo y validado: [herramientas/psvitaalive/ejemplo_seasaltvita.json](../herramientas/psvitaalive/ejemplo_seasaltvita.json).

## Reglas de contenido que aplicamos
- **Sin enlace «Game Files» si el juego no se puede repartir.** Un port que convierte los datos en el PC del usuario (guía
  [16](16_CONVERTIDOR_EN_PC.md)) pone en `requirements` qué hace falta (copia comprada, conversor, carpetas a copiar) y no enlaza datos.
- **Solo el VPK público** en el enlace Download (sin datos, sin código traducido del juego, sin atajos). El personal nunca.
- **Decir la verdad en `long_description`**: estado alfa, qué no se ha probado, que el público va más lento, que el sonido está
  comprimido, y que el código se ha hecho con ayuda de IA si es el caso.
- `status`: los proyectos propios usan `Verified`; el catálogo puede cambiarlo quien lo revise.
- Nombres de otros ports del mismo autor, para mantener el patrón: `shotgunk2vita`, `valdis-story-psvita`, `ddvita`,
  `touhou12-3vita-hisoutensoku`, y ahora `seasaltvita`.

## Errores que cometimos (para no repetirlos)
- Escribimos la carpeta de fuentes como `fonts` en la descripción y la real era `fuentes`: **copiar las rutas del propio proyecto**,
  no escribirlas de memoria.
- Leer la página del generador con una herramienta de texto devuelve sobre todo la lista de 876 autores y se corta antes de las
  reglas: **leer `app-generator.js`** (la función `validateApp` tiene todo).
- El Python de algunas instalaciones de Windows no verifica los certificados de `github.com`: la comprobación de URL cae a `curl`.
- Una ficha con el release como *pre-release* y sin `allow_prereleases: true` no aparecería como actualizable. ⚠️ (por el código; no
  comprobado en la tienda)
