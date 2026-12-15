"""MÁQUINA DE MATÉRIAS dos sites (07/12/2026, pedido da Ana: "fechar o modelo final e transformar numa máquina").

Como funciona (sem pedir nada a ninguém; roda no GitHub Actions):
  1. Pega a próxima pauta "pendente" em base_mestre/sites/aloinss_materias_prontas/FILA_PAUTAS.csv
     (quem enche a fila: Ana, ChatGPT ou Claude — tema, palavra-chave, linha A–E, links das fontes).
  2. Lê as fontes (só os links da pauta), a MEMÓRIA EDITORIAL e as matérias do site ligadas ao assunto.
  3. A IA grátis escreve (Gemini; se a cota acabar: Groq → OpenRouter :free → Mistral — ias_gratis.py, 09/12/2026) no MODELO FINAL (base_mestre/sites/MODELO_FINAL_MATERIA.md) e na voz do canal (PERFIS.json).
  4. Confere: tamanho, palavra-chave, acentos, título com número, URL curto, links internos no meio do texto,
     e se TODO número do painel está nas fontes (número sem fonte = refaz). Até 3 tentativas.
  5. Monta os componentes (painel, verificador, radar) e publica em RASCUNHO pelo materia_pronta.py
     (capa automática, cards, A−/A+/Ouvir, vídeo, FAQ, fontes, Rank Math).
  6. Marca a pauta como "rascunho" com o número do post e grava a matéria na memória.
Custo: R$ 0 (Gemini nível grátis + minutos do GitHub). Nada vai ao ar sozinho: a Ana aprova.
Uso: python3 maquina_materias.py            (próxima pauta)
     python3 maquina_materias.py --id 3     (uma pauta específica)
"""
import csv, datetime, html as H, json, os, re, sys, time
import requests

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import materia_site as M
import materia_pronta as P
import componentes_site as C
import infograficos_site as IG
import ias_gratis as IA

BASE = "base_mestre/sites/aloinss_materias_prontas"
FILA = f"{BASE}/FILA_PAUTAS.csv"
MEMO = f"{BASE}/MEMORIA_EDITORIAL.csv"
USO_IG = f"{BASE}/_componentes/USO_INFOGRAFICOS.csv"   # 07/12 (Ana): cada notícia explicada de um jeito diferente
PERFIS = f"{BASE}/_componentes/PERFIS.json"
MODELO = "base_mestre/sites/MODELO_FINAL_MATERIA.md"
LOGS = f"{BASE}/_logs"                                   # 09/12 (Ana): cada rodada diz qual IA escreveu
BR = datetime.timezone(datetime.timedelta(hours=-3))
UA = {"User-Agent": "Mozilla/5.0 (compatible; AloINSS-robo/1.0; +https://aloinss.com)"}


# ---------------- fila e memória ----------------
def le_csv(caminho):
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def grava_csv(caminho, linhas):
    campos = list(dict.fromkeys(k for l in linhas for k in l.keys()))   # coluna nova (ex.: "ia") entra sem quebrar as antigas
    with open(caminho, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";", restval="")
        w.writeheader()
        w.writerows(linhas)


def _palavras(t):
    return {w for w in re.findall(r"[a-z0-9]{4,}", M._norm(t))}


def ultimos_infograficos(n=3):
    try:
        return [r["tipo"] for r in le_csv(USO_IG)][-n:]
    except (OSError, KeyError):
        return []


def memoria_ligada(tema):
    alvo = _palavras(tema)
    saida = []
    for r in le_csv(MEMO):
        if len(alvo & _palavras(r["assunto"] + " " + r["resumo"])) >= 2:
            saida.append(r)
    return saida[:6]


# ---------------- fontes e site ----------------
def _jina(url):
    """14/12/2026 (Ana): Jina Reader grátis e sem chave — lê a página (e PDF) como texto limpo."""
    try:
        r = requests.get("https://r.jina.ai/" + url, headers={**UA, "X-Return-Format": "text"}, timeout=60)
        if r.status_code == 200 and len(r.text) > 300:
            print("Máquina: fonte lida pelo Jina Reader", url)
            return re.sub(r"\s+", " ", r.text).strip()[:14000]
    except Exception as e:
        print("Máquina: Jina não abriu", url, e)
    return ""


def texto_da_fonte(url):
    try:
        r = requests.get(url, headers=UA, timeout=40)
        r.raise_for_status()
    except Exception as e:
        print("Máquina: fonte não abriu", url, e)
        return _jina(url)
    t = r.text if "pdf" not in r.headers.get("content-type", "") else ""
    t = re.sub(r"(?is)<(script|style|nav|footer|header|noscript)[^>]*>.*?</\1>", " ", t)
    t = H.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"\s+", " ", t).strip()[:14000]
    if len(t) < 1500:  # página bloqueada, só menu ou PDF: tenta pelo Jina
        t = _jina(url) or t
    return t


def materias_do_site(auth, kw, tema):
    vistos, saida = set(), []
    termos = [kw] + [w for w in re.findall(r"\w{6,}", tema)][:3]
    for termo in termos:
        try:
            r = requests.get(f"{M.WP}/wp/v2/posts", params={"search": termo, "per_page": 6, "status": "publish",
                                                            "_fields": "id,title,link,date"}, auth=auth, timeout=60)
            itens = r.json() if r.status_code == 200 else []
        except Exception:
            itens = []
        for p in itens:
            if p["id"] in vistos:
                continue
            vistos.add(p["id"])
            saida.append({"titulo": H.unescape(p["title"]["rendered"]), "link": p["link"], "data": p["date"][:10]})
    return saida[:8]


