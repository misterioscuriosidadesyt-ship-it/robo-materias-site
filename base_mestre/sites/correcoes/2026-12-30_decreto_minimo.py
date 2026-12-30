# -*- coding: utf-8 -*-
"""Correção "previsão / falta o decreto" → mínimo oficial (Decreto 13.219, DOU extra de 23/12/2026, R$ 1.743). AGUARDA O OK DA ANA. Só monta e testa; não grava no site.
Uso: python3 -I este.py <json com os posts>...  → escreve 2026-12-30_decreto_minimo.json (corpo pronto para /wpvibe/v1/content/edit)"""
import json, re, sys
from pathlib import Path
E = {
2624: [("O mínimo de R$ 1.743 ainda é previsão: até 22/12/2026 faltava o decreto presidencial.", "O mínimo de R$ 1.743 é oficial: o decreto 13.219 saiu no Diário Oficial em 23/12/2026."),
       ("quem recebe o piso deve passar de R$ 1.621 para R$ 1.743", "quem recebe o piso passa de R$ 1.621 para R$ 1.743"),
       ("O valor só vira oficial com o decreto do presidente publicado no Diário Oficial.", "O valor é oficial: o decreto do presidente foi publicado no Diário Oficial em 23 de dezembro."),
       ("Previsão, à espera do decreto", "Valor oficial, decreto publicado"),
       ("Até 22/12/2026 era previsão. O governo ainda precisava publicar o decreto no Diário Oficial.", "Sim. O decreto 13.219 foi publicado no Diário Oficial em 23/12/2026 e vale desde 1º de janeiro de 2027.")],
2625: [("Com o mínimo previsto de R$ 1.743, o limite", "Com o mínimo de R$ 1.743, o limite"), ("Com R$ 1.743 (previsão)", "Com R$ 1.743"), ("com o piso previsto de R$ 1.743. Se passou", "com o piso de R$ 1.743. Se passou"),
       ("2027 (previsão)<span>benefício de R$ 1.743,00", "2027<span>benefício de R$ 1.743,00"), ("e sobre a previsão de R$ 1.743.", "e sobre R$ 1.743."),
       ("Usa a previsão de R$ 1.743 para o piso e de 5,36%", "Usa o valor oficial de R$ 1.743 para o piso e a previsão de 5,36%"), ("troque o benefício por R$ 1.743, lembrando que ainda é previsão.", "troque o benefício por R$ 1.743, o valor oficial."),
       ("Com o benefício previsto de '", "Com o benefício de '"), ("com o piso previsto de R$ 1.743.</p></div>", "com o piso de R$ 1.743.</p></div>")],
2627: [("novo piso inteiro, previsto em R$ 1.743,", "novo piso inteiro, de R$ 1.743,"), ("piso novo inteiro (previsão de R$ 1.743)", "piso novo inteiro (R$ 1.743)"), ("abaixo do piso previsto de R$ 1.743.", "abaixo do piso de R$ 1.743."),
       ("A previsão do mínimo subiu depois disso:", "O mínimo oficial ficou em R$ 1.743 depois disso:"), ("A previsão é de R$ 1.743, com pagamento", "O valor é de R$ 1.743, com pagamento"), ("O salário mínimo deve subir cerca de 7,5%", "O salário mínimo subiu cerca de 7,5%")],
2629: [("Com o piso previsto de R$ 1.743, sobe", "Com o piso de R$ 1.743, sobe")],
2631: [("piso novo, previsto em R$ 1.743, e os", "piso novo, de R$ 1.743, e os")],
2657: [("Os valores de 2027 são previsão, com o salário mínimo estimado em R$ 1.743.", "Os valores de 2027 usam o salário mínimo oficial de R$ 1.743."), ("deve ir de R$ 81,05 para R$ 87,15", "vai de R$ 81,05 para R$ 87,15"),
       ("Com a previsão de R$ 1.743 para 2027, as contas ficam assim. Repare que é previsão: o número só vira oficial com o decreto do mínimo e a portaria do governo.", "Com o mínimo oficial de R$ 1.743 em 2027, as contas ficam assim. A portaria do governo com a tabela completa sai em janeiro."),
       ("<th>2027 (previsão)</th>", "<th>2027</th>"), ("Pela previsão, a guia fica", "Com isso, a guia fica"), ("contribuição mensal prevista para 2027", "contribuição mensal para 2027"), ("cálculo sobre o mínimo previsto de R$ 1.743", "cálculo sobre o mínimo de R$ 1.743"),
       ("Conta do carnê em 2027 (previsão)", "Conta do carnê em 2027"), ("Valor abaixo do mínimo previsto de R$ 1.743.", "Valor abaixo do mínimo de R$ 1.743."), ("vem o salário mínimo previsto de R$ 1.743:", "vem o salário mínimo de R$ 1.743:")],
2658: [("A previsão para 2027 é de R$ 1.743, falta o decreto.", "Em 2027, ele é de R$ 1.743."), ("a previsão é de R$ 191,73 por mês", "o valor é de R$ 191,73 por mês")],
2660: [("Com o mínimo previsto de R$ 1.743, passam", "Com o mínimo de R$ 1.743, passam")],
2664: [("que na previsão para 2027 é de R$ 1.743.", "que em 2027 é de R$ 1.743.")],
2670: [("e a previsão para 2027 é de R$ 1.743, ainda dependendo do decreto.", "e em 2027 são R$ 1.743.")],
}
RES = {2625: ("o mínimo previsto de R$ 1.743", "o mínimo de R$ 1.743"), 2657: ("previsão de R$ 87,15 (5%)", "R$ 87,15 (5%)")}
P = {p["id"]: p for f in sys.argv[1:] for p in json.load(open(f))}
out = []
for i, ed in E.items():
    c = P[i]["content"]["raw"]
    if i == 2664: ed = ed + [("Math.max(1621,v)", "Math.max(1743,v)"), ("(1621>v?", "(1743>v?"), ("Math.max(1621,m*(p+2)", "Math.max(1743,m*(p+2)")]
    for a, b in ed:
        n = c.count(a); assert n == 1, (i, n, a); c = c.replace(a, b)
    if i in RES: assert P[i]["excerpt"]["raw"].count(RES[i][0]) == 1, (i, "resumo")
    out.append({"post_id": i, "edits": [{"old_content": a, "new_content": b} for a, b in ed], "resumo": RES.get(i)})
    print(i, P[i]["date"][:16], len(ed), "trocas", "+ resumo" if i in RES else "", "| sobrou 1621 em conta:", re.findall(r".{30}1621.{25}", c)[:4], "| previsão restante:", [re.sub(r"\s+", " ", x) for x in re.findall(r".{25}previs[ãt]\w*.{25}", c)])
json.dump(out, open(Path(__file__).with_suffix(".json"), "w"), ensure_ascii=False, indent=1)
print(sum(len(o["edits"]) for o in out), "trocas")
