# Teste das APIs grátis — 14/12/2026 23:55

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
| GDELT | ❌ falhou | 429 Client Error: Too Many Requests for url: https://api.gdeltproject.org/api/v2/doc/doc?query=Brazil+sourcelang%3Aenglish&mode=artlist&maxrecords=3&format=json |
| Crossref | ✅ ok | [{"titulo": "Volitional control of walking in aging", "ano": 2022, "doi": "10.18632/aging.203986"}] |
| PubMed | ✅ ok | [{"titulo": "Discharge-Time Functional Status and Frailty as Prognostic Factors for Unplanned Readmission After Acute Heart Failure: A Systematic Review Protoco |
| Europe PMC | ❌ falhou | HTTPSConnectionPool(host='www.ebi.ac.uk', port=443): Read timed out. (read timeout=60) |
| Open Food Facts | ❌ falhou | 503 Server Error: Service Temporarily Unavailable for url: https://world.openfoodfacts.org/cgi/search.pl?search_terms=biscoito+recheado&json=1&page_size=3&cc=br |
| Open-Meteo (alertas) | ✅ ok | [["2026-12-15", "Cuiabá", "CALOR", 36.3], ["2026-12-15", "Teresina", "CALOR", 38.6], ["2026-12-16", "Teresina", "CALOR", 38.8]] |
| PageSpeed | ❌ falhou | 429 Client Error: Too Many Requests for url: https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https%3A%2F%2Faloinss.com&strategy=mobile&category=p |
| OSV | ✅ ok | 8 |
| Stack Exchange | ✅ ok | [{"titulo": "How to concatenate two MP4 files using FFmpeg?", "link": "https://stackoverflow.com/questions/7333232/how-to-concatenate-two-mp4-files-using-ffmpeg |
