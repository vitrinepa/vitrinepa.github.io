"""Gera todos os arquivos da marca Vitrine PA a partir do código.

Uso (na raiz do projeto):
    python3 -m venv .venv && .venv/bin/pip install -r ferramentas/requirements.txt
    .venv/bin/python ferramentas/gerar_marca.py

Precisa de rsvg-convert (pacote librsvg) e magick (pacote imagemagick).
Os textos viram curvas, então os SVGs gerados não dependem das fontes instaladas.
"""
import math
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import textpath as T  # noqa: E402

# ------------------------------------------------------------------ marca
COR = {
    'rio': '#0E6B66',
    'canion': '#B04F22',
    'areia': '#F7F0E6',
    'rocha': '#1A2627',
    'canion_claro': '#E58A55',   # destaque sobre fundo escuro
}
# tons só para ilustração (nunca para texto)
MAPA = {'rua': '#FCF8F2', 'quadra': '#ECE2D2', 'margem': '#DDA27C', 'rio': COR['rio']}

FONTE_TITULO = os.path.join(RAIZ, 'brand', 'fontes', 'Unbounded[wght].ttf')
FONTE_TEXTO = os.path.join(RAIZ, 'brand', 'fontes', 'AtkinsonHyperlegibleNext[wght].ttf')
TITULO_VAR = {'wght': 700}
TITULO_TRACKING = -0.02


# ------------------------------------------------------------------ símbolo
def simbolo(fundo='claro'):
    """Pino de mapa com janela de loja (uma folha acesa). Quadro de 512x512.

    Retorna (svg_interno, bbox). O bbox inclui o arredondamento da ponta.
    fundo='canion' troca as cores para funcionar sobre o laranja.
    """
    pino = COR['canion'] if fundo != 'canion' else COR['areia']
    apagada = COR['rocha']
    acesa = COR['areia'] if fundo != 'canion' else COR['canion']
    cx, cy, r, ty = 256, 210, 130, 432
    a = math.acos(r / (ty - cy))
    pd = (cx + r * math.cos(math.pi / 2 - a), cy + r * math.sin(math.pi / 2 - a))
    pe = (cx + r * math.cos(math.pi / 2 + a), cy + r * math.sin(math.pi / 2 + a))
    d = f'M{cx} {ty}L{pd[0]:.1f} {pd[1]:.1f}A{r} {r} 0 1 0 {pe[0]:.1f} {pe[1]:.1f}Z'
    partes = [f'<path d="{d}" fill="{pino}" stroke="{pino}" stroke-width="18" stroke-linejoin="round"/>']
    lado, caixilho, raio = 160, 20, 22
    f = (lado - caixilho) / 2
    x0, y0 = cx - lado / 2, cy - lado / 2
    cantos = {(0, 0): 'tl', (1, 0): 'tr', (0, 1): 'bl', (1, 1): 'br'}
    for i in range(2):
        for j in range(2):
            cor = acesa if (i, j) == (1, 0) else apagada
            partes.append(f'<path d="{_ret_um_canto(x0 + i*(f+caixilho), y0 + j*(f+caixilho), f, f, raio, cantos[(i, j)])}" fill="{cor}"/>')
    return ''.join(partes), (cx - r - 9, cy - r - 9, cx + r + 9, ty + 9)


def _ret_um_canto(x, y, w, h, r, canto):
    tl = r if canto == 'tl' else 0
    tr = r if canto == 'tr' else 0
    br = r if canto == 'br' else 0
    bl = r if canto == 'bl' else 0
    return (f'M{x+tl:.1f} {y:.1f}H{x+w-tr:.1f}' + (f'A{tr} {tr} 0 0 1 {x+w:.1f} {y+tr:.1f}' if tr else '') +
            f'V{y+h-br:.1f}' + (f'A{br} {br} 0 0 1 {x+w-br:.1f} {y+h:.1f}' if br else '') +
            f'H{x+bl:.1f}' + (f'A{bl} {bl} 0 0 1 {x:.1f} {y+h-bl:.1f}' if bl else '') +
            f'V{y+tl:.1f}' + (f'A{tl} {tl} 0 0 1 {x+tl:.1f} {y:.1f}' if tl else '') + 'Z')


