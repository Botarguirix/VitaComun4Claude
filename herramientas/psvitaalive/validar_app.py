"""Valida una ficha apps/<id>.json de PSVitaAlive con las mismas reglas que su App Generator
(https://vegettosan.github.io/PSVitaAlive/tools/app-generator/index.html). Solo libreria estandar.

Uso:
  python validar_app.py ficha.json                 reglas que no necesitan red
  python validar_app.py ficha.json --online        ademas: ID y Title ID sin repetir en el catalogo, autores y categorias reales
  python validar_app.py ficha.json --urls          ademas: comprueba que cada URL (descarga, icono, capturas) responde
  python validar_app.py ficha.json --online --urls --editar     (--editar: la ficha ya existe, no avisar de repetidos)

Sale con codigo 0 si no hay errores (los AVISOS no cuentan). Ver conocimiento/20_PSVITAALIVE_CATALOGO.md.
"""
import datetime, json, os, re, sys, urllib.request

RAW = 'https://raw.githubusercontent.com/VegettoSan/PSVitaAlive/main'
ESTADOS = ('Verified', 'Legacy', 'Archive')
TIPOS = ['Download', 'PKG', 'DLC', 'Update', 'Patch', 'Mod', 'Mod Pack', 'Data Files', 'Game Files', 'Mirror', 'Repository',
         'Official Website', 'Documentation', 'Issues', 'Community', 'Plugin', 'Other']
CONOCIDAS = {'id', 'title_id', 'name', 'description', 'long_description', 'author_ids', 'category_id', 'subcategory_ids', 'version',
             'version_date', 'requirements', 'size', 'status', 'links', 'allow_prereleases', 'dr', 'icon', 'screenshots', 'source_name',
             'source_id', 'source_url', 'release_page', 'changelog', 'data_url', 'updated_at', 'downloads', 'data_size', 'score'}
# catalogo en formato compacto V2 (js/catalog-schema-v2.js): nombre largo -> corto. El generador escribe y valida con los largos.
ALIAS = {"title_id": "tid", "title_ids": "tids", "name": "n", "description": "d", "long_description": "ld", "author_ids": "aids",
         "author_id": "aid", "category_id": "cid", "subcategory_ids": "sids", "version": "v", "version_date": "vd",
         "allow_prereleases": "apr", "release_date": "rd", "updated_at": "ua", "date": "dt", "icon": "ic", "icon_url": "icu",
         "cover": "cv", "cover_url": "cvu", "background": "bg", "background_url": "bgu", "screenshots": "ss", "screenshot_urls": "ssu",
         "links": "l", "status": "st", "source": "so", "source_name": "sn", "source_id": "si", "source_url": "su",
         "source_catalog": "sct", "source_labels": "sl", "sources": "srcs", "release_page": "rp", "requirements": "req",
         "changelog": "cl", "downloads": "dl", "download_url": "dlu", "hash": "h", "hash2": "h2", "score": "sc", "size": "sz",
         "data_size": "dsz", "data_url": "du", "data_extract_path": "dxp", "data_size_bytes": "dsb", "game_data_languages": "gdl",
         "languages": "langs", "language": "lang", "extract_path": "xp", "installed_paths": "ips", "recommended": "rec", "type": "t",
         "url": "u", "avatar": "av", "bio": "b", "order": "ord", "subcategories": "subs", "required_fw": "rfw", "pkg_name": "pn",
         "rap": "rap", "content_id": "coid", "contentId": "coi", "region": "rg", "regions": "rgs", "zrif": "zr", "zRIF": "zR",
         "license": "lic", "required": "rq", "section": "sec", "line": "ln", "plugin_install_path": "pip",
         "plugin_config_section": "pcs", "plugin_config_line": "pcl", "plugins": "plg", "conflicts_with": "cwf", "replaces": "repl",
         "requires": "requires", "kernel_priority": "kp", "reboot_required": "rr", "last_seen": "ls", "original_name": "on",
         "overview": "ov", "install_count": "inct", "average_rating": "ar", "ratings_count": "rc", "likes_count": "lc",
         "comments_count": "cc", "user_liked": "ul", "user_rating": "ur", "dr": "dr", "id": "id"}
