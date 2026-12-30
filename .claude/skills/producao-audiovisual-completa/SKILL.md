---
name: producao-audiovisual-completa
description: Orquestra produção audiovisual do briefing à distribuição, incluindo pesquisa de Reels, análise de referências, guia de estilo, roteiro, storyboard, captação, edição com IA e aprovação. Use quando o usuário pedir um vídeo completo, uma série de conteúdos ou o processo audiovisual integrado.
---

# producao-audiovisual-completa | Orquestrador audiovisual do ContentOS

Esta é a skill central do módulo audiovisual do LKT. Coordena pesquisa, roteiro, produção, edição, aprovação, agenda e aprendizado. Chama especialistas e escolhe o caminho adequado ao pedido.

## Quatro módulos especializados
1. **Pesquisa e desmontagem:** pesquisa-reels-virais-lkt, apoiada por analisar-video.
2. **Guia de estilo:** estilo-video-lkt.
3. **Geração de cenas:** wan-video-generation-lkt, para criar takes com IA a partir de texto, imagem, áudio ou vídeo de referência.
4. **Edição assistida:** edicao-video-ia-lkt, apoiada pelas skills de motion, áudio, legenda e vídeo vertical.

Os módulos são separados para facilitar manutenção e instalação. Não são quatro etapas obrigatórias em todo pedido. O orquestrador usa apenas o que a tarefa exige.

## Fluxo ContentOS

Para projetos com acervo, abra o prompt mestre e as referências visuais do projeto ativo antes de criar. Para motion, siga a seção Direção de movimento e leitura de acervo de `roteiro-audiovisual`. Marque o gatilho de áudio, o ponto de chegada e a continuidade entre planos. Entregue só a etapa solicitada.

1. Briefing e objetivo: briefing-audiovisual.
2. Pesquisa: pesquisa-reels-virais-lkt para descobrir e selecionar referências, quando necessário.
3. Desmontagem: transcrição, estrutura narrativa e leitura plano a plano. Use rea-video opcionalmente para relatório e VIDEO.md.
4. Roteiro: gere roteiro-maquina.md com GANCHO, ESTRUTURA, CORPO e CHAMADA, além da decupagem completa. Use `roteiro` para vídeos curtos ou `roteiro-audiovisual` para produção por cena. Mostre a situação, a tensão e a virada na tabela Momento e tempo | O que aparece | Fala. Com fala, inclua desde a prévia o perfil de voz, a direção por virada e a narração completa com Audio Tags de `voiceover-tts`. Proteja a copy aprovada.
5. Guia visual: estilo-video-lkt cria estilo.md a partir de 3 a 5 referências aprovadas.
6. Produção: roteiro-audiovisual, storyboard, lista-de-planos, plano-de-captacao e direcao-de-cena.
7. Geração opcional: use wan-video-generation-lkt para takes que precisem ser criados por IA. Não confunda geração de cena com edição de gravação.
8. Quando solicitado, produza a voz antes da animação. Sincronize o motion com a tomada escolhida, use legendas sem tags e finalize a mixagem, os cortes e o preview via edicao-video-ia-lkt.
9. Reels de teste: crie variações controladas de gancho ou primeira imagem e defina métrica e critério de decisão.
10. Aprovação: mostre roteiro, preview, legenda, capa, CTA e pendências. Só avance após aprovação humana.
11. Agenda e publicação: registre no calendário do ContentOS. Agendamento e publicação externos exigem integração funcional e autorização explícita.
12. Aprendizado: leia métricas reais depois da publicação e registre o que repetir, ajustar ou abandonar.

## Modo rápido
Se o usuário já entregar vídeo, roteiro ou referência aprovada, pule pesquisa e briefing repetidos. Vá direto à análise, correção ou edição solicitada.

## Pastas locais
Use três pastas principais: Vídeo bruto, Referências e Vídeos prontos. Mantenha CLAUDE.md e estilo.md na raiz. Não altere os originais.

## Limites
- Números como 3.700 vídeos, 625 criadores e 14 publicações aparecem como exemplos visuais no vídeo de demonstração. Não os trate como resultados reais ou capacidade já instalada do LKT.
- A tela também exibe um cartão de 12 regras para o gancho, mas o conteúdo não está legível. Não invente a lista nem diga que foi copiada.
- Clonagem de voz exige consentimento explícito.
- Referências ensinam estrutura, não autorizam reutilizar imagem, voz, música ou roteiro de terceiros.
- Não prometa pesquisa em lote, execução noturna, render, agendamento ou publicação sem ferramenta e execução confirmadas.
- Arquivos originais nunca são sobrescritos.
