"""PAUTA ÚNICA (Ana, 07/12/2026 12h43): "a gente faz uma pauta bem grande, já procura tudo para fazer os boletins… as matérias
para virar artigo vão estar na nossa base, que é a pauta. Não tem motivo de ficar procurando coisa nova."

Lê as planilhas de pauta dos boletins (Alô INSS e Alô BPC) e põe na fila do site (FILA_PAUTAS.csv) cada tema que tem link de
fonte, sem repetir. A máquina de matérias (maquina_materias.py) pega dessa fila. Custo R$ 0.

Uso:
  python3 videos/subir_youtube/pauta_para_fila.py <planilha_inss.xlsx> [<planilha_bpc.xlsx>] [--de 2026-12-09] [--ate 2026-12-15]
O que NÃO entra: divulgação, charge, introdução, "texto pronto", "capa similar", pagamentos repetidos do dia, item sem link
e qualquer tema de crime/violência (regra da Ana de 07/12: criminalidade, facção e crime não entram).
"""
import csv, datetime, os, re, sys, unicodedata
import openpyxl

FILA = "base_mestre/sites/aloinss_materias_prontas/FILA_PAUTAS.csv"
PULA = ("TEXTO PRONTO", "INTRODUÇÃO", "CAPA SIMILAR", "CAPA E ESTRUTURA", "CHARGE", "SEM VÍDEO", "ARRISCADO", "CONSIGNADO +",
        "TEMA DA FOLHA", "O QUE FAZER HOJE", "O QUE A GENTE VAI COBRAR", "🎥", "NOTÍCIA ATUAL", "O QUE PRECISA ACONTECER",
        "QUEM PODE DESTRAVAR", "O PASSO A PASSO", "RISCO ", "1º PIX", "2º PIX", "3º PIX", "POR QUE TROCAR")
CRIME = ("cadeia", "prisao", "preso", "presos", "crime", "criminos", "faccao", "faccoes", "homicid", "assassin", "trafico", "policia",
         "estupro", "violencia", "maltrata", "sequestro", "roubo", "furto", "tiroteio", "arma ", "fraude", "pf descobre",
         "pf investiga", "quadrilha")


def _n(t):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()).strip()


def linha_de(titulo):
    t = _n(titulo)
    if any(w in t for w in ("golpe", "como ", "passo a passo", "o que fazer", "atualize", "como cobrar")):
        return "E"
    if any(w in t for w in ("bomba", "juiz", "juizes", "supersal", "ministros do stf", "penduric", "fundao", "mordomia")):
        return "C"
    if any(w in t for w in ("direito", "quase ninguem", "gratis", "de graca", "meia", "desconto", "sem imposto")):
        return "B"
    return "A"


def temas(planilha, canal, de, ate):
    wb = openpyxl.load_workbook(planilha, read_only=True, data_only=True)
    ws = wb["Pauta"] if "Pauta" in wb.sheetnames else wb.worksheets[0]
    for r in ws.iter_rows(values_only=True):
        if not isinstance(r[0], datetime.datetime) or not (de <= r[0].date() <= ate):
            continue
        for c in r[3:12]:
            if not c or "http" not in str(c):
                continue
            linhas = [x.strip() for x in str(c).split("\n") if x.strip()]
            tit = re.sub(r"^PAGAMENTO \d+ — ", "", linhas[0].split(" | ")[0]).strip(" -—")
            tit = re.sub(r"\s*\((?:FINAL|final)\)\s*$", "", tit).replace("💣 ", "").strip()
            if any(tit.upper().startswith(p) for p in PULA) or any(w in _n(tit) for w in CRIME) or len(tit.split()) < 5:
                continue
            links = re.findall(r"https?://[^\s|]+", str(c))
            yield {"data_pauta": r[0].date().isoformat(), "periodo": str(r[1] or ""), "canal_video": canal, "tema": tit, "fontes": " ".join(dict.fromkeys(links))}


def main(args):
    de = datetime.date.fromisoformat(args[args.index("--de") + 1]) if "--de" in args else datetime.date.today() - datetime.timedelta(days=3)
    ate = datetime.date.fromisoformat(args[args.index("--ate") + 1]) if "--ate" in args else de + datetime.timedelta(days=14)
    planilhas = [a for a in args if a.endswith(".xlsx")]
    with open(FILA, encoding="utf-8-sig", newline="") as f:
        fila = list(csv.DictReader(f, delimiter=";"))
    vistos = {_n(x["tema"])[:60] for x in fila} | {u for x in fila for u in x["fontes"].split()}
    novo = max([int(x["id"]) for x in fila if x["id"].isdigit()] or [0])
    entrou = []
    for p in planilhas:
        canal = "bpc" if "BPC" in os.path.basename(p).upper() else "inss"
        for t in temas(p, canal, de, ate):
            chave = _n(t["tema"])[:60]
            links = t["fontes"].split()
            if chave in vistos or any(u in vistos for u in links if "gov.br/inss/pt-br" not in u and len(u) > 30):
                continue
            vistos.add(chave)
            vistos.update(links)
            novo += 1
            fila.append({"id": str(novo), "canal": "aloinss", "linha": linha_de(t["tema"]), "tema": t["tema"],
                         "palavra_chave": "", "fontes": t["fontes"], "video_id": f"pauta {t['canal_video']} {t['data_pauta']} {t['periodo']}".strip(),
                         "status": "pendente", "post_id": "", "data": ""})
            entrou.append(fila[-1])
    with open(FILA, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(fila[0].keys()), delimiter=";")
        w.writeheader()
        w.writerows(fila)
    print(f"Pauta → fila do site: {len(entrou)} temas novos ({de} a {ate}).")
    for x in entrou:
        print(f"  {x['id']:>3} [{x['linha']}] {x['tema'][:90]}")


if __name__ == "__main__":
    main(sys.argv[1:])
