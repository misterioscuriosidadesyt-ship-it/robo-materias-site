# Robô de matérias do aloinss.com

Repositório público só com a máquina que escreve as matérias do site Alô INSS em **rascunho**.
Nenhuma matéria é publicada sem revisão. As senhas ficam nos segredos do GitHub, nunca no código.

- `videos/subir_youtube/maquina_materias.py`: pega a próxima pauta de `base_mestre/sites/aloinss_materias_prontas/FILA_PAUTAS.csv`, escreve com o Gemini (chave grátis), confere e manda o rascunho para o site.
- `videos/subir_youtube/materia_pronta.py`: publica/atualiza uma matéria já pronta.
- Rodar: aba **Actions** → "Máquina de matérias (rascunho)" → **Run workflow**.
