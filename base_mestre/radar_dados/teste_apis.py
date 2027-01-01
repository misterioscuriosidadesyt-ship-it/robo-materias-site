"""Testa cada API grátis uma vez e grava TESTE_APIS.md (ok / falhou)."""
import os, sys, json, time, datetime, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apis_gratis as A
TESTES = [("Câmara (no lugar do LexML)", lambda: A.camara_projetos("BPC", 3)), ("DataJud", lambda: A.datajud_teste()),
          ("IBGE", lambda: A.ibge_municipio("Campo Largo", "PR")), ("Nominatim", lambda: A.nominatim("Mairiporã, SP")),
          ("OpenStreetMap (Overpass)", lambda: A.overpass_inss("Campinas")[:3]), ("BrasilAPI CEP", lambda: A.cep("01001000")),
          ("ViaCEP", lambda: A.viacep("01001000").get("logradouro")), ("BrasilAPI feriados", lambda: len(A.feriados())),
          ("PTAX dólar", lambda: A.ptax()), ("Frankfurter", lambda: A.frankfurter()), ("Ipeadata", lambda: A.ipeadata(ultimos=2)),
          ("Banco Mundial", lambda: A.banco_mundial(anos=2)), ("OCDE (lista de temas)", lambda: A.ocde_temas("pension")[:3]), ("OMS", lambda: A.oms()[:2]),
          ("Wikipédia", lambda: A.wikipedia("Instituto Nacional do Seguro Social")["titulo"]), ("GDELT", lambda: A.gdelt(n=3)),
          ("Crossref", lambda: A.crossref("aging walking", 1)), ("PubMed", lambda: A.pubmed("elderly walking", 1)),
          ("Europe PMC", lambda: A.europepmc("elderly walking", 1)), ("Open Food Facts", lambda: A.alimento("biscoito recheado")[:1]),
          ("Open-Meteo (alertas)", lambda: A.clima_alertas()[:3]), ("PageSpeed", lambda: A.pagespeed("https://aloinss.com")),
          ("OSV", lambda: len(A.osv())), ("Stack Exchange", lambda: A.stackexchange("ffmpeg concat", 1)),
          ("Google Notícias RSS", lambda: A.google_noticias("INSS", 2)), ("Google Trends RSS", lambda: A.google_trends("BR", 3)),
          ("RSS INSS (gov.br)", lambda: A.noticias_oficiais("INSS", 2)), ("RSS Previdência", lambda: A.noticias_oficiais("Previdência", 2)),
          ("RSS MDS", lambda: A.noticias_oficiais("MDS", 2)), ("RSS Agência Brasil", lambda: A.noticias_oficiais("Agência Brasil", 2)),
          ("RSS canal YouTube", lambda: A.youtube_canal_rss("UC_x5XG1OV2P6uZZ5FSM9Ttw", 1)), ("Wikipédia mais lidos", lambda: A.wikipedia_mais_lidos("pt", 5)),
          ("MDS/SAGI município", lambda: A.mds_municipio(4104204)), ("dados.gov.br", lambda: A.dados_gov("INSS", 2)),
          ("TCU acórdãos", lambda: A.tcu_acordaos(2)), ("Wayback Machine", lambda: A.wayback("https://www.gov.br/inss/pt-br", "20250101")),
          ("NASA imagens", lambda: A.nasa_imagens("moon", 1)), ("Museu Met", lambda: A.museu_met("Brazil", 1)),
          ("Art Institute", lambda: A.art_institute("landscape", 1)), ("Biblioteca do Congresso", lambda: A.biblioteca_congresso("Brazil", 1)),
          ("Wikidata", lambda: A.wikidata("Santos Dumont", "pt", 1)), ("Gutendex", lambda: A.livros_dominio_publico("Machado", "pt", 1)),
          ("Nager feriados", lambda: len(A.feriados_mundo("US"))), ("QR Code", lambda: A.qr_code("https://aloinss.com", "teste_qr.png")),
          ("MyMemory tradução", lambda: A.traduzir("Aposentados recebem o 13º salário em dezembro")), ("Dicionário inglês", lambda: A.dicionario_ingles("pension")),
          ("ccMixter músicas", lambda: A.musicas_ccmixter("instrumental", 2)), ("Pollinations imagem", lambda: A.imagem_pollinations("an elderly couple smiling in a sunny park, photo", "teste_pollinations.jpg", 768, 1344)),
          ("edge-tts voz", lambda: A.voz_edge("Olá! Este é o teste da voz grátis do Alô INSS.", "teste_voz.mp3"))]
md = [f"# Teste das APIs grátis — {datetime.datetime.utcnow() - datetime.timedelta(hours=3):%d/%m/%Y %H:%M}\n", "| API | Resultado | Amostra |", "|---|---|---|"]
for nome, f in TESTES:
    try:
        v = f(); ok = v not in (None, [], "", 0)
        md.append(f"| {nome} | {'✅ ok' if ok else '⚠️ vazio'} | {json.dumps(v, ensure_ascii=False, default=str)[:160].replace('|', '/')} |")
    except Exception as e:
        md.append(f"| {nome} | ❌ falhou | {str(e)[:160].replace('|', '/')} |")
    print(md[-1]); time.sleep(3)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "TESTE_APIS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
