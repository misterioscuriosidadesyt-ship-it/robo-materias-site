"""Robô do site (06/12/2026, pedido da Ana): cada vídeo do Alô INSS / Alô BPC que o robô do YouTube sobe vira uma
matéria no aloinss.com no PADRÃO RANK MATH 90+ (Ana, 06/12 15h51): palavra-chave foco, título SEO com número e palavra forte,
meta descrição, URL curta, resumo rápido, tabela quando houver datas/valores, 3 imagens próprias (capa do vídeo + cards nos
50 fundos por tema validados), vídeo embutido, links internos e fonte oficial, perguntas frequentes, ~2.200 palavras.
Custo: R$ 0 (Gemini nível grátis, chave GEMINI_API_KEY). Chamado pelo youtube-subir.yml depois de subir o vídeo.
Segredos: WP_ALOINSS_USUARIO e WP_ALOINSS_SENHA (senha de aplicativo "robo-materias"). Sem eles, só avisa.
MATERIA_STATUS: "draft" (rascunho para a Ana aprovar, padrão) ou "agendar" (sai no mesmo horário do vídeo).
Uso: python3 materia_site.py <pasta_do_pedido>"""
import csv, datetime, glob, html as H, io, json, os, re, subprocess, sys, unicodedata
import requests

WP = "https://aloinss.com/wp-json"
CANAIS = {"inss": ("alo_inss", "noticias-do-inss"), "bpc": ("alo_bpc", "bpc-loas-e-auxilios")}
BR = datetime.timezone(datetime.timedelta(hours=-3))
FUNDOS = "videos/bancos/fundos_boletins_por_tema_2026-11-25"
FONTE = "videos/bancos/fontes/Montserrat_wght.ttf"
PALAVRAS_FORTES = ["urgente", "atenção", "confirmado", "surpresa", "garantido", "novidade", "exclusivo", "agora", "oficial",
                   "liberado", "aprovado", "importante", "grátis", "melhor", "guia", "completo", "essencial", "segredo", "alerta"]


def indice_fundos():
    try:
        return {int(r["n"]): r["tema"] for r in csv.DictReader(open(f"{FUNDOS}/INDICE.csv", encoding="utf-8"), delimiter=";")}
    except Exception:
        return {}


