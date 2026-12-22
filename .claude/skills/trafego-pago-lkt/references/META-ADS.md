# Meta Ads

Revisado em 2026-11-22.

## Estrutura

### Campanha
É o nível de objetivo principal.

Objetivos atuais do modelo ODAX:
- Reconhecimento;
- Tráfego;
- Engajamento;
- Leads;
- Promoção do app;
- Vendas.

Não usar "Conversão" como objetivo principal antigo quando a interface atual mostrar ODAX.

### Conjunto de anúncios
Controla, conforme disponibilidade da conta:
- local da conversão;
- meta de desempenho;
- público;
- localização;
- idade;
- gênero;
- sugestões/interesses;
- Advantage+;
- posicionamentos;
- orçamento quando alocado no conjunto;
- agenda;
- otimização.

### Anúncio
Controla:
- identidade;
- formato;
- mídia;
- Texto principal;
- Título;
- Descrição;
- Chamada para ação;
- link/destino;
- criativo;
- tracking do anúncio.

## Objetivo por intenção

### Reconhecimento
Usar para:
- alcance;
- lembrança;
- exposição;
- presença de marca.

### Tráfego
Usar quando a ação desejada é visitar um destino e não existe evento de conversão confiável ou quando visita é o objetivo real.

Priorizar visualização da página de destino quando disponível e relevante, em vez de apenas clique, se o destino for site.

### Engajamento
Usar para:
- visualização de vídeo;
- interação com publicação;
- participação;
- conversa em cenários onde a própria conta/interface oferece essa opção.

Não usar engajamento apenas porque o criativo é vídeo. O objetivo deve seguir a ação de negócio.

### Leads
Usar para:
- formulário instantâneo;
- mensagens;
- ligações;
- site com evento de lead;
- captação comercial.

Lead não é venda. Planejar qualificação e CRM.

### Vendas
Usar quando:
- existe compra ou conversão comercial mensurável;
- site/checkout permite tracking;
- catálogo ou evento de compra faz sentido;
- a intenção é otimizar para ação final.

### Promoção do app
Usar para instalação e ações no app quando aplicável.

## Local da conversão

Escolher somente entre as opções visíveis na conta.

Exemplos possíveis:
- Site;
- App;
- Formulário instantâneo;
- WhatsApp;
- Messenger;
- Instagram Direct;
- No anúncio;
- Ligações.

Não inventar uma opção que não aparece no print do usuário.

## Formulário instantâneo

Quando houver formulário, preencher o fluxo completo conforme a interface:

1. Tipo de formulário;
2. Apresentação;
3. Saudação;
4. Título;
5. Descrição;
6. Perguntas;
7. Informações de contato;
8. Explicação de uso dos dados;
9. Política de privacidade;
10. Encerramento;
11. Ação adicional.

### Qualificação

Perguntar apenas o necessário para a próxima ação comercial.

Campos comuns:
- nome;
- telefone;
- cidade;
- intenção;
- forma de compra;
- produto/modelo;
- prazo.

Pergunta demais reduz conclusão. Pergunta de menos aumenta curiosos.

## Mensagens

Quando o destino for WhatsApp, Direct ou Messenger, incluir:
- saudação;
- perguntas rápidas;
- mensagem de conversão;
- regra de encaminhamento;
- próxima ação comercial.

A saudação deve abrir conversa, não presumir compra.

## Posicionamentos

Usar Advantage+ quando fizer sentido e não houver limitação criativa.

Restringir posicionamentos quando:
- a peça quebra;
- a proporção é inadequada;
- texto fica ilegível;
- o cliente exige canal específico;
- existe hipótese clara.

## Criativos

A Meta recomenda diversificação criativa. Diversificar não significa duplicar a mesma peça com pequenas trocas.

Variar:
- argumento;
- gancho;
- benefício;
- prova;
- oferta;
- formato;
- duração;
- CTA.

## Simplificação

A orientação Performance 5 da Meta inclui simplificação da conta, automação, diversidade criativa, qualidade de dados e validação de resultados.

Com orçamento curto:
- evitar muitos conjuntos;
- evitar públicos sobrepostos;
- evitar campanhas redundantes;
- concentrar evento de conversão.

## Métricas por estágio

Entrega:
- alcance;
- impressões;
- CPM;
- frequência.

Atenção:
- visualizações;
- retenção;
- ThruPlay;
- 3s;
- hook rate quando calculável.

Interesse:
- CTR;
- cliques;
- CPC.

Conversão:
- formulário;
- conversa;
- lead;
- CPL;
- CPA;
- compra.

Negócio:
- lead qualificado;
- oportunidade;
- venda;
- CAC;
- ROAS;
- margem.

## Fonte oficial

- Estrutura Campaign / Ad Set / Ad:
  https://developers.facebook.com/docs/marketing-api/reference/v27.0
- Objetivos ODAX e metas de otimização:
  https://developers.facebook.com/docs/graph-api/reference/ad-campaign/
- Performance 5:
  https://www.facebookblueprint.com/student/path/253157-performance-5

## Diagnóstico de destino e fontes de estrutura

- Conversas. Confirmar identidade, Página, conta de anúncios, caixa de entrada e vínculos do Instagram, Messenger ou WhatsApp conforme os destinos usados. Em falha de entrega para mensagens, registrar código, texto e ativo afetado. Verificar cada canal em prévia ou em teste autorizado e registrar o recebimento antes de marcar como resolvido.
- Compra direta. Conferir preço vigente, endereço final, oferta na página e no checkout, dataset e Purchase com pedido aprovado. Escolher **Comprar agora** quando disponível e coerente com o destino. Indicar **não se aplica** em Saudações / Mensagens para checkout puro.
- Reckless é a referência externa prioritária para revisar a estrutura Meta LKT. A incorporação da Reckless e da Mase segue pendente até localizar materiais originais identificados pelo usuário, analisar as orientações por nível e confrontar cada orientação com a documentação oficial e a interface da conta. Registrar fonte, versão e decisão adotada.
