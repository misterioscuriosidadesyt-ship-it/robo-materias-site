# Fontes para renderizar os slides da Ana

Os slides do boletim usam **Bahnschrift SemiBold** (fonte do Windows). Sem ela, o LibreOffice troca por uma fonte mais larga, os títulos amarelos quebram em 2 linhas e o texto fica pior que o modelo dela (reclamação da Ana, 09/11/2026).
- `Barlow-SemiBold_como_Bahnschrift-SemiBold.ttf` = Barlow SemiBold (licença SIL OFL, Google Fonts) com o nome interno trocado para "Bahnschrift SemiBold", para o LibreOffice usar no lugar. Conferido: as quebras de linha batem com o PowerPoint dela.
- Antes de converter o .pptx: `mkdir -p ~/.fonts && cp Barlow-SemiBold_como_Bahnschrift-SemiBold.ttf ~/.fonts/ && fc-cache -f`.
- Conferir SEMPRE o título amarelo em 1 linha, como no slide original, antes de montar o vídeo.
