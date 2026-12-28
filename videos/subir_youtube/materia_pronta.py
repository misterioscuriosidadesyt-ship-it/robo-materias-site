"""Matéria PRONTA para o aloinss.com (06/12/2026, pedido da Ana: "matéria sobre o STJ e o prazo de revisão").
Diferente do materia_site.py (que escreve a partir do roteiro do vídeo com o Gemini), aqui o texto já vem escrito e conferido
em um materia.json (mesmo formato do robô + bloco "capa"). O script só monta no padrão validado (modelo 1678):
capa automática (capa_materia.py, fundo do banco) como imagem destacada, cards próprios nas seções com "fundo"
(sem repetir imagem), resumo, tabelas, FAQ, fontes, Leia também, caixa amarela com links, Rank Math, sempre RASCUNHO.
Uso: python3 materia_pronta.py <pasta com materia.json>   (segredos WP_ALOINSS_USUARIO e WP_ALOINSS_SENHA)"""
import datetime, glob, html as H, json, os, sys
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import materia_site as M
import componentes_site as C
import infograficos_site as IG
from capa_materia import capa, capa2, FOTOS_CAPA

COMPONENTES = "base_mestre/sites/aloinss_materias_prontas/_componentes/COMPONENTES.json"
DESC_BASE = "videos/subir_youtube/DESCRICAO_BASE_ALO_INSS_original_da_Ana.txt"


def lote_html(pasta, lote):
    """28/12/2026: matérias já montadas em HTML (gerador local). Só cria RASCUNHO, com capa e Rank Math. Não publica nem altera página no ar."""
    for j in lote:
        manual = j["site"] == "manualdoidoso"
        M.WP = "https://manualdoidoso.com.br/wp-json" if manual else "https://aloinss.com/wp-json"
        seg = "WP_MANUAL" if manual else "WP_ALOINSS"
        auth = (os.environ.get(seg + "_USUARIO", "").strip(), os.environ.get(seg + "_SENHA", "").strip())
        ja = requests.get(f"{M.WP}/wp/v2/posts", params={"slug": j["slug"], "status": "draft,publish,future", "context": "edit"}, auth=auth, timeout=60).json()
        if isinstance(ja, list) and ja:
            print("JÁ EXISTE:", j["slug"], ja[0]["id"], ja[0]["status"]); continue
        m = M.sobe_midia(auth, open(os.path.join(pasta, j["slug"] + "-capa.jpg"), "rb").read(), j["slug"] + "-capa.jpg", M.alt_capa(j["titulo"]), j["titulo"])
        d = {"title": j["titulo"], "slug": j["slug"], "status": "draft", "excerpt": j["descricao"], "categories": j["categorias"],
             "content": open(os.path.join(pasta, j["slug"] + ".html"), encoding="utf-8").read()}
        if m:
            d["featured_media"] = m["id"]
        r = requests.post(f"{M.WP}/wp/v2/posts", json=d, auth=auth, timeout=120)
        if r.status_code not in (200, 201):
            print("RECUSOU", j["slug"], r.status_code, r.text[:200]); continue
        p = r.json()
        rm = requests.post(f"{M.WP}/rankmath/v1/updateMeta", json={"objectID": p["id"], "objectType": "post", "meta": {
            "rank_math_focus_keyword": j["kw"], "rank_math_title": j["seo"] + " %sep% %sitename%", "rank_math_description": j["descricao"]}}, auth=auth, timeout=60)
        v = requests.get(f"{M.WP}/wp/v2/posts/{p['id']}", params={"context": "edit"}, auth=auth, timeout=60).json()
        print("RASCUNHO", j["slug"], p["id"], p["status"], "capa", v.get("featured_media"), "rankmath", rm.status_code, "bytes iguais", v["content"]["raw"].strip() == d["content"].strip(), len(v["content"]["raw"]))


