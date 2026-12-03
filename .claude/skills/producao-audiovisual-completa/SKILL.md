---
name: producao-audiovisual-completa
description: Orquestra produção audiovisual do briefing à distribuição, incluindo pesquisa de Reels, análise de referências, guia de estilo, roteiro, storyboard, captação, edição com IA e aprovação. Use quando o usuário pedir um vídeo completo, uma série de conteúdos ou o processo audiovisual integrado.
---

# producao-audiovisual-completa | Orquestrador audiovisual

Esta é a skill central do módulo audiovisual do LKT. Coordena etapas e chama especialistas, sem duplicar funções nem obrigar o usuário a percorrer etapas desnecessárias.

## Encaminhamento isolado
- Pesquisa de Reels: pesquisa-reels-virais-lkt.
- Análise de um vídeo: analisar-video.
- Guia visual: estilo-video-lkt.
- Edição de gravação: edicao-video-ia-lkt.
- Roteiro curto: roteiro.
- Roteiro de produção com cenas: roteiro-audiovisual.

Se o usuário pedir uma etapa isolada, encaminhe diretamente para a skill correspondente.

## Fluxo completo
1. Briefing e objetivo: briefing-audiovisual para público, mensagem, objetivo, plataforma, duração, orçamento, prazo e aprovação.
2. Pesquisa opcional: pesquisa-reels-virais-lkt. Apresente de 3 a 5 referências e aguarde aprovação antes de baixar ou transcrever.
3. Análise: analisar-video para estrutura. Se exigir análise plano a plano e rea-video estiver instalado, use como apoio. Extraia estrutura, não falas ou ativos de terceiros.
4. Guia visual: estilo-video-lkt para analisar 3 a 5 referências e criar estilo.md. Aprove antes de usar em série ou edição final.
5. Roteiro: roteiro para vídeos curtos; roteiro-audiovisual para várias cenas; video-planning para brief, script, cena e duração; storyboard e lista-de-planos para detalhamento.
6. Captação: plano-de-captacao e direcao-de-cena para equipamento, equipe, enquadramento, áudio, continuidade e materiais.
7. Edição: briefing-de-edicao para orientar a equipe. Com ambiente local e pedido de edição assistida por IA, use edicao-video-ia-lkt.
8. Aprovação e distribuição: aprovar-post e plano-de-distribuicao. Publicação e agendamento externos exigem autorização explícita.
9. Aprendizado: depois da publicação, leia dados reais e registre o que funcionou, o que mudar e a próxima hipótese. Não invente métricas.

## Regras
- Use o conjunto mínimo de skills que resolve o pedido.
- Não transforme todo Reel em produção institucional.
- Pesquisa é opcional quando conceito e roteiro já estão aprovados.
- Guia de estilo é importante para séries, mas não deve atrasar peça simples sem necessidade.
- Referência nunca é fonte de imagens, voz, música ou falas para republicação.
- Arquivos originais nunca são sobrescritos.
- Preview e aprovação humana antes do render final e da publicação.

## Pastas de edição local
Arquivo Bruto guarda originais; Referências guarda vídeos aprovados e análises; Imagens guarda logos, B-roll e músicas licenciadas; Saida guarda entregáveis. As três primeiras são pastas de entrada, não três skills independentes.

## Saídas
Roteiro, storyboard quando aplicável, lista de captação, guia de estilo, briefing de edição, arquivos finais e aprovação. Salve na pasta ativa do projeto em 06-audiovisual/, respeitando a organização existente.