# ---------------- componentes reutilizáveis (HTML gerado pelo robô, nunca pelo Gemini) ----------------
def painel(d):
    kpis = "".join(f'<div class="ai-kpi{" am" if i == 0 else ""}"><small>{H.escape(k["rotulo"])}</small><b>{H.escape(k["valor"])}</b></div>'
                   for i, k in enumerate(d.get("kpis", [])[:4]))
    barras = ""
    b = d.get("barras") or {}
    if b.get("itens"):
        mx = max(float(x.get("num") or 0) for x in b["itens"]) or 1
        linhas = "".join(f'<div class="l">{H.escape(x["rotulo"])}<i style="width:{max(4, round(100 * float(x.get("num") or 0) / mx))}%"></i>'
                         f'<em>{H.escape(x["valor"])}</em></div>' for x in b["itens"][:6])
        barras = (f'<div class="ai-hbar"><h4>{H.escape(b.get("titulo", ""))}</h4>{linhas}'
                  f'<div class="f">{H.escape(b.get("nota", ""))}</div></div>')
    return (f'<div class="ai-painel" role="img" aria-label="{H.escape(d.get("titulo", "Painel"))}"><div class="tp"><b>Painel Alô INSS: '
            f'<span>{H.escape(d.get("titulo", ""))}</span></b><small>Fontes: {H.escape(d.get("fonte", ""))}</small></div>'
            f'<div class="ai-kpis">{kpis}</div>{barras}</div>')


def verificador(d, n):
    ops = d.get("opcoes", [])[:6]
    opts = "".join(f'<option value="{i}">{H.escape(o["situacao"])}</option>' for i, o in enumerate(ops))
    dados = json.dumps([[o.get("tipo", "talvez"), o.get("titulo", ""), o.get("texto", "")] for o in ops], ensure_ascii=False)
    dados = dados.replace("</", "<\\/")
    return (f'<div class="ai-verif"><div class="topo">Alô INSS orienta: <span>{H.escape(d.get("titulo", "em qual situação você está?"))}</span></div>'
            f'<div class="corpo"><select id="aiV{n}" aria-label="Escolha a sua situação"><option value="">{H.escape(d.get("pergunta", "Escolha a sua situação"))}</option>{opts}</select>'
            f'<div class="res" id="aiVR{n}" aria-live="polite">Escolha uma opção para ver a resposta.</div>'
            f'<p class="obs">Orientação educativa com base na reportagem. Não substitui a análise do seu caso no INSS, na Defensoria ou com um advogado.</p></div></div>'
            f"<script>(function(){{var s=document.getElementById('aiV{n}'),r=document.getElementById('aiVR{n}');if(!s)return;var D={dados};"
            f"s.onchange=function(){{var x=D[s.value];if(!x){{r.className='res';r.innerHTML='Escolha uma opção para ver a resposta.';return}}"
            f"r.className='res '+x[0];r.innerHTML='<b>'+x[1]+'</b>'+x[2]}}}})();</script>")


def radar(d):
    cls = {"feito": "", "agora": ' class="agora"', "proximo": ' class="prox"'}
    li = "".join(f'<li{cls.get(e.get("estado", "feito"), "")}><b>{H.escape(e.get("data", ""))}{": " if e.get("data") else ""}{H.escape(e["titulo"])}</b>'
                 f'<small>{H.escape(e.get("texto", ""))}</small></li>' for e in d.get("etapas", [])[:7])
    fonte = (f'<p class="fonte">Fonte oficial: <a href="{H.escape(d["fonte_url"])}" target="_blank" rel="noopener">{H.escape(d.get("fonte_nome", "acompanhe aqui"))}</a>. '
             f'Atualizado em {datetime.datetime.now(BR):%d/%m/%Y}.</p>') if d.get("fonte_url") else ""
    return f'<div class="ai-radar"><div class="tit"><span>{H.escape(d.get("tipo", "Radar"))}</span> {H.escape(d.get("titulo", ""))}</div><ol>{li}</ol>{fonte}</div>'


def quebra_paragrafos(htm, limite=120):
    """Rank Math reprova parágrafo longo: divide <p> com mais de `limite` palavras em frases agrupadas (07/12)."""
    def troca(m):
        txt = m.group(1)
        if len(re.sub(r"<[^>]+>", " ", txt).split()) <= limite:
            return m.group(0)
        frases = re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ\"“])", txt)
        blocos, atual = [], []
        for f in frases:
            atual.append(f)
            if len(re.sub(r"<[^>]+>", " ", " ".join(atual)).split()) >= limite // 2:
                blocos.append(" ".join(atual)); atual = []
        if atual:
            blocos.append(" ".join(atual))
        return "".join(f"<p>{b}</p>" for b in blocos)
    return re.sub(r"<p>(.*?)</p>", troca, htm, flags=re.S)


def monta_componentes(j):
    for i, s in enumerate(j["secoes"]):
        s["html"] = quebra_paragrafos(s.get("html", ""))
        extra = ""
        if s.get("painel"):
            extra += painel(s.pop("painel"))
        if s.get("verificador"):
            extra += verificador(s.pop("verificador"), i)
        if s.get("radar"):
            extra += radar(s.pop("radar"))
        if extra:
            s["html"] = s["html"] + extra
        if s.get("infografico"):                    # 07/12 (Ana): infográfico de objeto, padrão de toda notícia
            ig = IG.infografico(s.pop("infografico"))
            s["html"] = s["html"].replace("</p>", "</p>" + ig, 1) if "</p>" in s["html"] else s["html"] + ig
    return j


