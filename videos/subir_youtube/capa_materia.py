"""Capa automática das matérias do Alô INSS (06/12/2026, pedido da Ana).
Estilo das capas do ChatGPT que ela aprovou: cartão branco com cantos amarelos, etiqueta da categoria,
selo ALÔ INSS, imagem do nosso banco à esquerda (fundos validados), título grande à direita com faixa
vermelha, frase em pílula branca e um destaque (número ou palavra) em caixa vermelha.
Uso:
  from capa_materia import capa
  png = capa(fundo="videos/bancos/.../31_dinheiro_no_bolso.jpg", categoria="DINHEIRO EM PERSPECTIVA",
             linha1="O ELEFANTE", linha2="NA SALA", frase="O que ninguém destacou nessa história",
             destaque="R$ 533", destaque2="MILHÕES", rodape="em pedidos extras")
"""
import io, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
FONTE = os.path.join(RAIZ, "videos/bancos/fontes/Montserrat_wght.ttf")
AM, PR, VM, BR = (255, 214, 10), (21, 21, 21), (222, 36, 46), (255, 255, 255)
W, H = 1672, 941


def f(tam, peso="Black"):
    ft = ImageFont.truetype(FONTE, tam)
    try:
        ft.set_variation_by_name(peso)
    except Exception:
        pass
    return ft


def sombra(base, caixa, raio, desl=(0, 10), blur=18, alfa=90):
    x0, y0, x1, y1 = caixa
    s = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle((x0 + desl[0], y0 + desl[1], x1 + desl[0], y1 + desl[1]), raio, fill=(0, 0, 0, alfa))
    base.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))


def caixa_texto(base, xy, texto, fonte, cor_txt, cor_fundo, pad=(28, 14), raio=22, alinhar="dir", sombra_on=True, inclinado=False):
    d = ImageDraw.Draw(base)
    l, t, r, b = d.textbbox((0, 0), texto, font=fonte)
    w, h = r - l + 2 * pad[0], b - t + 2 * pad[1]
    x, y = xy
    if alinhar == "dir":
        x = x - w
    elif alinhar == "centro":
        x = x - w // 2
    if sombra_on:
        sombra(base, (x, y, x + w, y + h), raio)
    camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(camada).rounded_rectangle((x, y, x + w, y + h), raio, fill=cor_fundo)
    if inclinado:
        camada = camada.rotate(-1.5, center=(x + w / 2, y + h / 2), resample=Image.BICUBIC)
    base.alpha_composite(camada)
    ImageDraw.Draw(base).text((x + pad[0] - l, y + pad[1] - t), texto, font=fonte, fill=cor_txt)
    return (x, y, x + w, y + h)


def cabe(d, texto, tam_max, larg, peso="Black"):
    tam = tam_max
    while tam > 30:
        ft = f(tam, peso)
        if d.textlength(texto, font=ft) <= larg:
            return ft
        tam -= 4
    return f(30, peso)


def lado_do_objeto(img):
    """Escolhe o recorte da imagem: o lado com mais 'coisa' (menos área clara vazia)."""
    g = img.convert("L").resize((200, 112))
    px = list(g.getdata())
    esq = sum(1 for i, v in enumerate(px) if (i % 200) < 100 and v < 225)
    dirr = sum(1 for i, v in enumerate(px) if (i % 200) >= 100 and v < 225)
    return "esq" if esq >= dirr else "dir"


