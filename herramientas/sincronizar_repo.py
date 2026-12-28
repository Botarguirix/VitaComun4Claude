"""Sincroniza D:\\Proyectos\\_VitaComun con el repositorio público VitaComun4Claude.

Uso:  python herramientas/sincronizar_repo.py            (prepara y muestra los cambios, NO sube nada)
      python herramientas/sincronizar_repo.py --push     (además hace commit y push)

      python herramientas/sincronizar_repo.py --auto     (para el gancho de Claude Code: solo actúa si algo cambió desde la última vez, y sube)

      python herramientas/sincronizar_repo.py --borrar RUTA   (única forma de quitar un archivo: de la carpeta y del repositorio)

NO sustituir este programa por una versión que copie y borre: ya pasó cinco veces y se perdieron 45 archivos (27-12-2026).

Qué hace: SUMA los cambios de este PC y los del repositorio (nunca borra ni pisa lo que subió otro PC: lo baja a
local o lo mezcla a tres bandas), sin los archivos privados (LOCAL_*.md, reservas_local/), cambia los enlaces a
ellos, añade al README los documentos nuevos y se detiene si encuentra
direcciones IP privadas, correos o el nombre de usuario de Windows. El repositorio es público.
Sync of the private-free copy of _VitaComun to the public GitHub repo; --push commits and pushes.
"""
import glob, os, re, shutil, subprocess, sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.environ.get('VC4_CLON', os.path.join(os.path.dirname(SRC), 'VitaComun4Claude'))
REPO = 'Botarguirix/VitaComun4Claude'
SKIP_FILES = re.compile(r'^(LOCAL_.*\.md|\.ultimo_sync|\.ultimo_sync_commit|sync_error\.log)$')
SKIP_DIRS = {'reservas_local', '.git', '__pycache__'}
SENSITIVE = [r'192\.168\.1\.\d+', r'PCH0\d+[A-Z0-9]+', r'@gmail', r'C:\\Users\\[A-Za-z]', r'IMEI[: ]+\d{6}']
DESC = {
    'HERRAMIENTAS.md': 'Todas las herramientas de todos los proyectos (ES/EN) · All tools used across projects',
    'ENTORNO.md': 'PC + Vita: instalación y problemas conocidos',
    'HARDWARE_VITA.md': 'Límites y mediciones reales de la consola',
}
INTRO = '''# VitaComun4Claude

**Base común de conocimiento para portar juegos a PS Vita con ayuda de Claude** (Valdis Story, Momodora, Aquatic Adventure, Rivals of Aether, NEO Scavenger, Sea Salt, 12 is Better Than 6, FTLVita…).
**Shared knowledge base for porting games to the PS Vita with Claude's help.**

Qué hay / What is here: hardware medido, entorno y herramientas, decompilación y datos, runners y AOT, rendimiento, pruebas, vita-agent, publicación, errores y soluciones, mejoras y cheats, menú MODS (fuentes), recortes aceptados, patrón táctil, LiveArea/logos (formato), plantillas de README, scripts y fuentes OFL.

> Solo documentación y herramientas **genéricas**: ni datos, ni código decompilado, ni arte de ningún juego. Los datos de consolas y direcciones de red son locales y no se publican.
> Documentation and **generic** tools only: no game data, decompiled code or game art. Console/network details are kept local.

**Cómo usarlo con Claude / How to use it with Claude:** *"Lee `conocimiento/00_INDICE.md` y las guías que apliquen antes de empezar."* / *"Read `conocimiento/00_INDICE.md` and the guides that apply before starting."*

## Documentos / Documents
'''
OUTRO = '''
### herramientas/ y recursos/

| Ruta | Contenido |
|---|---|
| `herramientas/vita/` | `deploy_port.sh`, `vita_pasos.sh`, `vita_reserva.sh`, `setup_wsl_agent.sh`, `bootstrap_noninteractive.py`, `mkpak2.py`, `modmgr.h`, `make_controls_ftlvita.py` (plantilla del mapa de controles) |
| `herramientas/flash/` | Traductor AS3 → C++17 (`as3cpp`), runtime, extractor de fuentes |
| `herramientas/convertidor/` | Convertidor de doble clic de ejemplo (`CONVERTIR.bat`) |
| `herramientas/sincronizar_repo.py` | Sincroniza la carpeta local con este repositorio sumando los cambios de todos los PC (nunca borra ni pisa) |
| `recursos/fuentes/` | 15 fuentes con licencia SIL OFL 1.1 para el menú MODS, con sus licencias |

## Licencias / Licenses
Las fuentes de `recursos/fuentes/` conservan su licencia OFL (ver `LICENCIAS.md`). El resto es documentación y scripts de uso libre; los programas de terceros (VitaSDK, vitaGL, JPEXS, UTMT, stb…) tienen sus propias licencias.
'''


