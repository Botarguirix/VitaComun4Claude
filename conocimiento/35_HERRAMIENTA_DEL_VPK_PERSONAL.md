# 35 · Cada port sube su herramienta para hacer el VPK personal

Regla del usuario (28-12-2026), **para todos los ports.** El repositorio lleva un programa con el que cada persona hace su VPK personal desde su copia del juego. Completa [30](30_QUE_LLEVA_CADA_RELEASE.md).

## Qué hace la herramienta
1. Comprueba la versión del juego por SHA-256 y se detiene si no es la admitida.
2. Convierte los datos originales en el PC de esa persona.
3. Compila y deja el VPK en una carpeta que git ignora (`build/personal/`).
4. Admite las imágenes propias para la LiveArea.
5. **Dice claramente qué lleva el VPK** (por ejemplo, si entraron los atajos nativos o no).

## Qué se sube y qué no
| Se sube | No se sube |
|---|---|
| El programa, el conversor y sus instrucciones | Datos, arte, sonido y textos del juego |
| | Código del juego o traducido de él (atajos nativos, tablas sacadas de sus gráficos) |
| | El VPK personal |

Si el VPK personal usa atajos que reescriben código del juego, la herramienta los recoge de una carpeta ignorada cuando existen y, si no, compila como el público y lo avisa. No prometer en el README el rendimiento del personal a quien no los tiene.

## Antes de subir
- [ ] Ejecutarla entera una vez y ver que sale el VPK.
- [ ] `git status` y `git ls-files`: no entra nada del juego.
- [ ] Anotarlo en el ROADMAP, con lo que no se haya probado.

## Ejemplo
[DeadEstateVita](https://github.com/Botarguirix/DeadEstateVita): `python tools/vpk_personal.py "<carpeta del juego>"`. 🖥️ Ejecutada en PC con los atajos presentes; ese VPK no se ha probado en una Vita.
