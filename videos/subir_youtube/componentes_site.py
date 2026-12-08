"""Componentes fixos das matérias (07/12/2026): chamada de compartilhar + grupo VIP, com ícones.
Usado pela máquina (maquina_materias.py) e pelas matérias feitas à mão (materia_pronta.py, campo "cta_auto")."""
import html as H
from urllib.parse import quote

IC = {
 "zap": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.8 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-4.9-4.3-5.1-4.5-.1-.2-1.2-1.6-1.2-3.1s.8-2.2 1.1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.6 2.1 1.1 1 2.1 1.3 2.4 1.4.3.2.5.1.6-.1l.9-1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.1.1.7-.1 1.4z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M14 8V6.5c0-.7.5-1 1-1h2V2h-3c-3 0-4 2-4 4.5V8H8v3.5h2V22h4V11.5h2.7L17 8z"/></svg>',
 "tg": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21.5 3.5 2.8 10.7c-1.3.5-1.3 1.2-.2 1.5l4.8 1.5 1.8 5.6c.2.6.4.8.8.8.4 0 .6-.2.9-.5l2.2-2.1 4.6 3.4c.8.5 1.4.2 1.6-.8l3-14.3c.3-1.2-.5-1.8-1.3-1.4zM9.7 14.6l-.4 3.7-1.4-4.6 9.9-6.2-8.1 7.1z"/></svg>',
 "link": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/></svg>',
 "sino": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 22a2.5 2.5 0 0 0 2.4-2h-4.8a2.5 2.5 0 0 0 2.4 2zm7-6V11a7 7 0 0 0-5.5-6.8V3.5a1.5 1.5 0 0 0-3 0v.7A7 7 0 0 0 5 11v5l-2 2v1h18v-1z"/></svg>',
 "yt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.8 15V9l5.8 3z"/></svg>',
 "din": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 15.9V19h-2v-1.1c-1.6-.3-2.8-1.3-2.9-2.9h1.9c.1.9.8 1.4 2 1.4 1.3 0 1.8-.6 1.8-1.2 0-.8-.5-1.2-2.1-1.6-1.9-.4-3.3-1.1-3.3-2.9 0-1.4 1.1-2.4 2.6-2.7V7h2v1.1c1.5.3 2.5 1.3 2.6 2.7h-1.9c-.1-.8-.6-1.3-1.7-1.3-1 0-1.6.5-1.6 1.1 0 .6.6 1 2 1.3 1.9.4 3.4 1.1 3.4 3.1 0 1.5-1.1 2.6-2.8 2.9z"/></svg>',
}

CSS = (".ai-share{background:#151515;border-radius:22px;padding:22px;margin:30px 0 14px;color:#fff;display:grid;grid-template-columns:1fr;gap:14px}"
       ".ai-share .t b{display:block;font-size:22px;line-height:1.2}.ai-share .t b span{color:#FFD60A}.ai-share .t small,.ai-zoom .ai-share .t small{display:block;color:#bbb;font-size:15px!important;margin-top:4px}"
       ".ai-share .bt{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}"
       ".ai-share .bt a,.ai-share .bt button{display:flex;align-items:center;justify-content:center;gap:8px;min-height:52px;border-radius:14px;border:0;font:inherit;font-weight:800;font-size:16px;color:#fff!important;text-decoration:none!important;cursor:pointer;transition:transform .15s,filter .15s}"
       ".ai-share .bt a:hover,.ai-share .bt button:hover{transform:translateY(-2px);filter:brightness(1.08)}"
       ".ai-share svg{width:22px;height:22px;flex:none}.ai-share .z{background:#25D366}.ai-share .f{background:#1877F2}.ai-share .g{background:#229ED9}.ai-share .c{background:#2b2b2b;outline:2px solid #444}"
       ".ai-vip{display:grid;grid-template-columns:auto 1fr auto;gap:16px;align-items:center;background:linear-gradient(135deg,#FFD60A,#FFC400);border-radius:22px;padding:20px 22px;margin:0 0 14px;color:#151515}"
       ".ai-vip .ic{width:56px;height:56px;border-radius:50%;background:#151515;color:#FFD60A;display:grid;place-items:center}.ai-vip .ic svg{width:30px;height:30px}"
       ".ai-vip b{display:block;font-size:20px;line-height:1.2}.ai-vip small,.ai-zoom .ai-vip small{display:block;font-size:15px!important;margin-top:3px}"
       ".ai-vip a{display:inline-flex;align-items:center;gap:8px;background:#151515;color:#fff!important;text-decoration:none!important;font-weight:800;padding:14px 20px;border-radius:14px;white-space:nowrap}.ai-vip a svg{width:20px;height:20px}"
       ".ai-vip.din{background:#fff;border:3px solid #151515}.ai-vip.din .ic{background:#1A9E45;color:#fff}"
       "@media(max-width:700px){.ai-share .bt{grid-template-columns:1fr 1fr}.ai-vip{grid-template-columns:auto 1fr}.ai-vip a{grid-column:1/-1;justify-content:center}}")


