"""Radar de pauta diário (15/12/2026): Google Notícias, Google Trends, notícias oficiais (gov.br, Agência Brasil),
Wikipédia mais lidos e últimos vídeos dos concorrentes -> RADAR_PAUTA.md. Sem chave, sem custo."""
import os, sys, csv, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import apis_gratis as A
TERMOS = ["INSS", "aposentados INSS", "BPC LOAS", "13º salário INSS", "consignado INSS", "pente-fino INSS", "Meu INSS golpe", "Bolsa Família", "salário mínimo 2027"]
hoje = datetime.datetime.utcnow() - datetime.timedelta(hours=3)
md = [f"# Radar de pauta — {hoje:%d/%m/%Y %H:%M}\nFontes grátis, sem chave. Conferir a matéria original antes de usar (regra: notícia atual, com fonte).\n"]


def bloco(titulo, f):
    md.append(f"\n## {titulo}")
    try:
        itens = f()
        md.extend(f"- [{i['titulo']}]({i['link']}){(' — ' + i['extra']) if i.get('extra') else ''}" for i in itens) if itens else md.append("- (nada)")
    except Exception as e:
        md.append(f"- falhou: {str(e)[:120]}")


bloco("Notícias oficiais — INSS (gov.br)", lambda: A.noticias_oficiais("INSS", 8))
bloco("Notícias oficiais — Previdência", lambda: A.noticias_oficiais("Previdência", 6))
bloco("Notícias oficiais — MDS (BPC, Bolsa Família)", lambda: A.noticias_oficiais("MDS", 6))
bloco("Agência Brasil — últimas", lambda: A.noticias_oficiais("Agência Brasil", 10))
for t in TERMOS:
    bloco(f"Google Notícias (24 h) — {t}", lambda t=t: A.google_noticias(t, 6))
for t in ("BPC", "aposentado", "INSS", "consignado"):   # 31/12/2026: projetos novos na Câmara (grátis, sem chave)
    bloco(f"Câmara — projetos novos sobre {t}", lambda t=t: [{"titulo": f"{p['projeto']} — {p['ementa'][:160]}", "link": p["link"]} for p in A.camara_projetos(t, 5)])
bloco("Google Trends — o que o Brasil busca agora", lambda: A.google_trends("BR", 20))
md.append("\n## Wikipédia — mais lidos ontem (curiosidades)")
try: md.extend(f"- {a} ({v:,} leituras)".replace(",", ".") for a, v in A.wikipedia_mais_lidos("pt", 15))
except Exception as e: md.append(f"- falhou: {str(e)[:120]}")
cc = os.path.join(AQUI, "CANAIS_CONCORRENTES.csv")
if os.path.exists(cc):
    for r in csv.DictReader(open(cc, encoding="utf-8"), delimiter=";"):
        if r.get("channel_id"):
            bloco(f"Concorrente — {r['nome']} ({r.get('nicho', '')})", lambda r=r: A.youtube_canal_rss(r["channel_id"], 3))
open(os.path.join(AQUI, "RADAR_PAUTA.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
print("\n".join(md)[:3000])
