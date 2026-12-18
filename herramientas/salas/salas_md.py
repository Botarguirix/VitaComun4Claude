#!/usr/bin/env python3
"""Genera y rellena docs/SALAS.md (una fila por sala) para cualquier port.

  crear    salas.txt SALAS.md --juego "Nombre" [--regex 'RE'] [--excluir 'RE']
           salas.txt: un nombre de archivo o de sala por línea (p. ej. `ls Data/*.arr`).
           --regex con dos grupos (X, Y) dibuja además el mapa en cuadrícula. Por defecto: (\\d+)-(\\d+)
           --excluir: nombres que existen pero no se recorren (van a la sección aparte).
  rellenar SALAS.md log1.txt [log2.txt ...]
           Lee líneas del recorrido con este formato (el de trucos.c de ESA, ver la guía):
             [recorrido] i/n sala NOMBRE: carga 77 ms, 59.9 fps, media 16.68 ms, peor 29.32 ms, 1 frames perdidos (>25 ms) [ok]
           y marca ✅ ([ok]), ⚠️ (cualquier otra etiqueta, p. ej. [CPU-bound]) o ❌ (línea "[recorrido] ... sala NOMBRE: FALLA ...").
           Si una sala sale en varios logs gana el último. La columna Notas no se toca.
Sin dependencias (python 3.8+).
"""
import argparse, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CAB = '| # | Sala | Estado | Carga | fps | Peor frame | Notas |'
SEP = '|---|---|---|---|---|---|---|'
LEY = 'Leyenda: ✅ visto en la Vita (carga y 60 fps) · ⚠️ carga pero baja de 60 fps · ❌ falla · ⬜ sin probar'
RE_MED = re.compile(r'\[recorrido\]\s+\d+/\d+\s+sala\s+(\S+?):\s+carga\s+(\d+)\s*ms,\s*([\d.]+)\s*fps.*?peor\s+([\d.]+)\s*ms.*?\[([^\]]+)\]')
RE_FALLA = re.compile(r'\[recorrido\].*?sala\s+(\S+?):\s+FALLA\s*(.*)')


def nombre(linea):
    n = linea.strip().replace('\\', '/').split('/')[-1]
    return re.sub(r'\.[A-Za-z0-9]+$', '', n)


def clave(n, rx):
    m = rx.fullmatch(n)
    if m and len(m.groups()) >= 2:
        return (0, int(m.group(1)), int(m.group(2)), n)
    return (1, 0, 0, n)


def crear(a):
    rx = re.compile(a.regex)
    ex = re.compile(a.excluir) if a.excluir else None
    todos = sorted({nombre(l) for l in open(a.lista, encoding='utf-8') if l.strip()}, key=lambda n: clave(n, rx))
    fuera = [n for n in todos if ex and ex.fullmatch(n)]
    salas = [n for n in todos if n not in fuera]
    o = ['# Salas de %s\n' % a.juego,
         'Listado generado de los datos del juego con `salas_md.py crear` (solo nombres; nada del juego entra al repositorio).',
         'Se rellena con `salas_md.py rellenar` tras cada recorrido; solo la columna Notas se escribe a mano.\n',
         'Cómo se carga una sala: <!-- completar -->\n', LEY + '\n']
    xy = [rx.fullmatch(n) for n in salas]
    if salas and all(m and len(m.groups()) >= 2 for m in xy):
        pts = {(int(m.group(1)), int(m.group(2))) for m in xy}
        W = max(x for x, _ in pts) + 1; H = max(y for _, y in pts) + 1
        o += ['## Mapa (%d salas en una cuadrícula de %d×%d)\n' % (len(salas), W, H), '```',
              '    ' + ''.join('%-3d' % x for x in range(W))]
        o += ['%3d ' % y + ''.join(' # ' if (x, y) in pts else ' · ' for x in range(W)) for y in range(H)]
        o += ['```\n']
    o += ['## Estado por sala\n', CAB, SEP]
    o += ['| %d | %s | ⬜ | | | | |' % (i + 1, n) for i, n in enumerate(salas)]
    o += ['\n## Salas que no se recorren (%d)\n' % len(fuera),
          '<!-- por qué: p. ej. ningún código del juego arma su nombre -->\n', ', '.join(fuera) or '(ninguna)',
          '\n## Salas especiales\n', '<!-- diálogos, jefes, secretos, teletransportes propios del juego -->']
    open(a.salida, 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
    print('%d salas, %d fuera -> %s' % (len(salas), len(fuera), a.salida))


def rellenar(a):
    res = {}
    for f in a.logs:
        for l in open(f, encoding='utf-8', errors='replace'):
            m = RE_MED.search(l)
            if m:
                n, carga, fps, peor, et = m.groups()
                est = '✅' if et.strip() == 'ok' else '⚠️'
                res[n] = (est, carga + ' ms', fps, peor + ' ms', None if est == '✅' else et.strip())
                continue
            m = RE_FALLA.search(l)
            if m:
                res[m.group(1)] = ('❌', '', '', '', m.group(2).strip() or 'falla')
    lineas = open(a.salas, encoding='utf-8').read().split('\n')
    hechas = 0
    for i, l in enumerate(lineas):
        c = [x.strip() for x in l.strip().strip('|').split('|')] if l.startswith('| ') else None
        if not c or len(c) < 7 or c[1] not in res:
            continue
        est, carga, fps, peor, etq = res[c[1]]
        notas = '|'.join(c[6:])
        if etq and etq not in notas:
            notas = (etq + ('; ' + notas if notas else ''))
        lineas[i] = '| %s | %s | %s | %s | %s | %s | %s |' % (c[0], c[1], est, carga, fps, peor, notas)
        hechas += 1
    open(a.salas, 'w', encoding='utf-8', newline='\n').write('\n'.join(lineas))
    cuenta = {e: sum(1 for v in res.values() if v[0] == e) for e in ('✅', '⚠️', '❌')}
    print('%d filas actualizadas (%s); en el log pero no en la tabla: %s' % (
        hechas, ' '.join('%s %d' % kv for kv in cuenta.items()),
        ', '.join(sorted(set(res) - {l.split('|')[2].strip() for l in lineas if l.startswith('| ') and l.count('|') >= 8})) or 'ninguna'))


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
s = p.add_subparsers(dest='orden', required=True)
c = s.add_parser('crear'); c.add_argument('lista'); c.add_argument('salida'); c.add_argument('--juego', required=True)
c.add_argument('--regex', default=r'(\d+)-(\d+)'); c.add_argument('--excluir')
r = s.add_parser('rellenar'); r.add_argument('salas'); r.add_argument('logs', nargs='+')
a = p.parse_args()
crear(a) if a.orden == 'crear' else rellenar(a)
