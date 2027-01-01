"""APIs grátis e SEM cadastro (14/12/2026, Ana: "pode instalar todos"). Nenhuma chave, nenhum custo.
Cada função devolve dados simples (dict/list). Uso direto:  python3 apis_gratis.py <funcao> <arg1> <arg2> ...
Ou pelo robô de consulta: crie consultas/pedidos/<nome>.json = {"funcao": "ibge_municipio", "args": ["Campo Largo", "PR"]}
e a resposta sai em consultas/respostas/<nome>.json (robô consulta-api.yml)."""
import sys, json, re, datetime, html, requests

UA = {"User-Agent": "Mozilla/5.0 (robo Alo INSS; aloinss.com; contato alo.meuinss@gmail.com)"}
T = 60


def _get(url, **kw):
    h = {**UA, **kw.pop("headers", {})}; to = kw.pop("timeout", T)
    for tentativa in range(4):  # 429/503 = serviço cheio: espera e tenta de novo
        r = requests.get(url, headers=h, timeout=to, **kw)
        if r.status_code not in (429, 502, 503) or tentativa == 3: break
        __import__("time").sleep(8 * (tentativa + 1))
    r.raise_for_status(); return r


# ---------------- leis e justiça ----------------
def lexml(termo, n=5):
    """Leis/normas oficiais. Ex.: lexml("lei 15.497 2026")."""
    itens = []
    for q in (f'dc.title all "{termo}"', f'dc.description all "{termo}"', f'urn any "{termo}"', termo):
        r = _get("https://www.lexml.gov.br/busca/SRU", params={"operation": "searchRetrieve", "version": "1.1", "query": q, "maximumRecords": n})
        itens = re.findall(r"<srw:recordData>(.*?)</srw:recordData>", r.text, re.S)
        if itens: break
    out = []
    for it in itens:
        g = lambda tag: html.unescape((re.search(rf"<dc:{tag}[^>]*>(.*?)</dc:{tag}>", it, re.S) or [None, ""])[1]).strip()
        urn = (re.search(r"<urn>(.*?)</urn>", it) or [None, ""])[1]
        out.append({"titulo": g("title"), "data": g("date"), "descricao": g("description")[:300], "urn": urn,
                    "link": f"https://www.lexml.gov.br/urn/{urn}" if urn else ""})
    return out


def _datajud_chave():
    """A chave pública é divulgada pelo próprio CNJ e pode mudar: o robô lê a atual na página oficial."""
    for u in ("https://datajud-wiki.cnj.jus.br/api-publica/acesso", "https://datajud-wiki.cnj.jus.br/api-publica/acesso/"):
        try:
            txt = re.sub(r"<[^>]+>", " ", _get(u).text)   # 31/12: tira as marcações do site antes de procurar
            m = re.search(r"APIKey\s+([A-Za-z0-9+/=]{30,})", txt)
            if m: return m.group(1)
        except Exception as e:
            print("DataJud: não li a chave em", u, str(e)[:80])
    return DATAJUD_CHAVE_DIVULGADA


DATAJUD_CHAVE_DIVULGADA = "TXpyMllLSUJIOW84aDU4bldtY2M6ZnQxaTN0WkxRcENaanQzWU9aRGw2dw=="  # divulgada pelo CNJ na wiki pública; pode mudar


def datajud_teste(tribunal="trf3"):
    r = requests.post(f"https://api-publica.datajud.cnj.jus.br/api_publica_{tribunal}/_search",
                      headers={**UA, "Authorization": "APIKey " + _datajud_chave(), "Content-Type": "application/json"},
                      json={"size": 1, "query": {"match_all": {}}}, timeout=T)
    r.raise_for_status(); return r.json().get("hits", {}).get("total", {})