def run(*a, cwd=None):
    return subprocess.run(a, cwd=cwd, check=True, capture_output=True, text=True).stdout


def head(p):
    for l in open(p, encoding='utf-8'):
        if l.startswith('# '):
            return l[2:].strip()
    return os.path.basename(p)


import hashlib
AUTO = '--auto' in sys.argv
STAMP = os.path.join(SRC, '.ultimo_sync')


def tree_hash():
    h = hashlib.sha256()
    for root, dirs, files in os.walk(SRC):
        dirs.sort()
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in sorted(files):
            if SKIP_FILES.match(f) and (root == SRC or f in ('.ultimo_sync', 'sync_error.log')):
                continue
            h.update(os.path.relpath(os.path.join(root, f), SRC).encode())
            h.update(open(os.path.join(root, f), 'rb').read())
    return h.hexdigest()


if AUTO:
    cur = tree_hash()
    if os.path.exists(STAMP) and open(STAMP).read().strip() == cur:
        sys.exit(0)  # nada nuevo desde la última sincronización

if not os.path.isdir(os.path.join(DST, '.git')):
    run('gh', 'repo', 'clone', REPO, DST, '--', '-c', 'core.autocrlf=false')
    login = run('gh', 'api', 'user', '--jq', '.login + " " + (.id|tostring)').split()
    run('git', 'config', 'user.name', login[0], cwd=DST)
    run('git', 'config', 'user.email', f'{login[1]}+{login[0]}@users.noreply.github.com', cwd=DST)
# una sola sincronización a la vez: varias sesiones terminan turnos al mismo tiempo
import atexit, time
CERROJO = os.path.join(DST, '.git', 'sincronizando')
for _ in range(60):
    try:
        os.mkdir(CERROJO)
        break
    except FileExistsError:
        try:
            if time.time() - os.path.getmtime(CERROJO) > 300:
                os.rmdir(CERROJO)   # quedó de una que se cortó
                continue
        except OSError:
            continue
        time.sleep(0.5)
else:
    print('Otra sincronización en marcha: se deja para la próxima.')
    sys.exit(0)
atexit.register(lambda: os.path.isdir(CERROJO) and os.rmdir(CERROJO))
run('git', 'pull', '--ff-only', cwd=DST)
if '--borrar' in sys.argv:
    quitar = sys.argv[sys.argv.index('--borrar') + 1].replace('\\', '/')
    for d in (SRC, DST):
        p = os.path.abspath(os.path.join(d, quitar))
        if p.startswith(os.path.abspath(d) + os.sep) and os.path.isfile(p):
            os.remove(p)
# 1. sumar los cambios de los dos lados (nunca borrar ni pisar el trabajo de otro PC)
#    base = estado del repositorio en la última sincronización de este PC (.ultimo_sync_commit); si no hay, el último
#    commit "Sync from local". Por archivo: solo cambió local -> se sube; solo cambió el repo -> se baja a local;
#    cambiaron los dos -> git merge-file (si choca en código: se deja la del repo y SRC/<archivo>.conflicto para revisar);
#    está en el repo y no en local -> se baja (no se borra nunca, salvo --borrar). En los .md, si chocan, quedan las dos versiones.
NP = '(archivo local, no publicado)'


