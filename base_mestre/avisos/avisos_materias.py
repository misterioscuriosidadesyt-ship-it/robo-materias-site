"""Robô de avisos (31/12/2026, grátis e sem chave).
A cada matéria nova do aloinss.com e do manualdoidoso.com.br (e episódio novo do podcast):
  - guarda uma cópia na Wayback Machine (Internet Archive) -> ajuda buscadores e IAs a confiarem no site.
O IndexNow (aviso ao Bing) já é feito pelo Rank Math dentro dos sites; aqui não precisa.
Guarda o que já foi visto em vistos.json para não repetir."""
import json, os, re, time, urllib.request, xml.etree.ElementTree as ET
AQUI = os.path.dirname(os.path.abspath(__file__))
VISTOS = os.path.join(AQUI, "vistos.json")
LOG = os.path.join(AQUI, "LOG_AVISOS.md")
FEEDS = ["https://aloinss.com/feed/", "https://manualdoidoso.com.br/feed/",
         "https://misterioscuriosidadesyt-ship-it.github.io/podcast-alo-inss/feed.xml"]
UA = {"User-Agent": "Mozilla/5.0 (robo-avisos-aloinss)"}
def get(url, t=60):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t).read()
vistos = json.load(open(VISTOS)) if os.path.exists(VISTOS) else {}
novos = []
for f in FEEDS:
    try:
        root = ET.fromstring(get(f))
        for it in root.iter("item"):
            link = (it.findtext("link") or "").strip()
            if link.startswith("http") and link not in vistos:
                novos.append((link, (it.findtext("title") or "").strip()))
    except Exception as e:
        print("feed com erro:", f, e)
print(f"{len(novos)} novo(s)")
linhas = []
for link, titulo in novos[:6]:            # 6 por rodada, devagar (a Wayback limita quem salva sem conta)
    st = "erro"
    try:
        r = urllib.request.urlopen(urllib.request.Request("https://web.archive.org/save/" + link, headers=UA), timeout=120)
        st = f"ok {r.status}"
    except Exception as e:
        st = f"erro {str(e)[:60]}"
    if st.startswith("ok") or "404" in st: vistos[link] = time.strftime("%Y-%m-%d %H:%M")   # erro de limite: tenta de novo na próxima rodada
    linhas.append(f"- {time.strftime('%d/%m/%Y %H:%M')} | Wayback {st} | {titulo[:90]} | {link}")
    print(linhas[-1]); time.sleep(30)
json.dump(vistos, open(VISTOS, "w"), ensure_ascii=False, indent=0)
if linhas:
    if not os.path.exists(LOG): open(LOG, "w").write("# Avisos de matérias novas (Wayback Machine)\n\n")
    open(LOG, "a").write("\n".join(linhas) + "\n")