def datajud(numero_processo, tribunal="trf3"):
    """Andamento de um processo (só dados). tribunal = trf1..trf6, tjsp, stj… Ex.: datajud("00000000020238260000", "tjsp")."""
    num = re.sub(r"\D", "", numero_processo)
    r = requests.post(f"https://api-publica.datajud.cnj.jus.br/api_publica_{tribunal}/_search",
                      headers={**UA, "Authorization": "APIKey " + _datajud_chave(), "Content-Type": "application/json"},
                      json={"query": {"match": {"numeroProcesso": num}}}, timeout=T)
    r.raise_for_status()
    hits = r.json().get("hits", {}).get("hits", [])
    out = []
    for h in hits:
        s = h["_source"]; movs = sorted(s.get("movimentos", []), key=lambda m: m.get("dataHora", ""), reverse=True)
        out.append({"processo": s.get("numeroProcesso"), "classe": (s.get("classe") or {}).get("nome"), "orgao": (s.get("orgaoJulgador") or {}).get("nome"),
                    "ultima_atualizacao": s.get("dataHoraUltimaAtualizacao"), "ultimos_movimentos": [(m.get("dataHora"), m.get("nome")) for m in movs[:5]]})
    return out


# ---------------- cidades, mapas, CEP ----------------
_MUN = None
def ibge_municipio(nome, uf=""):
    """Código, UF e população estimada de uma cidade. Ex.: ibge_municipio("Campo Largo", "PR")."""
    global _MUN
    if _MUN is None: _MUN = _get("https://servicodados.ibge.gov.br/api/v1/localidades/municipios").json()
    norm = lambda t: re.sub(r"[^a-z]", "", __import__("unicodedata").normalize("NFKD", t).encode("ascii", "ignore").decode().lower())
    cands = [m for m in _MUN if norm(m["nome"]) == norm(nome) and (not uf or m["microrregiao"]["mesorregiao"]["UF"]["sigla"] == uf.upper())]
    if not cands: return None
    m = cands[0]; cod = m["id"]; pop = None
    try:
        d = _get(f"https://servicodados.ibge.gov.br/api/v3/agregados/6579/periodos/-1/variaveis/9324", params={"localidades": f"N6[{cod}]"}).json()
        serie = d[0]["resultados"][0]["series"][0]["serie"]; ano = max(serie); pop = (ano, int(serie[ano]))
    except Exception as e:
        print("IBGE população:", str(e)[:80])
    return {"codigo": cod, "nome": m["nome"], "uf": m["microrregiao"]["mesorregiao"]["UF"]["sigla"], "populacao": pop}


def nominatim(lugar):
    """Latitude/longitude de um lugar (para o zoom no mapa dos regionais). Uso leve: 1 por segundo."""
    d = _get("https://nominatim.openstreetmap.org/search", params={"q": lugar, "format": "json", "limit": 1, "countrycodes": "br"}).json()
    return {"lat": float(d[0]["lat"]), "lon": float(d[0]["lon"]), "nome": d[0]["display_name"]} if d else None


def overpass_inss(cidade, uf=""):
    """Agências do INSS e CRAS de uma cidade no OpenStreetMap."""
    q = f'[out:json][timeout:50];area["name"="{cidade}"]["boundary"="administrative"]["admin_level"="8"]->.a;(nwr(area.a)["name"~"INSS|CRAS",i];);out center 50;'
    r = None
    for u in ("https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter", "https://overpass.private.coffee/api/interpreter"):
        try:
            r = requests.post(u, data={"data": q}, headers={"User-Agent": "AloINSS-robo/1.0 (alo.meuinss@gmail.com)", "Accept": "*/*"}, timeout=90); r.raise_for_status(); break
        except Exception as e:
            print("Overpass:", u, str(e)[:80]); r = None
    if r is None: raise RuntimeError("Overpass indisponível")
    return [{"nome": e.get("tags", {}).get("name"), "endereco": e.get("tags", {}).get("addr:street", ""),
             "lat": e.get("lat") or e.get("center", {}).get("lat"), "lon": e.get("lon") or e.get("center", {}).get("lon")} for e in r.json().get("elements", [])]


def cep(numero):
    """Endereço pelo CEP: BrasilAPI e, se falhar, ViaCEP."""
    n = re.sub(r"\D", "", numero)
    try: return _get(f"https://brasilapi.com.br/api/cep/v2/{n}").json()
    except Exception: return _get(f"https://viacep.com.br/ws/{n}/json/").json()


