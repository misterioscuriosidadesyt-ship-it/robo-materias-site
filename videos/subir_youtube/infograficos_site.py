"""Infográficos de "objeto" para as matérias do aloinss.com (07/12/2026, pedido da Ana: "gráficos intuitivos, bonitos,
memoráveis, que ajudem a contar a notícia" — padrão de TODAS as notícias, não só da matéria do STJ).
Só CSS + SVG em linha (sem imagem, sem crédito, ~3 a 6 KB cada). O Gemini só escolhe o tipo e preenche os dados;
o desenho é sempre este código. Tudo numa linha só (o wpautop do WordPress não quebra) e com o <script> protegido.

Tipos (campo "infografico" da seção):
  relogios  -> comparação de 2 prazos/valores: o que vale (dourado) x o que caiu (riscado em vermelho) ou antes x depois
  ampulheta -> interativo: o leitor diz quantos dias já passaram e vê a areia, a situação e o próximo passo
               (prazos, filas, pagamentos, demora administrativa)
  estrada   -> linha do tempo em forma de estrada com marcos e o "você está aqui" (leis, julgamentos, calendários)
"""
import html as H
import itertools


_n = itertools.count(1)
E = lambda s: H.escape(str(s or ""), quote=True)

CSS = ("<style>.ai-ig{background:radial-gradient(120% 90% at 50% 0,#262626 0,#111 60%,#0a0a0a 100%);color:#fff;border-radius:22px;padding:22px 18px 16px;"
       "margin:26px 0;box-shadow:0 14px 34px #0004,inset 0 1px 0 #ffffff14;font-family:inherit}"
       ".ai-ig .k{color:#f5c400;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase}"
       ".ai-ig .t{font-size:21px;font-weight:800;margin:6px 0 14px;line-height:1.25}"
       ".ai-ig .h{color:#f5c400;font-size:clamp(20px,4.6vw,28px);font-weight:900;text-align:center;margin:18px 0 4px;line-height:1.15}"
       ".ai-ig .s{text-align:center;font-size:16px;margin:0 0 12px}"
       ".ai-ig .f{border-top:1px solid #ffffff22;padding-top:10px;margin-top:12px;font-size:12.5px;color:#bbb;line-height:1.45}"
       ".ai-ig .f a{color:#f5c400}"
       ".ai-ig svg{display:block;width:100%;height:auto}.ai-ig p:empty,.ai-ig .g>p{display:none}.ai-ig .ct p{margin:0}"
       # relógios
       ".ai-rel .g{display:grid;grid-template-columns:1fr 34px 1fr;align-items:center;gap:6px}"
       ".ai-rel .o{display:flex;flex-direction:column;align-items:center;gap:12px}"
       ".ai-rel svg{max-width:220px;filter:drop-shadow(0 10px 14px #000a)}"
       ".ai-rel .m{font-size:34px;font-weight:900;text-align:center;color:#fff}"
       ".ai-rel .p{display:inline-block;padding:9px 14px;border-radius:9px;font-weight:900;font-size:clamp(13px,3.4vw,18px);letter-spacing:.02em;text-align:center}"
       ".ai-rel .ok{background:linear-gradient(#ffe45c,#f5c400);color:#111;box-shadow:0 4px 0 #a37f00,0 8px 14px #0007}"
       ".ai-rel .no{background:linear-gradient(#f04848,#d41c1c);color:#fff;box-shadow:0 4px 0 #8a0f0f,0 8px 14px #0007}"
       ".ai-rel .d{font-size:13px;color:#ccc;text-align:center;line-height:1.35}"
       # ampulheta
       ".ai-amp .g{display:grid;grid-template-columns:minmax(110px,170px) 1fr;grid-template-areas:'vi ct' 'vi rg' 'vi st';column-gap:18px;row-gap:4px;align-items:center}"".ai-amp .vi{grid-area:vi}.ai-amp .ct{grid-area:ct}.ai-amp .rg{grid-area:rg}.ai-amp .st{grid-area:st}"
       ".ai-amp svg{filter:drop-shadow(0 10px 14px #000a)}"
       ".ai-amp label{display:block;font-weight:700;margin-bottom:6px}"
       ".ai-amp .rg{position:relative;padding-top:30px;margin-top:6px}"".ai-amp .bd{position:absolute;top:0;transform:translateX(-50%);font-size:12.5px;font-weight:900;color:#fff;background:#000;border:2px solid #fff;border-radius:7px;padding:2px 6px;white-space:nowrap;z-index:2}"".ai-amp .bd:after{content:'';position:absolute;left:50%;top:100%;height:30px;border-left:3px solid #fff}"".ai-amp input[type=range]{-webkit-appearance:none;appearance:none;display:block;width:100%;height:18px;margin:8px 0!important;padding:0!important;border:0!important;border-radius:10px;background:var(--z)!important;box-shadow:inset 0 2px 5px #000a,0 0 0 2px #ffffff22;outline:none;cursor:pointer}"".ai-amp input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:32px;height:32px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#cfcfcf);border:5px solid #111;box-shadow:0 3px 10px #000d}"".ai-amp input[type=range]::-moz-range-thumb{width:24px;height:24px;border-radius:50%;background:#fff;border:5px solid #111;box-shadow:0 3px 10px #000d}"".ai-amp .zn{position:relative;height:18px;font-size:11.5px;font-weight:900;letter-spacing:.03em}.ai-amp .zn span{position:absolute;white-space:nowrap}"".ai-amp .df{font-size:17px;font-weight:900;color:#2fbf71;margin-top:2px}.ai-amp.over .df,.ai-amp.over .n{color:#ff4b4b}"".ai-amp .vi{position:relative}"".ai-amp .selo{position:absolute;left:50%;top:52%;transform:translate(-50%,-50%) rotate(-12deg);border:4px solid #2fbf71;color:#2fbf71;background:#03150bdd;font-weight:900;font-size:clamp(12px,3.2vw,16px);padding:6px 9px;border-radius:9px;text-align:center;line-height:1.1;letter-spacing:.03em;box-shadow:0 6px 16px #000c;white-space:nowrap}"".ai-amp .selo span{display:block}.ai-amp.over .selo{border-color:#ff3b3b;color:#fff;background:#d41c1cee;transform:translate(-50%,-50%) rotate(-12deg) scale(1.08)}"
       ".ai-amp .n{font-size:40px;font-weight:900;color:#f5c400;line-height:1}.ai-amp .n small{font-size:15px;color:#fff;font-weight:700}"
       ".ai-amp .st{border-radius:14px;padding:12px 14px;margin-top:10px;font-size:15.5px;line-height:1.4;background:#ffffff12;border-left:6px solid #2fbf71}"
       ".ai-amp .st b{display:block;font-size:17px;margin-bottom:2px}"
       ".ai-amp .st.am{border-color:#f5c400}.ai-amp .st.vm{border-color:#ff4b4b}"
       ".ai-amp .sand{transition:y .45s ease,height .45s ease}"
       ".ai-amp .fio{transition:opacity .3s}"
       # estrada
       ".ai-est ol{list-style:none;margin:8px 0 0;padding:0;display:flex;position:relative}"
       ".ai-est ol:before{content:'';position:absolute;left:0;right:0;top:22px;height:26px;border-radius:13px;"
       "background:linear-gradient(#3b3b3b,#1d1d1d);box-shadow:inset 0 2px 0 #ffffff1c,0 6px 12px #0008}"
       ".ai-est ol:after{content:'';position:absolute;left:14px;right:14px;top:34px;border-top:3px dashed #f5c400}"
       ".ai-est li{flex:1;position:relative;padding-top:66px;text-align:center;font-size:clamp(11.5px,1.6vw,13.5px);line-height:1.35;min-width:0;padding-left:4px;padding-right:4px}"
       ".ai-est li i{position:absolute;top:8px;left:50%;transform:translateX(-50%);width:30px;height:30px;border-radius:50% 50% 50% 0;rotate:-45deg;"
       "background:radial-gradient(circle at 35% 35%,#fff 0 3px,#ffe45c 4px,#c99a00);box-shadow:0 4px 8px #000a;z-index:1}"
       ".ai-est li.ja i{background:radial-gradient(circle at 35% 35%,#fff 0 3px,#bbb 4px,#666)}"
       ".ai-est li.ag i{background:radial-gradient(circle at 35% 35%,#fff 0 3px,#ff6b6b 4px,#c41414);animation:aiPulso 1.6s infinite}"
       ".ai-est li b{display:block;color:#f5c400;font-size:14px}.ai-est li.ja b{color:#ddd}.ai-est li.ag b{color:#ff6b6b}"
       ".ai-est li em{display:inline-block;background:#d41c1c;color:#fff;font-style:normal;font-weight:800;font-size:11px;border-radius:6px;padding:2px 6px;margin-bottom:4px}"
       "@keyframes aiPulso{50%{box-shadow:0 0 0 9px #ff4b4b33,0 4px 8px #000a}}"
       "@media(max-width:600px){.ai-est ol{flex-direction:column}.ai-est ol:before{left:8px;right:auto;top:0;bottom:0;width:22px;height:auto}"
       ".ai-est ol:after{left:18px;right:auto;top:10px;bottom:10px;border-top:0;border-left:3px dashed #f5c400}"
       ".ai-est li{text-align:left;padding:6px 0 14px 50px}.ai-est li i{left:19px;top:6px}.ai-amp .g{grid-template-columns:110px 1fr;grid-template-areas:'vi ct' 'rg rg' 'st st';column-gap:14px}}"
       "@media(prefers-reduced-motion:reduce){.ai-est li.ag i{animation:none}.ai-amp .sand{transition:none}}</style>")


