"""IAs GRÁTIS DE RESERVA da máquina de matérias (Ana, 09/12/2026: "quando a cota do Gemini acabar").

Ordem (10/12): Gemini (chaves grátis) → OpenRouter (só modelos ":free") → Mistral (plano Experiment) → Groq.
Tudo SEM cartão e SEM crédito: nenhuma chave paga entra aqui (GEMINI_API_KEY_PAGA nunca é lida).
O GitHub Models saiu da lista: o GitHub desligou o serviço em 30/07/2026.

Cada IA só entra se o segredo dela estiver cadastrado no repositório. Se uma IA recusar (cota, erro,
resposta sem JSON), passa para a próxima. A matéria guarda qual IA e qual modelo escreveram.
IA_FORCADA=gemini|groq|openrouter|mistral usa só aquela (para testar uma por uma).
"""
import json, os, re, time
import requests

ORDEM = ("gemini", "openrouter", "mistral", "groq")   # 10/12: Groq grátis só aceita pedido pequeno (8 mil tokens por minuto) — não cabe matéria inteira; fica por último
NOMES = {"gemini": "Gemini (grátis)", "groq": "Groq", "openrouter": "OpenRouter (:free)", "mistral": "Mistral (Experiment)"}

# 1º as chaves separadas só para as matérias (não disputam cota com as vozes dos vídeos), depois as 3 de sempre
SEGREDOS_GEMINI = ("GEMINI_API_KEY_MATERIAS", "GEMINI_API_KEY_MATERIAS_2",
                   "GEMINI_API_KEY", "GEMINI_API_KEY_ESTILO_GRATIS", "GEMINI_API_KEY_ENTRETENIMENTO")
MODELOS_GEMINI = ("gemini-3.5-flash", "gemini-3.5-flash-lite")

# Preferência por qualidade em português; o robô confere na hora quais existem (os nomes mudam com o tempo)
PREF_GROQ = ("gpt-oss-120b", "qwen3", "gpt-oss-20b", "llama-4-scout", "kimi-k2")   # 10/12: o Groq só tem estes de texto hoje
PREF_OPENROUTER = ("google/gemma-4-31b", "nvidia/nemotron-3-ultra", "meta/muse-ember", "nvidia/nemotron-3.5-super",
                   "google/gemma-4-26b", "deepseek/", "qwen/qwen3")   # 10/12: grátis que existem hoje
PREF_MISTRAL = ("mistral-medium-latest", "mistral-small-latest", "mistral-large-latest")

_esgotadas = set()     # chave/modelo que recusou por cota nesta rodada: não tenta de novo na reescrita


def chaves_gemini():
    return [c for c in dict.fromkeys(os.environ.get(n, "").strip() for n in SEGREDOS_GEMINI) if c]


def segredos_presentes():
    nomes = SEGREDOS_GEMINI + ("GROQ_API_KEY", "OPENROUTER_API_KEY", "MISTRAL_API_KEY")
    return {n: bool(os.environ.get(n, "").strip()) for n in nomes}


def disponiveis():
    d = []
    if chaves_gemini():
        d.append("gemini")
    for ia, seg in (("openrouter", "OPENROUTER_API_KEY"), ("mistral", "MISTRAL_API_KEY"), ("groq", "GROQ_API_KEY")):
        if os.environ.get(seg, "").strip():
            d.append(ia)
    forcada = os.environ.get("IA_FORCADA", "").strip().lower()
    if forcada:
        return [forcada] if forcada in d else []
    return d


def _json_da_resposta(t):
    t = re.sub(r"(?s)<think>.*?</think>", "", t or "")         # modelos que "pensam alto" (DeepSeek R1, Qwen)
    t = t[t.find("{"): t.rfind("}") + 1]
    return json.loads(t)


# ---------------- listas de modelos (conferidas na hora, de graça) ----------------
def _ordena(ids, pref):
    saida = []
    for p in pref:
        saida += [i for i in ids if p in i and i not in saida]
    return saida


