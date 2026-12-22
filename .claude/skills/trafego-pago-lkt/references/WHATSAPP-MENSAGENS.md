# WhatsApp - Padrão de Mensagens LKT

Este arquivo define o formato obrigatório para mensagens prontas para copiar e colar no WhatsApp.

## Origem do padrão

O padrão foi consolidado a partir de decisões anteriores de uso real:

- 09/11/2026: limite visual de aproximadamente 117 caracteres por linha e separação entre bloco e quebra simples;
- 10/11/2026: reforço para preservar quebras de linha e evitar mensagem "toda crua";
- 16/11/2026: confirmação de que negrito no WhatsApp usa somente um asterisco de cada lado.

## Formato de saída

Quando o usuário pedir uma mensagem pronta para WhatsApp, entregar em bloco de código `text`.

Motivo: preservar literalmente os asteriscos, os Enters e o espaçamento para copiar e colar.

Exemplo:

```text
Olá! Passando uma atualização da campanha. 👇

Entraram *47 novos contatos* e agora temos *84 leads registrados*.

Quando puder, me passa o retorno de quantos avançaram para negociação e venda.
```

## Negrito

Usar apenas o padrão nativo do WhatsApp:

`*texto*`

Correto:

`*R$ 34,15*`

Errado:

`**R$ 34,15**`

`__R$ 34,15__`

Não deixar asteriscos sobrando.

## Quebras e espaçamento

Existem dois níveis de quebra:

### 1. Quebra simples

Um Enter.

Usar quando as informações pertencem ao mesmo grupo e precisam ficar visualmente juntas.

Exemplo:

```text
Evento: Outlet Mulheres Empreendedoras
Data: 19/11
Horário: 19h
```

### 2. Separação de bloco

Dois Enters, criando exatamente uma linha vazia entre os blocos.

Usar quando muda a ideia, o assunto ou a função do trecho.

Exemplo:

```text
Olá! 😊

Passando para lembrar sobre a mensalidade contábil.

*Valor: R$ 400,00*

Caso já tenha realizado o pagamento, pode desconsiderar esta mensagem.
```

Não inserir duas ou três linhas vazias extras. O padrão é uma linha vazia entre blocos.

## Comprimento das linhas

Usar como teto visual aproximadamente 117 caracteres por linha.

Se a próxima palavra fizer a linha ultrapassar esse limite, quebrar antes dessa palavra.

Esse limite serve para leitura e organização visual. Ele não substitui a regra de separação de blocos.

Priorizar frases naturalmente curtas. Não preencher a linha com espaços, barras ou caracteres artificiais.

## Estrutura visual

Preferir:

- uma ideia por bloco;
- uma informação por linha em listas operacionais;
- blocos curtos, normalmente de 1 a 3 linhas;
- CTA final separado quando existir;
- emojis apenas quando combinarem com o tom da mensagem;
- linguagem natural, curta e legível no celular.

Evitar:

- texto inteiro em um bloco único;
- parágrafos longos;
- tabelas;
- pipes `|`;
- headings Markdown como `# Título`;
- separadores com `---`;
- blocos técnicos;
- writing blocks;
- formatação que o WhatsApp não interpreta.

## Quando o usuário pedir "só a mensagem"

Retornar somente o bloco copiável, sem explicação, introdução, observação ou comentário após a mensagem.

## Mensagens de tráfego pago

Quando a campanha tiver WhatsApp, aplicar o mesmo padrão a:

- saudação inicial;
- mensagem pronta do cliente;
- mensagem de conversão;
- follow-up;
- cobrança ou solicitação de orçamento de mídia;
- encerramento de campanha;
- atualização de leads e relatório curto para o cliente.

## Regra de orçamento em mensagem

Quando Caio informar um valor de mídia e pedir mensagem para o cliente, tratar o valor informado como verba líquida destinada aos anúncios, salvo indicação contrária.

Quando houver impostos/taxas aplicáveis à recarga, a mensagem deve mostrar de forma curta:

1. verba líquida de mídia;
2. período ou divisão por dia, quando informado;
3. impostos/taxas relevantes;
4. valor final que o cliente precisa depositar.

Não transformar a mensagem em aula de tributação. O objetivo é explicar o necessário para o cliente pagar corretamente.
