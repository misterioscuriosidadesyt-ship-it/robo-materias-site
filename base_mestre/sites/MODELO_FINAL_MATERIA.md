# MODELO FINAL DA MATÉRIA — regra única (fechado em 07/12/2026)

Este é o ÚNICO documento de regra das matérias dos sites. A máquina (`videos/subir_youtube/maquina_materias.py`)
lê este arquivo inteiro e manda para quem escreve. ChatGPT, Claude e qualquer robô seguem só isto.
Modelos aprovados no ar (rascunho): aloinss 1687 (STJ, Rank Math 92) e 1693 (LOAS, Rank Math 90).

## 1. Antes de escrever (responder por dentro, não aparece no texto)
1. O que aconteceu? 2. Por que importa para o aposentado/pensionista/BPC? 3. O que o leitor precisa saber para se situar?
4. O que os outros portais não destacaram? 5. Que matérias nossas ajudam a explicar (links no meio do texto)?
6. Que dúvida prática dá para resolver? 7. Uma ferramenta ajuda de verdade? 8. Que busca do Google isso responde?
9. O que está confirmado e o que não está? 10. Tem risco editorial?
Não forçar polêmica, correlação nem gráfico. Se não houver fonte para um número, o número não entra.

## 2. Voz (depende do canal — ver PERFIS.json)
- **aloinss.com (Alô INSS):** voz da Ana Paula. Abre com uma pessoa ou cena ("Imagina o seu José…"), "gente", "você",
  frases curtas, perguntas que o aposentado faria, "presta atenção nisso aqui". Lado do aposentado claro, fato separado de opinião.
  Sempre mostra o que ainda dá para fazer (tom de luta, nunca "acabou, perdeu"). Fecha com pergunta para comentar e convite
  para o grupo. Assina "Ana Paula, do Alô INSS".
- **Outros canais:** a voz do perfil do canal (PERFIS.json).
- Termo difícil sempre explicado ao lado. Algarismos (R$ 486,30, 10 anos). Português com acentos. Nada copiado de outro site.
- Golpe = "Atenção, isso é golpe!". Risco = alerta, nunca falsa segurança.

## 3. Estrutura (nesta ordem)
1. Capa automática (fundo do banco) + autoria + botões A−/A+/Ouvir (automáticos).
2. Resumo rápido (4 itens).
3. Abertura com história, na voz do canal.
4. 6 a 9 seções com H2 em forma de pergunta que o leitor faria; parágrafos curtos.
5. Componentes, só quando resolverem uma dúvida real (escolher pela utilidade, não pela quantidade):
   - **painel**: 4 números grandes + 1 gráfico de barras — TODO número tem que estar nas fontes;
   - **verificador** ("em qual situação você está?"): 3 a 6 situações → resposta + próximo passo;
   - **radar** (Legislativo ou da Justiça): etapas com data, etapa atual e próximas;
   - **infográfico de objeto — OBRIGATÓRIO, 1 por notícia** (07/12, Ana: "gráficos intuitivos, bonitos, memoráveis, que contem a notícia"; código em `videos/subir_youtube/infograficos_site.py`, exemplos em `_componentes/INFOGRAFICOS_EXEMPLOS.json`, só CSS+SVG, sem crédito de imagem, 5 a 10 KB):
     - `relogios`: dois relógios dourados 3D; o que vale em dourado, o que caiu riscado em vermelho (ou antes × depois). Ex.: STJ, 10 anos × 10 anos rejeitado. Sempre separar no rodapé a regra acolhida da interpretação rejeitada;
     - `ampulheta` (interativa): o leitor diz quantos dias já passaram, a areia cai e aparece a situação + o próximo passo. Para prazos, fila, pagamento, demora do INSS. Ex.: pedido parado (30 dias);
     - `estrada`: linha do tempo em forma de estrada com "VOCÊ ESTÁ AQUI" (lei, julgamento, calendário);
     - 07/12 (vitrine aprovada para mostrar à Ana, dados reais em `_componentes/VITRINE_INFOGRAFICOS.json` + fontes em `VITRINE_INFOGRAFICOS_FONTES.md`): `bolhas` (desproporção de dinheiro, bola proporcional), `iceberg` (a manchete é só a ponta; citado ≠ investigado), `setas` (índice oficial × o que pesa no bolso), `carrinhos` (poder de compra), `reservatorio` (nível × conta), `pessoas` (de cada 10). Regra de ouro: CONTRASTE que salta aos olhos — o número oficial ao lado do número que dói no bolso;
     - **TESTE DOS 3 SEGUNDOS (Ana, 07/12: "não pode a pessoa olhar e falar: mano, o que é isso?")**: quem bate o olho entende a notícia sem ler o texto. Rótulos de 1 a 2 palavras e óbvios (PRAZO ÚNICO / REJEITADO), objeto que todo mundo reconhece (relógio, ampulheta, estrada), uma manchete com a CONCLUSÃO ("10 ANOS. UM ÚNICO PRAZO."), cor com sentido fixo (dourado/verde = vale, vermelho riscado = caiu ou passou do prazo), nada de legenda tipo "cada quadrado é 1 ano". Notícia leve e gostosa de ler;
     - número do infográfico só das fontes; com o verificador e o simulador, a matéria fica com 3 interações ou mais;
   - tabelas (`ai-tabela`), dica (`ai-dica`), alerta (`ai-alerta`);
   - calculadora específica (feita à mão quando o tema pede, ex.: prazo de revisão).