def modelos_groq():
    try:
        r = requests.get("https://api.groq.com/openai/v1/models",
                         headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY'].strip()}"}, timeout=30)
        ids = [m["id"] for m in r.json().get("data", []) if m.get("active", True)]
    except Exception as e:
        print("IAs grátis: Groq não listou os modelos", e)
        return []
    return _ordena(ids, PREF_GROQ)[:3]


def _zero(v):
    try:
        return float(v) == 0
    except (TypeError, ValueError):
        return False


def _lista_openrouter():
    try:
        return requests.get("https://openrouter.ai/api/v1/models", timeout=30).json().get("data", [])
    except Exception as e:
        print("IAs grátis: OpenRouter não listou os modelos", e)
        return []


def gratis_openrouter(dados):
    """SÓ modelos de preço zero (entrada E saída). Nunca um modelo pago."""
    return [m for m in dados if _zero((m.get("pricing") or {}).get("prompt"))
            and _zero((m.get("pricing") or {}).get("completion"))
            and int(m.get("context_length") or 0) >= 16000
            and m["id"].endswith(":free") and not m["id"].startswith("~")
            and not re.search(r"lyria|toolcall|lfm-|router|nano", m["id"])]


def modelos_openrouter():
    ids = [m["id"] for m in gratis_openrouter(_lista_openrouter())]
    return _ordena(ids, PREF_OPENROUTER)[:3]


def modelos_mistral():
    try:
        r = requests.get("https://api.mistral.ai/v1/models",
                         headers={"Authorization": f"Bearer {os.environ['MISTRAL_API_KEY'].strip()}"}, timeout=30)
        ids = [m["id"] for m in r.json().get("data", [])]
    except Exception as e:
        print("IAs grátis: Mistral não listou os modelos", e)
        return []
    return [p for p in PREF_MISTRAL if p in ids][:2]


# ---------------- chamadas ----------------
def _gemini(texto):
    corpo = {"contents": [{"parts": [{"text": texto}]}],
             "generationConfig": {"responseMimeType": "application/json", "temperature": 0.55, "maxOutputTokens": 30000}}
    for i, chave in enumerate(chaves_gemini()):
        for modelo in MODELOS_GEMINI:
            marca = f"gemini:{i}:{modelo}"
            if marca in _esgotadas:
                continue
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent?key={chave}",
                                  json=corpo, timeout=400)
            except requests.RequestException as e:
                print("IAs grátis: Gemini", modelo, "erro", e)
                continue
            if r.status_code != 200:
                print(f"IAs grátis: Gemini chave {i + 1} {modelo} recusou ({r.status_code})")
                if r.status_code == 429:
                    _esgotadas.add(marca)
                time.sleep(5)
                continue
            try:
                return _json_da_resposta(r.json()["candidates"][0]["content"]["parts"][0]["text"]), modelo
            except Exception as e:
                print("IAs grátis: Gemini", modelo, "devolveu algo que não é JSON", e)
    return None, ""


def _compativel_openai(ia, url, chave, modelos, texto, max_tokens, extra_headers=None):
    cab = {"Authorization": f"Bearer {chave}", "Content-Type": "application/json", **(extra_headers or {})}
    for modelo in modelos:
        marca = f"{ia}:{modelo}"
        if marca in _esgotadas:
            continue
        corpo = {"model": modelo, "temperature": 0.55, "max_tokens": max_tokens,
                 "messages": [{"role": "system", "content": "Você é a redação de um site brasileiro. Escreva em português do Brasil correto, com acentos. Responda só com JSON válido."},
                              {"role": "user", "content": texto}],
                 "response_format": {"type": "json_object"}}
        for modo_json in (True, False):        # alguns modelos não aceitam o modo JSON: tenta de novo sem ele
            if not modo_json:
                corpo.pop("response_format", None)
            try:
                r = requests.post(url, headers=cab, json=corpo, timeout=400)
            except requests.RequestException as e:
                print(f"IAs grátis: {ia} {modelo} erro", e)
                break
            if r.status_code == 400 and modo_json and "response_format" in r.text:
                continue
            if r.status_code != 200:
                print(f"IAs grátis: {ia} {modelo} recusou ({r.status_code}) {r.text[:160]}")
                if r.status_code in (402, 413, 429):
                    _esgotadas.add(marca)
                break
            try:
                return _json_da_resposta(r.json()["choices"][0]["message"]["content"]), modelo
            except Exception as e:
                print(f"IAs grátis: {ia} {modelo} devolveu algo que não é JSON", e)
                break
        time.sleep(3)
    return None, ""