def _rodape(d):
    f = E(d.get("rodape") or d.get("fonte"))
    if d.get("fonte_url"):
        f += f' <a href="{E(d["fonte_url"])}" target="_blank" rel="noopener">{E(d.get("fonte_nome") or "Ver a fonte")}</a>'
    return f'<div class="f">{f}</div>' if f.strip() else ""


def _cabeca(d):
    k = f'<div class="k">{E(d.get("chamada", "Alô INSS explica"))}</div>'
    return k + (f'<div class="t">{E(d["titulo"])}</div>' if d.get("titulo") else "")


# ---------------------------------------------------------------- relógios
def _relogio(valor, unidade, vale, i):
    u = f"r{i}"
    anel = (f'<linearGradient id="{u}a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff6b0"/><stop offset=".35" stop-color="#f5c400"/>'
            f'<stop offset=".7" stop-color="#b07d00"/><stop offset="1" stop-color="#ffe066"/></linearGradient>') if vale else (
           f'<linearGradient id="{u}a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6e6e6"/><stop offset=".4" stop-color="#9a9a9a"/>'
           f'<stop offset=".75" stop-color="#555"/><stop offset="1" stop-color="#c8c8c8"/></linearGradient>')
    num = (f'<linearGradient id="{u}n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffec80"/><stop offset="1" stop-color="#f0b400"/></linearGradient>'
           if vale else f'<linearGradient id="{u}n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2f2f2"/><stop offset="1" stop-color="#9c9c9c"/></linearGradient>')
    face = f'<radialGradient id="{u}f" cx=".5" cy=".38" r=".7"><stop offset="0" stop-color="#363636"/><stop offset="1" stop-color="#0b0b0b"/></radialGradient>'
    cor_t = "#f5c400" if vale else "#8d8d8d"
    marcas = "".join(
        f'<rect x="97" y="{30 if k % 3 == 0 else 32}" width="6" height="{14 if k % 3 == 0 else 8}" rx="2" fill="{cor_t}" transform="rotate({k * 30} 100 100)"/>'
        for k in range(12) if not (len(str(valor)) > 4 and k in (3, 9)))
    n_ = len(str(valor))
    tam = 74 if n_ <= 2 else (56 if n_ <= 3 else (44 if n_ <= 4 else (32 if n_ <= 6 else 26)))
    corpo = (f'<circle cx="100" cy="100" r="94" fill="url(#{u}a)"/><circle cx="100" cy="100" r="94" fill="none" stroke="#0006" stroke-width="2"/>'
             f'<circle cx="100" cy="100" r="80" fill="#000" opacity=".5"/><circle cx="100" cy="102" r="78" fill="url(#{u}f)"/>{marcas}'
             f'<text x="100" y="{112 if tam > 60 else 110}" text-anchor="middle" font-size="{tam}" font-weight="900" fill="url(#{u}n)" '
             f'stroke="#0008" stroke-width="1.5" font-family="Arial Black,Arial,sans-serif">{E(valor)}</text>'
             f'<text x="100" y="146" text-anchor="middle" font-size="17" font-weight="800" fill="#fff" font-family="Arial,sans-serif" letter-spacing="1">{E(unidade)}</text>'
             f'<ellipse cx="100" cy="62" rx="56" ry="26" fill="#fff" opacity=".07"/>')
    risco = "" if vale else ('<circle cx="100" cy="100" r="91" fill="none" stroke="#e02424" stroke-width="13"/>'
                             '<line x1="36" y1="36" x2="164" y2="164" stroke="#e02424" stroke-width="14" stroke-linecap="round"/>')
    return f'<svg viewBox="0 0 200 200" aria-hidden="true" focusable="false"><defs>{anel}{num}{face}</defs>{corpo}{risco}</svg>'


def relogios(d):
    """d = {"titulo","a":{"valor":"10","unidade":"ANOS","rotulo":"PRAZO ÚNICO","detalhe":"..."},
            "b":{... "vale": false},"sinal":"+","manchete":"10 ANOS. UM ÚNICO PRAZO.","subtitulo":"...","rodape":"...","aria":"..."}
    b riscado por padrão (o que caiu). Use "vale": true nos dois para antes x depois sem risco."""
    i = next(_n)
    lados = []
    for lado, padrao in (("a", True), ("b", False)):
        x = d.get(lado) or {}
        vale = x.get("vale", padrao)
        det = f'<div class="d">{E(x["detalhe"])}</div>' if x.get("detalhe") else ""
        lados.append(f'<div class="o">{_relogio(x.get("valor", ""), x.get("unidade", ""), vale, f"{i}{lado}")}'
                     f'<span class="p {"ok" if vale else "no"}">{E(x.get("rotulo", ""))}</span>{det}</div>')
    aria = d.get("aria") or f'{d.get("titulo", "")}: {(d.get("a") or {}).get("rotulo", "")} vale; {(d.get("b") or {}).get("rotulo", "")}.'
    man = f'<div class="h">{E(d["manchete"])}</div>' if d.get("manchete") else ""
    sub = f'<p class="s">{E(d["subtitulo"])}</p>' if d.get("subtitulo") else ""
    return (f'<div class="ai-ig ai-rel" role="img" aria-label="{E(aria)}">{_cabeca(d)}<div class="g">{lados[0]}'
            f'<div class="m">{E(d.get("sinal", "+"))}</div>{lados[1]}</div>{man}{sub}{_rodape(d)}</div>')