REGRAS = """Você escreve matérias para o site Alô INSS (aloinss.com), da Ana Paula, para aposentados, pensionistas e quem recebe BPC.
A matéria precisa tirar 90+ no Rank Math e ser a melhor página do Google sobre o assunto.

CONTEÚDO
- Use SÓ as informações do roteiro. Não invente número, data, valor, nome de lei nem promessa. Se o roteiro não diz, não escreva.
- O roteiro é a fala de um vídeo: NÃO copie a fala. Nada de "senhoras e senhores", "bem-vindos", "fique comigo", "neste vídeo",
  "charada", "inscreva-se", recados dos inscritos, produtos à venda ou propaganda. Escreva como matéria de portal, direto na notícia.
- Escreva com TODOS os acentos e cedilhas do português (calendário, benefício, Câmara, começam, básica). INSS sempre em maiúsculas.
- Português do Brasil simples, frases curtas, parágrafos de no máximo 3 frases (até 80 palavras). Nada de "desvendando", "mergulhe",
  "no cenário atual", "é importante ressaltar", "em suma", "vale destacar", "além disso" repetido, travessões longos.
- Tom positivo e de luta pelos direitos: nunca "não existe", "não vai ter", "continua parado", "aguardando sem previsão".
  Projeto de lei (14º, 13º do BPC, abonos): conte o avanço, o próximo passo e quem cobrar (deputados, senadores), nunca que está parado.
  Risco de corte = alerta claro do que fazer. Golpe = "Atenção, isso é golpe!".
- Números, datas e valores sempre em algarismos (22 de dezembro, R$ 1.518, 14º salário).
- Calendário de pagamento, valores, prazos ou listas de quem tem direito: SEMPRE em tabela
  <table class="ai-tabela"><thead><tr><th>..</th></tr></thead><tbody><tr><td>..</td></tr></tbody></table>.
- Use 1 ou 2 caixas: <div class="ai-dica"><strong>Dica:</strong> ...</div> e, se houver risco ou golpe, <div class="ai-alerta"><strong>Atenção:</strong> ...</div>.
- Tamanho: 1.000 a 1.400 palavras no total (Ana, 07/12: sem encher linguiça). CADA seção tem de 120 a 180 palavras (2 a 4 parágrafos, mais tabela ou lista)
  e cada resposta do faq tem 40 a 60 palavras. Cubra TODAS as notícias do roteiro, cada uma com profundidade: o que é, quem tem direito,
  datas e valores, o que fazer agora (passo a passo) e onde conferir.

SEO (obrigatório)
- palavra_chave: 2 a 4 palavras, com acentos e INSS/BPC em maiúsculas, do jeito que o aposentado digita no Google, do assunto principal (ex.: "calendário INSS dezembro").
- Use a palavra_chave EXATA (mesmas palavras, mesma ordem) entre 20 e 30 vezes no texto todo (densidade ~1%), de forma natural,
  incluindo: na 1ª frase do 1º parágrafo, em pelo menos 3 títulos <h2>, e em 2 perguntas frequentes.
- titulo_seo: COMEÇA com a palavra_chave, tem um NÚMERO (ex.: 5, 2026, 22) e UMA destas palavras fortes: URGENTE, confirmado,
  surpresa, novidade, oficial, liberado, aprovado, importante, guia completo, atenção. Até 60 caracteres. Positivo.
- titulo: o título da matéria (H1), pode ser o titulo_seo um pouco mais longo (até 70 caracteres).
- slug: a palavra_chave sem acento, minúscula, com hífens, até 5 palavras.
- descricao: 140 a 155 caracteres, começa com a palavra_chave e promete o que o leitor vai saber.

FORMATO — responda SÓ com este JSON:
{"palavra_chave": "...", "titulo_seo": "...", "titulo": "...", "slug": "...", "descricao": "...",
 "resumo": ["3 a 4 frases curtas do que a pessoa precisa saber já"],
 "secoes": [{"h2": "pergunta que o leitor faz", "html": "<p>..</p> (pode ter <ul>, <table class=\"ai-tabela\">, <h3>, caixas)",
             "fundo": número de 1 a 50 do fundo que combina (lista abaixo),
             "card": "título curto do card, até 6 palavras", "card_itens": ["2 ou 3 frases de até 8 palavras"]}],
 "faq": [{"p": "pergunta", "r": "resposta de 2 a 3 frases"}],
 "fontes": [{"nome": "nome da fonte", "url": "só URLs que aparecem no roteiro"}]}
Faça de 7 a 9 seções e 5 perguntas no faq. A 1ª seção é sempre o assunto da palavra_chave (o principal do vídeo).
FUNDOS (número: tema): """


def aviso(msg):
    print(f"::warning::Matéria do site: {msg}")
    sys.exit(0)


def _git_arquivos(prefixo):
    try:
        out = subprocess.run(["git", "ls-tree", "-r", "--name-only", "HEAD", prefixo], capture_output=True, text=True, timeout=120).stdout
        return out.splitlines()
    except Exception:
        return []


def _git_texto(caminho):
    if os.path.exists(caminho):
        return open(caminho, encoding="utf-8").read()
    try:
        return subprocess.run(["git", "show", f"HEAD:{caminho}"], capture_output=True, text=True, timeout=120).stdout
    except Exception:
        return ""


def _parte_do_turno(texto, turno):
    """Arquivo com manhã e tarde juntos (BPC 09/12 em diante): fica só com a parte do turno."""
    partes = re.split(r"(?m)^# (?=.*(?:MANHÃ|TARDE))", texto)
    for p in partes[1:]:
        if ("MANHÃ" if turno == "manha" else "TARDE") in p.splitlines()[0]:
            return p
    return texto


