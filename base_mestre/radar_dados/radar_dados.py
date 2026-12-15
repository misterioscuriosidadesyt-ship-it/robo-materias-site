"""Radar de dados grátis (14/12/2026, Ana) — sem chave, sem custo, roda neste repositório público.
1) Banco Central (SGS): juros do consignado INSS e Selic -> BANCO_CENTRAL.md / .csv
2) Querido Diário: diários oficiais das cidades com benefícios para aposentado, idoso e BPC -> QUERIDO_DIARIO.md / .csv
Uso: python3 radar_dados.py   (o robô radar-dados.yml roda toda segunda)"""
import os, csv, json, datetime, re, html, requests

AQUI = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (radar Alo INSS; aloinss.com)"}
HOJE = datetime.date.today()

SERIES = {  # código SGS -> nome (conferido no dadosabertos.bcb.gov.br em 14/12/2026)
    25468: ("Juros do consignado INSS (aposentados e pensionistas)", "% ao mês"),
    20746: ("Juros do consignado INSS (aposentados e pensionistas)", "% ao ano"),
    25469: ("Juros do consignado (total)", "% ao mês"),
    25466: ("Juros do consignado de trabalhador do setor privado", "% ao mês"),
    432: ("Selic (meta)", "% ao ano"),
    433: ("Inflação IPCA do mês", "%"),
}


def banco_central():
    linhas, md = [], [f"# Banco Central — juros do consignado INSS e Selic\nAtualizado em {HOJE:%d/%m/%Y}. Fonte: Banco Central, SGS (dados abertos).\n",
                      "| Série | Último mês | Valor | Mês anterior | Há 12 meses |", "|---|---|---|---|---|"]
    ini = (HOJE - datetime.timedelta(days=430)).strftime("%d/%m/%Y")
    for cod, (nome, un) in SERIES.items():
        try:
            r = requests.get(f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{cod}/dados", params={"formato": "json", "dataInicial": ini},
                             headers=UA, timeout=60)
            r.raise_for_status(); d = r.json()
        except Exception as e:
            print("BCB falhou", cod, e); md.append(f"| {nome} ({un}) | — | não abriu | | |"); continue
        if cod == 432:  # Selic meta vem diária: fica 1 por mês
            por_mes = {}
            for x in d: por_mes[x["data"][3:]] = x
            d = list(por_mes.values())
        ult, ant = d[-1], (d[-2] if len(d) > 1 else None)
        doze = d[-13] if len(d) >= 13 else None
        for x in d: linhas.append([cod, nome, un, x["data"], x["valor"]])
        md.append(f"| {nome} ({un}) | {ult['data'][3:]} | **{ult['valor']}** | {ant['valor'] if ant else '—'} | {doze['valor'] if doze else '—'} |")
        print("BCB ok", cod, ult)
    md.append("\nComo usar: vídeo/matéria \"juro do consignado subiu/caiu\" e argumento da financeira. O teto do consignado INSS é definido pelo CNPS (não vem aqui).")
    open(os.path.join(AQUI, "BANCO_CENTRAL.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    with open(os.path.join(AQUI, "BANCO_CENTRAL.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";"); w.writerow(["codigo", "serie", "unidade", "data", "valor"]); w.writerows(linhas)


BUSCAS = [  # termos dos diários oficiais municipais que podem virar pauta regional
    '"benefício eventual" idoso', '"isenção de IPTU" aposentado', '"passe livre" idoso', '"BPC" "benefício de prestação continuada"',
    '"cartão do idoso"', '"auxílio" aposentados pensionistas', '"farmácia popular" idoso', '"programa" "pessoa idosa" lei',
]


BASES_QD = ["https://queridodiario.ok.org.br/api", "https://api.queridodiario.ok.org.br"]


def querido_diario():
    desde = (HOJE - datetime.timedelta(days=8)).isoformat()
    vistos, achados = set(), []
    for q in BUSCAS:
        gs = None
        for base in BASES_QD:  # o endereço da API já mudou uma vez; tenta os conhecidos
            try:
                r = requests.get(base + "/gazettes",
                                 params={"querystring": q, "published_since": desde, "size": 10, "excerpt_size": 400,
                                         "number_of_excerpts": 1, "sort_by": "descending_date"}, headers=UA, timeout=90)
                r.raise_for_status(); gs = r.json().get("gazettes", []); print("Querido Diário via", base); break
            except Exception as e:
                print("Querido Diário falhou", base, q, str(e)[:120])
        if gs is None: continue
        for g in gs:
            chave = (g.get("territory_id"), g.get("date"), q)
            if chave in vistos: continue
            vistos.add(chave)
            trecho = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", " ".join(g.get("excerpts") or []))))[:400]
            achados.append([g.get("date"), g.get("territory_name"), g.get("state_code"), q, trecho, g.get("url") or g.get("txt_url", "")])
        print("Querido Diário", q, len(gs))
    achados.sort(key=lambda x: x[0] or "", reverse=True)
    md = [f"# Querido Diário — benefícios em diários oficiais das cidades\nÚltimos 8 dias até {HOJE:%d/%m/%Y}. {len(achados)} trechos. Fonte: Querido Diário (Open Knowledge Brasil).\n",
          "Para pauta REGIONAL (só complementa, regra 19/11). Conferir no diário original antes de usar.\n"]
    for d, cid, uf, q, t, u in achados[:60]:
        md.append(f"- **{cid}/{uf}** ({d}) — busca `{q}`: {t} [diário]({u})")
    open(os.path.join(AQUI, "QUERIDO_DIARIO.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    with open(os.path.join(AQUI, "QUERIDO_DIARIO.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";"); w.writerow(["data", "cidade", "uf", "busca", "trecho", "link"]); w.writerows(achados)


def semanal_extra():
    """14/12 (Ana: 'pode instalar todos'): clima, velocidade dos sites e o mundo falando do Brasil."""
    import sys; sys.path.insert(0, AQUI); import apis_gratis as A
    md = [f"# Radar semanal extra — {HOJE:%d/%m/%Y}\n"]
    try:
        al = A.clima_alertas()
        md.append("## Calor e frio nas capitais (próximos 7 dias) — pauta de alerta para o idoso (Open-Meteo, uso não comercial)")
        md += [f"- {d} — {c}: **{t}** {v} °C" for d, c, t, v in al] or ["- Nenhum extremo previsto."]
    except Exception as e: md.append(f"Clima falhou: {e}")
    md.append("\n## Velocidade dos sites no celular (Google PageSpeed)")
    for u in ("https://aloinss.com", "https://manualdoidoso.com.br"):
        try:
            p = A.pagespeed(u); md.append(f"- {u}: nota **{p['nota']}**/100, carregamento {p['lcp']}. Melhorar: {'; '.join(p['melhorar']) or '—'}")
        except Exception as e: md.append(f"- {u}: falhou ({str(e)[:80]})")
    for lingua, rot in (("english", "inglês"), ("spanish", "espanhol")):
        try:
            g = A.gdelt("Brazil", lingua, 7, 15)
            md.append(f"\n## O mundo falando do Brasil em {rot} (GDELT, 7 dias)")
            md += [f"- [{x['titulo']}]({x['link']}) — {x['site']}" for x in g]
        except Exception as e: md.append(f"GDELT {rot} falhou: {str(e)[:80]}")
    open(os.path.join(AQUI, "RADAR_SEMANAL_EXTRA.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")


if __name__ == "__main__":
    banco_central()
    querido_diario()
    semanal_extra()
