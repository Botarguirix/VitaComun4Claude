// Pantalla de carga comun de los ports: imagen de fondo, texto del paso, barra y version del juego original.
// Se compone en memoria (RGBA, 960x544) y no depende del motor: en la Vita se sube como una textura y en el PC se puede guardar.
#pragma once
#include <cstdint>
#include <string>
#include <vector>

namespace carga {

constexpr int W = 960, H = 544;
struct Estado {
    std::string titulo;       // que se esta haciendo
    std::string paso;         // paso actual ("" = nada)
    std::string aviso;        // segunda linea, mas apagada ("" = nada)
    std::string version;      // version del juego original, siempre visible ("" = nada)
    float fraccion = -1;      // 0..1; negativa = sin barra
};
// fondo: PNG de 960x544 (sin el, un degradado liso). letra: .ttf. false si no hay letra (se vera sin texto).
bool abrir(const std::string& fondo, const std::string& letra);
void pinta(const Estado& e, std::vector<uint8_t>& rgba);
void cerrar();                // devuelve la memoria

} // namespace carga