def acha_roteiro(ped):
    """06/12: os roteiros ficam em 3 lugares — procura em todos. Devolve (de_onde, texto) ou (None, "")."""
    if ped.get("roteiro"):
        t = _git_texto(ped["roteiro"])
        if t:
            return ped["roteiro"], t
    if not ped.get("horario_pauta"):
        return None, ""
    h = datetime.datetime.strptime(ped["horario_pauta"], "%d/%m/%Y %H:%M")
    turno = "manha" if h.hour < 12 else "tarde"
    d, slug = f"{h:%Y-%m-%d}", CANAIS[ped["canal"]][0]
    # 1) pasta do vídeo feito: videos_feitos/<data>_alo_inss_boletim (manhã) ou <data>_alo_inss_tarde_* / <data>_alo_bpc_<turno>_*
    feitos = [c for c in _git_arquivos("videos/longos/maquina_canal_dark/videos_feitos") if c.endswith("/ROTEIRO.md")]
    for c in sorted(feitos, reverse=True):
        pasta = c.split("/")[-2]
        if not pasta.startswith(f"{d}_{slug}_"):
            continue
        e_tarde = "_tarde" in pasta
        if (turno == "tarde") == e_tarde:
            return c, _git_texto(c)
    # 2) pautas: <data>_alo_bpc_<turno>_ROTEIRO.md (antigo) ou <data>_alo_bpc_ROTEIROS.md (manhã e tarde juntos)
    for c in sorted(_git_arquivos("videos/longos/pautas"), reverse=True):
        nome = c.split("/")[-1]
        if nome == f"{d}_{slug}_{turno}_ROTEIRO.md":
            return c, _git_texto(c)
        if nome == f"{d}_{slug}_ROTEIROS.md":
            return c, _parte_do_turno(_git_texto(c), turno)
    return None, ""


def id_video(titulo):
    try:
        for linha in reversed(open("videos/subir_youtube/LOG_SUBIDAS.csv", encoding="utf-8").read().splitlines()):
            if titulo[:40] in linha:
                m = re.search(r"/video/([\w-]{11})", linha)
                if m:
                    return m.group(1)
    except FileNotFoundError:
        pass
    return None


def links_da_descricao(desc):
    """Pega os links da descrição; quando a linha do link só tem a seta (➤), usa a linha de cima como nome."""
    itens, vistos, anterior = [], set(), ""
    for linha in desc.splitlines():
        m = re.search(r"https?://\S+", linha)
        if not m:
            if linha.strip():
                anterior = linha.strip()
            continue
        u = m.group(0).rstrip(").,")
        if any(x in u for x in ("youtube.com", "youtu.be", "mailto:")) or u in vistos:
            continue
        rotulo = re.sub(r"https?://\S+", "", linha).strip(" :-–➤👉➡️🔗•\t")
        if len(re.sub(r"[^\wÀ-ú]", "", rotulo)) < 3:
            rotulo = anterior.strip(" :-–➤👉➡️🔗•")
        rotulo = re.sub(r"\s+", " ", rotulo).strip()
        if len(re.sub(r"[^\wÀ-ú]", "", rotulo)) < 3:
            continue
        vistos.add(u)
        itens.append(f'<li><a href="{u}" target="_blank" rel="noopener">{rotulo}</a></li>')
        anterior = ""
    return itens[:6]


def _txt(htm):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", htm))).strip()


def _norm(t):
    return unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()


def corpo_texto(j):
    return " ".join([" ".join(j.get("resumo", []))] + [s["h2"] + " " + s["html"] for s in j["secoes"]] +
                    [f["p"] + " " + f["r"] for f in j.get("faq", [])])


def conta_kw(j):
    t, kw = _norm(_txt(corpo_texto(j))), _norm(j["palavra_chave"])
    return len(re.findall(r"\b" + re.escape(kw) + r"\b", t)), len(t.split())


def gemini(texto, extra=""):
    chave = os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_API_KEY_ESTILO_GRATIS")
    if not chave:
        aviso("sem GEMINI_API_KEY")
    fundos = "; ".join(f"{n}: {t}" for n, t in indice_fundos().items())
    corpo = {"contents": [{"parts": [{"text": REGRAS + fundos + extra + "\n\nROTEIRO DO VÍDEO:\n" + texto[:80000]}]}],
             "generationConfig": {"responseMimeType": "application/json", "temperature": 0.6, "maxOutputTokens": 16000}}
    # 06/12: o Google tirou o 2.5-flash de contas novas — tenta do melhor para o mais simples (todos no nível grátis)
    r = None
    import time
    for k, modelo in enumerate(("gemini-3.5-flash", "gemini-3.5-flash", "gemini-3.5-flash", "gemini-3.5-flash-lite")):
        if k:
            time.sleep(25)
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent?key={chave}"
        try:
            r = requests.post(url, json=corpo, timeout=300)
        except requests.RequestException as e:
            print("Matéria do site:", modelo, "erro", e); continue
        if r.status_code == 200:
            print("Matéria do site: modelo", modelo); break
        print(f"Matéria do site: {modelo} recusou ({r.status_code})")
    if r is None or r.status_code != 200:
        aviso(f"Gemini recusou: {r.text[:200] if r is not None else ''}")
    t = r.json()["candidates"][0]["content"]["parts"][0]["text"]
    j = json.loads(t[t.find("{"): t.rfind("}") + 1])
    if not j.get("palavra_chave") or not j.get("secoes"):
        aviso("Gemini devolveu a matéria incompleta")
    return j