# ---------------- conferência (anti-invenção + SEO) ----------------
def _nums(txt):
    return {re.sub(r"[^\d,]", "", m).strip(",") for m in re.findall(r"\d[\d.]*(?:,\d+)?", txt)} - {""}


def confere(j, fontes_txt, memoria_txt, guia=False):
    lo, hi = (1800, 2500) if guia else (1000, 1400)   # 07/12 16h57 (Ana): notícia 1.000–1.400, guia 1.800–2.500, sem encher linguiça
    prob = []
    jj = dict(j, secoes=[dict(s, html=re.sub(r"(?s)<script.*?</script>", "", s.get("html", ""))) for s in j["secoes"]])
    n, pal = M.conta_kw(jj)
    dens = 100 * n / max(pal, 1)
    if pal > hi:          # 09/12 (Ana): passou do limite (a do Manual saiu com 1.680) = manda reescrever, mais curta
        prob.append(f"TEXTO LONGO DEMAIS: tem {pal} palavras e o máximo é {hi:,}".replace(",", ".") +
                    f"; CORTE cerca de {pal - hi + 100} palavras (tire repetição, frases de enchimento e parágrafos que repetem o painel), mantendo os componentes")
    elif pal < lo - 100:
        prob.append(f"o texto tem {pal} palavras; escreva entre {lo:,} e {hi:,} palavras".replace(",", ".") +
                    " — resposta logo no 1º parágrafo, direto ao ponto, sem repetir ideia nem encher linguiça")
    if not 0.7 <= dens <= 1.4:
        alvo = max(8, round(pal / 100))
        prob.append(f"a palavra-chave exata \"{j['palavra_chave']}\" apareceu {n} vezes; use ENTRE {alvo - 3} E {alvo + 3} vezes (nem menos, nem mais), espalhadas de forma natural pelo texto")
    acentos = len(re.findall(r"[áéíóúâêôãõç]", M.corpo_texto(jj).lower())) / max(pal, 1)
    if acentos < 0.08:
        prob.append("o texto veio sem acentos; escreva em português correto")
    if not re.search(r"\d", j.get("titulo_seo", "")):
        prob.append("o título SEO precisa ter um número")
    dom = M.WP.split("//")[-1].split("/")[0] + "/"   # 08/12: vale para aloinss e manualdoidoso
    internos = sum(s.get("html", "").count(dom) for s in j["secoes"])
    if internos < 2 and memoria_txt:
        prob.append("coloque pelo menos 2 links para matérias nossas (lista fornecida) NO MEIO do texto, onde ajudam a explicar")
    base_nums = _nums(fontes_txt + " " + memoria_txt)
    for s in j["secoes"]:
        for k in (s.get("painel") or {}).get("kpis", []):
            for x in _nums(k.get("valor", "")):
                if x not in base_nums and len(x) > 1:
                    prob.append(f"o número \"{k['valor']}\" do painel não está nas fontes; use só números das fontes ou tire o painel")
    for x in _nums(str((j.get("capa") or {}).get("destaque", ""))):
        if x not in base_nums and len(x) > 1:
            prob.append(f"o número da capa \"{j['capa']['destaque']}\" não está nas fontes")
    if not any(s.get("verificador") for s in j["secoes"]):
        prob.append("falta o verificador interativo (obrigatório): 3 a 6 situações do leitor, cada uma com resposta e próximo passo")
    if not any(s.get("painel") for s in j["secoes"]):
        prob.append("falta o painel com 4 números das fontes (obrigatório)")
    igs = [s["infografico"] for s in j["secoes"] if s.get("infografico")]
    if igs and igs[0].get("tipo") in ultimos_infograficos():
        prob.append(f"o infográfico \"{igs[0]['tipo']}\" foi usado nas últimas matérias ({', '.join(ultimos_infograficos())}); escolha outro tipo que explique esta notícia")
    if len(igs) != 1 or igs[0].get("tipo") not in IG.TIPOS:
        prob.append("coloque exatamente 1 \"infografico\" (tipo relogios, ampulheta, estrada, bolhas, iceberg, setas, carrinhos, reservatorio, pessoas, placar, memoria, extrato ou barras) na seção que ele explica melhor")
    for g in igs:                                   # 07/12 (Ana): didático e compartilhável, conferido aqui
        if len(str(g.get("manchete", ""))) < 8:
            prob.append("o infográfico precisa de \"manchete\": a conclusão em frase curta de WhatsApp (ex.: \"10 ANOS. UM ÚNICO PRAZO.\")")
        if len(str(g.get("manchete", ""))) > 60:
            prob.append("a manchete do infográfico passou de 60 letras; encurte (frase de WhatsApp)")
        if g.get("tipo") == "relogios":
            for l in ("a", "b"):
                if len(str((g.get(l) or {}).get("rotulo", "")).split()) > 3:
                    prob.append(f"o rótulo do relógio {l} tem mais de 3 palavras; use 1 a 2 palavras óbvias (ex.: PRAZO ÚNICO, REJEITADO)")
        if g.get("tipo") == "ampulheta" and (len(g.get("faixas", [])) < 2 or any(not f.get("texto") for f in g.get("faixas", []))):
            prob.append("a ampulheta precisa de pelo menos 2 faixas (dentro e passou do prazo), cada uma com o que fazer")
        if g.get("tipo") == "estrada" and not any(m.get("estado") == "agora" for m in g.get("marcos", [])):
            prob.append("a estrada precisa de 1 marco \"agora\" (o VOCÊ ESTÁ AQUI)")
        vals = [(g.get(l) or {}).get("valor", "") for l in ("a", "b")] + [str(g.get("prazo", ""))] + [m.get("data", "") for m in g.get("marcos", [])]
        for lst in ("itens", "linhas", "serie", "grupos"):   # números das bolhas, setas, carrinhos, reservatório e pessoas
            for it in g.get(lst, []):
                vals += [str(it[k]).replace(".", ",") if isinstance(it[k], float) else str(it[k]) for k in ("valor", "nivel", "conta", "a_txt", "b_txt") if it.get(k) not in (None, "")]
        for v in vals:
            for x in _nums(str(v)):
                if x not in base_nums and len(x) > 1:
                    prob.append(f"o número \"{v}\" do infográfico não está nas fontes; use só números das fontes")
    if len(j.get("fontes", [])) < 3:
        prob.append("liste pelo menos 3 fontes, oficiais primeiro")
    return prob