def viacep(numero): return _get(f"https://viacep.com.br/ws/{re.sub(r'[^0-9]', '', numero)}/json/").json()


def feriados(ano=None):
    """Feriados nacionais (mudam a data do pagamento do INSS)."""
    return _get(f"https://brasilapi.com.br/api/feriados/v1/{ano or datetime.date.today().year}").json()


def cnpj(numero): return _get(f"https://brasilapi.com.br/api/cnpj/v1/{re.sub(r'[^0-9]', '', numero)}").json()


# ---------------- economia e câmbio ----------------
def ptax(data=None):
    """Dólar oficial (PTAX) do dia; se não houve cotação, volta até 7 dias."""
    d = datetime.datetime.strptime(data, "%d/%m/%Y").date() if data else datetime.date.today()
    for _ in range(8):
        v = _get("https://olinda.bcb.gov.br/olinda/servico/PTAX/versao/v1/odata/CotacaoDolarDia(dataCotacao=@d)",
                 params={"@d": f"'{d:%m-%d-%Y}'", "$format": "json"}).json().get("value", [])
        if v: return {"data": f"{d:%d/%m/%Y}", "compra": v[0]["cotacaoCompra"], "venda": v[0]["cotacaoVenda"]}
        d -= datetime.timedelta(days=1)


def frankfurter(base="EUR", para="BRL"):
    """Câmbio de referência (euro, peso, libra…)."""
    for u in ("https://api.frankfurter.dev/v1/latest", "https://api.frankfurter.app/latest"):
        try: return _get(u, params={"base": base, "symbols": para}).json()
        except Exception as e: print("Frankfurter:", u, str(e)[:60])


def ipeadata(codigo="PRECOS12_IPCA12", ultimos=12):
    """Série do Ipeadata (ex.: PRECOS12_IPCA12 = IPCA mensal)."""
    v = _get(f"http://www.ipeadata.gov.br/api/odata4/ValoresSerie(SERCODIGO='{codigo}')").json().get("value", [])
    return [(x["VALDATA"][:10], x["VALVALOR"]) for x in v[-int(ultimos):]]


def banco_mundial(indicador="SP.DYN.LE00.IN", pais="BR", anos=5):
    """Indicador do Banco Mundial (ex.: SP.DYN.LE00.IN = expectativa de vida)."""
    d = _get(f"https://api.worldbank.org/v2/country/{pais}/indicator/{indicador}", params={"format": "json", "mrv": anos}).json()
    return [(x["date"], x["value"], x["country"]["value"]) for x in (d[1] if len(d) > 1 and d[1] else [])]


def ocde_temas(busca="pension"):
    """Lista os temas (dataflows) da OCDE que contêm a palavra — para achar o código certo antes de consultar."""
    t = _get("https://sdmx.oecd.org/public/rest/dataflow/all", headers={"Accept": "application/vnd.sdmx.structure+json"}, timeout=120).json()
    fl = t.get("data", {}).get("dataflows", [])
    return [(f"{x['agencyID']},{x['id']},{x['version']}", x.get("name")) for x in fl if busca.lower() in str(x.get("name", "")).lower()][:20]


def ocde(dataflow="OECD.SDD.TPS,DSD_PDB@DF_PDB_LV,1.0", chave="BRA+PRT+CHL+USA......", ultimos=1):
    """Estatística da OCDE em CSV (SDMX). Dataflow/chave variam por tema."""
    r = _get(f"https://sdmx.oecd.org/public/rest/data/{dataflow}/{chave}", params={"lastNObservations": ultimos, "format": "csvfilewithlabels"}, timeout=120)
    return r.text[:5000]


def oms(indicador="WHOSIS_000001", pais="BRA"):
    """Indicador da OMS (ex.: WHOSIS_000001 = expectativa de vida)."""
    v = _get(f"https://ghoapi.azureedge.net/api/{indicador}", params={"$filter": f"SpatialDim eq '{pais}'"}).json().get("value", [])
    return sorted([(x.get("TimeDim"), x.get("Dim1"), x.get("NumericValue")) for x in v], reverse=True)[:12]