def escreve(texto):
    """Escreve e confere o padrão Rank Math; se faltar tamanho ou palavra-chave, pede uma 2ª versão (grátis)."""
    melhor = None
    for tentativa in range(3):
        extra = ""
        if melhor is None and tentativa:
            extra = "\n\nA versão anterior veio SEM ACENTOS. Escreva em português correto, com todos os acentos."
        if melhor:
            n, pal = conta_kw(melhor)
            extra = (f"\n\nA versão anterior teve {pal} palavras e usou a palavra-chave \"{melhor['palavra_chave']}\" {n} vezes. "
                     "Refaça com 1.000 a 1.400 palavras e a palavra-chave exata entre 10 e 15 vezes.")
        j = gemini(texto, extra)
        n, pal = conta_kw(j)
        print(f"Matéria do site: tentativa {tentativa + 1}: {pal} palavras, palavra-chave {n}x ({100 * n / max(pal, 1):.1f}%)")
        if melhor is None or abs(pal - 1200) + 40 * abs(n - 12) < abs(conta_kw(melhor)[1] - 1200) + 40 * abs(conta_kw(melhor)[0] - 12):
            melhor = j
        acentos = len(re.findall(r"[áéíóúâêôãõç]", corpo_texto(j).lower())) / max(pal, 1)
        if acentos < 0.08:
            print("Matéria do site: texto veio sem acentos — refazendo")
            if melhor is j:
                melhor = None
            continue
        if pal >= 1800 and 0.9 <= 100 * n / pal <= 2.0:
            break
    return melhor or j


def ajeita_seo(j):
    kw = j["palavra_chave"].strip()
    j["palavra_chave"] = kw
    ts = j.get("titulo_seo", "").strip() or j.get("titulo", "")
    if not _norm(ts).startswith(_norm(kw)):
        ts = kw[:1].upper() + kw[1:] + ": " + ts
    if not re.search(r"\d", ts):
        ts += f" ({datetime.datetime.now(BR):%Y})"
    if not any(p in _norm(ts) for p in map(_norm, PALAVRAS_FORTES)):
        ts += " — confirmado"
    j["titulo_seo"] = ts[:1].upper() + ts[1:]
    t = (j.get("titulo") or ts).strip()
    j["titulo"] = t[:1].upper() + t[1:]
    for sec in j["secoes"]:
        sec["h2"] = sec["h2"].strip()[:1].upper() + sec["h2"].strip()[1:]
    j["slug"] = re.sub(r"[^a-z0-9]+", "-", _norm(j.get("slug") or kw)).strip("-")[:60]
    d = j.get("descricao", "").strip()
    if not _norm(d).startswith(_norm(kw)):
        d = f"{kw[:1].upper() + kw[1:]}: {d}"
    j["descricao"] = d[:158]
    return j