def publico(s):
    s = re.sub(r'\[([^\]]*)\]\((?:\.\./)?LOCAL_(?:ESTE_PC|VITAS)\.md\)', r'\1 ' + NP, s)
    s = re.sub(r'(?:\.\./)?LOCAL_(?:ESTE_PC|VITAS)\.md', NP, s)
    return s.replace(NP + ' ' + NP, NP).replace('Datos propios de este PC (consolas, direcciones): ', '').replace(' — **no publicar**.', '.')


TEXTO = ('.md', '.sh', '.py', '.h', '.c', '.txt', '.json', '.tsv', '.bat', '.example', '.gitignore', '.gitattributes')


def lf(rel, b):
    """el repositorio guarda los textos con LF; una carpeta de Windows puede tenerlos con CRLF: se comparan en LF"""
    return b.replace(b'\r\n', b'\n') if b is not None and rel.endswith(TEXTO) else b


def leer_local(rel):
    p = os.path.join(SRC, rel)
    if not os.path.isfile(p):
        return None
    b = lf(rel, open(p, 'rb').read())
    if rel.endswith(('.md', '.sh')):
        try:
            b = publico(b.decode('utf-8')).encode('utf-8')
        except UnicodeDecodeError:
            pass
    return b


def a_local(rel, b):
    """escribe en la carpeta local un texto del repositorio, conservando las líneas con enlaces privados y el fin de línea"""
    p = os.path.join(SRC, rel)
    v = leer(p)
    if v is not None and rel.endswith(('.md', '.sh')):
        crlf, t = b'\r\n' in v, lf(rel, v).decode('utf-8')
        priv = {publico(x): x for x in t.split('\n') if publico(x) != x}
        b = '\n'.join(priv.get(x, x) for x in b.decode('utf-8').split('\n')).encode('utf-8')
        if crlf:
            b = b.replace(b'\n', b'\r\n')
    escribir(p, b)


def leer(path):
    return open(path, 'rb').read() if os.path.isfile(path) else None


def escribir(path, b):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'wb').write(b)


BASEF = os.path.join(SRC, '.ultimo_sync_commit')
base = open(BASEF).read().strip() if os.path.exists(BASEF) else ''
if not base:
    base = run('git', 'log', '-1', '--format=%H', '--grep=Sync from local', cwd=DST).strip()


def en_base(rel):
    if not base:
        return None
    r = subprocess.run(['git', 'show', f'{base}:{rel}'], cwd=DST, capture_output=True)
    return r.stdout if r.returncode == 0 else None


locales = set()
for root, dirs, files in os.walk(SRC):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if (SKIP_FILES.match(f) and root == SRC) or f.endswith('.conflicto'):
            continue
        locales.add(os.path.relpath(os.path.join(root, f), SRC).replace('\\', '/'))
remotos = set(run('git', 'ls-files', cwd=DST).split('\n')) - {''}
informe = []
for rel in sorted((locales | remotos) - {'README.md'}):
    L, R, B = leer_local(rel), lf(rel, leer(os.path.join(DST, rel))), lf(rel, en_base(rel))
    if L == R:
        continue
    if R is None:                                   # nuevo en local (o borrado en el repo: se vuelve a poner)
        escribir(os.path.join(DST, rel), L)
        informe.append(('sube' if B is None else 'repone', rel))
    elif L is None:                                 # solo en el repo: se baja (otro PC lo añadió)
        escribir(os.path.join(SRC, rel), R)
        informe.append(('baja', rel))
    elif os.path.exists(os.path.join(SRC, rel + '.conflicto')):
        informe.append(('PENDIENTE: arreglar el local y borrar el .conflicto', rel))
    elif B == R:                                    # solo cambió en local
        escribir(os.path.join(DST, rel), L)
        informe.append(('sube', rel))
    elif B == L:
        a_local(rel, R)                             # solo cambió en el repo
        informe.append(('baja', rel))
    else:                                           # cambió en los dos: mezcla a tres bandas
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            pl, pb, pr = (os.path.join(td, n) for n in ('local', 'base', 'repo'))
            escribir(pl, L); escribir(pb, B or b''); escribir(pr, R)
            m = subprocess.run(['git', 'merge-file', '-p', *(['--union'] if rel.endswith('.md') else []), '-L', 'local', '-L', 'base', '-L', 'repo', pl, pb, pr],
                               capture_output=True)
        if m.returncode == 0:
            escribir(os.path.join(DST, rel), m.stdout)
            a_local(rel, m.stdout)
            informe.append(('mezcla', rel))
        else:
            escribir(os.path.join(SRC, rel + '.conflicto'), m.stdout)
            informe.append(('CONFLICTO: se deja la del repo, ver .conflicto', rel))