def cta(url, titulo, grupo, youtube="", simulacao=""):
    u = quote(url, safe="")
    msg = quote(f"{titulo} — veja aqui: {url}", safe="")
    share = (f'<div class="ai-share"><div class="t"><b>Ajude quem precisa <span>saber disso</span></b><small>Mande para seus pais, amigos e os grupos da família. Leva 2 segundos.</small></div><div class="bt">'
             f'<a class="z" href="https://wa.me/?text={msg}" target="_blank" rel="noopener">{IC["zap"]}WhatsApp</a>'
             f'<a class="f" href="https://www.facebook.com/sharer/sharer.php?u={u}" target="_blank" rel="noopener">{IC["fb"]}Facebook</a>'
             f'<a class="g" href="https://t.me/share/url?url={u}&amp;text={quote(titulo, safe="")}" target="_blank" rel="noopener">{IC["tg"]}Telegram</a>'
             f'<button type="button" class="c" onclick="var b=this;navigator.clipboard.writeText(\'{url}\').then(function(){{b.lastChild.textContent=\' Copiado!\'}})">{IC["link"]}<span> Copiar</span></button></div></div>')
    vip = (f'<div class="ai-vip"><div class="ic">{IC["sino"]}</div><div><b>Grupo VIP do Alô INSS no WhatsApp</b><small>Avisos de pagamento, golpes e novidades antes de todo mundo. É de graça.</small></div>'
           f'<a href="{grupo}" target="_blank" rel="noopener">{IC["zap"]}Entrar no grupo</a></div>')
    din = (f'<div class="ai-vip din"><div class="ic">{IC["din"]}</div><div><b>Quer saber quanto você consegue?</b><small>A equipe Alô INSS faz a simulação do consignado, 100% digital e com segurança.</small></div>'
           f'<a href="{simulacao}" target="_blank" rel="noopener">{IC["din"]}Fazer simulação</a></div>') if simulacao else ""
    return f'<style>{CSS}</style>' + din + share + vip


# ---------- 07/12/2026: barra fixa + "Nesta página" (sumário lateral) + simulador de consignado ----------
NAV_CSS = (".ai-fixa{position:fixed;left:0;right:0;top:0;z-index:9999;background:#fff;box-shadow:0 4px 18px #0002;transform:translateY(-110%);transition:transform .25s}"
 ".ai-fixa.on{transform:none}.ai-fixa .in{max-width:1180px;margin:auto;display:flex;align-items:center;gap:8px;padding:8px 16px}"
 ".ai-fixa .tt{flex:1;font-weight:800;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#151515}"
 ".ai-fixa button,.ai-fixa a{font:inherit;font-weight:800;font-size:15px;height:42px;box-sizing:border-box;padding:6px 12px;border:2px solid #151515;border-radius:10px;background:#fff;color:#151515!important;text-decoration:none!important;cursor:pointer;display:inline-flex;align-items:center;gap:6px}"
 ".ai-fixa .o{background:#FFD60A}.ai-fixa .z{background:#25D366;border-color:#25D366;color:#fff!important}.ai-fixa .z svg{width:18px;height:18px}"
 ".ai-fixa .pg{position:absolute;left:0;bottom:0;height:4px;background:#FFD60A;width:0}"
 ".ai-indice{position:fixed;top:96px;width:270px;z-index:50;display:none}.ai-indice.on{display:block}"
 ".ai-indice .cx{background:#fff;border-radius:18px;box-shadow:0 8px 28px #0001;padding:16px 16px 10px;margin-bottom:14px}"
 ".ai-indice h4{margin:0 0 8px;font-size:17px;color:#151515}.ai-indice ol{list-style:none;margin:0;padding:0;counter-reset:n;max-height:52vh;overflow:auto}"
 ".ai-indice li{counter-increment:n}.ai-indice ol a{display:grid;grid-template-columns:26px 1fr;gap:8px;align-items:start;padding:7px 8px;border-radius:10px;font-size:14px;line-height:1.3;font-weight:600;color:#151515!important;text-decoration:none!important}"
 ".ai-indice ol a:before{content:counter(n);width:24px;height:24px;border-radius:50%;background:#eee;display:grid;place-items:center;font-size:12px;font-weight:800}"
 ".ai-indice ol a.at{background:#FFF8D6}.ai-indice ol a.at:before{background:#FFD60A}"
 ".ai-indice .cta{background:#151515;color:#fff;border-radius:18px;padding:16px}.ai-indice .cta b{display:block;color:#FFD60A;font-size:18px;line-height:1.2}.ai-indice .cta p{font-size:14px;margin:6px 0 10px;color:#ddd}"
 ".ai-indice .cta a{display:inline-block;background:#FFD60A;color:#151515!important;font-weight:800;padding:10px 14px;border-radius:10px;text-decoration:none!important}"
 ".ai-indice-m{border:2px solid #151515;border-radius:14px;margin:18px 0;background:#fff}.ai-indice-m summary{cursor:pointer;font-weight:800;padding:14px 16px;list-style:none}.ai-indice-m ol{margin:0 0 10px;padding:0 16px 6px 36px}.ai-indice-m li{padding:5px 0;font-size:16px}"
 "@media(max-width:700px){.ai-fixa .tt{display:none}.ai-fixa button,.ai-fixa a{font-size:14px;padding:6px 9px}}")