# ---------------- conhecimento, ciência, notícias ----------------
def wikipedia(titulo, lang="pt"):
    """Resumo de um verbete (fatos e datas para conferir roteiros)."""
    d = _get(f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{requests.utils.quote(titulo.replace(' ', '_'))}").json()
    return {"titulo": d.get("title"), "resumo": d.get("extract"), "link": d.get("content_urls", {}).get("desktop", {}).get("page")}


def wikipedia_busca(termo, lang="pt", n=5):
    d = _get(f"https://{lang}.wikipedia.org/w/api.php", params={"action": "query", "list": "search", "srsearch": termo, "format": "json", "srlimit": n}).json()
    return [x["title"] for x in d["query"]["search"]]


def gdelt(termo="Brazil", lingua="english", dias=7, n=25):
    """Notícias do mundo sobre um assunto (para política e canais em outra língua)."""
    d = _get("https://api.gdeltproject.org/api/v2/doc/doc", params={"query": f"{termo} sourcelang:{lingua}", "mode": "artlist",
             "maxrecords": n, "format": "json", "timespan": f"{dias}d", "sort": "hybridrel"}, timeout=90).json()
    return [{"titulo": a.get("title"), "site": a.get("domain"), "data": a.get("seendate"), "link": a.get("url")} for a in d.get("articles", [])]


def crossref(termo, n=3):
    d = _get("https://api.crossref.org/works", params={"query": termo, "rows": n, "mailto": "alo.meuinss@gmail.com"}).json()
    return [{"titulo": (i.get("title") or [""])[0], "ano": (i.get("issued", {}).get("date-parts") or [[None]])[0][0], "doi": i.get("DOI")} for i in d["message"]["items"]]


def pubmed(termo, n=5):
    ids = _get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", params={"db": "pubmed", "term": termo, "retmode": "json", "retmax": n}).json()["esearchresult"]["idlist"]
    if not ids: return []
    s = _get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi", params={"db": "pubmed", "id": ",".join(ids), "retmode": "json"}).json()["result"]
    return [{"titulo": s[i]["title"], "ano": s[i].get("pubdate", "")[:4], "link": f"https://pubmed.ncbi.nlm.nih.gov/{i}/"} for i in ids]


def europepmc(termo, n=5):
    d = _get("https://www.ebi.ac.uk/europepmc/webservices/rest/search", params={"query": termo, "format": "json", "pageSize": n}).json()
    return [{"titulo": r.get("title"), "ano": r.get("pubYear"), "aberto": r.get("isOpenAccess"), "link": f"https://europepmc.org/article/{r.get('source')}/{r.get('id')}"} for r in d.get("resultList", {}).get("result", [])]


def alimento(busca_ou_codigo):
    """Open Food Facts: produto por código de barras ou por nome (Chef de Chinelo)."""
    if re.fullmatch(r"\d{8,14}", busca_ou_codigo):
        p = _get(f"https://world.openfoodfacts.org/api/v2/product/{busca_ou_codigo}.json").json().get("product", {})
        ps = [p] if p else []
    else:
        ps = _get("https://world.openfoodfacts.org/cgi/search.pl", params={"search_terms": busca_ou_codigo, "json": 1, "page_size": 3, "cc": "br"}).json().get("products", [])
    return [{"nome": p.get("product_name"), "marca": p.get("brands"), "acucar_100g": p.get("nutriments", {}).get("sugars_100g"),
             "sodio_100g": p.get("nutriments", {}).get("sodium_100g"), "nutriscore": p.get("nutriscore_grade")} for p in ps]


# ---------------- clima, site, código ----------------
CAPITAIS = {"São Paulo": (-23.55, -46.63), "Rio de Janeiro": (-22.91, -43.17), "Belo Horizonte": (-19.92, -43.94), "Brasília": (-15.79, -47.88),
            "Salvador": (-12.97, -38.50), "Fortaleza": (-3.73, -38.52), "Recife": (-8.05, -34.88), "Porto Alegre": (-30.03, -51.23),
            "Curitiba": (-25.43, -49.27), "Manaus": (-3.10, -60.02), "Belém": (-1.46, -48.50), "Goiânia": (-16.68, -49.25),
            "Cuiabá": (-15.60, -56.10), "Campo Grande": (-20.46, -54.62), "Teresina": (-5.09, -42.80), "Florianópolis": (-27.59, -48.55)}


def clima_alertas(min_calor=35, max_frio=8):
    """Capitais com calor (máx ≥ 35 °C) ou frio (mín ≤ 8 °C) nos próximos 7 dias. Open-Meteo: grátis só para uso NÃO comercial (pauta)."""
    out = []
    for cid, (la, lo) in CAPITAIS.items():
        d = _get("https://api.open-meteo.com/v1/forecast", params={"latitude": la, "longitude": lo, "daily": "temperature_2m_max,temperature_2m_min",
                 "timezone": "America/Sao_Paulo", "forecast_days": 7}).json()["daily"]
        for dia, mx, mn in zip(d["time"], d["temperature_2m_max"], d["temperature_2m_min"]):
            if mx is not None and mx >= min_calor: out.append((dia, cid, "CALOR", mx))
            if mn is not None and mn <= max_frio: out.append((dia, cid, "FRIO", mn))
    return sorted(out)


def pagespeed(url="https://aloinss.com", estrategia="mobile"):
    """Nota de desempenho do Google (0–100) e o que mais pesa. Sem chave a cota é dividida com o mundo todo;
    com a chave grátis PAGESPEED_KEY (Google Cloud) fica garantido."""
    p = {"url": url, "strategy": estrategia, "category": "performance"}
    if __import__("os").environ.get("PAGESPEED_KEY"): p["key"] = __import__("os").environ["PAGESPEED_KEY"]
    d = _get("https://www.googleapis.com/pagespeedonline/v5/runPagespeed", params=p, timeout=120).json()
    lh = d["lighthouseResult"]; nota = round((lh["categories"]["performance"]["score"] or 0) * 100)
    piores = sorted([(a.get("score") if a.get("score") is not None else 1, a["title"]) for a in lh["audits"].values()
                     if a.get("scoreDisplayMode") == "metricSavings" and (a.get("score") or 1) < 0.9])[:5]
    return {"url": url, "nota": nota, "lcp": lh["audits"]["largest-contentful-paint"]["displayValue"], "melhorar": [t for _, t in piores]}


def osv(pacote="requests", versao="2.25.0", ecossistema="PyPI"):
    r = requests.post("https://api.osv.dev/v1/query", json={"package": {"name": pacote, "ecosystem": ecossistema}, "version": versao}, headers=UA, timeout=T); r.raise_for_status()
    return [{"id": v["id"], "resumo": v.get("summary", "")} for v in r.json().get("vulns", [])]


def stackexchange(pergunta, n=5):
    d = _get("https://api.stackexchange.com/2.3/search/advanced", params={"q": pergunta, "site": "stackoverflow", "order": "desc", "sort": "relevance", "pagesize": n}).json()
    return [{"titulo": html.unescape(i["title"]), "link": i["link"], "respondida": i.get("is_answered")} for i in d.get("items", [])]


# ======================= 15/12/2026: mais 22 APIs sem chave (levantamento do Claude; Ana: "vamos colocar todas") =======================
import os, xml.etree.ElementTree as ET
ARQ = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "consultas", "arquivos")


