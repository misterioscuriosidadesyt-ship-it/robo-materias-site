# Teste das APIs grátis — 31/12/2026 20:59

| API | Resultado | Amostra |
|---|---|---|
| LexML | ⚠️ vazio | [] |
| DataJud | ✅ ok | {"value": 10000, "relation": "gte"} |
| IBGE | ✅ ok | {"codigo": 4104204, "nome": "Campo Largo", "uf": "PR", "populacao": ["2026", 146002]} |
| Nominatim | ✅ ok | {"lat": -23.3190348, "lon": -46.5876377, "nome": "Mairiporã, São Paulo, Região Sudeste, Brasil"} |
| OpenStreetMap (Overpass) | ❌ falhou | Overpass indisponível |
| BrasilAPI CEP | ✅ ok | {"cep": "01001000", "state": "SP", "city": "São Paulo", "neighborhood": "Sé", "street": "Praça da Sé", "service": "open-cep", "ibge": {"city": "3550308", "state |
| ViaCEP | ✅ ok | "Praça da Sé" |
| BrasilAPI feriados | ✅ ok | 14 |
| PTAX dólar | ✅ ok | {"data": "31/12/2026", "compra": 5.6762, "venda": 5.6768} |
| Frankfurter | ✅ ok | {"amount": 1.0, "base": "EUR", "date": "2026-12-31", "rates": {"BRL": 6.0522}} |
| Ipeadata | ❌ falhou | HTTPConnectionPool(host='www.ipeadata.gov.br', port=80): Max retries exceeded with url: /api/odata4/ValoresSerie(SERCODIGO='PRECOS12_IPCA12') (Caused by Connect |
| Banco Mundial | ✅ ok | [["2024", 76.023, "Brazil"], ["2023", 75.848, "Brazil"]] |
| OCDE (lista de temas) | ✅ ok | [["OECD.DAF.CM,DSD_FP@DF_BC,1.0", "Benefit payments and contributions to asset-backed pensions"], ["OECD.DAF.CM,DSD_FP@DF_FPS,1.0", "Asset-backed pensions - mai |
| OMS | ✅ ok | [[2023, "SEX_MLE", 72.8], [2023, "SEX_FMLE", 79.0]] |
| Wikipédia | ✅ ok | "Instituto Nacional do Seguro Social" |
| GDELT | ✅ ok | [{"titulo": "Neymar eyes 2030 World Cup return – Ex - Brazil international", "site": "punchng.com", "data": "20261231T181500Z", "link": "https://punchng.com/ney |
| Crossref | ✅ ok | [{"titulo": "Volitional control of walking in aging", "ano": 2022, "doi": "10.18632/aging.203986"}] |
| PubMed | ✅ ok | [{"titulo": "Device-based Peak Cadence Metrics Capture Real-world Walking Dysfunction in Older Adults with Multiple Sclerosis.", "ano": "2026", "link": "https:/ |
| Europe PMC | ✅ ok | [{"titulo": "Impact of built environment on elderly walking in community life circles: age-friendly perspective, Wuchang District, Wuhan.", "ano": "2026", "aber |
| Open Food Facts | ✅ ok | [{"nome": "Biscoito Original Batman Oreo Pacote 90g", "marca": "Oreo", "acucar_100g": 36.6666666666667, "sodio_100g": null, "nutriscore": "unknown"}] |
| Open-Meteo (alertas) | ✅ ok | [["2026-12-31", "Cuiabá", "CALOR", 36.3], ["2026-12-31", "Rio de Janeiro", "CALOR", 37.9], ["2026-12-31", "São Paulo", "CALOR", 37.7]] |
| PageSpeed | ❌ falhou | 429 Client Error: Too Many Requests for url: https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https%3A%2F%2Faloinss.com&strategy=mobile&category=p |
| OSV | ✅ ok | 8 |
| Stack Exchange | ✅ ok | [{"titulo": "How to concatenate two MP4 files using FFmpeg?", "link": "https://stackoverflow.com/questions/7333232/how-to-concatenate-two-mp4-files-using-ffmpeg |
| Google Notícias RSS | ✅ ok | [{"titulo": "MPS e INSS realizam mais de 419 mil atendimentos em mutirões em 2026 - Governo Federal", "link": "https://news.google.com/rss/articles/CBMiqwFBVV95 |
| Google Trends RSS | ✅ ok | [{"titulo": "clima para amanhã", "link": "https://trends.google.com/trending/rss?geo=BR", "data": "Thu, 31 Dec 2026 15:40:00 -0800", "extra": "200000+"}, {"titu |
| RSS INSS (gov.br) | ✅ ok | [{"titulo": "MPS e INSS realizam mais de 419 mil atendimentos em mutirões em 2026 - Governo Federal", "link": "https://news.google.com/rss/articles/CBMiqwFBVV95 |
| RSS Previdência | ✅ ok | [{"titulo": "Ministério da Previdência Social lança balanço da gestão 2023-2026 - Governo Federal", "link": "https://news.google.com/rss/articles/CBMixAFBVV95cU |
| RSS MDS | ✅ ok | [{"titulo": "Governo Federal prorroga até junho de 2027 prazo para exigência de biometria em benefícios sociais - Rede do Esporte", "link": "https://news.google |
| RSS Agência Brasil | ✅ ok | [{"titulo": "Anac prorroga prazo para obras no Aeroporto de Fernando de Noronha", "link": "https://agenciabrasil.ebc.com.br/economia/noticia/2026-12/anac-prorro |
| RSS canal YouTube | ✅ ok | [{"titulo": "Hardware hacking with Gemini Neon in Google Antigravity", "link": "https://www.youtube.com/watch?v=2wvRG12xP1c", "data": "2026-12-23T20:00:01+00:00 |
| Wikipédia mais lidos | ❌ falhou | 404 Client Error: Not Found for url: https://wikimedia.org/api/rest_v1/metrics/pageviews/top/pt.wikipedia/all-access/2026/12/31 |
| MDS/SAGI município | ✅ ok | {"bpc_residencia_total_i": 1676, "anomes_s": "202612", "municipio": "CAMPO LARGO", "bpc_val_f": 0.0, "bpc_val_s": "0.0", "ind_municipio_recebeu_recurso_igdm_i": |
| dados.gov.br | ❌ falhou | 401 Client Error: Unauthorized for url: https://dados.gov.br/api/3/action/package_search?q=INSS&rows=2 |
| TCU acórdãos | ✅ ok | [{"titulo": "ACÓRDÃO DE RELAÇÃO 3406/2026 ATA 48/2026 - PLENÁRIO", "data": "02/12/2026", "resumo": "", "link": "https://contas.tcu.gov.br/pesquisaJurisprudencia |
| Wayback Machine | ✅ ok | {"status": "200", "available": true, "url": "http://web.archive.org/web/20241223061540/https://www.gov.br/inss/pt-br", "timestamp": "20241223061540"} |
| NASA imagens | ✅ ok | [{"titulo": "Nearside of the Moon", "data": "2009-09-24", "id": "PIA12235", "preview": "https://images-assets.nasa.gov/image/PIA12235/PIA12235~medium.jpg", "arq |
| Museu Met | ❌ falhou | 410 Client Error: Gone for url: https://collectionapi.metmuseum.org/public/collection/v1/search?q=Brazil&hasImages=true |
| Art Institute | ✅ ok | [{"titulo": "Village Among the Trees", "data": "c. 1560", "imagem": "https://www.artic.edu/iiif/2/1e452e34-3a2b-0dca-35c3-c7236c612985/full/1686,/0/default.jpg" |
| Biblioteca do Congresso | ✅ ok | [{"titulo": "The United States and Brazil: Expanding Frontiers, Comparing Cultures", "data": null, "imagem": "https://www.loc.gov/static/collections/united-stat |
| Wikidata | ✅ ok | [{"id": "Q313211", "nome": "Alberto Santos-Dumont", "descricao": "French-Brazilian aviation pioneer (1873-1932)"}] |
| Gutendex | ❌ falhou | HTTPSConnectionPool(host='gutendex.com', port=443): Read timed out. (read timeout=60) |
| Nager feriados | ✅ ok | 17 |
| QR Code | ✅ ok | "/home/runner/work/robo-materias-site/robo-materias-site/consultas/arquivos/teste_qr.png" |
| MyMemory tradução | ❌ falhou | 429 Client Error: Too Many Requests for url: https://api.mymemory.translated.net/get?q=Aposentados+recebem+o+13%C2%BA+sal%C3%A1rio+em+dezembro&langpair=pt%7Cen& |
| Dicionário inglês | ✅ ok | [{"palavra": "pension", "fonetica": "/ˈpɛnʃ(ə)n/", "sentido": "An annuity paid regularly as benefit due to a retired employee, serviceman etc. in consideration  |
| ccMixter músicas | ✅ ok | [{"titulo": "I dunno", "artista": "grapes", "licenca": "http://creativecommons.org/licenses/by/3.0/", "comercial_ok": true, "mp3": "https://ccmixter.org/content |
| Pollinations imagem | ✅ ok | "/home/runner/work/robo-materias-site/robo-materias-site/consultas/arquivos/teste_pollinations.jpg" |
| edge-tts voz | ✅ ok | "/home/runner/work/robo-materias-site/robo-materias-site/consultas/arquivos/teste_voz.mp3" |