TOPO = ('<style>' + NAV_CSS + '</style>'
 '<div class="ai-ferramentas" id="aiFerramentas"><button type="button" id="aiMenos" aria-label="Diminuir a letra">A−</button>'
 '<button type="button" id="aiMais" aria-label="Aumentar a letra">A+</button><button type="button" id="aiOuvir">🔊 Ouvir a matéria</button></div>'
 "<script>(function(){var bar=document.getElementById('aiFerramentas');if(!bar)return;var art=bar.parentElement;var tam=19;art.classList.add('ai-zoom');"
 "function T(d){tam=Math.max(15,Math.min(28,tam+d));art.style.setProperty('--ai-tam',tam+'px')}T(0);"
 "var falando=false;function ouvir(btns){if(!('speechSynthesis' in window))return;if(falando){speechSynthesis.cancel();falando=false;btns.forEach(function(b){b.textContent='🔊 Ouvir'});return}"
 "var h1=document.querySelector('h1');var p=[h1?h1.textContent:''];art.querySelectorAll('h2,h3,p,li').forEach(function(el){if(el.closest('.ai-ferramentas,.ai-calc,.ai-verif,.ai-simul,.ai-autor,.ai-faq,.ai-share,.ai-vip,.ai-indice-m'))return;var t=el.textContent.trim();if(t)p.push(t)});"
 "var i=0;falando=true;btns.forEach(function(b){b.textContent='⏹ Parar'});function prox(){if(!falando)return;if(i>=p.length){falando=false;btns.forEach(function(b){b.textContent='🔊 Ouvir'});return}"
 "var u=new SpeechSynthesisUtterance(p[i++]);u.lang='pt-BR';u.rate=0.92;u.onend=prox;speechSynthesis.speak(u)}prox()}"
 "function monta(){var h1=document.querySelector('h1');var titulo=h1?h1.textContent.trim():document.title;var url=location.href.split('?')[0];"
 "var fx=document.createElement('div');fx.className='ai-fixa';fx.innerHTML='<div class=\"in\"><span class=\"tt\"></span><button type=\"button\" data-a=\"-\">A−</button><button type=\"button\" data-a=\"+\">A+</button><button type=\"button\" class=\"o\" data-a=\"o\">🔊 Ouvir</button><a class=\"z\" target=\"_blank\" rel=\"noopener\">📲 Enviar</a></div><div class=\"pg\"></div>';"
 "fx.querySelector('.tt').textContent=titulo;fx.querySelector('.z').href='https://wa.me/?text='+encodeURIComponent(titulo+' — '+url);document.body.appendChild(fx);"
 "var bO=[document.getElementById('aiOuvir'),fx.querySelector('.o')];document.getElementById('aiMenos').onclick=function(){T(-2)};document.getElementById('aiMais').onclick=function(){T(2)};"
 "fx.querySelector('[data-a=\"-\"]').onclick=function(){T(-2)};fx.querySelector('[data-a=\"+\"]').onclick=function(){T(2)};bO.forEach(function(b){b.onclick=function(){ouvir(bO)}});"
 "if(!('speechSynthesis' in window))bO.forEach(function(b){b.style.display='none'});"
 "var hs=[].slice.call(art.querySelectorAll('h2')).filter(function(h){return !h.closest('.ai-faq')||true});var lis='';hs.forEach(function(h,k){if(!h.id)h.id='sec'+(k+1);var t=h.getAttribute('data-menu');if(!t){t=h.textContent.split(/[?:]/)[0].trim();var w=t.split(' ');if(w.length>5)t=w.slice(0,5).join(' ')+'…'}lis+='<li><a href=\"#'+h.id+'\">'+t.replace(/</g,'&lt;')+'</a></li>'});"
 "var cta=document.querySelector('.ai-vip.din a')?'<div class=\"cta\"><b>Quanto você consegue no consignado?</b><p>Simulação grátis, sem pedir senha.</p><a href=\"#simulador\">Simular agora</a></div>':'<div class=\"cta\"><b>Grupo VIP do Alô INSS</b><p>Avisos de pagamento e golpes antes de todo mundo.</p><a href=\"https://chat.whatsapp.com/KyLVCFpPD1FCcV2xuuFeAF\" target=\"_blank\" rel=\"noopener\">Entrar no grupo</a></div>';"
 "if(document.getElementById('simulador'))cta='<div class=\"cta\"><b>Quanto você consegue no consignado?</b><p>Faça a conta aqui na matéria, sem pedir senha.</p><a href=\"#simulador\">Abrir o simulador</a></div>';"
 "var ind=document.createElement('aside');ind.className='ai-indice';ind.innerHTML='<div class=\"cx\"><h4>Nesta página</h4><ol>'+lis+'</ol></div>'+cta;document.body.appendChild(ind);"
 "var m=document.createElement('details');m.className='ai-indice-m';m.innerHTML='<summary>📑 Nesta página ('+hs.length+' partes) — toque para abrir</summary><ol>'+lis+'</ol>';var rs=art.querySelector('.ai-resumo');if(rs)rs.parentNode.insertBefore(m,rs.nextSibling);"
 "var links=[].slice.call(ind.querySelectorAll('a[href^=\"#sec\"],a[href^=\"#\"]'));"
 "function pos(){var r=art.getBoundingClientRect();var livre=window.innerWidth-r.right;var y=window.scrollY||0;var topo=bar.getBoundingClientRect().bottom<0;"
 "fx.classList.toggle('on',topo);var tot=document.documentElement.scrollHeight-innerHeight;fx.querySelector('.pg').style.width=(tot>0?100*y/tot:0)+'%';"
 "if(livre>300){ind.style.left=(r.right+24)+'px';ind.classList.toggle('on',topo);m.style.display='none'}else{ind.classList.remove('on');m.style.display=''}"
 "var at=null;hs.forEach(function(h){if(h.getBoundingClientRect().top<140)at=h.id});links.forEach(function(a){a.classList.toggle('at',a.getAttribute('href')==='#'+at)})}"
 "window.addEventListener('scroll',pos,{passive:true});window.addEventListener('resize',pos);pos()}"
 "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',monta);else monta()})();</script>")