def _rss(url, n=15):
    t = _get(url, timeout=60).text
    t = re.sub(r"^[^<]+", "", t)
    root = ET.fromstring(t.encode("utf-8"))
    ns = {"a": "http://www.w3.org/2005/Atom", "media": "http://search.yahoo.com/mrss/", "ht": "https://trends.google.com/trending/rss"}
    itens = root.findall(".//item") or root.findall(".//a:entry", ns)
    out = []
    for i in itens[:n]:
        tit = (i.findtext("title") or i.findtext("a:title", namespaces=ns) or "").strip()
        lk = i.findtext("link") or ((i.find("a:link", ns).get("href")) if i.find("a:link", ns) is not None else "")
        dt = i.findtext("pubDate") or i.findtext("a:published", namespaces=ns) or ""
        extra = i.findtext("ht:approx_traffic", namespaces=ns) or ""
        out.append({"titulo": html.unescape(tit), "link": (lk or "").strip(), "data": dt, "extra": extra})
    return out


def google_noticias(busca="INSS", n=15):
    """Notícias novas do Google Notícias (Brasil) sobre o assunto."""
    return _rss(f"https://news.google.com/rss/search?q={requests.utils.quote(busca)}+when:1d&hl=pt-BR&gl=BR&ceid=BR:pt-419", n)