CORTO = {v: k for k, v in ALIAS.items()}
MAPAS = {'sources', 'title_ids', 'overview'}   # sus claves son datos: no se traducen


def a_largo(x, pasar=False):
    if isinstance(x, list):
        return [a_largo(i, pasar) for i in x]
    if not isinstance(x, dict):
        return x
    return {(k if pasar else CORTO.get(k, k)): a_largo(v, not pasar and CORTO.get(k, k) in MAPAS) for k, v in x.items()}


def bajar(ruta):
    req = urllib.request.Request(f'{RAW}/{ruta}', headers={'User-Agent': 'validar_app.py'})
    return a_largo(json.load(urllib.request.urlopen(req, timeout=60)))


def responde(url):
    try:
        req = urllib.request.Request(url, headers={'Range': 'bytes=0-0', 'User-Agent': 'validar_app.py'})
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status
    except Exception as e:
        if 'CERTIFICATE' in str(e).upper():   # algunos Python de Windows no tienen todos los certificados de github.com: se prueba con curl
            try:
                import subprocess
                r = subprocess.run(['curl', '-sL', '-r', '0-0', '-o', os.devnull, '-w', '%{http_code}', url], capture_output=True, text=True, timeout=90)
                if r.stdout.strip().isdigit():
                    return int(r.stdout.strip())
            except Exception:
                pass
        return getattr(e, 'code', str(e))


def ruta_relativa_segura(v):
    return isinstance(v, str) and v and not v.startswith(('/', '\\')) and '..' not in v and ':' not in v and '\\' not in v