SIM_CSS = (".ai-simul{border:3px solid #151515;border-radius:22px;overflow:hidden;margin:26px 0;background:#fff}"
 ".ai-simul .topo{background:#151515;color:#fff;padding:18px 20px}.ai-simul .topo small{display:block;color:#FFD60A;font-weight:800;letter-spacing:.08em;font-size:13px}.ai-simul .topo b{display:block;font-size:24px;line-height:1.2;margin-top:4px}"
 ".ai-simul .corpo{display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:20px}"
 ".ai-simul label,.ai-zoom .ai-simul label{display:block;font-weight:800;font-size:15px!important;margin:10px 0 4px;color:#151515}"
 ".ai-simul select,.ai-simul input{width:100%;box-sizing:border-box;font-size:18px;padding:11px 12px;border:2px solid #151515;border-radius:12px;background:#fff;min-height:50px}"
 ".ai-simul .res{background:#151515;color:#fff;border-radius:18px;padding:18px;display:grid;gap:10px;align-content:start}"
 ".ai-simul .res span,.ai-zoom .ai-simul .res span{display:block;font-size:14px!important;color:#bbb;font-weight:700}.ai-simul .res b{display:block;font-size:34px;line-height:1.1;color:#FFD60A}"
 ".ai-simul .duo{display:grid;grid-template-columns:1fr 1fr;gap:10px}.ai-simul .duo div{background:#222;border-radius:12px;padding:10px}.ai-simul .duo b{font-size:20px;color:#fff}"
 ".ai-simul .bar{display:flex;height:14px;border-radius:8px;overflow:hidden;background:#333}.ai-simul .bar i{display:block;background:#FFD60A}.ai-simul .bar em{display:block;flex:1;background:#DE242E}"
 ".ai-simul .leg,.ai-zoom .ai-simul .leg{font-size:13px!important;color:#ccc}.ai-simul .leg i{display:inline-block;width:10px;height:10px;border-radius:2px;margin:0 4px 0 8px;vertical-align:middle}"
 ".ai-simul .aviso,.ai-zoom .ai-simul .aviso{font-size:13px!important;color:#555;padding:0 20px 16px;margin:0;line-height:1.5}"
 ".ai-simul .fim{background:#FFD60A;padding:16px 20px;display:flex;gap:12px;align-items:center;justify-content:space-between;flex-wrap:wrap}.ai-simul .fim b{font-size:18px;color:#151515}"
 ".ai-simul .fim a{display:inline-flex;align-items:center;gap:8px;background:#151515;color:#fff!important;font-weight:800;padding:13px 18px;border-radius:12px;text-decoration:none!important}"
 ".ai-simul .fim a.z{background:#25D366}.ai-simul .fim a svg{width:20px;height:20px;flex:none}"
 "@media(max-width:700px){.ai-simul .corpo{grid-template-columns:1fr}.ai-simul .res b{font-size:30px}}")


