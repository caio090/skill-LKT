---
name: roteiro-audiovisual
description: >
  Escreve roteiros de produção, comerciais e institucionais com ação, diálogos, continuidade visual, perfil de voz e Audio Tags. Use também para roteiro de motion cena a cena.
---

# roteiro-audiovisual — Roteiro de produção

## Quando usar

Depois de `briefing-audiovisual`, produção com mais de um plano/cena.

## Quando não usar

Vídeo curto de rede social sem produção formal → `roteiro` (módulo de
conteúdo).

## Entradas

`briefing-audiovisual` já preenchido.

## Dependências

`briefing-audiovisual`, `_memoria/preferencias.md`.

## Contexto que deve ser carregado

Briefing audiovisual do projeto ativo.

---

## Workflow

1. Estrutura narrativa (abertura, desenvolvimento, fechamento) alinhada
   à mensagem central do briefing.
2. Pra cada cena: ação, diálogo/narração, duração estimada, transição
   pra próxima cena.
3. Marcar onde precisa de depoimento real, produto em uso, ou
   demonstração.
4. Aplicar o padrão de fala abaixo antes de entregar o roteiro.
5. Salvar em `<pasta-do-projeto-ativo>/06-audiovisual/roteiro.md`.

## História e continuidade

Apresente a prévia em tabela com Momento e tempo | O que aparece | Fala. Em anúncios, use o modelo de `roteiro`. Abra com uma situação reconhecível, mostre a tensão e a pergunta do personagem. Revele uma pista, faça a virada, mostre o produto resolvendo o problema e feche com a ação esperada. Adapte ao gênero. Faça cada cena avançar a história por um gesto, objeto ou consequência que liga os planos. Se a tela já explica algo, a fala deve acrescentar uma ideia.

## Padrão LKT para fala

Acione `voiceover-tts` sempre que houver fala, mesmo sem pedido de síntese. Entregue perfil de voz por personagem (personalidade, sotaque, vocabulário, gírias, proximidade e ritmo), direção por virada e narração integral em bloco copiável. Use somente falas e Audio Tags em inglês entre colchetes antes de mudar a intenção, como `[confused] Fiz tudo… por que não vendeu?`. Deixe cena, minutagem e efeitos fora do bloco. Para humanos, traduza a direção e dê a fala limpa. Para síntese sem suporte a tags e para legendas, use a versão limpa.

Revise só texto novo com `texto-natural-pt-br`. Se já foi aprovado, confira a fala sem as tags contra o original. Preserve palavras, pontuação, ordem, preços e CTA. Separe sugestões. Não invente narração em peça sem fala. Não gere áudio sem pedido.

## Saídas

Roteiro cena a cena e, quando houver fala, o bloco separado para gravação.

## Caminho de salvamento

`<pasta-do-projeto-ativo>/06-audiovisual/`.

## Regras

- Toda cena serve à mensagem central do briefing — cortar cena que só
  "fica bonita" sem função narrativa.
- Duração total bate com o formato definido no briefing.

## Critérios de qualidade

Roteiro lido em voz alta bate com a duração estimada do formato.

## Critérios de validação

Toda cena tem ação, transição, duração e decisão de áudio. Ajuste a minutagem estimada pela tomada escolhida.

## Limitações

Não define enquadramento/plano técnico — isso é `storyboard`/
`lista-de-planos`.

## Contrato de handoff

Encaminha pra `storyboard` e `lista-de-planos`. No motion, sincronize a execução com a voz escolhida depois da aprovação do roteiro.

## Exemplos de gatilhos positivos

- "Escreve o roteiro do comercial de 30 segundos"
- "Roteiriza esse institucional"

## Exemplos de gatilhos negativos

- "Roteiriza um reels rápido" (é `roteiro`)
