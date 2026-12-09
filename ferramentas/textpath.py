"""Converte texto em <path> SVG usando HarfBuzz (com kerning e eixos variáveis)."""
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

_cache = {}
def _font(path, variations):
    key = (path, tuple(sorted(variations.items())))
    if key not in _cache:
        face = hb.Face(hb.Blob.from_file_path(path))
        f = hb.Font(face)
        if variations:
            f.set_variations(variations)
        _cache[key] = (face, f)
    return _cache[key]

def shape(path, text, size, variations=None, tracking=0.0, features=None):
    """Retorna (d, largura, ascender, descender) em unidades do tamanho dado.
    Origem: x=0 na baseline y=0 (y cresce para baixo, como no SVG)."""
    face, font = _font(path, variations or {})
    s = size / face.upem
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, features or {"kern": True, "liga": True})
    out = SVGPathPen(None, ntos=lambda v: f"{v:.2f}".rstrip('0').rstrip('.'))
    x = 0.0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        tp = TransformPen(out, (s, 0, 0, -s, x + pos.x_offset * s, -pos.y_offset * s))
        font.draw_glyph_with_pen(info.codepoint, tp)
        x += pos.x_advance * s
        if i < n - 1:
            x += tracking * size
    ext = font.get_font_extents("ltr")
    return out.getCommands(), x, ext.ascender * s, ext.descender * s

def cap_height(path, size, variations=None):
    face, font = _font(path, variations or {})
    ext = font.get_glyph_extents(font.get_nominal_glyph(ord('H')))
    return ext.y_bearing * size / face.upem
