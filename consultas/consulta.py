"""Robô de consulta: para cada consultas/pedidos/<nome>.json {"funcao": "...", "args": [...]} grava consultas/respostas/<nome>.json e apaga o pedido."""
import os, sys, json, glob, datetime
sys.path.insert(0, "base_mestre/radar_dados"); import apis_gratis as A
for p in sorted(glob.glob("consultas/pedidos/*.json")):
    nome = os.path.basename(p); ped = json.load(open(p, encoding="utf-8"))
    try: res = {"ok": True, "resultado": getattr(A, ped["funcao"])(*ped.get("args", []))}
    except Exception as e: res = {"ok": False, "erro": str(e)}
    res.update(pedido=ped, quando=datetime.datetime.utcnow().isoformat() + "Z")
    json.dump(res, open(f"consultas/respostas/{nome}", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    os.remove(p); print(nome, res["ok"])