6. "Análise Alô INSS": o elefante na sala — o que falta, a contradição, a pergunta que ninguém fez (com dados).
7. FAQ com 5 dúvidas reais de busca.
8. Fontes (oficiais primeiro: gov.br, Planalto, STF/STJ, Câmara/Senado, Agência Brasil).
9. Leia também (matérias nossas) + chamada (WhatsApp; simulação quando o assunto for empréstimo).

## 4. SEO (Rank Math 90+ como meta, sem texto artificial)
- Palavra-chave = a busca real do leitor; no começo do título SEO, na descrição, no URL curto (até ~40 caracteres),
  no 1º parágrafo, em 2 H2 e no alt das imagens; densidade perto de 1%.
- Título SEO com número; tamanho (Ana, 07/12 16h57): NOTÍCIA 1.000 a 1.400 palavras, GUIA/passo a passo (linha E) 1.800 a 2.500 — resposta no 1º parágrafo, sem encher linguiça; nota do Rank Math perto de 85 é aceita; links externos oficiais e 2+ links internos NO MEIO do texto.
- Página nossa que já aparece no Google: atualizar a mesma (backup antes), nunca criar outra concorrente.
- Nota real só no editor do Rank Math: auditoria semanal confere e registra.

## 5. Cinco linhas de produção (FILA_PAUTAS.csv, coluna "linha")
A notícia quente · B oportunidade escondida (erro de app, dúvida de busca) · C elefante na sala · D valeu a pena? · E guia permanente.

## 5b. LINHA DE RACIOCÍNIO DO INFOGRÁFICO (Ana, 07/12/2026 — vale para TODO post, robô incluído)
"Meia boca já tem um monte por aí." O infográfico existe para a pessoa ENTENDER e COMPARTILHAR ("olha só, o prazo é esse, foi isso").
Antes de desenhar, responder:
1. **Qual é a UMA coisa** que a pessoa precisa entender? (ex.: "é 10 anos, não 20"; "passou de 30 dias, o INSS tem que agir")
2. **Que objeto todo mundo reconhece** mostra isso? (relógio = prazo; ampulheta = tempo correndo; estrada = etapas). Nada abstrato (quadradinhos, barrinhas sem rótulo = REPROVADO).
3. **O estado aparece sem ler?** O que vale em dourado/verde; o que caiu RISCADO em vermelho; o que passou do prazo com CARIMBO vermelho. Se a pessoa precisa ler a legenda para entender, refazer.
4. **A pessoa se enxerga ali?** Quando der, ela mexe e vê o caso dela ("+22 dias além dos 30", "VOCÊ ESTÁ AQUI").
5. **Tem a frase de WhatsApp?** Manchete curta com a conclusão, que dá vontade de printar e mandar (ex.: "10 ANOS. UM ÚNICO PRAZO.", "PRAZO AGORA: 30 DIAS. ANTES ERAM 45.").
6. **Está certo?** Número só das fontes; ressalva jurídica no rodapé, separando a regra que vale da interpretação que caiu.
Teste final: "eu mandaria isso no grupo da família?" Se não, não publica.
**Lições da Ana (07/12 15h)**: bolhas SÓ para desproporção grande (3x ou mais), nunca para valores parecidos; reajuste/desconto no que a pessoa recebe = `extrato` (contracheque antes → depois + calculadora); pedaço do benefício (margem, desconto) = `barras`; projeto de lei na `estrada` SEMPRE até a sanção (comissões e plenário da Câmara, comissões e plenário do Senado, sanção), mostrando quantos passos faltam; setas fracas para reajuste.
**CONTEXTO SEMPRE (Ana, 07/12 12h22: "uma matéria vem em cima da outra e todo mundo esquece")**: notícia de político, escândalo ou votação traz o histórico — `memoria` (pilha de manchetes "LEMBRA?" + o que segue sem resposta) e `placar` (como lados rivais votaram as mesmas propostas; mostrar também quando NÃO votaram juntos — honestidade é o que dá credibilidade). Assunto que ninguém está mostrando = melhor lugar para um desses padrões. **PROIBIDO**: criminalidade, facção, crime violento. Caso de corrupção/financeiro com fonte pode, separando citado de investigado.
**PADRÃO OFICIAL (Ana, 07/12 12h15: "gostei, entra como padrão")**: os 9 tipos (relogios, ampulheta, estrada, bolhas, iceberg, setas, carrinhos, reservatorio, pessoas). **Cada notícia explicada de um jeito diferente**: não repetir o tipo das 3 últimas matérias (controle em `_componentes/USO_INFOGRAFICOS.csv`; a máquina confere sozinha). Se nenhum dos 9 conta bem a notícia, Claude cria um objeto novo seguindo as 6 perguntas e ele entra na biblioteca. Vale também nos vídeos longos do Alô INSS e do Alô BPC: `videos/longos/infografico_tela.py` vira o mesmo desenho em tela 1920x1080.
Referências aprovadas pela Ana: os 2 relógios do STJ (1687) e a ampulheta com régua e carimbo (1707) — prints em `aloinss_materias_prontas/_componentes/`.

