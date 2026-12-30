---
name: roteiro
description: >
  Cria roteiros curtos para Reels, Stories, anúncios e motion com situação, continuidade de tela, perfil de voz e narração com Audio Tags. Use para roteirizar vídeos curtos.
---

# roteiro — Roteiro curto para vídeo social

## Quando usar

Vídeo curto de rede social (reels, TikTok, stories, short) a partir de
uma pauta já definida.

## Quando não usar

Produção audiovisual maior (comercial, institucional, com equipe de
filmagem) → `roteiro-audiovisual` (mais completo, com cena/plano/
enquadramento/áudio).

## Entradas

Pauta (`pauta-de-conteudo`), duração alvo.

## Dependências

`pauta-de-conteudo`, `_memoria/preferencias.md`.

## Contexto que deve ser carregado

Tom de voz e posicionamento do projeto ativo.

---

## Workflow

Para projetos com acervo, abra o prompt mestre e as referências visuais do projeto ativo antes de criar. Para motion, siga a seção Direção de movimento e leitura de acervo de `roteiro-audiovisual`. Marque o gatilho de áudio, o ponto de chegada e a continuidade entre planos. Entregue só a etapa solicitada.

1. Identifique o público, a situação e a única ideia central do vídeo.
2. Aplique a sequência abaixo. Indique o plano ou corte quando a ação mudar.
3. Revise a fala nova e prepare o bloco de narração quando houver voz.
4. Salvar em `<pasta-do-projeto-ativo>/04-marketing/roteiros/<tema>.md`.

## Ficha rápida e ordem do roteiro

Todo roteiro abre com a ficha rápida: tema, objetivo, para quem, pergunta que segura, mensagem central, ação no final, objetivo do canal, formato e situação. Depois vêm história e fala, voz, narração marcada, narração limpa para legenda, base técnica, confirmação com o especialista, referências e próximo passo. Use o [modelo de roteiro](references/modelo-de-roteiro.md). Ele acrescenta itens de leitura e não substitui nenhuma regra abaixo. Em pedido só de voz, vá direto à narração.

## Roteiro LKT e continuidade de tela

Para vídeo, escolha uma situação que o público reconheça nos primeiros segundos. Mostre a ação que cria a pergunta. Desenvolva uma ideia por vez. Em anúncio curto, use esta sequência como guia e junte momentos quando necessário.

| Momento | O que aparece | Fala |
|---|---|---|
| Começo | O dono publica o anúncio e fica com o celular na mão. | Você preparou o produto, fez o post, colocou o preço… |
| Tensão | Ele atualiza a tela. Nenhum pedido. | Mas o pedido não veio. E aí bate aquela pergunta: “Fiz tudo… por que não vendeu?” |
| Descoberta | Pelo olhar do comprador, o dedo procura como pedir. | Às vezes, a pessoa até viu. Só não achou onde pedir. |
| Virada | Na mesma tela, o contato escondido ganha destaque. | Olha a diferença quando o número aparece bem aqui. |
| Produto | A ferramenta mostra a edição do anúncio. | Agora dá pra ver o lanche, o preço e como pedir. |
| Fecho | Volta o mesmo celular com o anúncio pronto. | Veja como montar o seu. |

Exemplo fictício de estrutura. Adapte à história e às funções reais do produto. Use palavras do público e um próximo passo concreto. Evite prometer vendas. Em conteúdo sem objetivo comercial, resolva a pergunta sem forçar uma chamada de venda.

Entregue a tabela com tempo estimado por momento quando houver duração alvo. Dê a cada cena uma informação nova. Ligue uma tela à próxima por objeto, gesto ou consequência. Deixe a fala avançar o raciocínio enquanto a imagem mostra a ação. Se o pedido for só de voz, vá direto à narração. Se for uma prévia para aprovação, aguarde a escolha antes de detalhar o motion.

## Padrão LKT para fala

Acione `voiceover-tts` sempre que houver fala, mesmo sem pedido de síntese. Entregue perfil de voz por personagem (personalidade, sotaque, vocabulário, gírias, proximidade e ritmo), direção por virada e narração integral em bloco copiável. Use somente falas e Audio Tags em inglês entre colchetes antes de mudar a intenção, como `[confused] Fiz tudo… por que não vendeu?`. Deixe cena, minutagem e efeitos fora do bloco. Para humanos, traduza a direção e dê a fala limpa. Para síntese sem suporte a tags e para legendas, use a versão limpa.

Revise só texto novo com `texto-natural-pt-br`. Se já foi aprovado, confira a fala sem as tags contra o original. Preserve palavras, pontuação, ordem, preços e CTA. Separe sugestões. Não invente narração em peça sem fala. Não gere áudio sem pedido.

## Saídas

Roteiro pronto pra gravação simples (sem equipe de produção completa).

## Caminho de salvamento

`<pasta-do-projeto-ativo>/04-marketing/roteiros/`.

## Regras

- Varie palavras, abertura, ritmo e chamada final entre roteiros da mesma série. Compare com os três últimos, conforme Fala viva no [modelo de roteiro](references/modelo-de-roteiro.md).
- Gancho é sempre a primeira coisa escrita, não deixar pro final.
- Uma ideia central por vídeo curto — não amontoar.

## Critérios de qualidade

Roteiro cabe na duração alvo sem parecer apressado ou vazio.

## Critérios de validação

A ficha rápida explica o vídeo sozinha e a história cumpre o objetivo dela. O gancho levanta uma pergunta, o desenvolvimento traz a resposta e o fecho indica o próximo passo quando cabível. Com fala, confira perfil de voz, interpretação e bloco marcado.

## Limitações

Não cobre produção audiovisual complexa (isso é `roteiro-audiovisual`).

## Contrato de handoff

`texto-natural-pt-br` (texto novo) e `voiceover-tts` (fala). Se a gravação precisar de equipe/
equipamento, encaminhar pro módulo audiovisual.

## Exemplos de gatilhos positivos

- "Escreve o roteiro desse reels"
- "Roteiriza esse vídeo curto pro TikTok"

## Exemplos de gatilhos negativos

- "Roteiriza o comercial institucional" (é `roteiro-audiovisual`)
