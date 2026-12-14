#!/bin/bash
# Maneja la Vita con vita-agent: pulsaciones, esperas y capturas en una sola orden.
#   vita_pasos.sh <carpeta_proyecto> paso...
#   paso = UP DOWN LEFT RIGHT CROSS CIRCLE START SELECT L R (usa tools/vita_input/tap_X.json)
#          HOLD (hold_CROSS.json) · wN (esperar N s; en la IA, lanzar en segundo plano si es largo) · cap:NOMBRE
# El proyecto necesita tools/va.sh y tools/local.env apuntando a la consola correcta (ver conocimiento/07).
# Las capturas quedan en <proyecto>/build/capturas/. Comprobar antes la IP con: tools/va.sh system snapshot
PROJ="$1"; shift
[ -x "$PROJ/tools/va.sh" ] || [ -f "$PROJ/tools/va.sh" ] || { echo "no encuentro $PROJ/tools/va.sh"; exit 1; }
cd "$PROJ" || exit 1
p=$(pwd -W 2>/dev/null || pwd); d=${p:0:1}; W="/mnt/${d,,}${p:2}"   # el agente exige rutas absolutas de WSL
mkdir -p build/capturas
run() { MSYS_NO_PATHCONV=1 timeout 90 bash tools/va.sh "$@" </dev/null | grep -o '"status":"[a-z_]*"' | head -1; }
for s in "$@"; do
  case "$s" in
    w*) sleep "${s#w}" ;;
    cap:*) run screen capture --output "$W/build/capturas/${s#cap:}.jpg" ;;
    HOLD) run input submit "$W/tools/vita_input/hold_CROSS.json"; sleep 2 ;;
    *) run input submit "$W/tools/vita_input/tap_$s.json"; sleep 1 ;;
  esac
done