# ---------------- redação ----------------
ESQUEMA = """
Responda SOMENTE com um JSON neste formato:
{"palavra_chave": "...", "titulo_seo": "até 60 caracteres, começa com a palavra-chave, tem um número e uma palavra forte positiva (ex.: simples, fácil, passo a passo, novidade, oficial), nunca palavra negativa como "travado" — sem exagerar nem prometer o que a fonte não diz",
 "titulo": "título da página (pode ser maior, pergunta ou promessa clara)", "slug": "url-curta-com-a-palavra-chave",
 "descricao": "até 155 caracteres, começa com a palavra-chave",
 "categoria": "slug de categoria do site (ex.: noticias-do-inss, aposentadoria-e-pensao, bpc-loas-e-auxilios)",
 "capa": {"fundo": numero_do_fundo, "categoria": "ETIQUETA CURTA EM MAIÚSCULAS", "linha1": "ATÉ 18 LETRAS", "linha2": "ATÉ 20 LETRAS",
          "frase": "frase curta", "destaque": "número curto das fontes (ex.: 10, R$ 486)", "destaque2": "PALAVRA", "rodape": "complemento curto"},
 "resumo": ["4 itens curtos"],
 "secoes": [{"h2": "pergunta que o leitor faria", "menu": "rótulo curto para o menu lateral (2 a 4 palavras)", "html": "<p>…</p> com <table class=\\"ai-tabela\\">, <div class=\\"ai-dica\\">, <div class=\\"ai-alerta\\"> quando útil e links <a href> para matérias nossas no meio do texto",
             "fundo": numero_ou_null, "card": "título do card (só em 3 seções)", "card_itens": ["3 itens curtos"],
             "painel": {"titulo": "...", "fonte": "nomes das fontes", "kpis": [{"rotulo": "...", "valor": "..."}],
                        "barras": {"titulo": "...", "nota": "fonte e data", "itens": [{"rotulo": "...", "valor": "texto", "num": número}]}},
             "verificador": {"titulo": "em qual situação você está?", "pergunta": "Escolha a sua situação",
                             "opcoes": [{"situacao": "...", "tipo": "sim|nao|talvez", "titulo": "resposta curta", "texto": "o que significa + próximo passo"}]},
             "radar": {"tipo": "Radar Legislativo ou Radar da Justiça", "titulo": "...", "fonte_url": "link oficial", "fonte_nome": "...",
                       "etapas": [{"data": "...", "titulo": "...", "texto": "...", "estado": "feito|agora|proximo"}]},
             "infografico": UM destes três formatos (escolha o que melhor CONTA a notícia):
               {"tipo": "relogios", "chamada": "Alô INSS explica", "titulo": "frase-imagem curta", "a": {"valor": "10", "unidade": "ANOS", "rotulo": "O QUE VALE"},
                "b": {"valor": "10", "unidade": "ANOS", "rotulo": "O QUE CAIU", "vale": false}, "sinal": "+ ou × ou →", "manchete": "FRASE CURTA EM MAIÚSCULAS",
                "subtitulo": "uma linha", "rodape": "fonte + ressalva", "aria": "descrição para leitor de tela"}  -> comparação de dois prazos/valores (o que vale x o que caiu, ou antes x depois com "vale": true nos dois)
               {"tipo": "ampulheta", "chamada": "Teste do seu prazo", "titulo": "pergunta", "pergunta": "Há quantos dias você ...?", "prazo": dias_do_prazo, "maximo": dias, "padrao": dias,
                "faixas": [{"ate": dias, "cor": "verde|amarelo|vermelho", "titulo": "situação", "texto": "o que fazer"}], "rodape": "fonte"}  -> prazos, filas, pagamentos, demora do INSS (interativo)
               {"tipo": "bolhas", "itens": [{"num": 164.6, "valor": "R$ 164,6 bi", "rotulo": "...", "cor": "vermelho|dourado|laranja|verde|azul|cinza"}] (2 a 3), "manchete": "..."}  -> SÓ desproporção grande de dinheiro (o que custa o povo × o que custa Brasília, 3x ou mais); nunca para comparar valores parecidos
               {"tipo": "iceberg", "ponta": "o que a manchete mostra", "fundo": [{"tag": "investigado|indiciado|citado|...", "texto": "..."}] (3 a 6), "legenda": "citado não é culpado...", "manchete": "..."}  -> caso grande onde a notícia é só a ponta; NUNCA chamar de investigado quem só foi citado
               {"tipo": "setas", "itens": [{"num": 4.63, "valor": "4,63%", "rotulo": "Inflação oficial", "cor": "verde"}] (2 a 4), "manchete": "..."}  -> índice oficial × o que pesa no bolso (alta de preço, reajuste)
               {"tipo": "carrinhos", "linhas": [{"ano": "2012", "nota": "...", "qtd": 2.28, "valor": "2,28", "cor": "verde", "agora": false}] (até 6), "manchete": "..."}  -> poder de compra (quantas cestas, quantos botijões etc. cabem no salário)
               {"tipo": "reservatorio", "itens": [{"rotulo": "dez/2025", "nivel": 19.7, "cor": "laranja|azul", "conta": "+6,11%", "conta_nota": "jan/2026"}] (2), "manchete": "..."}  -> nível (represa, fundo, caixa) × preço/conta
               {"tipo": "pessoas", "grupos": [{"qtd": 3, "cor": "vermelho", "rotulo": "3 ganham até 1 mínimo (32,2%)"}] (somando 10), "serie": [{"ano": "2019", "valor": "30%"}], "manchete": "..."}  -> "de cada 10 brasileiros..."
               {"tipo": "placar", "lados": ["PT", "PL"], "itens": [{"tema": "...", "data": "dd/mm/aaaa", "a": "sim|nao|div|sv", "a_txt": "57×3", "b": "sim|nao|div|sv", "b_txt": "48×29", "res": "juntos|separados|rachado|escondido"}] (4 a 10), "manchete": "..."}  -> como lados rivais votaram as MESMAS propostas (só votos com fonte; mostrar também quando NÃO votaram juntos)
               {"tipo": "memoria", "contador": "384 DIAS DE CASO", "itens": [{"data": "...", "texto": "...", "estado": "velho|hoje|aberto"}] (4 a 6), "manchete": "..."}  -> o contexto que a pressa da notícia apaga: "lembra disso?" + o que segue sem resposta
               {"tipo": "extrato", "extratos": [{"topo": "QUEM GANHA 1 SALÁRIO MÍNIMO", "antes": 1621, "depois": 1741, "rotulo_antes": "Hoje", "rotulo_depois": "A partir de janeiro", "obs": "..."}] (1 a 2), "calculadora": {"minimo_antes": 1621, "minimo_depois": 1741, "indice": 4.93, "nota": "..."} (opcional), "manchete": "..."}  -> reajuste, aumento ou desconto no valor que a pessoa RECEBE (contracheque antes → depois + calculadora)
               {"tipo": "barras", "itens": [{"rotulo": "2026", "total": 1621, "parte": 567.35}] (1 a 3), "rotulo_parte": "Margem para empréstimo (35%)", "rotulo_resto": "Fica livre no seu bolso", "destaque": "+R$ 42 POR MÊS", "manchete": "..."}  -> que pedaço do benefício vai para algo (margem, desconto, imposto, mensalidade)
               {"tipo": "estrada", "chamada": "Radar da Justiça", "titulo": "...", "marcos": [{"data": "...", "texto": "até 6 palavras", "estado": "ja|agora|futuro"}] (até 8), "rodape": "fonte"}  -> linha do tempo de lei, julgamento ou calendário; PROJETO DE LEI sempre até o fim do caminho (comissões e plenário da Câmara, comissões e plenário do Senado, sanção do presidente), para a pessoa ver quantos passos faltam
            }],
 "faq": [{"p": "dúvida real de busca", "r": "resposta curta"}],
 "relacionadas": [{"t": "título de matéria nossa", "u": "link"}],
 "fontes": [{"nome": "...", "url": "..."}]}
PROIBIDO (Ana, 07/12): criminalidade, facção e crime violento não entram em matéria nem em infográfico. Notícia de político SEMPRE com contexto (o histórico que já saiu, como votaram antes). OBRIGATÓRIO: exatamente 1 "infografico" (nunca invente número; ressalvas jurídicas no rodapé). Ele tem que passar no TESTE DOS 3 SEGUNDOS: quem bate o olho entende a notícia sem ler o texto — rótulos de 1 a 2 palavras e óbvios (ex.: PRAZO ÚNICO x REJEITADO), manchete com a conclusão (ex.: "10 ANOS. UM ÚNICO PRAZO."), linguagem leve, nada técnico. Raciocínio antes de preencher: (1) qual é a UMA coisa que a pessoa precisa entender; (2) qual objeto mostra isso (relógio = prazo/comparação, ampulheta = tempo correndo, estrada = etapas); (3) o estado tem que aparecer sem ler (o que caiu fica riscado, o que passou do prazo fica vermelho); (4) a pessoa se enxerga ali; (5) a manchete é a frase que ela mandaria no WhatsApp da família. Meia boca não serve: tem que dar vontade de compartilhar, exatamente 1 "verificador" (o leitor escolhe a situação dele e recebe resposta + próximo passo) e 1 "painel" com números das fontes. "radar" quando houver lei, projeto ou julgamento em andamento. No máximo 1 de cada.
Exatamente 3 seções com "fundo" + "card" (fundos diferentes da capa e entre si). Seções sem card: "fundo": null.
Não escreva HTML de botões, scripts ou estilos: o robô monta os componentes.
"""