# ---------------------------------------------------------------- ampulheta (interativa)
def ampulheta(d):
    """d = {"titulo","pergunta":"Há quantos dias você fez o pedido?","prazo":30,"maximo":120,"padrao":20,"unidade":"dias",
            "faixas":[{"ate":30,"cor":"verde","titulo":"...","texto":"..."},{"ate":45,"cor":"amarelo",...},{"ate":9999,"cor":"vermelho",...}],
            "rodape":"...","fonte_url":"...","fonte_nome":"...","manchete":"...","subtitulo":"..."}
    07/12 (Ana: "o desenho não ajuda a mostrar que já passou do prazo"): régua colorida verde/amarelo/vermelho com a bandeira do
    prazo, contador "X dias além dos 30" / "faltam X dias" e CARIMBO na ampulheta (verde DENTRO DOS 30 DIAS / vermelho PASSOU DOS 30 DIAS)."""
    i = next(_n)
    u = f"am{i}"
    prazo = max(1, int(d.get("prazo", 30)))
    mx = int(d.get("maximo", prazo * 3))
    pd = min(int(d.get("padrao", prazo // 2)), mx)
    un = str(d.get("unidade", "dias"))
    fx = d.get("faixas") or [{"ate": prazo, "cor": "verde", "titulo": "Dentro do prazo", "texto": ""},
                             {"ate": 10 ** 6, "cor": "vermelho", "titulo": "Passou do prazo", "texto": ""}]
    cls = {"verde": "", "amarelo": "am", "vermelho": "vm"}
    cor = {"verde": "#2fbf71", "amarelo": "#f5c400", "vermelho": "#ff4b4b"}
    dados = "|".join(f'{int(f["ate"])}~{cls.get(f.get("cor"), "")}~{E(f.get("titulo", ""))}~{E(f.get("texto", ""))}' for f in fx)
    f0 = next((f for f in fx if pd <= int(f["ate"])), fx[-1])
    # régua: faixas de cor com bordas duras
    pos, ini = [], 0.0
    for f in fx:
        fim = min(100.0, 100 * int(f["ate"]) / mx)
        pos.append(f'{cor.get(f.get("cor"), "#2fbf71")} {ini:.1f}% {fim:.1f}%')
        ini = fim
        if fim >= 100:
            break
    if ini < 100:
        pos.append(f'#ff4b4b {ini:.1f}% 100%')
    zona = "linear-gradient(90deg," + ",".join(pos) + ")"
    pp = 100 * prazo / mx

    def dif(v):
        if v > prazo:
            return f"+{v - prazo} {un} além dos {prazo}"
        if v == prazo:
            return f"Hoje completa {prazo} {un}"
        return f"Faltam {prazo - v} {un} para os {prazo}"
    over = pd > prazo
    fr = min(pd / prazo, 1)
    vidro = ("M24 22 C24 72 56 88 56 100 C56 112 24 128 24 178 H96 C96 128 64 112 64 100 C64 88 96 72 96 22 Z")
    svg = (f'<svg viewBox="0 0 120 200" aria-hidden="true" focusable="false"><defs>'
           f'<linearGradient id="{u}m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a3"/><stop offset=".5" stop-color="#c98a1b"/><stop offset="1" stop-color="#7a4a08"/></linearGradient>'
           f'<linearGradient id="{u}a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e0a92a"/><stop offset=".5" stop-color="#ffd76a"/><stop offset="1" stop-color="#c98a1b"/></linearGradient>'
           f'<linearGradient id="{u}v" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".3" stop-color="#fff" stop-opacity=".05"/>'
           f'<stop offset=".8" stop-color="#fff" stop-opacity=".02"/><stop offset="1" stop-color="#fff" stop-opacity=".2"/></linearGradient>'
           f'<clipPath id="{u}c1"><path d="M27 24 C27 72 58 88 58 100 H62 C62 88 93 72 93 24 Z"/></clipPath>'
           f'<clipPath id="{u}c2"><path d="M58 100 C58 112 27 128 27 176 H93 C93 128 62 112 62 100 Z"/></clipPath></defs>'
           f'<path class="fd" d="{vidro}" fill="{"#ff4b4b33" if over else "#ffffff10"}"/>'
           f'<rect class="sand" data-p="t" clip-path="url(#{u}c1)" x="20" y="{28 + 72 * fr:.1f}" width="80" height="{72 - 72 * fr:.1f}" fill="url(#{u}a)"/>'
           f'<rect class="sand" data-p="b" clip-path="url(#{u}c2)" x="20" y="{176 - 70 * fr:.1f}" width="80" height="{70 * fr:.1f}" fill="url(#{u}a)"/>'
           f'<rect class="fio" x="59" y="100" width="2" height="76" fill="#ffd76a" opacity="{1 if 0 < fr < 1 else 0}"/>'
           f'<path class="vd" d="{vidro}" fill="url(#{u}v)" stroke="{"#ff4b4b" if over else "#ffffffaa"}" stroke-width="3"/>'
           f'<rect x="10" y="8" width="100" height="16" rx="5" fill="url(#{u}m)"/><rect x="10" y="176" width="100" height="16" rx="5" fill="url(#{u}m)"/>'
           f'<rect x="16" y="22" width="6" height="156" rx="3" fill="url(#{u}m)"/><rect x="98" y="22" width="6" height="156" rx="3" fill="url(#{u}m)"/></svg>')
    s1 = "PASSOU DOS" if over else "DENTRO DOS"
    js = (f'(function(){{var w=document.getElementById("{u}");if(!w)return;var q=function(s){{return w.querySelector(s)}},r=q("input"),n=q(".n span"),df=q(".df"),'
          f'st=q(".st"),t=q("[data-p=t]"),b=q("[data-p=b]"),fio=q(".fio"),vd=q(".vd"),fd=q(".fd"),s1=q(".selo .a"),'
          f'P={prazo},U="{E(un)}",F=w.getAttribute("data-f").split("|").map(function(x){{return x.split("~")}});'
          f'function up(){{var v=+r.value,f=Math.min(v/P,1),o=v>P;n.textContent=v;t.setAttribute("y",28+72*f);t.setAttribute("height",72-72*f);'
          f'b.setAttribute("y",176-70*f);b.setAttribute("height",70*f);fio.setAttribute("opacity",f>0&&1>f?1:0);'
          f'vd.setAttribute("stroke",o?"#ff4b4b":"#ffffffaa");fd.setAttribute("fill",o?"#ff4b4b33":"#ffffff10");'
          f'w.classList.toggle("over",o);s1.textContent=o?"PASSOU DOS":"DENTRO DOS";'
          f'df.textContent=o?"+"+(v-P)+" "+U+" além dos "+P:(v==P?"Hoje completa "+P+" "+U:"Faltam "+(P-v)+" "+U+" para os "+P);'
          f'var z=F[F.length-1];for(var k=0;F.length>k;k++){{if(+F[k][0]>=v){{z=F[k];break}}}}'
          f'st.className="st "+z[1];st.querySelector("b").textContent=z[2];st.querySelector("span").textContent=z[3]}}'
          f'r.addEventListener("input",up);up()}})();')
    assert "<" not in js  # o wpautop do WordPress estraga "<" dentro de <script>
    marca = d.get("marca") or f"{prazo} {un.upper()}"
    return (f'<div class="ai-ig ai-amp{" over" if over else ""}" id="{u}" data-f="{dados}">{_cabeca(d)}<div class="g">'
            f'<div class="vi">{svg}<div class="selo" aria-hidden="true"><span class="a">{s1}</span><span>{prazo} {E(un.upper())}</span></div></div><div class="ct">'
            f'<div><label for="{u}r">{E(d.get("pergunta", "Há quantos dias você fez o pedido?"))}</label></div>'
            f'<div class="n"><span>{pd}</span> <small>{E(un)}</small></div><div class="df">{E(dif(pd))}</div>'
            f'</div><div class="rg" style="--z:{zona}"><div class="bd" style="left:{pp:.1f}%">🏁 {E(marca)}</div>'
            f'<div><input type="range" id="{u}r" min="0" max="{mx}" value="{pd}" step="1" aria-describedby="{u}s"></div>'
            f'<div class="zn" aria-hidden="true"><span style="left:0;color:#2fbf71">NO PRAZO</span>'
            f'<span style="right:0;color:#ff6b6b">PASSOU DO PRAZO ▶</span></div></div>'
            f'<div class="st {cls.get(f0.get("cor"), "")}" id="{u}s" aria-live="polite"><b>{E(f0.get("titulo", ""))}</b><span>{E(f0.get("texto", ""))}</span></div>'
            f'</div>' + (f'<div class="h">{E(d["manchete"])}</div>' if d.get("manchete") else '') + (f'<p class="s">{E(d["subtitulo"])}</p>' if d.get("subtitulo") else '') + f'{_rodape(d)}<script>{js}</script></div>')


# ---------------------------------------------------------------- estrada (linha do tempo)
def estrada(d):
    """d = {"titulo","marcos":[{"data":"12/08/2025","texto":"...","estado":"ja|agora|futuro"}], "rodape"...}"""
    li = ""
    for m in d.get("marcos", [])[:8]:
        c = {"ja": "ja", "agora": "ag"}.get(m.get("estado"), "")
        tag = "<em>VOCÊ ESTÁ AQUI</em><br>" if c == "ag" else ""
        li += f'<li class="{c}"><i></i>{tag}<b>{E(m.get("data"))}</b>{E(m.get("texto"))}</li>'
    man = (f'<div class="h">{E(d["manchete"])}</div>' if d.get("manchete") else "") + (f'<p class="s">{E(d["subtitulo"])}</p>' if d.get("subtitulo") else "")
    return f'<div class="ai-ig ai-est">{_cabeca(d)}<ol>{li}</ol>{man}{_rodape(d)}</div>'


# ================================================================ 07/12 (Ana): contrastes que saltam aos olhos
# bolhas (desproporção), iceberg (o que aparece × o que está por baixo), setas (oficial × o que pesa no bolso),
# carrinhos (poder de compra), reservatorio (nível × conta), pessoas (de cada 10)
CORES = {"vermelho": ("#ff7a7a", "#c41414"), "dourado": ("#ffe680", "#c99a00"), "verde": ("#7ff0b0", "#1d8f50"),
         "azul": ("#9fd3ff", "#1f6fc4"), "cinza": ("#e0e0e0", "#6a6a6a"), "laranja": ("#ffc07a", "#d96a00")}

CSS2 = ("<style>"
        ".ai-bol .g{display:flex;align-items:flex-end;justify-content:center;gap:clamp(10px,4vw,34px);flex-wrap:wrap;margin:6px 0}"
        ".ai-bol .o{flex:1;display:flex;flex-direction:column;align-items:center;text-align:center;min-width:0}.ai-bol .o svg{width:auto}"
        ".ai-bol .o svg{filter:drop-shadow(0 10px 14px #000a)}"
        ".ai-bol .o b{font-size:clamp(16px,4vw,22px);font-weight:900;margin-top:8px}.ai-bol .o small{font-size:13px;color:#ddd;line-height:1.3;max-width:210px}"
        ".ai-ice{padding:0;overflow:hidden}.ai-ice>.k,.ai-ice>.t{padding:0 18px}.ai-ice>.k{padding-top:20px}"
        ".ai-ice .ar{background:linear-gradient(#1b2a3a,#2d4b66);padding:14px 18px 0;text-align:center}"
        ".ai-ice .pt{display:inline-block;background:linear-gradient(160deg,#fff,#cfe9ff);color:#123;font-weight:900;font-size:15px;padding:16px 26px 12px;"
        "clip-path:polygon(18% 0,82% 0,100% 100%,0 100%);min-width:210px}"
        ".ai-ice .ag{background:linear-gradient(#0f5e9c,#062a4a 75%,#031526);padding:0 14px 18px;border-top:3px solid #7fc8ff}"
        ".ai-ice .mb{background:linear-gradient(180deg,#d8f0ff,#8cc6ef 60%,#5a9fd1);color:#0b2238;margin:0 auto;padding:16px 16px 26px;"
        "clip-path:polygon(0 0,100% 0,96% 40%,100% 70%,86% 100%,14% 100%,0 72%,4% 38%);max-width:620px}"
        ".ai-ice .mb ul{list-style:none;margin:0;padding:0;display:grid;gap:7px}"
        ".ai-ice .mb li{background:#ffffffb3;border-radius:9px;padding:7px 10px;font-size:14px;line-height:1.3;font-weight:600}"
        ".ai-ice .mb li em{font-style:normal;font-weight:900;font-size:11px;border-radius:5px;padding:1px 6px;margin-right:6px;color:#fff;background:#c41414}"
        ".ai-ice .mb li em.c{background:#6a6a6a}.ai-ice .mb .lg{font-size:12px;margin-top:8px;text-align:center;font-weight:700}"
        ".ai-ice .h,.ai-ice .s,.ai-ice .f{margin-left:18px;margin-right:18px}.ai-ice .f{padding-bottom:16px}"
        ".ai-set .g{display:flex;align-items:flex-end;justify-content:center;gap:clamp(8px,4vw,30px);height:250px;border-bottom:3px solid #ffffff55;padding:0 4px}"
        ".ai-set .o{flex:1;max-width:150px;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}"
        ".ai-set .o b{font-size:clamp(20px,5vw,30px);font-weight:900;margin-bottom:4px}"
        ".ai-set .o i{display:block;width:100%;clip-path:polygon(50% 0,100% 26px,72% 26px,72% 100%,28% 100%,28% 26px,0 26px);min-height:40px;"
        "box-shadow:inset 0 -10px 20px #0005}"
        ".ai-set .rt{display:flex;justify-content:center;gap:clamp(8px,4vw,30px);padding:8px 4px 0}"
        ".ai-set .rt span{flex:1;max-width:150px;text-align:center;font-size:13px;line-height:1.3;font-weight:700;color:#ddd}"
        ".ai-car .ln{display:grid;grid-template-columns:86px 1fr 58px;align-items:center;gap:8px;padding:8px 0;border-bottom:1px solid #ffffff14}"
        ".ai-car .ln span{font-size:13px;color:#ddd;line-height:1.2}.ai-car .ln span b{display:block;color:#fff;font-size:15px}"
        ".ai-car .cs{display:flex;gap:4px;align-items:center}.ai-car .cs div{overflow:hidden;flex:none}"
        ".ai-car .cs svg{width:56px;height:48px;filter:drop-shadow(0 3px 4px #0009)}"
        ".ai-car .ln strong{font-size:22px;font-weight:900;text-align:right}"
        ".ai-car .ln.ag{background:#f5c40014;border-radius:10px;padding-left:6px;padding-right:6px}"
        ".ai-res .g{display:flex;justify-content:center;gap:clamp(12px,6vw,50px);flex-wrap:wrap}"
        ".ai-res .o{display:flex;flex-direction:column;align-items:center;gap:8px;width:min(46%,200px)}"
        ".ai-res .o svg{filter:drop-shadow(0 10px 14px #000a)}.ai-res .o>b{font-size:15px}"
        ".ai-res .tag{background:linear-gradient(#ff5a5a,#c41414);color:#fff;font-weight:900;font-size:clamp(14px,3.8vw,18px);padding:7px 12px 7px 18px;"
        "clip-path:polygon(12px 0,100% 0,100% 100%,12px 100%,0 50%);box-shadow:0 4px 0 #7a0c0c;text-align:center}"
        ".ai-res .tag small{display:block;font-size:11px;font-weight:700}"
        ".ai-pes .g{display:grid;grid-template-columns:repeat(10,1fr);gap:4px;max-width:560px;margin:4px auto 10px}"
        ".ai-pes .g svg{filter:drop-shadow(0 4px 5px #000a)}"
        ".ai-pes .lg{display:grid;gap:6px;max-width:560px;margin:0 auto}"
        ".ai-pes .lg div{display:flex;gap:8px;align-items:center;font-size:14.5px;line-height:1.3}"
        ".ai-pes .lg i{flex:none;width:16px;height:16px;border-radius:4px}"
        ".ai-pes .sr{display:flex;justify-content:center;gap:8px;flex-wrap:wrap;margin-top:12px}"
        "@media(max-width:600px){.ai-ice .mb{clip-path:polygon(0 0,100% 0,100% 88%,90% 100%,10% 100%,0 88%)}}"
        ".ai-pes .sr span{background:#ffffff14;border-radius:20px;padding:5px 12px;font-size:13px}.ai-pes .sr b{color:#f5c400}"
        "</style>")


def _fim(d):
    man = f'<div class="h">{E(d["manchete"])}</div>' if d.get("manchete") else ""
    sub = f'<p class="s">{E(d["subtitulo"])}</p>' if d.get("subtitulo") else ""
    return man + sub + _rodape(d)


def _aria(d):
    return E(d.get("aria") or (str(d.get("titulo", "")) + ". " + str(d.get("manchete", ""))))


def _grad(u, cor, ang="r"):
    a, b = CORES.get(cor, CORES["dourado"])
    if ang == "r":
        return f'<radialGradient id="{u}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".18" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>'
    return f'<linearGradient id="{u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{b}"/><stop offset=".45" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'


def bolhas(d):
    """d = {"titulo","itens":[{"num":164.6,"valor":"R$ 164,6 bi","rotulo":"...","cor":"vermelho"}], "manchete","rodape"}
    Área do círculo proporcional ao número: a desproporção salta aos olhos."""
    i = next(_n)
    its = d.get("itens", [])[:3]
    mx = max(float(x.get("num") or 0) for x in its) or 1
    out = ""
    for k, x in enumerate(its):
        r = max(14, 110 * (float(x.get("num") or 0) / mx) ** 0.5)
        u = f"b{i}{k}"
        out += (f'<div class="o"><svg viewBox="0 0 {2 * r + 4:.0f} {2 * r + 4:.0f}" style="width:{(2 * r + 4) / 2.24:.1f}%;min-width:{(2 * r + 4) * .55:.0f}px;max-width:{2 * r + 4:.0f}px" aria-hidden="true">'
                f'<defs>{_grad(u, x.get("cor", "dourado"))}</defs><circle cx="{r + 2:.1f}" cy="{r + 2:.1f}" r="{r:.1f}" fill="url(#{u})"/>'
                f'<ellipse cx="{r * .75 + 2:.1f}" cy="{r * .5 + 2:.1f}" rx="{r * .35:.1f}" ry="{r * .18:.1f}" fill="#fff" opacity=".25"/></svg>'
                f'<b style="color:{CORES.get(x.get("cor", "dourado"))[0]}">{E(x.get("valor"))}</b><small>{E(x.get("rotulo"))}</small></div>')
    return f'<div class="ai-ig ai-bol" role="img" aria-label="{_aria(d)}">{_cabeca(d)}<div class="g">{out}</div>{_fim(d)}</div>'


def iceberg(d):
    """d = {"titulo","ponta":"o que aparece na manchete","fundo":[{"texto":"...","tag":"investigado|citado|..."}],"legenda":"...","manchete","rodape"}"""
    li = "".join(f'<li>{f"<em class={chr(34)}{"" if (x.get("tag") or "").lower().startswith(("invest", "indici")) else "c"}{chr(34)}>{E(x["tag"].upper())}</em>" if x.get("tag") else ""}{E(x.get("texto"))}</li>'
                 for x in d.get("fundo", [])[:7])
    lg = f'<div class="lg">{E(d["legenda"])}</div>' if d.get("legenda") else ""
    return (f'<div class="ai-ig ai-ice" role="img" aria-label="{_aria(d)}">{_cabeca(d)}<div class="ar"><div class="pt">{E(d.get("ponta"))}</div></div>'
            f'<div class="ag"><div class="mb"><ul>{li}</ul>{lg}</div></div>{_fim(d)}</div>')


def setas(d):
    """d = {"titulo","itens":[{"num":4.63,"valor":"4,63%","rotulo":"Inflação oficial","cor":"verde"}],"manchete","rodape"}
    Setas para cima com altura proporcional: o oficial baixinho, o que pesa no bolso lá em cima."""
    its = d.get("itens", [])[:4]
    mx = max(float(x.get("num") or 0) for x in its) or 1
    col, rt = "", ""
    for x in its:
        a, b = CORES.get(x.get("cor", "vermelho"))
        h = max(16, 100 * float(x.get("num") or 0) / mx)
        col += (f'<div class="o"><b style="color:{a}">{E(x.get("valor"))}</b>'
                f'<i style="height:{h * .82:.0f}%;background:linear-gradient(90deg,{b},{a} 45%,{b})"></i></div>')
        rt += f'<span>{E(x.get("rotulo"))}</span>'
    return f'<div class="ai-ig ai-set" role="img" aria-label="{_aria(d)}">{_cabeca(d)}<div class="g">{col}</div><div class="rt">{rt}</div>{_fim(d)}</div>'


_CARRO = ('<svg viewBox="0 0 46 40" aria-hidden="true"><path d="M2 4h7l5 22h24l5-16H12" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>'
          '<path d="M13 11h29l-4 13H16z" fill="{c}" opacity=".85"/><circle cx="17" cy="33" r="3.6" fill="{c}"/><circle cx="35" cy="33" r="3.6" fill="{c}"/></svg>')


def carrinhos(d):
    """d = {"titulo","linhas":[{"ano":"mar/2012","nota":"o pico","qtd":2.28,"cor":"verde","agora":false}],"manchete","rodape"}
    Cada carrinho = 1 cesta básica que o salário mínimo compra. Pedaço de carrinho = fração."""
    out = ""
    for x in d.get("linhas", [])[:6]:
        q = float(x.get("qtd") or 0)
        c = CORES.get(x.get("cor", "dourado"))[0]
        cs = ""
        for k in range(int(q) + (1 if q % 1 else 0)):
            w = 56 * min(1, q - k)
            cs += f'<div style="width:{w:.0f}px">{_CARRO.replace("{c}", c)}</div>'
        nota = f'<br>{E(x["nota"])}' if x.get("nota") else ""
        out += (f'<div class="ln{" ag" if x.get("agora") else ""}"><span><b>{E(x.get("ano"))}</b>{nota}</span><div class="cs">{cs}</div>'
                f'<strong style="color:{c}">{E(x.get("valor") or str(q).replace(".", ","))}</strong></div>')
    return f'<div class="ai-ig ai-car" role="img" aria-label="{_aria(d)}">{_cabeca(d)}{out}{_fim(d)}</div>'


def _tanque(u, nivel, cor):
    a, b = CORES.get(cor, CORES["azul"])
    y = 20 + 160 * (1 - nivel / 100)
    return (f'<svg viewBox="0 0 140 200" aria-hidden="true"><defs><linearGradient id="{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/>'
            f'<stop offset="1" stop-color="{b}"/></linearGradient><clipPath id="{u}c"><rect x="14" y="20" width="112" height="160" rx="14"/></clipPath></defs>'
            f'<rect x="10" y="16" width="120" height="168" rx="18" fill="#ffffff12" stroke="#ffffffaa" stroke-width="3"/>'
            f'<g clip-path="url(#{u}c)"><rect x="0" y="{y:.0f}" width="140" height="200" fill="url(#{u})"/>'
            f'<path d="M0 {y:.0f} q17 -8 35 0 t35 0 t35 0 t35 0 v8 h-140z" fill="#fff" opacity=".35"/></g>'
            + "".join(f'<rect x="10" y="{20 + 160 * k / 4:.0f}" width="12" height="2" fill="#fff" opacity=".6"/>' for k in range(1, 4)) +
            f'<text x="70" y="{min(y + 34, 170) if nivel > 25 else y - 10:.0f}" text-anchor="middle" font-size="30" font-weight="900" fill="#fff" stroke="#0007" stroke-width="1" '
            f'font-family="Arial Black,Arial,sans-serif">{str(nivel).replace(".", ",")}%</text>'
            f'<path d="M24 30 v120" stroke="#fff" stroke-opacity=".18" stroke-width="7" stroke-linecap="round"/></svg>')


def reservatorio(d):
    """d = {"titulo","itens":[{"rotulo":"dez/2025","nivel":19.7,"cor":"laranja","conta":"+6,11%","conta_nota":"jan/2026"}],"manchete","rodape"}"""
    i = next(_n)
    out = ""
    for k, x in enumerate(d.get("itens", [])[:2]):
        tag = f'<div class="tag">CONTA {E(x["conta"])}<small>{E(x.get("conta_nota", ""))}</small></div>' if x.get("conta") else ""
        out += f'<div class="o"><b>{E(x.get("rotulo"))}</b>{_tanque(f"t{i}{k}", float(x.get("nivel") or 0), x.get("cor", "azul"))}{tag}</div>'
    return f'<div class="ai-ig ai-res" role="img" aria-label="{_aria(d)}">{_cabeca(d)}<div class="g">{out}</div>{_fim(d)}</div>'


_PESSOA = ('<svg viewBox="0 0 30 60" aria-hidden="true"><circle cx="15" cy="10" r="8" fill="{c}"/>'
           '<path d="M3 58 V30 a12 12 0 0 1 24 0 V58 z" fill="{c}"/></svg>')


def pessoas(d):
    """d = {"titulo","grupos":[{"qtd":3,"cor":"vermelho","rotulo":"ganham até 1 mínimo (32,2%)"}],"serie":[{"ano":"2019","valor":"30%"}],"manchete","rodape"}
    10 bonequinhos = 10 trabalhadores; cada grupo pinta a sua parte."""
    bon, lg = "", ""
    for g in d.get("grupos", []):
        c = CORES.get(g.get("cor", "cinza"))[0]
        bon += _PESSOA.replace("{c}", c) * int(g.get("qtd", 0))
        lg += f'<div><i style="background:{c}"></i>{E(g.get("rotulo"))}</div>'
    sr = "".join(f'<span>{E(s.get("ano"))}: <b>{E(s.get("valor"))}</b></span>' for s in d.get("serie", []))
    sr = f'<div class="sr">{sr}</div>' if sr else ""
    return f'<div class="ai-ig ai-pes" role="img" aria-label="{_aria(d)}">{_cabeca(d)}<div class="g">{bon}</div><div class="lg">{lg}</div>{sr}{_fim(d)}</div>'


# ================================================================ 07/12 12h22 (Ana): contexto que a pressa da notícia apaga
# placar (como 2 lados votaram nas mesmas votações) e memoria (pilha de manchetes: "lembra disso?")
CSS3 = ("<style>"
        ".ai-pla .sc{display:flex;justify-content:center;align-items:center;gap:14px;margin:4px 0 14px;flex-wrap:wrap}"
        ".ai-pla .sc div{text-align:center;background:#ffffff10;border-radius:14px;padding:8px 14px;min-width:92px}"
        ".ai-pla .sc b{display:block;font-size:34px;font-weight:900;line-height:1}.ai-pla .sc small{font-size:12px;color:#ccc;font-weight:700}"
        ".ai-pla .hd,.ai-pla .ln{display:grid;grid-template-columns:1fr 92px 92px 108px;gap:6px;align-items:center}"
        ".ai-pla .hd{font-size:12px;font-weight:900;color:#bbb;padding:0 2px 6px;text-align:center}.ai-pla .hd span:first-child{text-align:left}"
        ".ai-pla .ln{background:#ffffff0c;border-radius:12px;padding:8px;margin-bottom:6px}"
        ".ai-pla .ln>span{font-size:14px;line-height:1.25;font-weight:700}.ai-pla .ln>span small{display:block;color:#aaa;font-weight:400;font-size:12px}"
        ".ai-pla .v{border-radius:8px;text-align:center;font-weight:900;font-size:13px;padding:5px 2px;line-height:1.1;color:#fff}"
        ".ai-pla .v small{display:block;font-size:10.5px;font-weight:700;opacity:.9}"
        ".ai-pla .v.sim{background:linear-gradient(#2fbf71,#1d8f50)}.ai-pla .v.nao{background:linear-gradient(#ff5a5a,#b81414)}"
        ".ai-pla .v.div{background:linear-gradient(#f5c400,#b08a00);color:#111}.ai-pla .v.sv{background:#555}"
        ".ai-pla .r{text-align:center;font-weight:900;font-size:12.5px;border-radius:8px;padding:6px 2px;line-height:1.1}"
        ".ai-pla .r.j{background:#f5c400;color:#111;box-shadow:0 3px 0 #8a6d00}.ai-pla .r.s{border:2px solid #777;color:#ccc}.ai-pla .r.e{border:2px dashed #ff6b6b;color:#ff8a8a}"
        "@media(max-width:600px){.ai-pla .hd,.ai-pla .ln{grid-template-columns:1fr 64px 64px;}.ai-pla .hd span:last-child{display:none}"
        ".ai-pla .ln .r{grid-column:1/-1}.ai-pla .ln>span{font-size:13px}}"
        ".ai-mem ol{list-style:none;margin:6px 0 0;padding:0;position:relative}"
        ".ai-mem ol:before{content:'';position:absolute;left:14px;top:6px;bottom:6px;border-left:3px dotted #ffffff44}"
        ".ai-mem li{position:relative;margin:0 0 12px 38px;background:linear-gradient(#f6f0e2,#e6dcc4);color:#1a1a1a;border-radius:6px;padding:10px 12px 10px 12px;"
        "box-shadow:0 6px 14px #000a;font-family:Georgia,'Times New Roman',serif}"
        ".ai-mem li:nth-child(odd){transform:rotate(-.8deg)}.ai-mem li:nth-child(even){transform:rotate(.7deg)}"
        ".ai-mem li:before{content:'';position:absolute;left:-30px;top:14px;width:14px;height:14px;border-radius:50%;background:#888;box-shadow:0 0 0 4px #111}"
        ".ai-mem li b{display:block;font-size:15.5px;line-height:1.25}.ai-mem li small{font-family:Arial,sans-serif;font-size:11.5px;font-weight:800;color:#7a5a00;letter-spacing:.04em}"
        ".ai-mem li.velho{filter:saturate(.3);opacity:.82}.ai-mem li.velho:after{content:'LEMBRA?';position:absolute;right:10px;top:8px;font-family:Arial;font-weight:900;font-size:12px;"
        "color:#c41414;border:2px solid #c41414;border-radius:5px;padding:1px 6px;transform:rotate(6deg)}"
        ".ai-mem li.hoje{background:linear-gradient(#fff,#f2eee4);transform:none;outline:3px solid #f5c400}.ai-mem li.hoje:before{background:#f5c400}"
        ".ai-mem li.hoje:after{content:'HOJE';position:absolute;right:10px;top:8px;font-family:Arial;font-weight:900;font-size:12px;color:#fff;background:#c41414;border-radius:5px;padding:2px 7px}"
        ".ai-mem li.aberto{background:#111;color:#fff;outline:3px dashed #ff6b6b;font-family:Arial,sans-serif;transform:none}.ai-mem li.aberto small{color:#ff8a8a}"
        ".ai-mem .cont{display:inline-block;background:#c41414;color:#fff;font-weight:900;border-radius:10px;padding:6px 12px;font-size:15px;margin-bottom:6px}"
        "</style>")


def placar(d):
    """d = {"titulo","lados":["PT","PL"],"cores":["vermelho","azul"],"itens":[{"tema":"...","data":"...","a":"sim|nao|div|sv","a_txt":"57×3",
            "b":"sim","b_txt":"48×29","res":"juntos|separados|escondido|rachado"}],"manchete","rodape"}
    Placar de votações: como dois lados que brigam em público votaram as MESMAS propostas. Conta sozinho o resumo."""
    la, lb = (d.get("lados") or ["A", "B"])[:2]
    rot = {"sim": "SIM", "nao": "NÃO", "div": "RACHOU", "sv": "SEM VOTO<br>NOMINAL"}
    res = {"juntos": ("j", "🤝 JUNTOS"), "separados": ("s", "LADOS OPOSTOS"), "escondido": ("e", "VOTO ESCONDIDO"), "rachado": ("s", "UM RACHOU")}
    linhas, cont = "", {"juntos": 0, "separados": 0, "escondido": 0, "rachado": 0}
    for x in d.get("itens", [])[:10]:
        cont[x.get("res", "separados")] = cont.get(x.get("res", "separados"), 0) + 1
        c, t = res.get(x.get("res"), res["separados"])
        va = f'<div class="v {x.get("a", "sv")}">{rot.get(x.get("a"), "?")}<small>{E(x.get("a_txt", ""))}</small></div>'
        vb = f'<div class="v {x.get("b", "sv")}">{rot.get(x.get("b"), "?")}<small>{E(x.get("b_txt", ""))}</small></div>'
        linhas += f'<div class="ln"><span>{E(x.get("tema"))}<small>{E(x.get("data", ""))}</small></span>{va}{vb}<div class="r {c}">{t}</div></div>'
    n = sum(cont.values())
    sc = (f'<div class="sc"><div><b style="color:#f5c400">{cont["juntos"]}</b><small>JUNTOS</small></div>'
          f'<div><b>{cont["separados"] + cont["rachado"]}</b><small>SEPARADOS / RACHOU</small></div>'
          f'<div><b style="color:#ff8a8a">{cont["escondido"]}</b><small>VOTO ESCONDIDO</small></div>'
          f'<div><b>{n}</b><small>VOTAÇÕES</small></div></div>')
    hd = f'<div class="hd"><span>VOTAÇÃO</span><span>{E(la)}</span><span>{E(lb)}</span><span>RESULTADO</span></div>'
    return f'<div class="ai-ig ai-pla" role="img" aria-label="{_aria(d)}">{_cabeca(d)}{sc}{hd}{linhas}{_fim(d)}</div>'


def memoria(d):
    """d = {"titulo","contador":"384 dias de caso","itens":[{"data":"18/11/2025","texto":"...","estado":"velho|hoje|aberto"}],"manchete","rodape"}
    Pilha de recortes de jornal: o que já saiu (LEMBRA?), o de hoje (HOJE) e o que segue sem resposta."""
    li = "".join(f'<li class="{E(x.get("estado", "velho"))}"><small>{E(x.get("data"))}</small><b>{E(x.get("texto"))}</b></li>' for x in d.get("itens", [])[:7])
    ct = f'<div class="cont">{E(d["contador"])}</div>' if d.get("contador") else ""
    return f'<div class="ai-ig ai-mem" role="img" aria-label="{_aria(d)}">{_cabeca(d)}{ct}<ol>{li}</ol>{_fim(d)}</div>'


# ================================================================ 07/12 15h (Ana): "bolas não serviram", "setas dá para fazer melhor"
# extrato (contracheque antes → depois + calculadora) e barras (o benefício dividido: parte do empréstimo × parte livre)
CSS4 = ("<style>"
        ".ai-ext .g{display:grid;grid-template-columns:1fr 1fr;gap:16px}"
        ".ai-ext .rc{background:linear-gradient(#fffdf6,#f1ead8);color:#1a1a1a;border-radius:6px 6px 0 0;padding:14px 16px 22px;position:relative;"
        "box-shadow:0 10px 22px #000b;font-family:'Courier New',monospace}"
        ".ai-ext .rc:after{content:'';position:absolute;left:0;right:0;bottom:-10px;height:10px;"
        "background:linear-gradient(-45deg,transparent 7px,#f1ead8 0) 0 0/14px 10px,linear-gradient(45deg,transparent 7px,#f1ead8 0) 0 0/14px 10px}"
        ".ai-ext .rc .tp{font-family:Arial,sans-serif;font-weight:900;font-size:13px;letter-spacing:.05em;border-bottom:2px dashed #999;padding-bottom:6px;margin-bottom:8px}"
        ".ai-ext .rc .a{font-size:13px;color:#777}.ai-ext .rc .a s{font-size:20px;color:#999;display:block}"
        ".ai-ext .rc .d{font-size:13px;margin-top:6px}.ai-ext .rc .d b{display:block;font-family:Arial,sans-serif;font-size:clamp(26px,6vw,34px);color:#14853f;font-weight:900}"
        ".ai-ext .rc .mais{display:inline-block;margin-top:8px;background:#14853f;color:#fff;font-family:Arial,sans-serif;font-weight:900;border-radius:6px;padding:4px 10px;"
        "transform:rotate(-3deg);box-shadow:0 3px 0 #0b5527}"
        ".ai-ext .rc .ob{font-size:11px;color:#777;margin-top:8px;font-family:Arial,sans-serif}"
        ".ai-ext .calc{margin-top:22px;background:#ffffff10;border-radius:14px;padding:14px}"
        ".ai-ext .calc label{font-weight:800;display:block;margin-bottom:6px}"
        ".ai-ext .calc .in{display:flex;align-items:center;gap:8px;flex-wrap:wrap}"
        ".ai-ext .calc input{font-size:22px;font-weight:800;width:170px;max-width:100%;padding:8px 10px;border-radius:10px;border:2px solid #f5c400!important;background:#111!important;color:#fff!important}"
        ".ai-ext .calc .r{font-size:17px;margin-top:10px;line-height:1.4}.ai-ext .calc .r b{color:#7ff0b0;font-size:24px}"
        "@media(max-width:600px){.ai-ext .g{grid-template-columns:1fr}}"
        ".ai-bar .ln{margin:12px 0 18px}.ai-bar .ln .t{display:flex;justify-content:space-between;font-weight:800;margin-bottom:6px;gap:8px;flex-wrap:wrap}"
        ".ai-bar .ln .t span{color:#ccc;font-weight:700;font-size:14px}"
        ".ai-bar .tr{display:flex;height:54px;border-radius:12px;overflow:hidden;box-shadow:inset 0 2px 6px #0009,0 6px 14px #0008}"
        ".ai-bar .tr div{display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;font-size:clamp(11px,3vw,15px);line-height:1.1;padding:0 6px;min-width:0}"
        ".ai-bar .p1{background:linear-gradient(#ffe45c,#d9a800);color:#111}.ai-bar .p2{background:linear-gradient(#5a5a5a,#3a3a3a);color:#eee}"
        ".ai-bar .lg{display:flex;gap:16px;flex-wrap:wrap;font-size:13px;color:#ccc}.ai-bar .lg i{display:inline-block;width:14px;height:14px;border-radius:3px;vertical-align:-2px;margin-right:6px}"
        ".ai-bar .dif{display:inline-block;background:#f5c400;color:#111;font-weight:900;border-radius:10px;padding:8px 14px;font-size:clamp(16px,4vw,22px);box-shadow:0 4px 0 #8a6d00;margin-top:4px}"
        "</style>")


def _brl(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def extrato(d):
    """d = {"titulo","extratos":[{"topo":"QUEM GANHA O MÍNIMO","antes":1621,"depois":1741,"rotulo_antes":"Hoje (2026)","rotulo_depois":"Em janeiro de 2027","obs":"..."}],
            "calculadora":{"minimo_antes":1621,"minimo_depois":1741,"indice":4.93,"nota":"previsão do INPC"},"manchete","rodape"}
    Contracheque de papel: valor de hoje riscado, valor novo grande em verde, carimbo "+R$ X POR MÊS". A calculadora mostra o caso da pessoa."""
    i = next(_n)
    u = f"ex{i}"
    rc = ""
    for x in d.get("extratos", [])[:2]:
        a, b = float(x["antes"]), float(x["depois"])
        ob = f'<div class="ob">{E(x["obs"])}</div>' if x.get("obs") else ""
        rc += (f'<div class="rc"><div class="tp">{E(x.get("topo", "EXTRATO DO BENEFÍCIO"))}</div>'
               f'<div class="a">{E(x.get("rotulo_antes", "Hoje"))}<s>{_brl(a)}</s></div>'
               f'<div class="d">{E(x.get("rotulo_depois", "Depois"))}<b>{_brl(b)}</b></div>'
               f'<span class="mais">+{_brl(b - a)} POR MÊS</span>{ob}</div>')
    calc, js = "", ""
    c = d.get("calculadora")
    if c:
        ma, md, ix = float(c["minimo_antes"]), float(c["minimo_depois"]), float(c["indice"])
        calc = (f'<div class="calc"><label for="{u}i">Quanto você recebe hoje?</label><div class="in">R$ <input id="{u}i" inputmode="decimal" '
                f'placeholder="ex.: 2.500,00" aria-describedby="{u}r"></div><div class="r" id="{u}r" aria-live="polite">Digite o valor do seu benefício.</div>'
                f'<div class="ob" style="font-size:12px;color:#aaa;margin-top:6px">{E(c.get("nota", ""))}</div></div>')
        js = (f'(function(){{var w=document.getElementById("{u}");if(!w)return;var i=w.querySelector("input"),r=w.querySelector(".r");'
              f'function f(v){{return "R$ "+v.toLocaleString("pt-BR",{{minimumFractionDigits:2,maximumFractionDigits:2}})}}'
              f'i.addEventListener("input",function(){{var v=parseFloat(i.value.replace(/\\./g,"").replace(",","."));'
              f'if(!(v>0)){{r.textContent="Digite o valor do seu benefício.";return}}'
              f'var n={ma}>=v?{md}:Math.max({md},v*(1+{ix}/100));'
              f'r.innerHTML="Em janeiro de 2027: <b>"+f(n)+"</b> por mês (+"+f(n-v)+")";}})}})();')
        js = js.replace("<b>", "\\x3cb>").replace("</b>", "\\x3c/b>")
        assert "<" not in js
    sc = f"<script>{js}</script>" if js else ""
    return (f'<div class="ai-ig ai-ext" id="{u}" role="group" aria-label="{_aria(d)}">{_cabeca(d)}<div class="g">{rc}</div>{calc}'
            f'{_fim(d)}{sc}</div>')


def barras(d):
    """d = {"titulo","itens":[{"rotulo":"2026","total":1621,"parte":567.35}],"rotulo_parte":"Pode ir para o empréstimo (35%)",
            "rotulo_resto":"Fica livre no seu bolso","destaque":"+R$ 42 POR MÊS DE MARGEM","manchete","rodape"}
    O benefício como uma barra: o pedaço dourado é a parte do assunto (margem, desconto, imposto), o resto é o que sobra."""
    its = d.get("itens", [])[:3]
    mx = max(float(x["total"]) for x in its) or 1
    ln = ""
    for x in its:
        t, p = float(x["total"]), float(x["parte"])
        w = 100 * t / mx
        ln += (f'<div class="ln"><div class="t">{E(x.get("rotulo"))}<span>benefício de {_brl(t)}</span></div>'
               f'<div class="tr" style="width:{w:.1f}%"><div class="p1" style="width:{100 * p / t:.1f}%">{_brl(p)}</div>'
               f'<div class="p2" style="flex:1">{_brl(t - p)}</div></div></div>')
    lg = (f'<div class="lg"><span><i style="background:#f5c400"></i>{E(d.get("rotulo_parte", ""))}</span>'
          f'<span><i style="background:#555"></i>{E(d.get("rotulo_resto", ""))}</span></div>')
    dest = f'<div style="text-align:center;margin-top:14px"><span class="dif">{E(d["destaque"])}</span></div>' if d.get("destaque") else ""
    return f'<div class="ai-ig ai-bar" role="img" aria-label="{_aria(d)}">{_cabeca(d)}{ln}{lg}{dest}{_fim(d)}</div>'


TIPOS = {"relogios": relogios, "ampulheta": ampulheta, "estrada": estrada, "bolhas": bolhas, "iceberg": iceberg,
         "setas": setas, "carrinhos": carrinhos, "reservatorio": reservatorio, "pessoas": pessoas,
         "placar": placar, "memoria": memoria, "extrato": extrato, "barras": barras}


def infografico(d):
    """Monta o infográfico pelo campo "tipo". Tipo desconhecido = nada (a matéria sai sem ele, não quebra)."""
    f = TIPOS.get((d or {}).get("tipo", ""))
    return (CSS + CSS2 + CSS3 + CSS4 + f(d)) if f else ""