# ---------- imagens: card próprio nos 50 fundos validados (Ana, 25/11) ----------
def card(n, titulo, itens):
    from PIL import Image, ImageDraw, ImageFont
    import numpy as np
    arq = sorted(glob.glob(f"{FUNDOS}/{int(n):02d}_*.jpg")) or sorted(glob.glob(f"{FUNDOS}/*.jpg"))
    W, Hh = 1200, 675
    bg = Image.open(arq[0]).convert("RGB").resize((W, Hh))
    g = np.asarray(bg.convert("L"), dtype=np.float32)
    # 1º: os fundos da Ana têm uma área clara feita para o texto — escreve nela em preto
    claro = g > 225
    lin = np.where(claro.mean(axis=1) > 0.45)[0]
    caixa = None
    if len(lin) > Hh * 0.4:
        y0, y1 = lin.min(), lin.max()
        col = np.where(claro[y0:y1].mean(axis=0) > 0.75)[0]
        if len(col) > W * 0.4:
            caixa = (col.min(), y0, col.max(), y1)
    if caixa and (caixa[2] - caixa[0]) > W * 0.4 and (caixa[3] - caixa[1]) > Hh * 0.4:
        x0, ytop = caixa[0] + 20, caixa[1] + 24
        pw = min(caixa[2] - caixa[0] - 40, 760)
        cor_t, cor_i, cor_s = "#151515", "#2A2A2A", "#151515"
        ybase = caixa[3] - 30
    else:
        ed = np.abs(np.diff(g, axis=1))
        esq = ed[:, : W // 2].mean() <= ed[:, W // 2:].mean()
        pw = W // 2 + 10; x0 = 30 if esq else W - pw - 30
        pn = Image.new("RGBA", (pw, Hh - 80), (12, 12, 12, 225)); bg.paste(pn, (x0, 40), pn)
        ytop, cor_t, cor_i, cor_s, ybase = 70, "#FFFFFF", "#F2F2F2", "#FFD60A", Hh - 48
    d = ImageDraw.Draw(bg)

    def f(tam, peso="ExtraBold"):
        ft = ImageFont.truetype(FONTE, tam)
        try:
            ft.set_variation_by_name(peso)
        except Exception:
            pass
        return ft
    d.rounded_rectangle((x0 + 30, ytop, x0 + 30 + 150, ytop + 42), 8, fill="#FFD60A")
    d.text((x0 + 44, ytop + 6), "ALÔ INSS", font=f(26), fill="#151515")

    def quebra(txt, ft, larg):
        linhas, atual = [], ""
        for p in txt.split():
            t = (atual + " " + p).strip()
            if d.textlength(t, font=ft) <= larg:
                atual = t
            else:
                linhas.append(atual); atual = p
        return linhas + [atual] if atual else linhas
    y, larg = ytop + 70, pw - 60
    for tam in (54, 48, 42, 38):
        lt = quebra(titulo.upper(), f(tam), larg)
        if len(lt) <= 3:
            break
    for l in lt:
        d.text((x0 + 30, y), l, font=f(tam), fill=cor_t); y += int(tam * 1.18)
    d.rectangle((x0 + 30, y + 12, x0 + 130, y + 18), fill="#FFD60A" if cor_t != "#151515" else "#DE242E"); y += 42
    for it in itens[:3]:
        lin = quebra(it, f(28, "SemiBold"), larg - 40)
        if y + 36 * len(lin) > ybase - 40:
            break
        d.ellipse((x0 + 32, y + 10, x0 + 46, y + 24), fill="#FFD60A" if cor_t != "#151515" else "#DE242E")
        for l in lin:
            d.text((x0 + 62, y), l, font=f(28, "SemiBold"), fill=cor_i); y += 36
        y += 12
    d.text((x0 + 30, ybase - 30), "aloinss.com", font=f(22, "Bold"), fill=cor_s)
    out = io.BytesIO(); bg.save(out, "JPEG", quality=86, optimize=True, progressive=True)
    return out.getvalue()


def alt_capa(titulo):
    """Texto alternativo da capa: frase simples, sem emoji e sem tudo em maiúsculas (14/12/2026)."""
    t = re.sub(r"[^\w\s.,:;!?%$/()\-–—'\"ºª°]", "", str(titulo or ""), flags=re.UNICODE)
    t = " ".join(t.split()).strip(" -–—")
    if t and sum(c.isupper() for c in t) > 0.6 * sum(c.isalpha() for c in t):
        t = t.lower()
        t = t[:1].upper() + t[1:]
        for sig in ("INSS", "BPC", "LOAS", "STF", "STJ", "CRAS", "PIS", "CPF", "CNIS", "PL", "Lula"):
            t = re.sub(rf"\b{sig}\b", sig, t, flags=re.I)
    return f"Capa da matéria: {t}"[:200]


def sobe_midia(auth, dados, nome, alt, legenda, tipo="image/jpeg"):
    r = requests.post(f"{WP}/wp/v2/media", data=dados, auth=auth, timeout=180,
                      headers={"Content-Disposition": f'attachment; filename="{nome}"', "Content-Type": tipo})
    if r.status_code not in (200, 201):
        print("Matéria do site: imagem não subiu", r.status_code, r.text[:150]); return None
    m = r.json()
    requests.post(f"{WP}/wp/v2/media/{m['id']}", json={"alt_text": alt, "caption": legenda, "title": alt}, auth=auth, timeout=60)
    return m


def figura(m, alt, legenda):
    u = m.get("source_url", "")
    return (f'<figure class="ai-img wp-caption aligncenter"><img src="{u}" alt="{H.escape(alt)}" width="1200" height="675" '
            f'class="wp-image-{m["id"]}" loading="lazy" /><figcaption>{H.escape(legenda)}</figcaption></figure>')


def leia_tambem(auth, cat_id, kw):
    try:
        r = requests.get(f"{WP}/wp/v2/posts", params={"categories": cat_id, "per_page": 4, "status": "publish",
                                                       "_fields": "title,link"}, auth=auth, timeout=60).json()
        return [f'<li><a href="{p["link"]}">{p["title"]["rendered"]}</a></li>' for p in r][:3]
    except Exception:
        return []


def main(pasta):
    ped = json.load(open(os.path.join(pasta, "pedido.json"), encoding="utf-8"))
    if ped.get("canal") not in CANAIS or ped.get("materia_site") is False:
        print("Matéria do site: só para Alô INSS e Alô BPC — nada a fazer"); return
    usuario, senha = os.environ.get("WP_ALOINSS_USUARIO", "").strip(), os.environ.get("WP_ALOINSS_SENHA", "").strip()
    if not usuario or not senha:
        aviso("faltam os segredos WP_ALOINSS_USUARIO e WP_ALOINSS_SENHA (senha de aplicativo do aloinss.com)")
    auth = (usuario, senha)
    rot, base = acha_roteiro(ped)
    if not rot:
        base = ped.get("descricao", "")
    if len(base.split()) < 200:
        aviso("roteiro não encontrado (e a descrição é curta) — matéria não criada")
    print("Matéria do site: base =", rot or "descrição do vídeo")
    j = ajeita_seo(escreve(f"Título do vídeo: {ped['titulo']}\n\n{base}"))
    kw = j["palavra_chave"]
    cat = requests.get(f"{WP}/wp/v2/categories", params={"slug": CANAIS[ped["canal"]][1]}, auth=auth, timeout=60).json()
    cat_id = cat[0]["id"] if cat else None

    # imagens: capa do vídeo (destacada) + 3 cards
    data = datetime.datetime.now(BR).strftime("%Y-%m-%d")
    capa_id, figs = None, {}
    capa = os.path.join(pasta, ped.get("capa", "capa.jpg"))
    if os.path.exists(capa):
        m = sobe_midia(auth, open(capa, "rb").read(), f"{j['slug']}-capa{os.path.splitext(capa)[1]}", alt_capa(j.get("titulo_seo") or ped["titulo"]),
                       "Capa do vídeo do Alô INSS", "image/png" if capa.lower().endswith(".png") else "image/jpeg")
        capa_id = m and m["id"]
    secs = j["secoes"]
    escolhidas = sorted({0, len(secs) // 2, len(secs) - 2 if len(secs) > 3 else len(secs) - 1})
    usados = set()
    for k, i in enumerate(escolhidas):
        s = secs[i]
        n = int(s.get("fundo") or 34)
        while n in usados:                      # 06/12 (Ana): nunca a mesma imagem duas vezes na matéria
            n = n % 50 + 1
        usados.add(n)
        try:
            img = card(n, s.get("card") or s["h2"], s.get("card_itens") or [])
        except Exception as e:
            print("Matéria do site: card falhou", e); continue
        alt = f"{kw}: {s.get('card_alt') or s.get('card') or s['h2']}"
        m = sobe_midia(auth, img, f"{j['slug']}-{k + 1}.jpg", alt, s.get("card") or s["h2"])
        if m:
            figs[i] = figura(m, alt, s.get("card") or s["h2"])
    if not capa_id:
        # sem capa do vídeo (só no teste): imagem de destaque própria, diferente das de dentro do texto
        n = next(x for x in (34, 17, 31, 48, 7, 9) if x not in usados)
        try:
            m = sobe_midia(auth, card(n, j["titulo_seo"].split(":")[0], j.get("resumo", [])[:2]), f"{j['slug']}-destaque.jpg",
                           f"{kw} — destaque", j["titulo"])
            capa_id = m and m["id"]
        except Exception as e:
            print("Matéria do site: destaque falhou", e)

    # montagem
    vid = ped["video_id"] if "video_id" in ped else id_video(ped["titulo"])
    partes = ['<div class="ai-resumo"><strong>Resumo rápido</strong><ul>' +
              "".join(f"<li>{H.escape(x)}</li>" for x in j.get("resumo", [])[:4]) + "</ul></div>"]
    if vid:
        partes.append(f'<p>[embed]https://www.youtube.com/watch?v={vid}[/embed]</p>'
                      f'<p style="text-align:center;font-size:15px">Assista ao vídeo completo do Alô INSS sobre {H.escape(kw)}.</p>')
    for i, s in enumerate(secs):
        partes.append(f"<h2>{s['h2']}</h2>")
        if i in figs:
            partes.append(figs[i])
        partes.append(s["html"])
    if j.get("faq"):
        import componentes_site as _C   # 07/12 16h47 (Ana): perguntas fechadas, abre no +
        partes.append(_C.faq(j["faq"], "Dúvidas sobre " + kw, H.escape))
    fontes = [f for f in j.get("fontes", []) if f.get("url") and f["url"].split("?")[0] in base]
    fontes.append({"nome": "Portal oficial do INSS (gov.br)", "url": "https://www.gov.br/inss/pt-br"})
    partes.append("<p><strong>Fontes:</strong> " + " · ".join(
        f'<a href="{f["url"]}" target="_blank" rel="noopener">{H.escape(f["nome"])}</a>' for f in fontes[:4]) + "</p>")
    lt = leia_tambem(auth, cat_id, kw) if cat_id else []
    if lt:
        partes.append("<h3>Leia também no Alô INSS</h3><ul>" + "".join(lt) + "</ul>")
    lk = links_da_descricao(ped.get("descricao", ""))
    if lk:
        partes.append('<div class="ai-cta"><p><strong>Quer receber as notícias do INSS todo dia?</strong></p><ul>' + "".join(lk) + "</ul></div>")
    html = "\n".join(partes)

    dados = {"title": j["titulo"], "content": html, "excerpt": j["descricao"], "status": "draft", "slug": j["slug"],
             "categories": [cat_id] if cat_id else []}
    if capa_id:
        dados["featured_media"] = capa_id
    if os.environ.get("MATERIA_STATUS") == "agendar" and ped.get("horario_pauta"):
        quando = datetime.datetime.strptime(ped["horario_pauta"], "%d/%m/%Y %H:%M").replace(tzinfo=BR)
        if quando > datetime.datetime.now(BR):
            dados.update(status="future", date=quando.strftime("%Y-%m-%dT%H:%M:%S"))
        else:
            dados["status"] = "publish"
    r = requests.post(f"{WP}/wp/v2/posts", json=dados, auth=auth, timeout=120)
    if r.status_code not in (200, 201):
        aviso(f"site recusou ({r.status_code}): {r.text[:200]}")
    p = r.json()
    meta = {"rank_math_focus_keyword": kw, "rank_math_title": j["titulo_seo"] + " %sep% %sitename%",
            "rank_math_description": j["descricao"]}
    rm = requests.post(f"{WP}/rankmath/v1/updateMeta", json={"objectID": p["id"], "objectType": "post", "meta": meta},
                       auth=auth, timeout=60)
    n, pal = conta_kw(j)
    print(f"Matéria do site: Rank Math {'ok' if rm.status_code == 200 else 'FALHOU ' + str(rm.status_code)} | "
          f"palavra-chave '{kw}' {n}x em {pal} palavras ({100 * n / max(pal, 1):.1f}%) | imagens {len(figs) + bool(os.path.exists(capa))}")
    print("Matéria do site:", p.get("status"), p.get("link"), "| editar:", f"https://aloinss.com/wp-admin/post.php?post={p['id']}&action=edit")
    with open("videos/subir_youtube/LOG_MATERIAS_SITE.csv", "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now(BR):%d/%m/%Y %H:%M};{ped['canal']};{j['titulo']};{p.get('status')};{p.get('link')}\n")


if __name__ == "__main__":
    main(sys.argv[1])
