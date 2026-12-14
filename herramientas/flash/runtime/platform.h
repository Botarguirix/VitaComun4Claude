// platform.h — capa de plataforma del runtime: ruta de datos, lectura de archivos, hora y log.
// PC y Vita comparten esta interfaz; cada backend fija la ruta de datos al arrancar.
#pragma once
#include <chrono>
#include <cstdarg>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

namespace platform {

// Carpeta que contiene `data/`, `img/`, `OST/` y los mods:  PC = carpeta de Steam; Vita = ux0:data/neoscavvita/
inline std::string& dataRoot() { static std::string r = "./"; return r; }
inline void setDataRoot(std::string r) { if (!r.empty() && r.back() != '/' && r.back() != '\\') r += '/'; dataRoot() = std::move(r); }

inline std::string resolve(const std::string& rel) {
    if (rel.size() > 1 && (rel[1] == ':' || rel[0] == '/')) return rel;  // ya es absoluta (C:/..., ux0:..., /...)
    return dataRoot() + rel;
}
inline bool readFile(const std::string& rel, std::string& out) {
    std::ifstream f(resolve(rel), std::ios::binary);
    if (!f) return false;
    std::ostringstream ss; ss << f.rdbuf(); out = ss.str();
    return true;
}
inline bool fileExists(const std::string& rel) { std::ifstream f(resolve(rel), std::ios::binary); return (bool)f; }
inline bool writeFile(const std::string& rel, const std::string& data) {
    std::ofstream f(resolve(rel), std::ios::binary);
    if (!f) return false;
    f.write(data.data(), (std::streamsize)data.size());
    return (bool)f;
}

// "/_assets/189_nombre.bin" -> "assets/189.bin"  (el prefijo numerico es el id del recurso en el SWF)
inline std::string embedPath(const char* src) {
    std::string s = src ? src : "";
    size_t slash = s.rfind('/');
    std::string base = slash == std::string::npos ? s : s.substr(slash + 1);
    size_t us = base.find('_'), dot = base.rfind('.');
    if (us == std::string::npos || dot == std::string::npos) return "assets/" + base;
    return "assets/" + base.substr(0, us) + base.substr(dot);
}

inline double nowMs() {
    static const auto t0 = std::chrono::steady_clock::now();
    return (double)std::chrono::duration_cast<std::chrono::microseconds>(std::chrono::steady_clock::now() - t0).count() / 1000.0;
}

// Log con la etiqueta de cuello de botella del proyecto: [CPU-bound], [GPU-bound], [VMEM-bound], [RAM-bound], [bandwidth-bound]
// o categorias normales ([datos], [mods], [arranque]...). En la Vita se redirige a port.log.
inline void log(const char* tag, const char* fmt, ...) __attribute__((format(printf, 2, 3)));
inline void log(const char* tag, const char* fmt, ...) {
    char buf[1024];
    va_list ap;
    va_start(ap, fmt);
    std::vsnprintf(buf, sizeof buf, fmt, ap);
    va_end(ap);
    std::printf("%s %s\n", tag, buf);
    std::fflush(stdout);
}

}  // namespace platform
