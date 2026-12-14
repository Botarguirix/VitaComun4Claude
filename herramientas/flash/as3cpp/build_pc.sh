#!/usr/bin/env bash
# Compila TODAS las clases generadas a objetos (con cabecera precompilada) y las enlaza con un main de PC.
# Uso: tools/as3cpp/build_pc.sh <dir_gen> [jobs] [main.cpp]
# Salida: <dir_gen>/obj/*.o, <dir_gen>/neoscav_pc.exe   (el informe de simbolos sin resolver queda en <dir_gen>/link.log)
export PATH=/c/msys64/ucrt64/bin:$PATH
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
GEN="$(cd "${1:?falta dir_gen}" && pwd)"
JOBS="${2:-8}"
MAIN="${3:-$ROOT/port/pc/main_pc.cpp}"
FLAGS="-std=c++17 -O0 -g0 -w -DAS3_TRACE -I$ROOT/runtime -I$GEN"
mkdir -p "$GEN/obj"
cd "$GEN"
if [ ! -f all.h.gch ] || [ all.h -nt all.h.gch ] || [ "$ROOT/runtime/as3rt.h" -nt all.h.gch ] || [ "$ROOT/runtime/flash.h" -nt all.h.gch ]; then
  echo "== precompilando all.h"
  g++ $FLAGS -x c++-header all.h -o all.h.gch || exit 1
fi
echo "== compilando objetos"
ls *.cpp | xargs -P "$JOBS" -I{} sh -c "[ obj/{}.o -nt {} ] && [ obj/{}.o -nt all.h.gch ] || g++ $FLAGS -c {} -o obj/{}.o > obj/{}.log 2>&1 || echo FALLO {}"
echo "== main + enlace"
g++ $FLAGS -c "$MAIN" -o obj/main_pc.o || exit 1
g++ obj/*.o -lz -o neoscav_pc.exe > link.log 2>&1
tail -3 link.log
grep -c "undefined reference" link.log
ls -la neoscav_pc.exe 2>/dev/null