def validar(app, nombre_archivo, online, urls, editar):
    err, avisos = [], []
    E, A = err.append, avisos.append
    for k in ('id', 'title_id', 'name', 'description', 'long_description', 'version', 'version_date', 'requirements', 'status'):
        if not str(app.get(k, '')).strip():
            E(f'{k}: obligatorio')
    if app.get('id') and not re.fullmatch(r'[a-z0-9_-]+', app['id']):
        E('id: solo minusculas, numeros, guiones y guiones bajos')
    if nombre_archivo and app.get('id') and os.path.basename(nombre_archivo) != app['id'] + '.json':
        A(f'el archivo deberia llamarse {app["id"]}.json')
    if app.get('title_id') and not re.fullmatch(r'[A-Z0-9]{9}', app['title_id']):
        A('title_id: lo normal son 9 caracteres A-Z0-9 (el TITLE_ID de param.sfo)')
    if len(app.get('description', '')) > 200:
        A(f'description: {len(app["description"])} caracteres (mejor menos de ~200)')
    if not isinstance(app.get('author_ids'), list) or not app['author_ids']:
        E('author_ids: al menos un autor')
    if not app.get('category_id'):
        E('category_id: obligatorio')
    if not app.get('subcategory_ids'):
        E('subcategory_ids: al menos una')
    vd = str(app.get('version_date', ''))
    try:
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', vd):
            raise ValueError
        datetime.date.fromisoformat(vd)
    except ValueError:
        E('version_date: formato AAAA-MM-DD')
    s = app.get('size')
    if not (isinstance(s, int) and not isinstance(s, bool) and 0 < s < 2 ** 53):
        E('size: bytes del VPK, entero mayor que 0')
    if app.get('status') not in ESTADOS:
        E('status: ' + ' / '.join(ESTADOS))
    if 'dr' in app:
        if not (isinstance(app['dr'], int) and 1 <= app['dr'] <= 65535):
            E('dr: entero de 1 a 65535')
        elif not any(str(l.get('type', '')).lower() in ('game files', 'data files') for l in app.get('links', [])):
            E('dr: pide un enlace Game Files o Data Files')
    links = app.get('links')
    if not isinstance(links, list) or not links:
        E('links: al menos uno')
        links = []
    for i, l in enumerate(links, 1):
        p = f'link {i}'
        if l.get('type') not in TIPOS:
            E(f'{p}: type debe ser uno de {", ".join(TIPOS)}')
        if not l.get('name'):
            E(f'{p}: falta name')
        if not re.match(r'https?://\S+$', str(l.get('url', ''))):
            E(f'{p}: url http(s) no valida')
        if 'size' in l and not (isinstance(l['size'], int) and l['size'] > 0):
            E(f'{p}: size mayor que 0')
        if 'required' in l and (l.get('type') != 'Plugin' or not isinstance(l['required'], bool)):
            E(f'{p}: required solo en enlaces Plugin (booleano)')
        if 'installed_paths' in l:
            v = l['installed_paths']
            if l.get('type') not in ('Game Files', 'Data Files'):
                A(f'{p}: installed_paths solo tiene sentido en Game Files / Data Files')
            if not isinstance(v, list) or len(v) > 16 or len(set(map(str, v))) != len(v) or not all(ruta_relativa_segura(x) for x in v):
                E(f'{p}: installed_paths = hasta 16 rutas relativas seguras y sin repetir')
        if l.get('type') in ('Game Files', 'Data Files', 'Plugin') and not l.get('extract_path'):
            A(f'{p}: sin extract_path (por defecto el generador pone ux0:data/ o ur0:tai/ para plugins)')
    dl = [l for l in links if l.get('type') == 'Download' and l.get('recommended')]
    if dl and isinstance(s, int) and dl[0].get('size') != s:
        A('size: no coincide con el del enlace Download recomendado (en las fichas del catalogo suelen ser iguales)')
    if not any(l.get('type') == 'Download' for l in links):
        A('no hay ningun enlace Download')
    for k in app:
        if k not in CONOCIDAS:
            A(f'campo desconocido para el generador: {k}')
    if online:
        try:
            catalogo, autores, cats = bajar('catalog.json'), bajar('authors.json'), bajar('categories.json')
        except Exception as e:
            A(f'no se pudo bajar el catalogo ({e}); se omiten las comprobaciones de red')
            catalogo = autores = cats = None
        if catalogo is not None:
            if not editar:
                for a in catalogo:
                    if a.get('id') == app.get('id'):
                        E(f'id "{app["id"]}" ya existe en el catalogo (usa --editar si es una actualizacion)')
                    if a.get('title_id') == app.get('title_id'):
                        E(f'title_id "{app["title_id"]}" ya existe en el catalogo: {a.get("id")}')
            ids = {a.get('id') for a in autores}
            for x in app.get('author_ids', []):
                if x not in ids:
                    E(f'autor "{x}" no tiene perfil en authors.json (hay que crearlo en el generador)')
            c = next((c for c in cats if c.get('id') == app.get('category_id')), None)
            if app.get('category_id') and not c:
                E('category_id: no es una categoria oficial (' + ', '.join(c['id'] for c in cats) + ')')
            elif c:
                permitidas = {x.get('id') for x in c.get('subcategories', [])}
                for x in app.get('subcategory_ids', []):
                    if x not in permitidas:
                        E(f'subcategoria "{x}" no es de {c["id"]}: {", ".join(sorted(permitidas))}')
    if urls:
        lista = [(l.get('name', 'link'), l.get('url')) for l in links] + [('icon', app.get('icon'))] + [('captura', u) for u in app.get('screenshots', [])]
        for n, u in lista:
            if u:
                st = responde(u)
                (A if st not in (200, 206) else (lambda *_: None))(f'URL {n}: respuesta {st} ({u})')
    return err, avisos


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        print(__doc__)
        return 2
    app = json.load(open(args[0], encoding='utf-8'))
    err, avisos = validar(app, args[0], '--online' in sys.argv, '--urls' in sys.argv, '--editar' in sys.argv)
    for a in avisos:
        print('AVISO ', a)
    for e in err:
        print('ERROR ', e)
    print(f'{args[0]}: {len(err)} errores, {len(avisos)} avisos' + ('  -> LISTA PARA SUBIR' if not err else ''))
    return 1 if err else 0


if __name__ == '__main__':
    sys.exit(main())
