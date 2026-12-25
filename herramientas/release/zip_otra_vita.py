#!/usr/bin/env python3
"""Zip para jugar en otra Vita: el VPK de la release y todos los datos que necesita, con sus instrucciones.

Ejemplo (desde la carpeta del port):
  python -I ../_VitaComun/herramientas/release/zip_otra_vita.py --juego "Dead Estate" --version 0.2.4-alpha \\
      --vpk build/rel024/devita.vpk --datos build/datos=ux0:data/deadestate/datos --datos build/videos=ux0:data/deadestate/videos \\
      --prueba ux0:data/deadestate/datos/game.dat --nota "Menu MODS: L + R + SELECT." --salida build/zip_vita

USO PERSONAL: lleva datos del juego. Nunca se sube a GitHub ni se adjunta a la release. Por eso se niega a escribir dentro de un
repositorio en una ruta que git no ignore. Deja fuera partidas, registros y volcados, y al final vuelve a leer el zip y lo compara todo.
Personal-use zip (release VPK + game data) to install a port on another Vita. Never publish it.
"""
import argparse, fnmatch, hashlib, os, re, subprocess, sys, zipfile

FUERA = ['*.log', 'psp2core-*', '*.psp2dmp', 'guion.txt', '*.bak', '*.tmp', 'Thumbs.db', '.DS_Store', '.git', '__pycache__', 'save', 'saves', 'savedata']
YA = ('.png', '.jpg', '.ogg', '.mp3', '.mp4', '.zip', '.vpk', '.pak', '.gz')   # ya comprimidos: se guardan tal cual


def sha(f):
    h = hashlib.sha256()
    for b in iter(lambda: f.read(1 << 20), b''):
        h.update(b)
    return h.hexdigest()


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--juego', required=True); a.add_argument('--version', required=True); a.add_argument('--vpk', required=True)
    a.add_argument('--datos', action='append', default=[], metavar='LOCAL=ux0:RUTA', help='carpeta o archivo y su sitio en la Vita (repetible)')
    a.add_argument('--prueba', action='append', default=[], metavar='ux0:RUTA', help='archivo que tiene que ir en el zip; si falta, error')
    a.add_argument('--requisito', action='append', default=[]); a.add_argument('--nota', action='append', default=[])
    a.add_argument('--fuera', action='append', default=[], help='otro patron que dejar fuera'); a.add_argument('--salida', default='build/zip_vita')
    o = a.parse_args()
    base = re.sub(r'[^A-Za-z0-9]+', '', o.juego) + 'Vita-' + o.version
    os.makedirs(o.salida, exist_ok=True); dst = os.path.join(o.salida, base + '-otra-vita.zip')
    if subprocess.run(['git', 'rev-parse', '--git-dir'], cwd=o.salida, capture_output=True).returncode == 0 and \
            subprocess.run(['git', 'check-ignore', '-q', os.path.abspath(dst)], cwd=o.salida).returncode != 0:
        sys.exit(f'PARADO: git no ignora {dst} y el zip lleva datos del juego. Usa una carpeta ignorada (build/).')
    fuera = [p.lower() for p in FUERA + o.fuera]; quita = lambda n: any(fnmatch.fnmatch(n.lower(), p) for p in fuera)
    lista, saltados = [(o.vpk, os.path.basename(o.vpk))], []
    for d in o.datos:
        loc, _, ux = d.rpartition('=ux0:')
        if not loc or not ux or '..' in ux.split('/'): sys.exit('--datos va como LOCAL=ux0:RUTA: ' + d)
        if os.path.isfile(loc): lista.append((loc, 'ux0/' + ux)); continue
        if not os.path.isdir(loc): sys.exit('no existe ' + loc)
        for r, ds, fs in os.walk(loc):
            saltados += [os.path.join(r, x) for x in ds + fs if quita(x)]; ds[:] = sorted(x for x in ds if not quita(x))
            lista += [(os.path.join(r, f), 'ux0/' + ux.strip('/') + '/' + os.path.relpath(os.path.join(r, f), loc).replace(os.sep, '/')) for f in sorted(fs) if not quita(f)]
    nombres = {n for _, n in lista}
    if len(nombres) != len(lista): sys.exit('PARADO: dos archivos van al mismo sitio')
    for p in o.prueba:
        if 'ux0/' + p.replace('ux0:', '', 1) not in nombres: sys.exit('PARADO: falta en el zip ' + p)
    mb = sum(os.path.getsize(l) for l, _ in lista) / 1048576
    with open(o.vpk, 'rb') as f: hv = sha(f)
    req = ['HENkaku o Enso', 'VitaShell'] + o.requisito
    txt = f"""{o.juego} PSVITA v{o.version} - instalar en otra Vita
USO PERSONAL: lleva datos de tu copia del juego. No lo compartas ni lo subas a ningun sitio.

Hace falta: {', '.join(req)}.
Espacio en ux0: unos {mb * 1.1:.0f} MB.

1. En la Vita, abre VitaShell y conecta por USB (SELECT) o FTP.
2. Copia lo que hay dentro de la carpeta "ux0" a la raiz de ux0:, juntando carpetas.
   No borres nada de lo que ya tenga la Vita.
"""
    if o.prueba: txt += '   Tiene que quedar: ' + ', '.join(o.prueba) + '\n'
    txt += f"""3. Copia {os.path.basename(o.vpk)} a la Vita e instalalo con VitaShell.
4. Abre el juego. El primer arranque puede tardar mas.

""" + ''.join(n + '\n' for n in o.nota) + f'\nSHA-256 de {os.path.basename(o.vpk)}: {hv}\n'
    tmp = dst + '.parte'; h = {}
    with zipfile.ZipFile(tmp, 'w', allowZip64=True) as z:
        z.writestr(base + '/LEEME.txt', txt.replace('\n', '\r\n').encode('utf-8'), zipfile.ZIP_DEFLATED)
        for l, n in lista:
            z.write(l, base + '/' + n, zipfile.ZIP_STORED if l.lower().endswith(YA) else zipfile.ZIP_DEFLATED, 1)
    with zipfile.ZipFile(tmp) as z:   # se vuelve a leer entero y se compara con el original
        if len(z.namelist()) != len(lista) + 1: sys.exit('PARADO: el zip no tiene todos los archivos')
        for l, n in lista:
            with open(l, 'rb') as f, z.open(base + '/' + n) as g:
                if sha(f) != sha(g): sys.exit('PARADO: distinto del original: ' + n)
    os.replace(tmp, dst)
    if saltados: print('Fuera del zip:', ', '.join(saltados[:20]))
    print(f'{dst}\n{len(lista)} archivos + LEEME, {os.path.getsize(dst) / 1048576:.0f} MB, comprobado contra los originales\nVPK {hv}')


if __name__ == '__main__':
    main()