def google_trends(pais="BR", n=20):
    """O que o país está buscando agora (Google Trends)."""
    return _rss(f"https://trends.google.com/trending/rss?geo={pais}", n)


# gov.br não tem RSS aberto (404 em 15/12): as notícias oficiais vêm pelo Google Notícias filtrado no site do órgão
FEEDS_OFICIAIS = {"INSS": "site:gov.br/inss", "Previdência": "site:gov.br/previdencia", "MDS": "site:gov.br/mds",
                  "Agência Brasil": "https://agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml"}


def noticias_oficiais(fonte="INSS", n=10):
    u = FEEDS_OFICIAIS[fonte]
    if u.startswith("http"): return _rss(u, n)
    return _rss(f"https://news.google.com/rss/search?q={requests.utils.quote(u)}+when:7d&hl=pt-BR&gl=BR&ceid=BR:pt-419", n)


def youtube_canal_rss(channel_id, n=5):
    """Últimos vídeos de um canal (concorrente) sem gastar cota do YouTube."""
    return _rss(f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}", n)


def wikipedia_mais_lidos(lang="pt", n=20):
    d = (datetime.date.today() - datetime.timedelta(days=1))
    j = _get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top/{lang}.wikipedia/all-access/{d:%Y/%m/%d}").json()
    arts = [a for a in j["items"][0]["articles"] if ":" not in a["article"] and a["article"] not in ("Main_Page", "Wikipédia:Página_principal", "Especial:Pesquisar")]
    return [(a["article"].replace("_", " "), a["views"]) for a in arts[:n]]


def mds_municipio(codigo_ibge):
    """Dados sociais do município no MDS/SAGI (BPC, Bolsa Família…). Campos variam: devolve o registro mais recente."""
    c6 = str(codigo_ibge)[:6]
    d = _get("https://aplicacoes.mds.gov.br/sagi/servicos/misocial", params={"q": f"codigo_ibge:{c6}", "rows": 1, "sort": "anomes_s desc", "wt": "json"}, timeout=90).json()
    docs = d.get("response", {}).get("docs", [])
    return {k: v for k, v in (docs[0].items() if docs else []) if any(p in k.lower() for p in ("bpc", "bolsa", "anomes", "municipio", "codigo", "idoso", "deficien"))}


def dados_gov(busca="INSS benefícios município", n=5):
    """Catálogo de dados abertos do governo (conjuntos sobre o assunto)."""
    d = _get("https://dados.gov.br/api/3/action/package_search", params={"q": busca, "rows": n}).json()
    return [{"titulo": p.get("title"), "orgao": (p.get("organization") or {}).get("title"), "link": f"https://dados.gov.br/dados/conjuntos-dados/{p.get('name')}"} for p in d["result"]["results"]]


def tcu_acordaos(n=10):
    """Últimos acórdãos do TCU (decisões sobre gastos públicos)."""
    d = _get("https://dados-abertos.apps.tcu.gov.br/api/acordao/recupera-acordaos", params={"inicio": 0, "quantidade": n}, timeout=90).json()
    return [{"titulo": a.get("titulo") or a.get("tipo"), "data": a.get("dataSessao"), "resumo": (a.get("sumario") or "")[:300], "link": a.get("urlAcordao") or a.get("urlArquivo")} for a in d]


def wayback(url, data=""):
    """Versão antiga de uma página (data = AAAAMMDD; vazio = a mais recente)."""
    d = _get("https://archive.org/wayback/available", params={"url": url, "timestamp": data}).json()
    return d.get("archived_snapshots", {}).get("closest")