for a, r in informe:
    print(f'  {a}: {r}')
# 2. README: se respeta el del repositorio y solo se añaden los documentos que aún no enlaza
os.chdir(DST)
docs = [p for p in ('HERRAMIENTAS.md', 'ENTORNO.md', 'HARDWARE_VITA.md') if os.path.exists(p)]
docs += sorted(glob.glob('conocimiento/*.md')) + sorted(glob.glob('guias/*.md'))
if os.path.exists('README.md'):
    rd = open('README.md', encoding='utf-8').read()
    nuevos = [p.replace('\\', '/') for p in docs if p.replace('\\', '/') not in rd]
    if nuevos:
        rd = rd.rstrip('\n') + '\n\n### Nuevos / New\n\n| Archivo | Contenido |\n|---|---|\n' + ''.join(
            f'| [{p}]({p}) | {DESC.get(p, head(p))} |\n' for p in nuevos)
        open('README.md', 'w', encoding='utf-8', newline='\n').write(rd)
else:
    secs = [('Raíz / Root', docs[:3]), ('conocimiento/', sorted(glob.glob('conocimiento/*.md'))),
            ('guias/', sorted(glob.glob('guias/*.md')))]
    out = [INTRO]
    for t2, fl in secs:
        out.append(f'\n### {t2}\n\n| Archivo | Contenido |\n|---|---|\n')
        for p in fl:
            p = p.replace('\\', '/')
            out.append(f'| [{p}]({p}) | {DESC.get(p, head(p))} |\n')
    out.append(OUTRO)
    open('README.md', 'w', encoding='utf-8', newline='\n').write(''.join(out))
# 4. comprobación de datos privados
bad = []
for p in glob.glob('**/*', recursive=True):
    p = p.replace('\\', '/')
    if p.startswith('recursos/fuentes/'):  # avisos de copyright de los autores de las fuentes (públicos)
        continue
    if os.path.isfile(p) and p.endswith(('.md', '.sh', '.py', '.h', '.bat', '.txt')) and p != 'herramientas/sincronizar_repo.py':
        s = open(p, encoding='utf-8', errors='ignore').read()
        for pat in SENSITIVE:
            m = re.search(pat, s)
            if m:
                bad.append((p, m.group(0)))
if bad:
    msg = 'PARADO: posibles datos privados:\n' + ''.join(f'   {a} {b}\n' for a, b in bad)
    print(msg)
    if AUTO:  # no bloquear a Claude: se anota y se sigue
        open(os.path.join(SRC, 'sync_error.log'), 'w', encoding='utf-8').write(msg)
        sys.exit(0)
    sys.exit(1)
st = run('git', 'status', '--short')
print(st or 'Sin cambios: el repositorio ya está al día.')
if ('--push' in sys.argv or AUTO) and st:
    run('git', 'add', '-A')
    run('git', 'commit', '-m', 'Sync from local _VitaComun', '-m', 'Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>')
    print(run('git', 'push').strip() or 'Subido.')
open(BASEF, 'w').write(run('git', 'rev-parse', 'HEAD', cwd=DST).strip()) if ('--push' in sys.argv or AUTO or not st) else None
if AUTO:
    open(STAMP, 'w').write(cur)
    if os.path.exists(os.path.join(SRC, 'sync_error.log')):
        os.remove(os.path.join(SRC, 'sync_error.log'))