def simbolo_em(x, y, altura, fundo='claro'):
    """Símbolo recortado no bbox, com canto superior esquerdo em (x, y)."""
    frag, (bx0, by0, bx1, by1) = simbolo(fundo)
    s = altura / (by1 - by0)
    return (f'<g transform="translate({x - bx0*s:.2f} {y - by0*s:.2f}) scale({s:.5f})">{frag}</g>',
            (bx1 - bx0) * s)


# ------------------------------------------------------------------ texto
def texto(s, x, y, tamanho, fonte=FONTE_TEXTO, var=None, cor=COR['rocha'], alinhar='inicio', tracking=0.0):
    d, w, _, _ = T.shape(fonte, s, tamanho, var or {'wght': 400}, tracking)
    if alinhar == 'meio':
        x -= w / 2
    elif alinhar == 'fim':
        x -= w
    return f'<path transform="translate({x:.2f} {y:.2f})" d="{d}" fill="{cor}"/>', w


def nome(x, base, cap, tom='positivo'):
    """Escreve "Vitrine" + selo "PA". cap = altura das maiúsculas. Retorna (svg, largura)."""
    tinta = COR['rocha'] if tom == 'positivo' else COR['areia']
    tamanho = cap / T.cap_height(FONTE_TITULO, 100, TITULO_VAR) * 100
    d1, w1, _, _ = T.shape(FONTE_TITULO, 'Vitrine', tamanho, TITULO_VAR, TITULO_TRACKING)
    out = [f'<path transform="translate({x:.2f} {base:.2f})" d="{d1}" fill="{tinta}"/>']
    espaco = tamanho * 0.24
    t2 = tamanho * 0.62
    d2, w2, _, _ = T.shape(FONTE_TITULO, 'PA', t2, TITULO_VAR, 0.02)
    cap2 = cap * 0.62
    px, ph = tamanho * 0.16, cap2 + tamanho * 0.30
    sx = x + w1 + espaco
    sy = base - cap / 2 - ph / 2
    out.append(f'<rect x="{sx:.2f}" y="{sy:.2f}" width="{w2 + 2*px:.2f}" height="{ph:.2f}" rx="{ph*0.28:.2f}" fill="{COR["canion"]}"/>')
    out.append(f'<path transform="translate({sx + px:.2f} {sy + ph/2 + cap2/2:.2f})" d="{d2}" fill="{COR["areia"]}"/>')
    return ''.join(out), sx + w2 + 2 * px - x


def logo_horizontal(altura=160, tom='positivo'):
    sim, sw = simbolo_em(0, 0, altura)
    cap = 0.40 * altura
    gap = 0.20 * altura
    txt, tw = nome(sw + gap, altura / 2 + cap / 2, cap, tom)
    return sim + txt, sw + gap + tw, altura


def logo_vertical(altura_simbolo=240, tom='positivo'):
    cap = 0.30 * altura_simbolo
    txt, tw = nome(0, 0, cap, tom)
    _, (bx0, by0, bx1, by1) = simbolo()
    sw = (bx1 - bx0) * altura_simbolo / (by1 - by0)
    largura = max(tw, sw)
    sim, _ = simbolo_em((largura - sw) / 2, 0, altura_simbolo)
    base = altura_simbolo + 0.34 * altura_simbolo + cap
    txt, _ = nome((largura - tw) / 2, base, cap, tom)
    return sim + txt, largura, base + 2