def nasa_imagens(busca="moon", n=5, tipo="image"):
    """NASA: fotos e vídeos em domínio público (tipo image ou video)."""
    d = _get("https://images-api.nasa.gov/search", params={"q": busca, "media_type": tipo, "page_size": n}).json()
    out = []
    for it in d["collection"]["items"][:n]:
        dd = it["data"][0]; lk = (it.get("links") or [{}])[0].get("href")
        out.append({"titulo": dd.get("title"), "data": dd.get("date_created", "")[:10], "id": dd.get("nasa_id"), "preview": lk,
                    "arquivos": it.get("href")})
    return out


def museu_met(busca="Brazil", n=5):
    """Museu Metropolitano: obras e fotos em domínio público (com imagem)."""
    ids = (_get("https://collectionapi.metmuseum.org/public/collection/v1/search", params={"q": busca, "hasImages": "true"}).json().get("objectIDs") or [])[:n * 3]
    out = []
    for i in ids:
        o = _get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}").json()
        if o.get("isPublicDomain") and o.get("primaryImage"):
            out.append({"titulo": o.get("title"), "data": o.get("objectDate"), "imagem": o.get("primaryImage"), "link": o.get("objectURL")})
        if len(out) >= n: break
    return out


def art_institute(busca="landscape", n=5):
    d = _get("https://api.artic.edu/api/v1/artworks/search", headers={"AIC-User-Agent": "AloINSS-robo (alo.meuinss@gmail.com)"}, params={"q": busca, "limit": n, "fields": "id,title,date_display,image_id,is_public_domain",
             "query[term][is_public_domain]": "true"}).json()
    return [{"titulo": a["title"], "data": a.get("date_display"), "imagem": f"https://www.artic.edu/iiif/2/{a['image_id']}/full/1686,/0/default.jpg"} for a in d["data"] if a.get("image_id")]


def biblioteca_congresso(busca="Brazil", n=5):
    """Biblioteca do Congresso dos EUA: fotos e mapas históricos (conferir 'rights' de cada um)."""
    d = _get("https://www.loc.gov/photos/", params={"q": busca, "fo": "json", "c": n}).json()
    return [{"titulo": r.get("title"), "data": r.get("date"), "imagem": (r.get("image_url") or [None])[-1], "link": r.get("url")} for r in d.get("results", [])[:n]]


def wikidata(busca, lang="pt", n=3):
    d = _get("https://www.wikidata.org/w/api.php", params={"action": "wbsearchentities", "search": busca, "language": lang, "format": "json", "limit": n}).json()
    return [{"id": x["id"], "nome": x.get("label"), "descricao": x.get("description")} for x in d.get("search", [])]


def wikidata_sparql(consulta):
    """Consulta livre ao Wikidata (SPARQL)."""
    d = _get("https://query.wikidata.org/sparql", params={"query": consulta, "format": "json"}, timeout=90).json()
    return [{k: v["value"] for k, v in b.items()} for b in d["results"]["bindings"]][:50]


def livros_dominio_publico(busca, idioma="pt", n=5):
    """Projeto Gutenberg (Gutendex): livros em domínio público."""
    d = _get("https://gutendex.com/books", params={"search": busca, "languages": idioma}).json()
    return [{"titulo": b["title"], "autor": ", ".join(a["name"] for a in b.get("authors", [])), "texto": b["formats"].get("text/plain; charset=utf-8") or b["formats"].get("text/plain; charset=us-ascii")} for b in d["results"][:n]]


def feriados_mundo(pais="US", ano=None):
    d = _get(f"https://date.nager.at/api/v3/PublicHolidays/{ano or datetime.date.today().year}/{pais}").json()
    return [(x["date"], x["localName"], x["name"]) for x in d]


def qr_code(texto, nome="qr.png", tamanho=800):
    """Gera QR Code (PNG) em consultas/arquivos/."""
    os.makedirs(ARQ, exist_ok=True)
    r = _get("https://api.qrserver.com/v1/create-qr-code/", params={"size": f"{tamanho}x{tamanho}", "data": texto, "margin": 10})
    p = os.path.join(ARQ, nome); open(p, "wb").write(r.content); return p