def simulador(simulacao, zap_ana="", salario=1621, bpc=False):
    """Simulador de consignado (educativo). Margem: aposentadoria/pensão 35% p/ empréstimo; BPC 30% (Lei 10.820/2003, art. 6º).
    Teto de juros do CNPS: 1,85% a.m.; prazo até 108 meses (INSS, 2026)."""
    opcoes = "".join(f'<option value="{n}"{" selected" if n == 84 else ""}>{n} meses</option>' for n in (24, 36, 48, 60, 72, 84, 96, 108))
    zap = f'<a class="z" href="{zap_ana}" target="_blank" rel="noopener">{IC["zap"]}Falar no WhatsApp</a>' if zap_ana else ""
    return ('<style>' + SIM_CSS + '</style><div class="ai-simul" id="simulador"><div class="topo"><small>ALÔ INSS CALCULA · CONSIGNADO</small>'
            '<b>Quanto você consegue pegar no consignado?</b></div><div class="corpo"><div>'
            '<label for="sPerfil">Qual é o seu benefício?</label><select id="sPerfil"><option value="0.35">Aposentadoria ou pensão do INSS</option><option value="0.30"' + (' selected' if bpc else '') + '>BPC/LOAS</option></select>'
            f'<label for="sBen">Valor do benefício (R$)</label><input id="sBen" type="number" inputmode="decimal" min="0" step="0.01" value="{salario}">'
            '<label for="sUsado">Quanto já desconta de empréstimo por mês (R$)</label><input id="sUsado" type="number" inputmode="decimal" min="0" step="0.01" value="0">'
            f'<label for="sPrazo">Em quantas parcelas?</label><select id="sPrazo">{opcoes}</select>'
            '<label for="sTaxa">Juros ao mês (%) — o teto do INSS é 1,85</label><input id="sTaxa" type="number" inputmode="decimal" min="0" max="1.85" step="0.01" value="1.85">'
            '</div><div class="res" aria-live="polite"><div><span>Parcela máxima livre</span><b id="sPar">R$ 0</b></div>'
            '<div><span>Dinheiro na mão (aproximado)</span><b id="sVal">R$ 0</b></div>'
            '<div class="duo"><div><span>Total pago</span><b id="sTot">R$ 0</b></div><div><span>Só de juros</span><b id="sJur">R$ 0</b></div></div>'
            '<div class="bar"><i id="sBar"></i><em></em></div><div class="leg"><i style="background:#FFD60A"></i>o que você recebe<i style="background:#DE242E"></i>juros</div></div></div>'
            '<p class="aviso">Conta educativa: não inclui IOF, seguro nem tarifas, e não é oferta nem garantia de aprovação. Margem para empréstimo: 35% do benefício para aposentadoria e pensão '
            'e 30% para o BPC (Lei 10.820/2003). Juros limitados a 1,85% ao mês pelo Conselho Nacional de Previdência Social; prazo de até 108 parcelas. Antes de contratar, peça o Custo Efetivo Total (CET).</p>'
            f'<div class="fim"><b>Quer o valor real, sem pedir senha?</b><span><a href="{simulacao}" target="_blank" rel="noopener">{IC["din"]}Simular com a Alô INSS</a> {zap}</span></div></div>'
            "<script>(function(){function g(i){return document.getElementById(i)}if(!g('sPar'))return;function brl(v){return v.toLocaleString('pt-BR',{style:'currency',currency:'BRL'})}"
            "function c(){var m=+g('sPerfil').value,b=Math.max(0,+g('sBen').value||0),u=Math.max(0,+g('sUsado').value||0),n=+g('sPrazo').value,r=Math.min(1.85,Math.max(0,+g('sTaxa').value||0))/100;"
            "var p=Math.max(0,b*m-u);var v=r?p*(1-Math.pow(1+r,-n))/r:p*n;var t=p*n;g('sPar').textContent=brl(p);g('sVal').textContent=brl(v);g('sTot').textContent=brl(t);g('sJur').textContent=brl(Math.max(0,t-v));"
            "g('sBar').style.width=(t?100*v/t:0)+'%'}"
            "['sPerfil','sBen','sUsado','sPrazo','sTaxa'].forEach(function(i){g(i).addEventListener('input',c);g(i).addEventListener('change',c)});c()})();</script>")