# ------------------------------------------------------------------ mapa
def mapa(w=800, h=600, pino=(330, 300), altura_pino=190, etiqueta=None):
    """Mapa ilustrado: quadras, uma avenida, o rio com margens de cânion e o pino.

    etiqueta: texto opcional num balão ao lado da cabeça do pino.
    """
    p = [f'<rect width="{w}" height="{h}" fill="{MAPA["rua"]}"/>']
    passo, rua = 78, 16
    q = []
    for i in range(-4, w // passo + 5):
        for j in range(-4, h // passo + 5):
            q.append(f'<rect x="{i*passo + rua/2}" y="{j*passo + rua/2}" width="{passo-rua}" height="{passo-rua}" rx="9"/>')
    p.append(f'<g fill="{MAPA["quadra"]}" transform="rotate(-12 {w/2} {h/2})">{"".join(q)}</g>')
    p.append(f'<path d="M-40 {h*0.86:.0f}L{w+40} {h*0.22:.0f}" stroke="{MAPA["rua"]}" stroke-width="26"/>')
    rio = (f'M{w*0.92:.0f} -80C{w*0.66:.0f} {h*0.18:.0f} {w*0.84:.0f} {h*0.42:.0f} {w*0.70:.0f} {h*0.62:.0f}'
           f'S{w*0.60:.0f} {h*0.92:.0f} {w*0.74:.0f} {h+80}')
    p.append(f'<path d="{rio}" fill="none" stroke="{MAPA["margem"]}" stroke-width="150"/>')
    p.append(f'<path d="{rio}" fill="none" stroke="{MAPA["rio"]}" stroke-width="104"/>')
    px, py = pino
    _, (bx0, by0, bx1, by1) = simbolo()
    s = altura_pino / (by1 - by0)
    sw = (bx1 - bx0) * s
    p.append(f'<ellipse cx="{px}" cy="{py + altura_pino/2 - 4:.1f}" rx="{sw*0.30:.1f}" ry="{sw*0.08:.1f}" fill="{COR["rocha"]}" opacity=".22"/>')
    sim, _ = simbolo_em(px - sw / 2, py - altura_pino / 2, altura_pino)
    p.append(sim)
    if etiqueta:
        t, tw = texto(etiqueta, 0, 0, 28, var={'wght': 700}, cor=COR['areia'])
        ex, ey, eh, pad = px + sw / 2 + 18, py - altura_pino * 0.30, 52, 20
        p.append(f'<path d="M{ex} {ey}l-12 0l12 -10z" fill="{COR["rocha"]}"/>')
        p.append(f'<rect x="{ex}" y="{ey - eh/2:.1f}" width="{tw + 2*pad:.1f}" height="{eh}" rx="{eh/2}" fill="{COR["rocha"]}"/>')
        p.append(f'<g transform="translate({ex + pad:.1f} {ey + 10:.1f})">{t}</g>')
    return ''.join(p)


# ------------------------------------------------------------------ arquivos
def svg(w, h, corpo, fundo=None, titulo=None):
    t = f'<title>{titulo}</title>' if titulo else ''
    r = f'<rect width="{w}" height="{h}" fill="{fundo}"/>' if fundo else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" '
            f'viewBox="0 0 {w:.2f} {h:.2f}" role="img">{t}{r}{corpo}</svg>\n')


def salvar(caminho, conteudo):
    caminho = os.path.join(RAIZ, caminho)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write(conteudo)
    return caminho


def png(origem, destino, w=None, h=None):
    cmd = ['rsvg-convert', os.path.join(RAIZ, origem), '-o', os.path.join(RAIZ, destino)]
    if w:
        cmd += ['-w', str(w)]
    if h:
        cmd += ['-h', str(h)]
    subprocess.run(cmd, check=True)


def og_image():
    W, H = 1200, 630
    b = []
    # mapa à direita, sangrando
    mw = 470
    b.append(f'<svg x="{W-mw}" y="0" width="{mw}" height="{H}" viewBox="160 0 {mw*600/H:.1f} 600" '
             f'preserveAspectRatio="xMidYMid slice">{mapa(800, 600, (380, 290), 230)}</svg>')
    lg, lw, lh = logo_horizontal(64)
    b.append(f'<g transform="translate(72 72)">{lg}</g>')
    y = 236
    for linha in ('Sua loja num link só:', 'preço, horário', 'e WhatsApp'):
        t, largura = texto(linha, 72, y, 46, FONTE_TITULO, {'wght': 700}, tracking=-0.02)
        assert 72 + largura < W - mw - 24, f'título não cabe: {linha}'
        b.append(t)
        y += 64
    t, _ = texto('Páginas para o comércio de Paulo Afonso – BA.', 72, 470, 28)
    b.append(t)
    t, _ = texto('Você vê pronta e só paga se aprovar.', 72, 512, 28, var={'wght': 700})
    b.append(t)
    return svg(W, H, ''.join(b), COR['areia'], 'Vitrine PA')


def main():
    # símbolo e logos
    frag, (bx0, by0, bx1, by1) = simbolo()
    salvar('brand/simbolo.svg', svg(bx1 - bx0, by1 - by0,
           f'<g transform="translate({-bx0} {-by0})">{frag}</g>', titulo='Vitrine PA'))
    for tom, arq in (('positivo', 'logo'), ('negativo', 'logo-negativo')):
        corpo, w, h = logo_horizontal(160, tom)
        salvar(f'brand/{arq}.svg', svg(w, h, corpo, titulo='Vitrine PA'))
        png(f'brand/{arq}.svg', f'brand/{arq}.png', w=1600)
    corpo, w, h = logo_vertical(240, 'positivo')
    salvar('brand/logo-vertical.svg', svg(w, h, corpo, titulo='Vitrine PA'))
    corpo, w, h = logo_vertical(240, 'negativo')
    salvar('brand/logo-vertical-negativo.svg', svg(w, h, corpo, titulo='Vitrine PA'))

    # perfil do Instagram: símbolo a 94% no quadro de 512 => pontas a ~68% do raio do círculo
    frag, _ = simbolo()
    k = 0.94
    salvar('brand/perfil-instagram.svg', svg(1080, 1080,
           f'<g transform="scale({1080/512:.5f}) translate({256*(1-k):.2f} {256*(1-k):.2f}) scale({k})">{frag}</g>',
           COR['rocha'], 'Vitrine PA'))
    png('brand/perfil-instagram.svg', 'brand/perfil-instagram.png', 1080, 1080)

    # imagem de compartilhamento (WhatsApp, Facebook)
    salvar('brand/og-image.svg', og_image())
    png('brand/og-image.svg', 'brand/og-image.png', 1200, 630)

    # mapa da abertura do site
    salvar('img/mapa.svg', svg(800, 600, mapa(etiqueta='Sua loja aqui'), titulo='Mapa ilustrado com o pino da Vitrine PA'))

    # favicon: pino sobre quadrado arredondado Rocha (lê bem em aba clara e escura)
    frag, _ = simbolo()
    fav = (f'<rect width="512" height="512" rx="112" fill="{COR["rocha"]}"/>'
           f'<g transform="translate(-20.5 -20.5) scale(1.08)">{frag}</g>')
    salvar('favicon.svg', svg(512, 512, fav, titulo='Vitrine PA'))
    tmp = []
    for n in (16, 32, 48):
        destino = f'brand/.fav-{n}.png'
        png('favicon.svg', destino, n, n)
        tmp.append(os.path.join(RAIZ, destino))
    subprocess.run(['magick', *tmp, os.path.join(RAIZ, 'favicon.ico')], check=True)
    for t in tmp:
        os.remove(t)
    # ícones de tela inicial (fundo cheio, o sistema arredonda os cantos)
    salvar('brand/.icone.svg', svg(512, 512,
           f'<g transform="translate(40.96 40.96) scale(0.84)">{frag}</g>', COR['rocha']))
    png('brand/.icone.svg', 'apple-touch-icon.png', 180, 180)
    png('brand/.icone.svg', 'icon-192.png', 192, 192)
    png('brand/.icone.svg', 'icon-512.png', 512, 512)
    os.remove(os.path.join(RAIZ, 'brand/.icone.svg'))
    print('Arquivos da marca gerados.')


if __name__ == '__main__':
    main()
