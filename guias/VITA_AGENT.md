# vita-agent: instalación y uso (controlar la Vita desde el PC)

Con [vita-agent-use](https://github.com/shoui520/vita-agent-use) (probado con el commit `ae140b9`) la IA captura la pantalla, instala y lanza apps, pulsa botones, copia archivos y lee registros de una PS Vita 3.65 sin que el usuario la toque.

> **¿Ya está montado en este PC?** Casi siempre sí: no reinstales. Mira (archivo local, no publicado) (qué consola está libre y qué lanzador usar) y salta a «Uso diario».
> ```powershell
> wsl.exe -e bash -c 'ls -d ~/vita-agent-use ~/va-venv ~/wsl-agent*.sh ~/vita-agent-config*'
> ```
> El aviso `Failed to start the systemd user session` no impide nada.

## Instalación

### 1. En el PC (una vez)
El cliente es Python y usa `fcntl`: **va en WSL/Ubuntu, no en Windows nativo**.
```bash
# dentro de WSL
git clone https://github.com/shoui520/vita-agent-use ~/vita-agent-use
python3 -m venv ~/va-venv
~/va-venv/bin/pip install cryptography
```
Si WSL no existe: `wsl --install -d Ubuntu` en PowerShell como administrador (instala software: pedir permiso al usuario).

### 2. En la Vita (una vez por consola; lo hace el usuario)
Compilar el plugin (`cmake -S . -B build && cmake --build build`, problemas conocidos en [../ENTORNO.md](../ENTORNO.md)) y copiar `vita_agent_kernel.skprx`, `vita_agent_loader.suprx` y `vita_agent_shell.suprx` a `ur0:tai/`. En `ur0:tai/config.txt` (copia de seguridad antes; **la IA no lo toca sin permiso**):
```
*KERNEL
ur0:tai/vita_agent_kernel.skprx

*main
ur0:tai/vita_agent_loader.suprx
```
El `shell` no se lista: lo arranca el loader. Reiniciar. Recomendados: NoSleep y NoLockScreen. Incompatible: Vitacompanion.

### 3. Emparejar (una vez por pareja PC–consola)
Una configuración y un lanzador **por consola**; nunca reescribir los de otra.

| Paso | Quién |
|---|---|
| 1. VitaShell → SELECT (FTP, puerto 1337), consola en la misma red | Usuario |
| 2. En `~/vita-agent-use`: `~/va-venv/bin/python bootstrap_noninteractive.py <ip> ~/vita-agent-config-<proyecto> Claude` (script en [../herramientas/vita/](../herramientas/vita/bootstrap_noninteractive.py); solo lee `config.txt`) | IA |
| 3. Cerrar VitaShell, consola despierta | Usuario |
| 4. `session pair`, comparar la huella y pulsar **OK** | IA + usuario |
| 5. `system snapshot` | IA |

Lanzador `~/wsl-agent-<proyecto>.sh` (con `chmod +x`):
```bash
#!/usr/bin/env bash
export VITA_AGENT_CONFIG_DIR="$HOME/vita-agent-config-<proyecto>"
cd ~/vita-agent-use && exec ~/va-venv/bin/python client/vita_agent.py "$@"
```

## Uso diario
Antes: **reservar la consola** (`vita_reserva.sh tomar <n> "Proyecto" "motivo"`) y soltarla al terminar; las consolas van por turnos, ver [TURNOS_DE_VITAS.md](TURNOS_DE_VITAS.md).

Desde Git Bash en Windows (`MSYS_NO_PATHCONV=1` evita que se rompan las rutas `/mnt/...`; usar siempre rutas absolutas):
```bash
export MSYS_NO_PATHCONV=1
A='~/wsl-agent-<proyecto>.sh'
wsl.exe -e bash -lc "$A system snapshot"        # ¿es la consola correcta? ¿foreground libre?
wsl.exe -e bash -lc "$A fs mkdir --yes ux0:data/miport"
wsl.exe -e bash -lc "$A fs upload --yes /mnt/d/ruta/juego.vpk ux0:data/miport/juego-v2.vpk"
wsl.exe -e bash -lc "$A app install --yes ux0:data/miport/juego-v2.vpk --timeout 180"
wsl.exe -e bash -lc "$A app launch TITLEID"
wsl.exe -e bash -lc "$A screen capture --output /mnt/d/ruta/captura.jpg"
wsl.exe -e bash -lc "$A app close TITLEID"
wsl.exe -e bash -lc "$A fs download ux0:data/miport/log.txt /mnt/d/ruta/log.txt"
```
Entradas: `input submit`, `touch`, `macro` (ver `--help` de cada orden y [../conocimiento/07_VITA_AGENT_RAPIDO.md](../conocimiento/07_VITA_AGENT_RAPIDO.md)).

## Cosas que cuestan tiempo si no se saben
- **Un solo cliente a la vez** por consola: no lanzar una segunda orden mientras corre una subida.
- Archivos grandes: 1 GB por Wi-Fi tardó más de 10 minutos; lanzarlo en segundo plano. `--skip-hash` acelera (solo comprueba tamaño).
- `system snapshot` primero: si `foreground` es otra app, puede estar el usuario jugando: no instalar ni cerrar.
- Subir con **nombre nuevo** en vez de sobrescribir; no usar `fs trash` en rutas que se reutilizan.
- Ocultar IMEI y MAC al mostrar la salida del snapshot. No publicar IPs.
- PS + SELECT en la consola detiene el agente.
