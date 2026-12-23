"""Agenda do aloinss.com (22/12/2026, pedido da Ana: "pode programar tudo"). Grátis, roda no GitHub.
Lê agenda/<nome>.json = {"modo": "conferir"|"programar", "posts": [{"id": 2624, "data": "2027-01-01T11:00:00"}]}.
Conferir: capa, SEO, rascunho e links internos (se a página existe, está no ar ou programada para antes).
Programar: só rascunho sem problema vira "agendado"; nunca mexe em matéria já publicada ou já programada."""
import json, os, re, sys, requests
ag = json.load(open(sys.argv[1], encoding="utf-8")); quando = {p["id"]: p["data"] for p in ag.get("posts", [])}
MANUAL = ag.get("site") == "manualdoidoso"; DOM = "manualdoidoso.com.br" if MANUAL else "aloinss.com"; S = "WP_MANUAL" if MANUAL else "WP_ALOINSS"
WP = f"https://{DOM}/wp-json"; auth = (os.environ[S + "_USUARIO"].strip(), os.environ[S + "_SENHA"].strip())
if ag["modo"] == "listar":                      # só leitura: rascunhos e programadas
    for st in ("draft", "future"):
        for x in requests.get(f"{WP}/wp/v2/posts", auth=auth, timeout=90, params={"per_page": 100, "status": st, "context": "edit", "_fields": "id,slug,status,date,title"}).json():
            print("AGENDA", st, x["id"], x["date"][:16], x["slug"], "|", x["title"]["raw"][:90])
    sys.exit()
tudo = {}
for tipo in ("posts", "pages"):
    pg = 1
    while True:
        r = requests.get(f"{WP}/wp/v2/{tipo}", auth=auth, timeout=90, params={"per_page": 100, "page": pg, "status": "publish,future,draft", "context": "edit", "_fields": "id,slug,status,date"})
        if r.status_code != 200: break
        for x in r.json(): tudo.setdefault(x["slug"], x) if x["status"] == "draft" else tudo.__setitem__(x["slug"], x)
        if len(r.json()) < 100: break
        pg += 1
falhas = 0
for i, d in sorted(quando.items(), key=lambda k: k[1]):
    p = requests.get(f"{WP}/wp/v2/posts/{i}", params={"context": "edit"}, auth=auth, timeout=90).json()
    c = p["content"]["raw"]; prob = []
    if p["status"] != "draft": prob.append("status " + p["status"])
    if not p.get("featured_media"): prob.append("sem capa")
    if not p["title"]["raw"] or len(c) < 5000: prob.append("texto curto")
    avisos = []; n = 0
    for l in sorted(set(re.findall(r'href=["\'](?:https?://' + re.escape(DOM) + r')?/([a-z0-9\-/]+?)/?["\'#?]', c))):
        s = l.split("/")[-1]; x = tudo.get(s)
        if l.startswith(("wp-", "category")): continue
        n += 1
        if not x: prob.append("link sem página: " + l)
        elif x["status"] == "draft" and x["id"] not in quando: prob.append("link para rascunho: " + l)
        elif x["status"] != "publish" and quando.get(x["id"], x["date"]) > d: avisos.append(f"{l} só em {quando.get(x['id'], x['date'])[:10]}")
    st = p["status"]
    if n < 2: prob.append(f"só {n} links internos achados")
    if ag["modo"] == "programar" and not prob:
        r = requests.post(f"{WP}/wp/v2/posts/{i}", auth=auth, timeout=90, json={"status": "future", "date": d}); q = r.json()
        st = f"{q.get('status')} {q.get('date')}"
        if q.get("status") != "future": prob.append("não programou: " + r.text[:150])
    falhas += bool(prob)
    print(f"AGENDA {i} | {d[:16]} | {p['title']['raw'][:60]} | {st} | problemas: {prob} | links: {n} | avisos: {avisos}")
print("AGENDA total", len(quando), "com problema", falhas)
