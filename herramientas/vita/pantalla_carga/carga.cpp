#include "carga.h"
#include "stb_image.h"
#include "stb_truetype.h"
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstring>

namespace carga {

static std::vector<uint8_t> gFondo, gTtf; static stbtt_fontinfo gInfo; static bool gHayLetra = false;

static std::vector<uint8_t> lee(const std::string& p) {   // entero y de una vez: en la Vita las lecturas pequenas son lentas
    std::vector<uint8_t> v; FILE* f = std::fopen(p.c_str(), "rb"); if (!f) return v;
    std::setvbuf(f, nullptr, _IOFBF, 64 * 1024);
    std::fseek(f, 0, SEEK_END); const long n = std::ftell(f); std::fseek(f, 0, SEEK_SET);
    v.resize(n > 0 ? (size_t)n : 0); if (n > 0 && std::fread(v.data(), 1, (size_t)n, f) != (size_t)n) v.clear();
    std::fclose(f); return v;
}
bool abrir(const std::string& fondo, const std::string& letra) {
    cerrar();
    const std::vector<uint8_t> png = lee(fondo);
    int w = 0, h = 0, c = 0; unsigned char* px = png.empty() ? nullptr : stbi_load_from_memory(png.data(), (int)png.size(), &w, &h, &c, 4);
    if (px && w == W && h == H) gFondo.assign(px, px + (size_t)W * H * 4);
    if (px) stbi_image_free(px);
    if (gFondo.empty()) {   // sin imagen (VPK para compartir): degradado
        gFondo.resize((size_t)W * H * 4);
        for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { uint8_t* p = &gFondo[((size_t)y * W + x) * 4]; const int k = y * 40 / H; p[0] = (uint8_t)(18 + k / 3); p[1] = (uint8_t)(18 + k / 3); p[2] = (uint8_t)(40 + k); p[3] = 255; }
    }
    gTtf = lee(letra);
    int of = gTtf.empty() ? -1 : stbtt_GetFontOffsetForIndex(gTtf.data(), 0);
    return gHayLetra = of >= 0 && stbtt_InitFont(&gInfo, gTtf.data(), of);
}
void cerrar() { gHayLetra = false; std::vector<uint8_t>().swap(gFondo); std::vector<uint8_t>().swap(gTtf); }

static void punto(std::vector<uint8_t>& o, int x, int y, uint32_t rgb, int a) {
    if (x < 0 || y < 0 || x >= W || y >= H || a <= 0) return;
    uint8_t* p = &o[((size_t)y * W + x) * 4]; const int c[3] = {(int)(rgb >> 16 & 255), (int)(rgb >> 8 & 255), (int)(rgb & 255)};
    for (int k = 0; k < 3; k++) p[k] = (uint8_t)(p[k] + (c[k] - p[k]) * a / 255);
}
static void caja(std::vector<uint8_t>& o, int x0, int y0, int x1, int y1, uint32_t rgb, int a) {
    for (int y = y0; y < y1; y++) for (int x = x0; x < x1; x++) punto(o, x, y, rgb, a);
}
static std::vector<int> letras(const std::string& s) {   // UTF-8 -> codigos
    std::vector<int> v;
    for (size_t i = 0; i < s.size();) {
        const unsigned char c = (unsigned char)s[i]; int n = c < 0x80 ? 1 : c < 0xE0 ? 2 : c < 0xF0 ? 3 : 4, u = n == 1 ? c : c & (0xFF >> (n + 1));
        for (int k = 1; k < n && i + k < s.size(); k++) u = u << 6 | (s[i + k] & 0x3F);
        v.push_back(u); i += n;
    }
    return v;
}
static float ancho(const std::string& s, float px) {
    const float e = stbtt_ScaleForPixelHeight(&gInfo, px); float x = 0;
    for (int u : letras(s)) { int aw, l; stbtt_GetCodepointHMetrics(&gInfo, u, &aw, &l); x += aw * e; }
    return x;
}
// y = linea base; si no cabe en maxW se encoge
static void texto(std::vector<uint8_t>& o, float x, int y, const std::string& s, float px, uint32_t rgb, float maxW) {
    if (!gHayLetra || s.empty()) return;
    const float w0 = ancho(s, px); if (w0 > maxW) px *= maxW / w0;
    const float e = stbtt_ScaleForPixelHeight(&gInfo, px); std::vector<uint8_t> m;
    for (int u : letras(s)) {
        int aw, l, x0, y0, x1, y1; stbtt_GetCodepointHMetrics(&gInfo, u, &aw, &l); stbtt_GetCodepointBitmapBox(&gInfo, u, e, e, &x0, &y0, &x1, &y1);
        const int w = x1 - x0, h = y1 - y0;
        if (w > 0 && h > 0) {
            m.assign((size_t)w * h, 0); stbtt_MakeCodepointBitmap(&gInfo, m.data(), w, h, w, e, e, u);
            const int bx = (int)std::lround(x) + x0, by = y + y0;
            for (int j = 0; j < h; j++) for (int i = 0; i < w; i++) punto(o, bx + i + 2, by + j + 2, 0x05050F, m[(size_t)j * w + i] * 3 / 4);
            for (int j = 0; j < h; j++) for (int i = 0; i < w; i++) punto(o, bx + i, by + j, rgb, m[(size_t)j * w + i]);
        }
        x += aw * e;
    }
}

void pinta(const Estado& e, std::vector<uint8_t>& o) {
    o = gFondo; if (o.empty()) return;
    const int X = 60, A = 500;   // el texto va abajo a la izquierda: ahi la imagen debe quedar despejada
    texto(o, X, 330, e.titulo, 38, 0xFFFFFF, A);
    texto(o, X, 364, e.aviso, 25, 0xB9BEE6, A);
    if (e.fraccion >= 0) {
        const float f = std::min(1.f, e.fraccion); const int y = 412, n = (int)((A - 6) * f);
        texto(o, X, y - 12, e.paso, 25, 0xFFFFFF, A - 70);
        char b[8]; std::snprintf(b, sizeof b, "%d%%", (int)(f * 100)); if (gHayLetra) texto(o, X + A - ancho(b, 25), y - 12, b, 25, 0xFFFFFF, 70);
        caja(o, X, y, X + A, y + 16, 0xFFFFFF, 220); caja(o, X + 2, y + 2, X + A - 2, y + 14, 0x0B0B2A, 255);
        caja(o, X + 3, y + 3, X + 3 + n, y + 13, 0xE5317F, 255); caja(o, X + 3, y + 3, X + 3 + n, y + 6, 0xFF8DB8, 255);
    }
    texto(o, X, 500, e.version, 25, 0xF2D65C, A);
}

} // namespace carga