def capa(fundo, categoria, linha1, linha2, frase="", destaque="", destaque2="", rodape="", saida=None):
    base = Image.new("RGBA", (W, H), (246, 246, 243, 255))
    d = ImageDraw.Draw(base)
    # cantos amarelos (como nas capas aprovadas)
    d.polygon([(W - 260, 0), (W, 0), (W, 260)], fill=AM)
    d.polygon([(0, H - 230), (0, H), (230, H)], fill=AM)
    d.polygon([(0, 200), (40, 260), (0, 320)], fill=AM)
    # cartão branco
    card = (22, 34, W - 22, H - 26)
    sombra(base, card, 42, blur=22, alfa=70)
    ImageDraw.Draw(base).rounded_rectangle(card, 42, fill=BR)
    # imagem do banco à esquerda, com fade para o branco
    im = Image.open(fundo).convert("RGB")
    lado = lado_do_objeto(im)
    alvo_w, alvo_h = int(W * 0.58), card[3] - card[1]
    esc = max(alvo_w / (im.width * 0.62), alvo_h / im.height)
    im2 = im.resize((int(im.width * esc), int(im.height * esc)), Image.LANCZOS)
    x0 = 0 if lado == "esq" else im2.width - alvo_w
    y0 = max(0, (im2.height - alvo_h) // 2)
    recorte = im2.crop((x0, y0, x0 + alvo_w, y0 + alvo_h)).convert("RGBA")
    mask = Image.new("L", recorte.size, 255)
    md = ImageDraw.Draw(mask)
    ini = int(alvo_w * 0.55)
    for x in range(ini, alvo_w):
        md.line([(x, 0), (x, alvo_h)], fill=int(255 * (1 - (x - ini) / (alvo_w - ini)) ** 1.6))
    cm = Image.new("L", (W, H), 0)
    ImageDraw.Draw(cm).rounded_rectangle(card, 42, fill=255)
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    camada.paste(recorte, (card[0], card[1]), mask)
    camada.putalpha(Image.composite(camada.getchannel("A"), Image.new("L", (W, H), 0), cm))
    base.alpha_composite(camada)
    # etiqueta da categoria (topo esquerdo) e selo (topo direito)
    d = ImageDraw.Draw(base)
    tag = caixa_texto(base, (88, 52), categoria, f(46), PR, AM, pad=(26, 12), raio=14, alinhar="esq")
    d = ImageDraw.Draw(base)
    d.rectangle((tag[0], tag[1] + 6, tag[0] + 9, tag[3] - 6), fill=VM)
    sx = W - 70
    ft_selo = f(62)
    w_alo = d.textlength("ALÔ ", font=ft_selo); w_inss = d.textlength("INSS", font=ft_selo)
    caixa = (sx - w_alo - w_inss - 56, 42, sx, 150)
    sombra(base, caixa, 26, alfa=60)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle(caixa, 26, fill=AM)
    d.text((caixa[0] + 28, 58), "ALÔ ", font=ft_selo, fill=PR)
    d.text((caixa[0] + 28 + w_alo, 58), "INSS", font=ft_selo, fill=VM)
    # títulos à direita
    dir_x = W - 70
    larg = int(W * 0.52)
    y = 175
    ft1 = cabe(d, linha1, 150, larg)
    l, t, r, b = d.textbbox((0, 0), linha1, font=ft1)
    d.text((dir_x - (r - l) - l, y - t), linha1, font=ft1, fill=PR)
    y += (b - t) + 26
    ft2 = cabe(d, linha2, 150, larg - 60)
    bx = caixa_texto(base, (dir_x, y), linha2, ft2, BR, VM, pad=(34, 16), raio=28, inclinado=False)
    y = bx[3] + 18
    if frase:
        ftf = cabe(ImageDraw.Draw(base), frase, 46, larg - 40, "Bold")
        fx = caixa_texto(base, (dir_x - 20, y), frase, ftf, PR, BR, pad=(26, 12), raio=26)
        y = fx[3] + 34
    if destaque:
        d = ImageDraw.Draw(base)
        ftd = f(150); ftd2 = f(92)
        w1 = d.textlength(destaque, font=ftd); w2 = d.textlength(" " + destaque2, font=ftd2) if destaque2 else 0
        caixa_d = (dir_x - w1 - w2 - 70, y, dir_x, y + 190)
        sombra(base, caixa_d, 32)
        camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
        ImageDraw.Draw(camada).rounded_rectangle(caixa_d, 32, fill=VM)
        base.alpha_composite(camada.rotate(-1.2, center=((caixa_d[0] + caixa_d[2]) / 2, (caixa_d[1] + caixa_d[3]) / 2), resample=Image.BICUBIC))
        d = ImageDraw.Draw(base)
        l, t, r, b = d.textbbox((0, 0), destaque, font=ftd)
        d.text((caixa_d[0] + 35 - l, y + 95 - (b - t) // 2 - t), destaque, font=ftd, fill=AM)
        if destaque2:
            l2, t2, r2, b2 = d.textbbox((0, 0), destaque2, font=ftd2)
            d.text((caixa_d[0] + 35 + w1 + d.textlength(" ", font=ftd2) - l2, y + 95 - (b2 - t2) // 2 - t2), destaque2, font=ftd2, fill=BR)
        y = caixa_d[3] + 14
        # seta vermelha apontando para o destaque
        ax, ay = caixa_d[0] - 30, (caixa_d[1] + caixa_d[3]) // 2
        d.line([(ax - 110, ay + 45), (ax - 20, ay + 5)], fill=VM, width=13)
        d.polygon([(ax, ay - 5), (ax - 48, ay - 14), (ax - 30, ay + 30)], fill=VM)
    if rodape:
        ftr = cabe(ImageDraw.Draw(base), rodape, 46, larg - 60, "Bold")
        caixa_texto(base, (dir_x - 40, y), rodape, ftr, PR, BR, pad=(26, 10), raio=24)
    out = base.convert("RGB")
    if saida:
        out.save(saida, "JPEG", quality=88, optimize=True, progressive=True)
    b = io.BytesIO(); out.save(b, "JPEG", quality=88, optimize=True, progressive=True)
    return b.getvalue()


# ---------------- 07/12/2026: CAPA v2 (pedido da Ana) ----------------
# Foto real do banco ocupando a capa inteira (sem espaço branco), letra grossa e inclinada como nas thumbs do canal
# (Montserrat Black Italic com contorno preto), faixa vermelha "rasgada" atrás do título, 2ª linha em amarelo,
# selo ALÔ INSS e etiqueta. Sem sensacionalismo: o texto vem da matéria.
FONTE_IT = os.path.join(RAIZ, "videos/bancos/fontes/Montserrat_wght_Italic.ttf")
FOTOS_CAPA = os.path.join(RAIZ, "videos/bancos/horizontal/fotos")


def fi(tam, peso="Black Italic"):
    ft = ImageFont.truetype(FONTE_IT, tam)
    try:
        ft.set_variation_by_name(peso)
    except Exception:
        pass
    return ft


def _cabe_it(d, texto, tam_max, larg):
    tam = tam_max
    while tam > 40:
        ft = fi(tam)
        if d.textlength(texto, font=ft) <= larg:
            return ft
        tam -= 4
    return fi(40)


def _texto_contorno(d, xy, texto, ft, cor, borda=8, sombra_on=True):
    x, y = xy
    if sombra_on:
        d.text((x + 6, y + 8), texto, font=ft, fill=(0, 0, 0), stroke_width=borda, stroke_fill=(0, 0, 0))
    d.text((x, y), texto, font=ft, fill=cor, stroke_width=borda, stroke_fill=(0, 0, 0))


def _faixa_rasgada(base, caixa, cor=(200, 22, 30)):
    import random
    random.seed(7)
    x0, y0, x1, y1 = caixa
    pts = []
    for x in range(x0, x1 + 1, 18):
        pts.append((x, y0 + random.randint(-10, 8)))
    for x in range(x1, x0 - 1, -18):
        pts.append((x, y1 + random.randint(-8, 10)))
    camada = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(camada).polygon(pts, fill=cor + (235,))
    base.alpha_composite(camada.filter(ImageFilter.GaussianBlur(0.8)))


def capa2(foto, categoria, linha1, linha2, destaque="", saida=None, W2=1672, H2=941, marca=("ALÔ ", "INSS")):
    im = Image.open(foto).convert("RGB")
    esc = max(W2 / im.width, H2 / im.height)
    im = im.resize((int(im.width * esc) + 1, int(im.height * esc) + 1), Image.LANCZOS)
    x0 = (im.width - W2) // 2
    y0 = max(0, int((im.height - H2) * 0.35))
    from PIL import ImageEnhance
    im = ImageEnhance.Color(im.crop((x0, y0, x0 + W2, y0 + H2))).enhance(1.15)
    base = im.convert("RGBA")
    # escurece a parte de baixo (onde vai o texto) e um pouco o topo
    g = Image.new("L", (1, H2))
    for yy in range(H2):
        t = yy / H2
        g.putpixel((0, yy), int(255 * (0.82 * max(0, (t - 0.30) / 0.70) ** 1.25 + 0.10 * max(0, 1 - t / 0.18))))
    base.alpha_composite(Image.merge("RGBA", (Image.new("L", (W2, H2), 0),) * 3 + (g.resize((W2, H2)),)))
    d = ImageDraw.Draw(base)
    # selo ALÔ INSS (topo direito) e etiqueta (topo esquerdo)
    fs = f(58)
    wa, wi = d.textlength(marca[0], font=fs), d.textlength(marca[1], font=fs)
    cx = (W2 - 60 - wa - wi - 52, 44, W2 - 60, 140)
    sombra(base, cx, 24, alfa=110)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle(cx, 24, fill=AM, outline=PR, width=4)
    d.text((cx[0] + 26, 58), marca[0], font=fs, fill=PR)
    d.text((cx[0] + 26 + wa, 58), marca[1], font=fs, fill=VM)
    if categoria:
        ft = fi(42)
        w = d.textlength(categoria, font=ft)
        caixa = (56, 52, 56 + w + 52, 128)
        sombra(base, caixa, 16, alfa=110)
        d = ImageDraw.Draw(base)
        d.rounded_rectangle(caixa, 16, fill=VM, outline=BR, width=3)
        d.text((82, 62), categoria, font=ft, fill=BR)
    # títulos (embaixo), estilo thumb
    larg = W2 - 120
    ft1 = _cabe_it(d, linha1, 128, larg - 40)
    ft2 = _cabe_it(d, linha2, 150, larg)
    l1, t1, r1, b1 = d.textbbox((0, 0), linha1, font=ft1)
    l2, t2, r2, b2 = d.textbbox((0, 0), linha2, font=ft2)
    h1, h2 = b1 - t1, b2 - t2
    yb = H2 - 70 - h2           # linha 2 (amarela)
    ya = yb - 34 - h1           # linha 1 (branca) sobre a faixa vermelha
    _faixa_rasgada(base, (40, ya - 26, W2 - 40, ya + h1 + 30))
    d = ImageDraw.Draw(base)
    _texto_contorno(d, ((W2 - (r1 - l1)) // 2 - l1, ya - t1), linha1, ft1, BR, borda=7)
    _texto_contorno(d, ((W2 - (r2 - l2)) // 2 - l2, yb - t2), linha2, ft2, AM, borda=9)
    if destaque:            # pílula azul com texto amarelo, como nas thumbs do BPC
        ftd = fi(64)
        w = d.textlength(destaque, font=ftd)
        caixa = (W2 - 60 - w - 64, ya - 26 - 130, W2 - 60, ya - 26 - 30)
        sombra(base, caixa, 26, alfa=120)
        d = ImageDraw.Draw(base)
        d.rounded_rectangle(caixa, 26, fill=(23, 56, 170), outline=BR, width=5)
        _texto_contorno(d, (caixa[0] + 32, caixa[1] + 14), destaque, ftd, AM, borda=4, sombra_on=False)
    out = base.convert("RGB")
    if saida:
        out.save(saida, "JPEG", quality=88, optimize=True, progressive=True)
    b = io.BytesIO(); out.save(b, "JPEG", quality=88, optimize=True, progressive=True)
    return b.getvalue()