def _protege_script(htm):
    """O WordPress (wpautop) enfia </p> antes de <div>/<aside> mesmo dentro de <script> e quebra o JavaScript.
    Troca '<' de tags que estão DENTRO das strings do script por \\x3c (o navegador entende igual)."""
    import re
    def troca(m):
        return m.group(1) + re.sub(r"<(?=[a-zA-Z/])", r"\\x3c", m.group(2)) + m.group(3)
    return re.sub(r"(?s)(<script>)(.*?)(</script>)", troca, htm)


TOPO = _protege_script(TOPO)
_simulador_original = simulador


def simulador(*a, **k):
    return _protege_script(_simulador_original(*a, **k))


# ---------- 07/12/2026 16h23 (Ana): "não tem um link das nossas redes sociais, youtube" → bloco "Siga o Alô INSS" em toda matéria ----------
REDES = [("yt", "YouTube Alô INSS", "https://www.youtube.com/channel/UCuxSbv0uZ5VnLcARdrjW_wg?sub_confirmation=1"),
         ("yt", "YouTube Alô BPC", "https://www.youtube.com/channel/UCwiBgCxhmTZi3lwgJniw7Og?sub_confirmation=1"),
         ("ig", "Instagram", "https://www.instagram.com/aloinss/"),
         ("tt", "TikTok", "https://www.tiktok.com/@aloinss"),
         ("fb", "Facebook", "https://www.facebook.com/anapaula.aloinss"),
         ("gf", "Grupo no Facebook", "https://www.facebook.com/groups/aloinss")]
REDES_CSS = (".ai-siga{display:block!important;margin:26px 0;padding:18px;border-radius:18px;background:#151515;color:#fff;text-align:center}"
 ".ai-siga b{display:block;font-size:19px;margin-bottom:4px}.ai-siga small{display:block;color:#bbb;font-size:14px;margin-bottom:12px}"
 ".ai-siga .bt{display:flex!important;width:100%;flex-wrap:wrap;gap:8px;justify-content:center}"
 ".ai-siga a{display:inline-flex;align-items:center;gap:6px;padding:10px 14px;border-radius:999px;font-weight:800;font-size:15px;white-space:nowrap;color:#fff!important;text-decoration:none!important}"
 ".ai-siga .yt{background:#FF0000}.ai-siga .ig{background:linear-gradient(45deg,#f9a825,#e91e63,#7b1fa2)}.ai-siga .tt{background:#000;border:1px solid #444}"
 ".ai-siga .fb,.ai-siga .gf{background:#1877F2}.ai-siga svg{width:18px;height:18px}"
 ".ai-siga .tp{display:grid;gap:10px;margin:8px 0 16px}.ai-siga a.big{display:flex!important;gap:14px;justify-content:center;text-align:left;border-radius:16px;padding:16px 18px;font-size:19px;white-space:normal}"
 ".ai-siga a.big svg{width:44px;height:44px;flex:none}.ai-siga a.big small{display:block;margin:2px 0 0;color:#ffe3e3;font-size:14px;font-weight:600}"
 ".ai-siga a.med{justify-content:center;border-radius:14px;background:#b30000}.ai-siga .bt a{padding:7px 12px;font-size:14px;opacity:.9}")
