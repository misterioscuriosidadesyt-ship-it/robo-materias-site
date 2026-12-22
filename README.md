# Robô de matérias do aloinss.com

Repositório público só com a máquina que escreve as matérias do site Alô INSS em **rascunho**.
Nenhuma matéria é publicada sem revisão. As senhas ficam nos segredos do GitHub, nunca no código.

- `videos/subir_youtube/maquina_materias.py`: pega a próxima pauta de `base_mestre/sites/aloinss_materias_prontas/FILA_PAUTAS.csv`, escreve com IA grátis, confere e manda o rascunho para o site. Ordem de reserva (09/12/2026): Gemini (chaves grátis) → Groq → OpenRouter (só modelos `:free`) → Mistral (plano Experiment). Nenhuma chave paga. Cada matéria registra qual IA escreveu (`materia.json` → `escrito_por`, coluna `ia` da fila e `_logs/HISTORICO_IAS.csv`).
- `videos/subir_youtube/ias_gratis.py`: as IAs de reserva.
- `videos/subir_youtube/materia_pronta.py`: publica/atualiza uma matéria já pronta.
- Rodar: aba **Actions** → "Máquina de matérias (rascunho)" → **Run workflow**.

## Testes e conferência (09/12/2026)
- Testar 1 matéria com uma IA só: criar o branch `maquina/pauta-<id>-groq` (ou `-gemini`, `-openrouter`, `-mistral`), ou escolher a IA no campo "ia" do Run workflow.
- Conferir os segredos sem escrever nada e sem gastar cota: criar o branch `maquina/conferir`. Resultado em `base_mestre/sites/aloinss_materias_prontas/_logs/ULTIMA_EXECUCAO.md`.
- Notícia com mais de 1.400 palavras (guia: 2.500) volta para reescrever, até 3 tentativas.

## Série "Alô INSS hoje" (Ana, 22/12/2026)
- Pelo menos 2 matérias por semana (terça e quinta) com "Alô INSS" ou "Alô INSS hoje" no título, porque o público pesquisa esses termos (Search Console, 21/09 a 20/12: "alô inss" 143 aparições, "alô inss hoje" 114).
- Na fila, a coluna `video_id` recebe `série Alô INSS hoje AAAA-MM-DD`; a máquina só escreve a partir dessa data.
- Cada matéria com assunto e palavra-chave próprios, para uma não disputar a busca com a outra. Assunto que já tem página: atualizar a página, não criar outra.