## 6. Limites
Nunca prometer "direito garantido", "prazo estourou" ou resultado certo: dizer o que a lei/fonte diz e qual o próximo passo (ex.: "depois de 30 dias o pedido deve ir para a força-tarefa"). Vale para o verificador também.
Sem crime organizado/facções/investigação que exponha a equipe. Crítica firme e com prova, sem ataque pessoal.
Ferramentas não pedem CPF, senha nem número de benefício. Nada vai ao ar sem o ok da Ana (máquina só faz rascunho).

## 7. Memória
Cada matéria feita vira linha em `MEMORIA_EDITORIAL.csv` (assunto, data, números, situação, próximos passos, post).
A máquina lê a memória antes de escrever e linka as matérias ligadas no meio do texto.

## 8. Como a máquina roda (07/12/2026)
**AUTOMÁTICO (Ana, 07/12 12h47)**: quando a Ana valida a pauta da semana, Claude grava `videos/longos/pautas/<pasta>/VALIDADA.md` (data do ok, `de:` e `ate:`); o robô `.github/workflows/pauta-para-site.yml` passa os temas para a fila sozinho, e a máquina publica cada tema no dia do vídeo (o mais atual primeiro; data futura espera). **PAUTA ÚNICA (Ana, 07/12/2026 12h43)**: a pauta grande da semana (planilhas do Alô INSS e do Alô BPC em `videos/longos/pautas/`) é a base de TUDO: boletins, vídeos da tarde, BPC e artigos do site. Ao fechar a pauta, rodar `python3 videos/subir_youtube/pauta_para_fila.py <pauta_INSS.xlsx> <pauta_BPC.xlsx> --de AAAA-MM-DD --ate AAAA-MM-DD`: cada tema com link vira pauta de artigo em `FILA_PAUTAS.csv` (sem repetir; sem divulgação, charge, introdução; sem crime). Pesquisa nova só para algo muito específico. O artigo e o vídeo do mesmo tema usam o MESMO infográfico (`materia.json` guarda `infografico_video`; `videos/longos/infografico_tela.py materia.json` gera a tela 1920x1080).
- Fila: `aloinss_materias_prontas/FILA_PAUTAS.csv` (id;canal;linha;tema;palavra_chave;fontes;video_id;status;post_id;data). Nova pauta = nova linha com status `pendente`.
- Rodar agora uma pauta: empurrar o branch `maquina/pauta-<id>` (workflow `maquina-materias.yml`). Pauta com post_id refaz o MESMO rascunho.
- Horário automático (2x/dia): `relogio-materias.yml` precisa ficar no branch main — cópia pronta em `base_mestre/sites/relogio-materias_PARA_O_MAIN.yml` (aguardando ok da Ana para colocar no main).
- A máquina confere sozinha: tamanho, palavra-chave (~1%), acentos, título com número, links internos e NÚMEROS DO PAINEL CONTRA AS FONTES. Guarda a melhor de 4 versões.
- Teste 1 (07/12): pauta "pedido parado no INSS" → rascunho 1707, Rank Math 92 (conferido no editor).

## Pendente (Ana, 07/12): revisar onde aparecem os anúncios, para não ficar "aquele monte de anúncio pipocando". A página tem que ser referência e campeã.