def escreve(pauta, perfil, fontes, memoria, internas, problemas_antes=None, rascunho_antes=None):
    modelo = open(MODELO, encoding="utf-8").read()
    fundos = "; ".join(f"{n}: {t}" for n, t in M.indice_fundos().items())
    mem = "\n".join(f"- {m['assunto']} ({m['data']}): {m['resumo']}. Números: {m['numeros']}. Situação: {m['situacao']}. Link: {m['link']}" for m in memoria) or "(nada)"
    inter = "\n".join(f"- {x['titulo']} ({x['data']}): {x['link']}" for x in internas) or "(nada)"
    def monta(limite_fonte, limite_anterior):
        fts = "\n\n".join(f"### FONTE {i + 1}: {u}\n{t[:limite_fonte]}" for i, (u, t) in enumerate(fontes) if t) or "(as fontes não abriram)"
        return _pedido(pauta, perfil, modelo, fundos, mem, inter, fts, problemas_antes, rascunho_antes, limite_anterior)
    validas = max(1, sum(1 for _, t in fontes if t))
    j, ia, modelo_ia = IA.escreve_json(monta(14000, 60000), monta(max(2500, 18000 // validas), 6000))
    if not j:
        registra([f"- Pauta {pauta['id']}: {pauta['tema']}", "- **Nenhuma IA grátis conseguiu escrever** (cotas esgotadas ou chaves não cadastradas).",
                  f"- IAs tentadas: {', '.join(IA.NOMES[x] for x in IA.disponiveis()) or 'nenhuma'}",
                  f"- IA forçada no teste: {os.environ.get('IA_FORCADA') or 'não'}"])
        M.aviso("nenhuma IA grátis escreveu (cotas esgotadas ou segredos não cadastrados): " + ", ".join(IA.disponiveis() or ["nenhuma"]))
    return j, ia, modelo_ia


def _pedido(pauta, perfil, modelo, fundos, mem, inter, fts, problemas_antes, rascunho_antes, limite_anterior):
    texto = (f"Você é a redação do site {perfil['site']}. Escreva UMA matéria seguindo À RISCA o modelo abaixo.\n\n{modelo}\n\n"
             f"## VOZ DESTE CANAL\n{perfil['voz']}\n\n"
             f"## TAMANHO\n{'GUIA (passo a passo): 1.800 a 2.500 palavras' if pauta['linha'] == 'E' else 'NOTÍCIA: 1.000 a 1.400 palavras'} no total (Ana, 07/12: texto longo sem necessidade é encher linguiça). A resposta vem no 1º parágrafo.\n\n"
             f"## PAUTA\nLinha: {pauta['linha']} | Tema: {pauta['tema']} | Palavra-chave: {pauta['palavra_chave'] or '(escolha você: o termo que o aposentado digita no Google sobre este tema, 2 a 5 palavras)'}\n"
             f"Hoje: {datetime.datetime.now(BR):%d/%m/%Y}.\n\n"
             f"## MEMÓRIA EDITORIAL (o que já publicamos sobre assuntos ligados)\n{mem}\n\n"
             f"## MATÉRIAS NOSSAS PARA LINKAR NO MEIO DO TEXTO\n{inter}\n\n"
             f"## FUNDOS DISPONÍVEIS PARA CAPA E CARDS (número: tema)\n{fundos}\n\n"
             f"## FONTES (use SÓ estas informações; número que não está aqui não entra)\n{fts}\n\n{ESQUEMA}\n"
             f"## INFOGRÁFICO DIFERENTE A CADA NOTÍCIA (Ana, 07/12)\nAs últimas matérias usaram: {', '.join(ultimos_infograficos()) or 'nenhum'}. "
             f"NÃO repita esses tipos: pense em outra forma de explicar ESTA notícia.")
    if problemas_antes:
        texto += ("\n\n## CORRIJA A VERSÃO ANTERIOR\nProblemas encontrados: " + "; ".join(problemas_antes) +
                  "\nVersão anterior (ajuste, não comece do zero):\n" + json.dumps(rascunho_antes, ensure_ascii=False)[:limite_anterior])
    return texto


# ---------------- fotos reais do banco para capa e cards (07/12/2026) ----------------
def corta(texto, n):
    """Corta no fim da palavra (14/12/2026: nada de "Etapas fundamentais no aplic")."""
    texto = " ".join(str(texto or "").split())
    if len(texto) <= n:
        return texto
    curto = texto[:n + 1].rsplit(" ", 1)[0]
    curto = re.sub(r"\s+(de|da|do|das|dos|e|a|o|as|os|na|no|em|para|com|por|ao|à)$", "", curto, flags=re.I)
    return curto.rstrip(" ,:;-") or texto[:n]


def escolhe_fotos(j, tema):
    fotos = le_csv(f"{BASE}/_componentes/FOTOS_CAPA.csv")
    usadas = set()

    def melhor(texto):
        alvo = _palavras(texto)
        ok = [f for f in fotos if f["arquivo"] not in usadas]
        f = max(ok, key=lambda f: len(alvo & _palavras(f["tags"]))) if ok else None
        if f:
            usadas.add(f["arquivo"])
        return f and f["arquivo"]

    c = j.setdefault("capa", {})
    c["foto"] = melhor(tema)
    c.setdefault("linha1", j["palavra_chave"].upper()[:24])
    c["destaque_v2"] = (str(c.get("destaque", "")) + " " + str(c.get("destaque2", ""))).strip()[:14]
    for s in j["secoes"]:
        if s.get("fundo") and s.get("card"):
            s["foto"] = melhor(s["h2"] + " " + s["card"] + " " + tema)
            s["card_alt"] = " ".join(str(s["card"]).split())   # texto completo vai para o alt (SEO)
            s["card"] = corta(s["card"], 28)
            s["card_itens"] = [corta((s.get("card_itens") or [""])[0], 30)]


# ---------------- registro de cada rodada (09/12/2026) ----------------
def registra(linhas_md, linha_csv=None):
    os.makedirs(LOGS, exist_ok=True)
    agora = f"{datetime.datetime.now(BR):%d/%m/%Y %H:%M}"
    with open(f"{LOGS}/ULTIMA_EXECUCAO.md", "w", encoding="utf-8") as f:
        f.write(f"# Última rodada da máquina de matérias — {agora}\n\n" + "\n".join(linhas_md) + "\n")
    if linha_csv:
        caminho = f"{LOGS}/HISTORICO_IAS.csv"
        hist = le_csv(caminho) if os.path.exists(caminho) else []
        grava_csv(caminho, hist + [linha_csv])


def modo_conferir():
    segredos, testes = IA.conferir()
    registra(["Só conferência: nenhuma matéria escrita, nenhuma cota gasta.", "",
              "## Segredos no repositório robo-materias-site", "| Segredo | Situação |", "|---|---|"] + segredos +
             ["", "## As chaves abrem?", "| IA | Resultado |", "|---|---|"] + (testes or ["| — | nenhuma chave de IA cadastrada |"]))
    print("\n".join(segredos + testes))


# ---------------- principal ----------------
def main():
    if "--conferir" in sys.argv:
        return modo_conferir()
    fila = le_csv(FILA)
    escolha = None
    if "--id" in sys.argv:
        alvo = sys.argv[sys.argv.index("--id") + 1]
        escolha = next((p for p in fila if p["id"] == alvo), None)
    else:
        hoje = f"{datetime.datetime.now(BR):%Y-%m-%d}"

        def dia(p):                                    # 07/12 (Ana): matéria no dia do vídeo da pauta; tema de data futura espera
            m = re.search(r"\d{4}-\d{2}-\d{2}", p.get("video_id", ""))
            return m.group(0) if m else "0000-00-00"
        prontas = [p for p in fila if p["status"].strip() == "pendente" and dia(p) <= hoje]
        # 09/12 (Ana): a cada 2 matérias normais, 1 da lista de achados (linha X: erros, Detran, casa, compras...)
        feitas = sorted([p for p in fila if p["status"].startswith("rascunho") and p.get("data")], key=lambda p: p["data"])
        vez_do_achado = len(feitas) >= 2 and all(p.get("linha") != "X" for p in feitas[-2:])
        achados = [p for p in prontas if p.get("linha") == "X"]
        normais = [p for p in prontas if p.get("linha") != "X"]
        if vez_do_achado and achados:
            escolha = achados[0]                                 # na ordem da fila
        else:
            escolha = max(normais or achados, key=dia) if (normais or achados) else None   # notícia quente primeiro
    if not escolha:
        print("Máquina: nenhuma pauta pendente na fila.")
        return
    perfis = json.load(open(PERFIS, encoding="utf-8"))
    perfil = perfis.get(escolha["canal"] or "aloinss")
    if not perfil or not perfil.get("ativo"):
        escolha["status"] = f"parado: canal {escolha['canal']} ainda não ligado"
        grava_csv(FILA, fila)
        print("Máquina:", escolha["status"])
        return
    M.WP = perfil["wp"]
    os.environ["WP_ALOINSS_USUARIO"] = os.environ.get(perfil["segredo_usuario"], "")
    os.environ["WP_ALOINSS_SENHA"] = os.environ.get(perfil["segredo_senha"], "")
    auth = (os.environ["WP_ALOINSS_USUARIO"], os.environ["WP_ALOINSS_SENHA"])
    print(f"Máquina: pauta {escolha['id']} — {escolha['tema']}")
    t = requests.get(f"{M.WP}/wp/v2/users/me", auth=auth, headers=UA, timeout=60)   # 08/12: confere a senha ANTES de gastar o Gemini
    print(f"Máquina: login no site {perfil['site']}: {t.status_code} usuário_len={len(auth[0])} senha_len={len(auth[1])} {t.text[:200]}")
    if t.status_code != 200:
        registra([f"- Pauta {escolha['id']}: o login no site {perfil['site']} falhou ({t.status_code}). Nenhuma IA foi usada."])
        sys.exit(1)

    fontes = [(u, texto_da_fonte(u)) for u in escolha["fontes"].split() if u.startswith("http")]
    memoria = memoria_ligada(escolha["tema"] + " " + escolha["palavra_chave"])
    internas = materias_do_site(auth, escolha["palavra_chave"], escolha["tema"])
    internas += [{"titulo": m["assunto"], "link": m["link"], "data": m["data"]} for m in memoria if m.get("link")]
    fontes_txt = " ".join(t for _, t in fontes)
    memoria_txt = " ".join(m["numeros"] + " " + m["resumo"] for m in memoria) + " " + " ".join(x["link"] for x in internas)

    def nota(jj, pp):
        q = dict(jj, secoes=[dict(s, html=re.sub(r"(?s)<script.*?</script>", "", s.get("html", ""))) for s in jj["secoes"]])
        n, pal = M.conta_kw(q)
        lo, hi = (1800, 2500) if escolha.get('linha') == 'E' else (1000, 1400)
        return len(pp) * 10 + abs(100 * n / max(pal, 1) - 1.0) * 20 + (max(0, lo - pal) + max(0, pal - hi)) / 100

    j, prob, melhor, quem = None, None, None, []
    for tentativa in range(3):      # 09/12: repositório público (minutos grátis) — até 3 escritas; passou de 1.400 palavras = reescreve
        j, ia, modelo_ia = escreve(escolha, perfil, fontes, memoria, internas, prob, j)
        j["_ia"], j["_modelo_ia"] = ia, modelo_ia
        quem.append(f"{IA.NOMES.get(ia, ia)} / {modelo_ia}")
        if escolha["palavra_chave"]:
            j["palavra_chave"] = escolha["palavra_chave"]
        prob = confere(j, fontes_txt, memoria_txt, escolha.get('linha') == 'E')
        print(f"Máquina: tentativa {tentativa + 1}: {len(prob)} problema(s)", prob)
        if melhor is None or nota(j, prob) < nota(*melhor):      # guarda a melhor versão, não a última
            melhor = (json.loads(json.dumps(j)), prob)
        graves = [p for p in prob if not re.match(r"o texto tem \d+ palavras|a palavra-chave exata", p)]   # texto LONGO conta como grave
        if not graves:
            break
    j, prob = melhor
    ia, modelo_ia = j.pop("_ia", ""), j.pop("_modelo_ia", "")
    if prob and any("não está nas fontes" in p for p in prob):     # número sem fonte nunca vai ao site
        for s in j["secoes"]:
            s.pop("painel", None)
        print("Máquina: painel retirado (números sem fonte)")

    j = M.ajeita_seo(j)
    j["titulo_seo"] = j["titulo_seo"].replace(" — confirmado", "")          # palavra forte vem do texto, não colada no fim
    if escolha.get("post_id", "").strip().isdigit():                          # pauta refeita: atualiza o mesmo rascunho
        j["post_id"] = int(escolha["post_id"])
        j["reaproveitar_imagens"] = True
    j["slug"] = re.sub(r"[^a-z0-9]+", "-", M._norm(j["palavra_chave"])).strip("-")[:45]
    if escolha.get("categoria"):                       # 09/12: categoria definida na fila vale mais que a do Gemini
        j["categoria"] = escolha["categoria"]
    j["autoria"] = perfil["autoria"].format(data=f"{datetime.datetime.now(BR):%d/%m/%Y}")
    if re.fullmatch(r"[\w-]{11}", escolha.get("video_id", "").strip()):    # só id do YouTube; "pauta inss 2026-12-09" é a origem
        j["video_id"] = escolha["video_id"].strip()
    url = f"{perfil['site']}/{j['slug']}/"
    emprest = re.search(r"empr[eé]stimo|consignado", M._norm(escolha["tema"] + " " + escolha["palavra_chave"]))
    j["cta"] = C.cta(url, j["titulo"], perfil["whatsapp_grupo"], perfil.get("youtube", ""), perfil["simulacao"] if emprest else "")
    escolhe_fotos(j, escolha["tema"] + " " + escolha["palavra_chave"])
    nums = " | ".join(k.get("valor", "") + " " + k.get("rotulo", "") for s in j["secoes"] for k in (s.get("painel") or {}).get("kpis", []))
    tipo_ig = next((s["infografico"].get("tipo", "") for s in j["secoes"] if s.get("infografico")), "")
    j["infografico_video"] = next((json.loads(json.dumps(s["infografico"])) for s in j["secoes"] if s.get("infografico")), None)  # o vídeo do boletim usa o mesmo
    j = monta_componentes(j)

    pasta = f"{BASE}/{datetime.datetime.now(BR):%Y-%m-%d}_{j['slug']}"
    os.makedirs(pasta, exist_ok=True)
    j["escrito_por"] = f"{IA.NOMES.get(ia, ia)} / {modelo_ia}"     # 09/12 (Ana): toda matéria registra qual IA escreveu
    json.dump(j, open(f"{pasta}/materia.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pid = P.main(pasta)

    escolha.update(status="rascunho" + (" (revisar: " + "; ".join(prob)[:180] + ")" if prob else ""), post_id=str(pid),
                   data=f"{datetime.datetime.now(BR):%Y-%m-%d %H:%M}", ia=j["escrito_por"])
    grava_csv(FILA, fila)
    mem = le_csv(MEMO)
    mem.append({"assunto": escolha["tema"], "data": f"{datetime.datetime.now(BR):%Y-%m-%d}", "resumo": " ".join(j.get("resumo", []))[:300],
                "numeros": nums, "situacao": "rascunho para aprovar", "proximos_passos": "", "post_id": str(pid),
                "link": f"{perfil['site']}/{j['slug']}/", "fontes": " | ".join(f["nome"] for f in j.get("fontes", []))[:200],
                "ia": j["escrito_por"]})
    grava_csv(MEMO, mem)
    uso = le_csv(USO_IG)
    uso.append({"data": f"{datetime.datetime.now(BR):%Y-%m-%d}", "onde": "site", "post_ou_video": str(pid), "tipo": tipo_ig, "assunto": escolha["tema"]})
    grava_csv(USO_IG, uso)
    q = dict(j, secoes=[dict(s, html=re.sub(r"(?s)<script.*?</script>", "", s.get("html", ""))) for s in j["secoes"]])
    palavras = M.conta_kw(q)[1]
    link = f"{perfil['site']}/?p={pid}&preview=true"
    registra([f"- Pauta {escolha['id']}: {escolha['tema']}", f"- Site: {perfil['site']}",
              f"- **Escrita por: {j['escrito_por']}**", f"- Tentativas: {' → '.join(quem)}",
              f"- Palavras: {palavras}", f"- Rascunho {pid}: {link}",
              f"- Conferência: {'tudo certo' if not prob else 'revisar — ' + '; '.join(prob)}",
              f"- IA forçada no teste: {os.environ.get('IA_FORCADA') or 'não (ordem normal)'}"],
             {"data": f"{datetime.datetime.now(BR):%Y-%m-%d %H:%M}", "pauta": escolha["id"], "site": perfil["site"],
              "ia": j["escrito_por"], "forcada": os.environ.get("IA_FORCADA", ""), "tentativas": str(len(quem)),
              "palavras": str(palavras), "post_id": str(pid), "problemas": "; ".join(prob)[:300]})
    print(f"Máquina: pronto — rascunho {pid} escrito por {j['escrito_por']}: {link}")


if __name__ == "__main__":
    main()
