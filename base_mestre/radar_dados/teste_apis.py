"""Testa cada API grátis uma vez e grava TESTE_APIS.md (ok / falhou)."""
import os, sys, json, time, datetime, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apis_gratis as A
TESTES = [("LexML", lambda: A.lexml("15.497", 3)), ("DataJud", lambda: A.datajud_teste()),
          ("IBGE", lambda: A.ibge_municipio("Campo Largo", "PR")), ("Nominatim", lambda: A.nominatim("Mairiporã, SP")),
          ("OpenStreetMap (Overpass)", lambda: A.overpass_inss("Campinas")[:3]), ("BrasilAPI CEP", lambda: A.cep("01001000")),
          ("ViaCEP", lambda: A.viacep("01001000").get("logradouro")), ("BrasilAPI feriados", lambda: len(A.feriados())),
          ("PTAX dólar", lambda: A.ptax()), ("Frankfurter", lambda: A.frankfurter()), ("Ipeadata", lambda: A.ipeadata(ultimos=2)),
          ("Banco Mundial", lambda: A.banco_mundial(anos=2)), ("OCDE (lista de temas)", lambda: A.ocde_temas("pension")[:3]), ("OMS", lambda: A.oms()[:2]),
          ("Wikipédia", lambda: A.wikipedia("Instituto Nacional do Seguro Social")["titulo"]), ("GDELT", lambda: A.gdelt(n=3)),
          ("Crossref", lambda: A.crossref("aging walking", 1)), ("PubMed", lambda: A.pubmed("elderly walking", 1)),
          ("Europe PMC", lambda: A.europepmc("elderly walking", 1)), ("Open Food Facts", lambda: A.alimento("biscoito recheado")[:1]),
          ("Open-Meteo (alertas)", lambda: A.clima_alertas()[:3]), ("PageSpeed", lambda: A.pagespeed("https://aloinss.com")),
          ("OSV", lambda: len(A.osv())), ("Stack Exchange", lambda: A.stackexchange("ffmpeg concat", 1))]
md = [f"# Teste das APIs grátis — {datetime.datetime.utcnow() - datetime.timedelta(hours=3):%d/%m/%Y %H:%M}\n", "| API | Resultado | Amostra |", "|---|---|---|"]
for nome, f in TESTES:
    try:
        v = f(); ok = v not in (None, [], "", 0)
        md.append(f"| {nome} | {'✅ ok' if ok else '⚠️ vazio'} | {json.dumps(v, ensure_ascii=False, default=str)[:160].replace('|', '/')} |")
    except Exception as e:
        md.append(f"| {nome} | ❌ falhou | {str(e)[:160].replace('|', '/')} |")
    print(md[-1]); time.sleep(3)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "TESTE_APIS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