_ICR = {"yt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>'}


def redes():
    # 07/12 16h57 (Ana): "focar bastante no YouTube, já que o canal é referência" → YouTube em destaque, demais redes pequenas
    yt = (f'<a class="yt big" href="{REDES[0][2]}" target="_blank" rel="noopener">{_ICR["yt"]}<span>Inscreva-se no canal Alô INSS'
          '<small>Todo dia, o que muda no seu benefício, explicado simples</small></span></a>'
          f'<a class="yt med" href="{REDES[1][2]}" target="_blank" rel="noopener">{_ICR["yt"]}Canal Alô BPC LOAS</a>')
    bt = "".join(f'<a class="{c}" href="{u}" target="_blank" rel="noopener">{n}</a>' for c, n, u in REDES[2:])
    return (f'<style>{REDES_CSS}</style><div class="ai-siga"><b>Assista no YouTube</b>'
            f'<div class="tp">{yt}</div><small>Também estamos no</small><div class="bt">{bt}</div></div>')


# ---------- 07/12/2026 16h23 (Ana): barras "amontoadas, meio triste" → rótulo em cima, valor grande, barra larga embaixo ----------
HBAR_V2 = (".ai-hbar{background:linear-gradient(180deg,#262626,#171717)!important;padding:18px 18px 12px!important}"
 ".ai-hbar h4{font-size:17px!important;margin-bottom:6px!important}"
 ".ai-hbar .l{display:grid!important;grid-template-columns:1fr!important;gap:5px!important;margin:16px 0!important;font-size:13px!important;"
 "color:#bdbdbd!important;font-weight:700;text-transform:uppercase;letter-spacing:.04em}"
 ".ai-hbar .l em{order:1;text-align:left!important;font-size:21px;line-height:1.2;text-transform:none;letter-spacing:0;color:#fff}"
 ".ai-hbar .l i{order:2;height:16px!important;border-radius:999px!important;min-width:12px;box-shadow:inset 0 -3px 0 #0003,0 0 14px #FFD60A40}"
 ".ai-hbar .l i.cz{box-shadow:inset 0 -3px 0 #0003}.ai-hbar .l i.vm{box-shadow:inset 0 -3px 0 #0003,0 0 14px #DE242E50}")


# ---------- 07/12/2026 16h47 (Ana): perguntas frequentes fechadas, abre no "+" (igual ao modelo do ChatGPT) ----------
FAQ_CSS = (".ai-faq h2{margin-bottom:14px}.ai-faq .eti{display:block;color:#DE242E;font-weight:800;font-size:13px;letter-spacing:.12em;text-transform:uppercase;margin:0 0 4px}"
 ".ai-faq details{background:#fff;border-left:4px solid #FFD60A;border-radius:14px;box-shadow:0 4px 18px #0000000f;margin:0 0 12px;padding:0}"
 ".ai-faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:14px;padding:18px 20px;font-weight:800;font-size:17px;line-height:1.35;color:#151515}"
 ".ai-faq summary::-webkit-details-marker{display:none}.ai-faq summary::after{content:'+';font-size:26px;font-weight:700;line-height:1;flex:none}"
 ".ai-faq details[open] summary::after{content:'\\2212'}.ai-faq details>div{padding:0 20px 18px;font-size:17px;line-height:1.6;color:#333}"
 ".ai-faq details>div p{margin:0}")


def faq(itens, titulo, esc):
    q = "".join(f'<details><summary>{esc(f["p"])}</summary><div><p>{esc(f["r"])}</p></div></details>' for f in itens)
    return (f'<style>{FAQ_CSS}</style><div class="ai-faq"><span class="eti">Perguntas frequentes</span>'
            f'<h2 data-menu="Perguntas">{esc(titulo)}</h2>{q}</div>')
