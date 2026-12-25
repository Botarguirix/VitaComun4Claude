"""Sincroniza D:\\Proyectos\\_VitaComun con el repositorio público VitaComun4Claude.

Uso:  python herramientas/sincronizar_repo.py            (prepara y muestra los cambios, NO sube nada)
      python herramientas/sincronizar_repo.py --push     (además hace commit y push)

      python herramientas/sincronizar_repo.py --auto     (para el gancho de Claude Code: solo actúa si algo cambió desde la última vez, y sube)

Qué hace: copia _VitaComun a un clon local, SIN los archivos privados (LOCAL_*.md, reservas_local/),
cambia los enlaces a ellos, regenera README.md (índice de todos los MD) y se detiene si encuentra
direcciones IP privadas, correos o el nombre de usuario de Windows. El repositorio es público.
Sync of the private-free copy of _VitaComun to the public GitHub repo; --push commits and pushes.
"""
import glob, os, re, shutil, subprocess, sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.environ.get('VC4_CLON', os.path.join(os.path.dirname(SRC), 'VitaComun4Claude'))
REPO = 'Botarguirix/VitaComun4Claude'
SKIP_FILES = re.compile(r'^(LOCAL_.*\.md|\.ultimo_sync|sync_error\.log)$')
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
| `herramientas/release/zip_otra_vita.py` | Zip personal con todo para jugar en otra Vita (regla en `conocimiento/25`) |
| `herramientas/convertidor/` | Convertidor de doble clic de ejemplo (`CONVERTIR.bat`) |
| `herramientas/sincronizar_repo.py` | Este mismo repositorio se genera con él desde la carpeta local |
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
run('git', 'pull', '--ff-only', cwd=DST)
# 1. copiar (sin lo privado) y borrar lo que ya no existe en el origen
keep = set()
for root, dirs, files in os.walk(SRC):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        if SKIP_FILES.match(f) and root == SRC:
            continue
        rel = os.path.relpath(os.path.join(root, f), SRC)
        keep.add(rel)
        os.makedirs(os.path.dirname(os.path.join(DST, rel)) or DST, exist_ok=True)
        shutil.copyfile(os.path.join(root, f), os.path.join(DST, rel))
keep.add('README.md')
for root, dirs, files in os.walk(DST):
    dirs[:] = [d for d in dirs if d != '.git']
    for f in files:
        rel = os.path.relpath(os.path.join(root, f), DST)
        if rel not in keep:
            os.remove(os.path.join(DST, rel))
# 2. enlaces a archivos privados
for p in glob.glob(os.path.join(DST, '**', '*.*'), recursive=True):
    if not p.endswith(('.md', '.sh')):
        continue
    s = o = open(p, encoding='utf-8').read()
    s = re.sub(r'\[([^\]]*)\]\((?:\.\./)?LOCAL_(?:ESTE_PC|VITAS)\.md\)', r'\1 (archivo local, no publicado)', s)
    s = re.sub(r'(?:\.\./)?LOCAL_(?:ESTE_PC|VITAS)\.md', '(archivo local, no publicado)', s)
    NP = '(archivo local, no publicado)'
    s = s.replace(NP + ' ' + NP, NP).replace('Datos propios de este PC (consolas, direcciones): ', '').replace(' — **no publicar**.', '.')
    if s != o:
        open(p, 'w', encoding='utf-8', newline='').write(s)
# 3. README (índice de todos los MD)
os.chdir(DST)
secs = [('Raíz / Root', [p for p in ('HERRAMIENTAS.md', 'ENTORNO.md', 'HARDWARE_VITA.md') if os.path.exists(p)]),
        ('conocimiento/', sorted(glob.glob('conocimiento/*.md'))), ('guias/', sorted(glob.glob('guias/*.md')))]
out = [INTRO]
for t, fl in secs:
    out.append(f'\n### {t}\n\n| Archivo | Contenido |\n|---|---|\n')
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
if AUTO:
    open(STAMP, 'w').write(cur)
    if os.path.exists(os.path.join(SRC, 'sync_error.log')):
        os.remove(os.path.join(SRC, 'sync_error.log'))