def traduzir(texto, de="pt", para="en"):
    """MyMemory: tradução grátis (cota diária pequena)."""
    d = _get("https://api.mymemory.translated.net/get", params={"q": texto[:480], "langpair": f"{de}|{para}", "de": "alo.meuinss@gmail.com"}).json()
    return d["responseData"]["translatedText"]


def dicionario_ingles(palavra):
    d = _get(f"https://api.dictionaryapi.dev/api/v2/entries/en/{palavra}").json()
    return [{"palavra": e["word"], "fonetica": e.get("phonetic"), "sentido": e["meanings"][0]["definitions"][0]["definition"]} for e in d[:2]]


def musicas_ccmixter(tags="instrumental", n=5):
    """ccMixter: músicas Creative Commons (conferir licença: só 'by' ou 'by-sa', sem 'nc' se for monetizado)."""
    d = _get("https://ccmixter.org/api/query", params={"f": "json", "tags": tags, "limit": n * 2, "sort": "rank"}).json()
    out = []
    for m in d:
        lic = m.get("license_url", "")
        arq = next((f.get("download_url") for f in m.get("files", []) if str(f.get("download_url", "")).endswith(".mp3")), None)
        out.append({"titulo": m.get("upload_name"), "artista": m.get("user_name"), "licenca": lic, "comercial_ok": "-nc" not in lic, "mp3": arq, "pagina": m.get("file_page_url")})
    return out[:n]


def imagem_pollinations(prompt, nome="imagem.jpg", largura=1080, altura=1920):
    """Plano B de imagem por IA (sem chave). Qualidade abaixo do ChatGPT/Gemini."""
    os.makedirs(ARQ, exist_ok=True)
    r = _get(f"https://image.pollinations.ai/prompt/{requests.utils.quote(prompt)}", params={"width": largura, "height": altura, "nologo": "true", "seed": 7}, timeout=180)
    p = os.path.join(ARQ, nome); open(p, "wb").write(r.content); return p


def voz_edge(texto, nome="voz.mp3", voz="pt-BR-FranciscaNeural"):
    """Plano B de voz (Microsoft Edge, não oficial). Vozes: pt-BR-FranciscaNeural, pt-BR-AntonioNeural, en-US-JennyNeural, es-ES-ElviraNeural…"""
    import asyncio, edge_tts
    os.makedirs(ARQ, exist_ok=True); p = os.path.join(ARQ, nome)
    asyncio.run(edge_tts.Communicate(texto, voz).save(p)); return p


if __name__ == "__main__":
    f = globals()[sys.argv[1]]
    print(json.dumps(f(*sys.argv[2:]), ensure_ascii=False, indent=1, default=str))


def ver_pagina(url, n=1500, perto=""):
    """Diagnóstico: status e começo de uma página (ou os trechos perto de uma palavra)."""
    try:
        r = _get(url)
        if perto: return {"status": r.status_code, "trechos": [r.text[max(0, m.start() - 200):m.start() + 300] for m in re.finditer(perto, r.text)][:6]}
        return {"status": r.status_code, "inicio": r.text[:n]}
    except Exception as e:
        return {"erro": str(e)[:300]}


def camara_projetos(termo, n=10):
    """Projetos de lei na Câmara (grátis, sem chave) — substitui o LexML, que o Senado bloqueou com verificação anti-robô (31/12/2026).
    Ex.: camara_projetos("BPC") ou camara_projetos("aposentado")."""
    r = _get("https://dadosabertos.camara.leg.br/api/v2/proposicoes",
             params={"keywords": termo, "ordem": "DESC", "ordenarPor": "id", "itens": n})
    out = []
    for p in r.json().get("dados", []):
        out.append({"projeto": f"{p.get('siglaTipo')} {p.get('numero')}/{p.get('ano')}", "ementa": (p.get("ementa") or "")[:300],
                    "link": f"https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao={p.get('id')}"})
    return out
