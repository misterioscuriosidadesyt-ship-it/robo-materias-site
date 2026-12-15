# Radar de dados grátis (14/12/2026)
Ana: "esses literalmente não tenho nem que colocar o segredo no github? caso não pode fazer". Sem chave, sem custo.
- **Banco Central (SGS)** → BANCO_CENTRAL.md/.csv: juros do consignado INSS (série 25468 % a.m. e 20746 % a.a.), consignado total (25469), privado (25466), Selic (432), IPCA (433).
- **Querido Diário** → QUERIDO_DIARIO.md/.csv: trechos dos diários oficiais das cidades (últimos 8 dias) sobre benefício eventual, isenção de IPTU, passe livre, cartão do idoso, BPC etc. Pauta regional só complementa.
- **Jina Reader** → dentro de videos/subir_youtube/maquina_materias.py: quando a fonte não abre, vem curta ou é PDF, o robô lê pelo r.jina.ai.
- Roda toda segunda 7h17 (radar-dados.yml). Repositório público = minutos grátis.

## 23 APIs sem cadastro instaladas (15/12/2026 00h) — Ana: "pode instalar todos"
- Biblioteca: `apis_gratis.py` (uma função por API). Teste: `teste_apis.py` → `TESTE_APIS.md`.
- Radar semanal extra (segunda 7h17): `RADAR_SEMANAL_EXTRA.md` = alertas de calor/frio nas capitais (Open-Meteo, só pauta), velocidade do aloinss.com e manualdoidoso (PageSpeed), o mundo falando do Brasil em inglês e espanhol (GDELT).
- Robô de consulta (qualquer conversa do Claude): criar `consultas/pedidos/<nome>.json` = {"funcao": "ibge_municipio", "args": ["Campo Largo","PR"]} → resposta em `consultas/respostas/<nome>.json`.
- Teste de 15/12: 17 ok (IBGE, Nominatim, BrasilAPI CEP/feriados, ViaCEP, PTAX, Frankfurter, Ipeadata, Banco Mundial, OCDE-temas, OMS, Wikipédia, Crossref, PubMed, Open-Meteo, OSV, Stack Exchange).
- Fora do ar/cheios na hora do teste (tentam de novo sozinhos): GDELT (429), Europe PMC (lento), Open Food Facts (503), Overpass (resposta inválida).
- Pendentes: DataJud (a chave pública do CNJ mudou — ler a atual em https://datajud-wiki.cnj.jus.br/api-publica/acesso e trocar DATAJUD_CHAVE_DIVULGADA); PageSpeed (sem chave a cota do mundo todo acaba; chave grátis PAGESPEED_KEY do Google Cloud resolve); LexML (busca SRU volta vazia — ajustar formato).

## Mais 22 APIs sem chave (15/12/2026) — Ana: "vamos colocar todas … plano b"
- Em apis_gratis.py: google_noticias, google_trends, noticias_oficiais (INSS, Previdência, MDS, Agência Brasil), youtube_canal_rss, wikipedia_mais_lidos, mds_municipio, dados_gov, tcu_acordaos, wayback, nasa_imagens, museu_met, art_institute, biblioteca_congresso, wikidata (+sparql), livros_dominio_publico, feriados_mundo, qr_code, traduzir (MyMemory), dicionario_ingles, musicas_ccmixter, imagem_pollinations (plano B de imagem), voz_edge (plano B de voz, não oficial).
- Arquivos gerados (QR, imagem, voz) saem em consultas/arquivos/.
- Radar de pauta DIÁRIO 6h37 (radar-pauta.yml) → RADAR_PAUTA.md. Concorrentes: preencher CANAIS_CONCORRENTES.csv (nome;nicho;channel_id).
- ccMixter: só usar música com licença sem "-nc" em vídeo monetizado (campo comercial_ok).
- Teste 15/12 00h40 (22 novas): ✅ Google Notícias, Google Trends, Agência Brasil, RSS de canal do YouTube, Wikipédia mais lidos, TCU, NASA, Biblioteca do Congresso, Wikidata, Nager, QR Code, MyMemory, dicionário, ccMixter, Pollinations, edge-tts.
  Ajustados: notícias do gov.br (não tem RSS aberto → Google Notícias filtrado no site do órgão), Art Institute (cabeçalho próprio), Wayback (endereço completo).
  Fora: Museu Met (API respondeu 410 = desativada), dados.gov.br (agora exige cadastro/token), MDS/SAGI (não respondeu JSON — investigar), Gutendex (503 na hora).
- Pollinations: a imagem sai com a marca "pollinations.ai" no canto (o "sem logo" exige conta). Só plano B, cortando a marca.