def main(pasta):
    j = json.load(open(os.path.join(pasta, "materia.json"), encoding="utf-8"))
    if j.get("lote_html"):
        return lote_html(pasta, j["lote_html"])
    if os.path.exists(COMPONENTES):                 # componentes reutilizáveis (A−/A+/Ouvir, estilos) quando a matéria não traz os seus
        comp = json.load(open(COMPONENTES, encoding="utf-8"))
        j.setdefault("estilo", comp["estilo"])
    if C.HBAR_V2 not in j.get("estilo", ""):
        j["estilo"] = j.get("estilo", "").replace("</style>", C.HBAR_V2 + "</style>", 1) if "</style>" in j.get("estilo", "") else j.get("estilo", "") + f"<style>{C.HBAR_V2}</style>"
    j.setdefault("topo", C.TOPO)                   # 07/12: barra fixa + "Nesta página" + A−/A+/Ouvir
    manual = j.get("site") == "manualdoidoso"      # 22/12 (Ana): matéria pronta também no Manual do Idoso
    if manual:
        M.WP = "https://manualdoidoso.com.br/wp-json"
    casa, nome_site = M.WP.split("/wp-json")[0], "Manual do Idoso" if manual or "manualdoidoso" in M.WP else "Alô INSS"
    selo = ("MANUAL ", "DO IDOSO") if manual else ("ALÔ ", "INSS")
    seg = "WP_MANUAL" if manual else "WP_ALOINSS"
    usuario, senha = os.environ.get(seg + "_USUARIO", "").strip(), os.environ.get(seg + "_SENHA", "").strip()
    if not usuario or not senha:
        M.aviso(f"faltam os segredos {seg}_USUARIO e {seg}_SENHA")
    auth = (usuario, senha)
    kw, slug = j["palavra_chave"], j["slug"]
    cat = requests.get(f"{M.WP}/wp/v2/categories", params={"slug": j.get("categoria", "noticias-do-inss")}, auth=auth, timeout=60).json()
    cat_id = cat[0]["id"] if cat else None

    if j.get("substitui_post"):                    # backup da página publicada que esta matéria vai substituir (só após o ok da Ana)
        v = requests.get(f"{M.WP}/wp/v2/posts/{j['substitui_post']}", params={"context": "edit"}, auth=auth, timeout=60).json()
        print("=====BACKUP_INICIO=====" + json.dumps({"id": v["id"], "title": v["title"]["raw"], "slug": v["slug"], "featured_media": v["featured_media"],
              "content": v["content"]["raw"], "excerpt": v["excerpt"]["raw"]}, ensure_ascii=False) + "=====BACKUP_FIM=====")
    pid = j.get("post_id")
    antigas, capa_antiga = [], None
    if pid and j.get("reaproveitar_imagens"):
        import re
        r0 = requests.get(f"{M.WP}/wp/v2/posts/{pid}", params={"context": "edit"}, auth=auth, timeout=60).json()
        capa_antiga = r0.get("featured_media") or None
        antigas = [int(x) for x in re.findall(r'wp-image-(\d+)', r0["content"]["raw"])]
    # capa (imagem destacada) feita do banco de fundos
    c = j["capa"]
    fundo = (glob.glob(f"{M.FUNDOS}/{int(c['fundo']):02d}_*.jpg") or [c["fundo"]])[0]
    usados = {int(c["fundo"])} if str(c["fundo"]).isdigit() else set()
    if c.get("foto") and c.get("refazer"):
        capa_antiga = None
    if c.get("foto"):                               # 07/12: capa v2 = foto real do banco + letra das thumbs
        dest = c.get("destaque_v2") or (str(c.get("destaque", "")) + " " + str(c.get("destaque2", ""))).strip()
        img = None if capa_antiga else capa2(os.path.join(FOTOS_CAPA, c["foto"]), c["categoria"], c["linha1"], c["linha2"], dest,
                                             saida=os.path.join(pasta, "capa.jpg"), marca=selo)
    else:
      img = None if capa_antiga else capa(fundo, c["categoria"], c["linha1"], c["linha2"], c.get("frase", ""), c.get("destaque", ""),
               c.get("destaque2", ""), c.get("rodape", ""), saida=os.path.join(pasta, "capa.jpg"))
    if capa_antiga:
        capa_id = capa_antiga
    else:
        m = M.sobe_midia(auth, img, f"{slug}-capa.jpg", M.alt_capa(j["titulo"]), j["titulo"])
        capa_id = m and m["id"]

    # cards nas seções marcadas com "fundo" (nunca a mesma imagem duas vezes)
    figs = {}
    for i, s in enumerate(j["secoes"]):
        if not s.get("fundo"):
            continue
        n = int(s["fundo"])
        while n in usados:
            n = n % 50 + 1
        usados.add(n)
        alt = f"{kw}: {s.get('card_alt') or s.get('card') or s['h2']}"
        if s.get("foto"):                           # 07/12: card v2 = foto real + título no estilo das thumbs
            if antigas:
                antigas.pop(0)
            itens = s.get("card_itens") or [""]
            dados = capa2(os.path.join(FOTOS_CAPA, s["foto"]), "", (s.get("card") or s["h2"]).upper(), itens[0].upper(), "", W2=1200, H2=675, marca=selo)
            open(os.path.join(pasta, f"card_{i + 1}.jpg"), "wb").write(dados)
            mm = M.sobe_midia(auth, dados, f"{slug}-foto-{len(figs) + 1}.jpg", alt, s.get("card") or s["h2"])
        elif antigas:
            mid = antigas.pop(0)
            mm = requests.get(f"{M.WP}/wp/v2/media/{mid}", auth=auth, timeout=60).json()
        else:
            dados = M.card(n, s.get("card") or s["h2"], s.get("card_itens") or [])
            open(os.path.join(pasta, f"card_{i + 1}.jpg"), "wb").write(dados)
            mm = M.sobe_midia(auth, dados, f"{slug}-{len(figs) + 1}.jpg", alt, s.get("card") or s["h2"])
        if mm:
            figs[i] = M.figura(mm, alt, s.get("card") or s["h2"])

    partes = [x for x in (j.get("estilo", ""), f'<p class="ai-autor">{j["autoria"]}</p>' if j.get("autoria") else "", j.get("topo", "")) if x]
    partes += ['<div class="ai-resumo"><strong>Resumo rápido</strong><ul>' +
              "".join(f"<li>{H.escape(x)}</li>" for x in j.get("resumo", [])[:4]) + "</ul></div>"]
    if j.get("video_id"):
        partes.append(f'<p>[embed]https://www.youtube.com/watch?v={j["video_id"]}[/embed]</p>')
    for i, s in enumerate(j["secoes"]):
        menu = f' data-menu="{H.escape(s["menu"])}"' if s.get("menu") else ""
        partes.append(f"<h2{menu}>{H.escape(s['h2'], quote=False)}</h2>")
        if i in figs:
            partes.append(figs[i])
        htm = s["html"]
        if s.get("infografico"):                    # 07/12 (Ana): infográfico de objeto (relógios, ampulheta, estrada) em toda notícia
            ig = IG.infografico(s["infografico"])
            htm = htm.replace("[[INFOGRAFICO]]", ig) if "[[INFOGRAFICO]]" in htm else htm.replace("</p>", "</p>" + ig, 1)
        partes.append(htm)
    if j.get("simulador", True):                   # 07/12 (Ana): simulador de consignado em toda matéria ("usar e abusar")
        bpc = any(w in M._norm(kw + " " + j["titulo"]) for w in ("bpc", "loas"))
        partes.append("<h2 data-menu=\"No seu bolso\">No seu bolso: quanto você consegue no consignado?</h2><p>" + j.get("simulador_intro", "Já que o assunto é o seu benefício, vale saber quanto ele "
                      "permite pegar com segurança.") + " Mexa nos valores abaixo: a conta é feita aqui na página, sem pedir CPF nem senha.</p>"
                      + C.simulador(j.get("simulacao_url", "https://manualdoidoso.com.br/simule-agora/"), "", 1621, bpc))
    if j.get("faq"):
        partes.append(C.faq(j["faq"], "Dúvidas sobre " + kw, H.escape))   # 07/12 16h47 (Ana): fechadas, abre no +
    fontes = j.get("fontes", []) + ([{"nome": "Portal oficial do INSS (gov.br)", "url": "https://www.gov.br/inss/pt-br"}] if j.get("fonte_inss", True) else [])
    partes.append("<p><strong>Fontes:</strong> " + " · ".join(
        f'<a href="{f["url"]}" target="_blank" rel="noopener">{H.escape(f["nome"])}</a>' for f in fontes) + "</p>")
    lt = [f'<li><a href="{x["u"]}">{H.escape(x["t"])}</a></li>' for x in j.get("relacionadas", [])] or (M.leia_tambem(auth, cat_id, kw) if cat_id else [])
    if lt:
        partes.append(f"<h3>Leia também no {nome_site}</h3><ul>" + "".join(lt) + "</ul>")
    if j.get("cta"):
        partes.append(j["cta"]); desc = ""
    else:
        desc = open(DESC_BASE, encoding="utf-8").read() if os.path.exists(DESC_BASE) else ""
    lk = M.links_da_descricao(desc) if desc else []
    if lk and not j.get("redes", True):
        partes.append('<div class="ai-cta"><p><strong>Quer receber as notícias do INSS todo dia?</strong></p><ul>' + "".join(lk) + "</ul></div>")
    if j.get("redes", True):                       # 07/12 16h23 (Ana): redes sociais + YouTube em toda matéria
        partes.append(C.redes())

    dados = {"title": j["titulo"], "content": "\n".join(partes), "excerpt": j["descricao"], "status": "draft", "slug": slug,
             "categories": [cat_id] if cat_id else []}
    if capa_id:
        dados["featured_media"] = capa_id
    if pid:
        dados.pop("status")                     # atualização mantém o status (rascunho continua rascunho)
    r = requests.post(f"{M.WP}/wp/v2/posts" + (f"/{pid}" if pid else ""), json=dados, auth=auth, timeout=120)
    if r.status_code not in (200, 201):
        M.aviso(f"site recusou ({r.status_code}): {r.text[:200]}")
    p = r.json()
    meta = {"rank_math_focus_keyword": kw, "rank_math_title": j["titulo_seo"] + " %sep% %sitename%", "rank_math_description": j["descricao"]}
    rm = requests.post(f"{M.WP}/rankmath/v1/updateMeta", json={"objectID": p["id"], "objectType": "post", "meta": meta}, auth=auth, timeout=60)
    for de in j.get("redireciona_de", []):           # 22/12 (Ana): página repetida passa a levar para esta (301, Rank Math)
        v = requests.get(f"{M.WP}/wp/v2/posts/{de}", auth=auth, timeout=60).json()
        rd = requests.post(f"{M.WP}/rankmath/v1/updateRedirection", auth=auth, timeout=60, json={
            "objectID": de, "objectType": "post", "hasRedirect": True, "redirectionID": "", "redirectionUrl": p["link"],
            "redirectionSources": v["link"], "redirectionType": "301"})
        ck = requests.get(v["link"], allow_redirects=False, timeout=60)
        print("Redirecionamento:", v["link"], rd.status_code, rd.text[:200], "| conferência:", ck.status_code, ck.headers.get("Location"))
    if j.get("descarta_rascunho"):                   # rascunho de aprovação já aproveitado: lixeira, e só se ainda for rascunho
        rr = requests.get(f"{M.WP}/wp/v2/posts/{j['descarta_rascunho']}", params={"context": "edit"}, auth=auth, timeout=60).json()
        if rr.get("status") == "draft":
            print("Rascunho para a lixeira:", requests.delete(f"{M.WP}/wp/v2/posts/{rr['id']}", auth=auth, timeout=60).status_code)
    rend = requests.get(f"{M.WP}/wp/v2/posts/{p['id']}", params={"context": "edit"}, auth=auth, timeout=60).json()["content"]["rendered"]
    import re as _re
    scripts = _re.findall(r"<script>(.*?)</script>", rend, _re.S)
    print("Conferência: scripts no site =", len(scripts), "| <p> dentro de script:", any("<p>" in s or "</p>" in s for s in scripts),
          "| &#038; dentro de script:", any("&#038;" in s or "&#8217;" in s for s in scripts),
          "| botões:", rend.count("<button"), "| selects:", rend.count("<select"))
    print("=====RENDER_INICIO=====" + rend.replace("\n", "\\n") + "=====RENDER_FIM=====")
    n, pal = M.conta_kw(j)
    print(f"Matéria pronta: Rank Math {'ok' if rm.status_code == 200 else 'FALHOU ' + str(rm.status_code)} | '{kw}' {n}x em {pal} palavras"
          f" | imagens {len(figs) + bool(capa_id)}")
    print("Matéria pronta: id", p["id"], p.get("status"), f"preview: {casa}/?p={p['id']}&preview=true",
          f"| editar: {casa}/wp-admin/post.php?post={p['id']}&action=edit")
    return p["id"]


if __name__ == "__main__":
    main(sys.argv[1])
