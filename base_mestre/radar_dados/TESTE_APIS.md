# Teste das APIs grátis — 15/12/2026 00:21

| API | Resultado | Amostra |
|---|---|---|
| LexML | ⚠️ vazio | [] |
| DataJud | ❌ falhou | 401 Client Error: Unauthorized for url: https://api-publica.datajud.cnj.jus.br/api_publica_trf3/_search |
| IBGE | ✅ ok | {"codigo": 4104204, "nome": "Campo Largo", "uf": "PR", "populacao": ["2026", 146002]} |
| Nominatim | ✅ ok | {"lat": -23.3190348, "lon": -46.5876377, "nome": "Mairiporã, São Paulo, Região Sudeste, Brasil"} |
| OpenStreetMap (Overpass) | ❌ falhou | Expecting value: line 1 column 1 (char 0) |
| BrasilAPI CEP | ✅ ok | {"cep": "01001000", "state": "SP", "city": "São Paulo", "neighborhood": "Sé", "street": "Praça da Sé", "service": "open-cep", "ibge": {"city": "3550308", "state |
| ViaCEP | ✅ ok | "Praça da Sé" |
| BrasilAPI feriados | ✅ ok | 14 |
| PTAX dólar | ✅ ok | {"data": "14/12/2026", "compra": 5.768, "venda": 5.7686} |
| Frankfurter | ✅ ok | {"amount": 1.0, "base": "EUR", "date": "2026-12-14", "rates": {"BRL": 6.2002}} |
| Ipeadata | ✅ ok | [["2026-10-01", 7706.59], ["2026-11-01", 7734.33]] |
| Banco Mundial | ✅ ok | [["2024", 76.023, "Brazil"], ["2023", 75.848, "Brazil"]] |
| OCDE (lista de temas) | ✅ ok | [["OECD.DAF.CM,DSD_FP@DF_BC,1.0", "Benefit payments and contributions to asset-backed pensions"], ["OECD.DAF.CM,DSD_FP@DF_FPS,1.0", "Asset-backed pensions - mai |
| OMS | ✅ ok | [[2023, "SEX_MLE", 72.8], [2023, "SEX_FMLE", 79.0]] |
| Wikipédia | ✅ ok | "Instituto Nacional do Seguro Social" |
| GDELT | ✅ ok | [{"titulo": "Brazil holds rates steady again , keeps cautious tone", "site": "aol.com", "data": "20261209T234500Z", "link": "https://www.aol.com/articles/brazil |
| Crossref | ✅ ok | [{"titulo": "Volitional control of walking in aging", "ano": 2022, "doi": "10.18632/aging.203986"}] |
| PubMed | ✅ ok | [{"titulo": "Discharge-Time Functional Status and Frailty as Prognostic Factors for Unplanned Readmission After Acute Heart Failure: A Systematic Review Protoco |
| Europe PMC | ✅ ok | [{"titulo": "Impact of built environment on elderly walking in community life circles: age-friendly perspective, Wuchang District, Wuhan.", "ano": "2026", "aber |
| Open Food Facts | ✅ ok | [{"nome": "Wafer Recheado com Cobertura Sabor Chocolate", "marca": "Lacta", "acucar_100g": 46, "sodio_100g": 0.201, "nutriscore": "e"}] |
| Open-Meteo (alertas) | ✅ ok | [["2026-12-15", "Cuiabá", "CALOR", 36.3], ["2026-12-15", "Teresina", "CALOR", 38.6], ["2026-12-16", "Teresina", "CALOR", 38.8]] |
| PageSpeed | ❌ falhou | 429 Client Error: Too Many Requests for url: https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https%3A%2F%2Faloinss.com&strategy=mobile&category=p |
| OSV | ✅ ok | 8 |
| Stack Exchange | ✅ ok | [{"titulo": "How to concatenate two MP4 files using FFmpeg?", "link": "https://stackoverflow.com/questions/7333232/how-to-concatenate-two-mp4-files-using-ffmpeg |
| Google Notícias RSS | ✅ ok | [{"titulo": "Meu INSS ganha ferramenta de inteligência artificial - Agência Brasil", "link": "https://news.google.com/rss/articles/CBMiygFBVV95cUxNT19nS1JFNFRpZ |
| Google Trends RSS | ✅ ok | [{"titulo": "miami heat", "link": "https://trends.google.com/trending/rss?geo=BR", "data": "Mon, 14 Dec 2026 19:00:00 -0800", "extra": "200+"}, {"titulo": "dall |
| RSS INSS (gov.br) | ✅ ok | [{"titulo": "Calendário de pagamentos do INSS de 2027 está disponível — Instituto Nacional do Seguro Social - INSS - Governo Federal", "link": "https://news.goo |
| RSS Previdência | ✅ ok | [{"titulo": "Encontro nacional debate aprimoramento da Política de Reabilitação Profissional — Ministério da Previdência Social - Governo Federal", "link": "htt |
| RSS MDS | ✅ ok | [{"titulo": "O CECAD precisa de JavaScript habilitado no navegador. - CECAD", "link": "https://news.google.com/rss/articles/CBMikAFBVV95cUxOOU9UYTl4czZieGZtZTZI |
| RSS Agência Brasil | ✅ ok | [{"titulo": "Raoni ensinou que alegria também é forma de resistência, diz professor", "link": "https://agenciabrasil.ebc.com.br/direitos-humanos/noticia/2026-12 |
| RSS canal YouTube | ✅ ok | [{"titulo": "🎹 Turning everyday sounds into music with Gemini 4", "link": "https://www.youtube.com/shorts/-TdPrW_yVek", "data": "2026-12-14T17:00:35+00:00", "ex |
| Wikipédia mais lidos | ✅ ok | [["Raoni Metuktire", 11276], ["Diego Lopes", 10633], ["Mell Muzzillo", 7696], ["Lee Majors", 7455], ["JonBenét Ramsey", 6090]] |
| MDS/SAGI município | ❌ falhou | Expecting value: line 1 column 1 (char 0) |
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
| MyMemory tradução | ✅ ok | "Retirees receive a 13th-month bonus in December" |
| Dicionário inglês | ✅ ok | [{"palavra": "pension", "fonetica": "/ˈpɛnʃ(ə)n/", "sentido": "An annuity paid regularly as benefit due to a retired employee, serviceman etc. in consideration  |
| ccMixter músicas | ✅ ok | [{"titulo": "I dunno", "artista": "grapes", "licenca": "http://creativecommons.org/licenses/by/3.0/", "comercial_ok": true, "mp3": "https://ccmixter.org/content |
| Pollinations imagem | ✅ ok | "/home/runner/work/robo-materias-site/robo-materias-site/consultas/arquivos/teste_pollinations.jpg" |
| edge-tts voz | ✅ ok | "/home/runner/work/robo-materias-site/robo-materias-site/consultas/arquivos/teste_voz.mp3" |