def escreve_json(texto_completo, texto_compacto):
    """Tenta cada IA na ordem. Devolve (json, "ia", "modelo"). texto_compacto vai para quem tem limite curto (Groq)."""
    for ia in disponiveis():
        print(f"IAs grátis: tentando {NOMES[ia]}")
        if ia == "gemini":
            j, modelo = _gemini(texto_completo)
        elif ia == "groq":
            j, modelo = _compativel_openai("groq", "https://api.groq.com/openai/v1/chat/completions",
                                           os.environ["GROQ_API_KEY"].strip(), modelos_groq(), texto_compacto, 8000)
        elif ia == "openrouter":
            j, modelo = _compativel_openai("openrouter", "https://openrouter.ai/api/v1/chat/completions",
                                           os.environ["OPENROUTER_API_KEY"].strip(), modelos_openrouter(), texto_completo, 12000,
                                           {"HTTP-Referer": "https://aloinss.com", "X-Title": "Robo de materias Alo INSS"})
        else:
            j, modelo = _compativel_openai("mistral", "https://api.mistral.ai/v1/chat/completions",
                                           os.environ["MISTRAL_API_KEY"].strip(), modelos_mistral(), texto_completo, 12000)
        if j and isinstance(j, dict) and j.get("secoes"):
            print(f"IAs grátis: escreveu com {NOMES[ia]} / {modelo}")
            return j, ia, modelo
    return None, "", ""


def conferir():
    """Só confere (sem escrever matéria e sem gastar cota): quais segredos existem e se as chaves abrem."""
    linhas = []
    for n, ok in segredos_presentes().items():
        linhas.append(f"| {n} | {'cadastrado' if ok else '— (não cadastrado)'} |")
    testes = []
    for i, chave in enumerate(chaves_gemini()):
        try:
            s = requests.get(f"https://generativelanguage.googleapis.com/v1beta/models?key={chave}", timeout=30).status_code
        except Exception:
            s = "erro"
        testes.append(f"| Gemini chave {i + 1} | {'abre' if s == 200 else f'não abriu ({s})'} |")
    if os.environ.get("GROQ_API_KEY", "").strip():
        ms = modelos_groq()
        testes.append(f"| Groq | {'abre — modelos: ' + ', '.join(ms) if ms else 'não abriu'} |")
        try:   # lista completa da conta, para escolher os modelos que cabem a matéria
            r = requests.get("https://api.groq.com/openai/v1/models", timeout=30,
                             headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY'].strip()}"})
            todos = sorted(f"{m['id']} ({m.get('context_window', '?')})" for m in r.json().get("data", []))
            testes.append(f"| Groq (todos) | {', '.join(todos)} |")
        except Exception:
            pass
    if os.environ.get("OPENROUTER_API_KEY", "").strip():
        try:
            s = requests.get("https://openrouter.ai/api/v1/key", timeout=30,
                             headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY'].strip()}"}).status_code
        except Exception:
            s = "erro"
        ms = modelos_openrouter()
        testes.append(f"| OpenRouter | {'abre' if s == 200 else f'não abriu ({s})'} — escolhidos: {', '.join(ms) or 'nenhum achado'} |")
        dados = _lista_openrouter()
        livres = sorted(f"{m['id']} ({m.get('context_length')})" for m in gratis_openrouter(dados))
        testes.append(f"| OpenRouter (todos os grátis) | {len(dados)} modelos no total; grátis: {', '.join(livres) or 'nenhum'} |")
    if os.environ.get("MISTRAL_API_KEY", "").strip():
        ms = modelos_mistral()
        testes.append(f"| Mistral | {'abre — modelos: ' + ', '.join(ms) if ms else 'não abriu'} |")
    return linhas, testes
