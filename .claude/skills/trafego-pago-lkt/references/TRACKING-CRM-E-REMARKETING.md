# Tracking, CRM e remarketing

## Objetivo

Fechar o ciclo entre anúncio e resultado comercial.

Sem tracking e retorno do comercial, o gerenciador mostra apenas uma parte do negócio.

## Meta Pixel

Pixel envia eventos do navegador para a Meta.

Usos:
- medir ações no site;
- criar públicos;
- otimizar campanhas;
- atribuir conversões.

Eventos comuns:
- PageView;
- ViewContent;
- Lead;
- Contact;
- InitiateCheckout;
- Purchase.

Usar o evento que representa a ação real do negócio.

## Conversions API

CAPI envia eventos via servidor/API.

Pode complementar o Pixel.

Quando browser e servidor enviam o mesmo evento:
- configurar deduplicação;
- preservar event_id quando aplicável.

Não afirmar que CAPI está ativa apenas porque existe Pixel.

Fonte:
https://developers.facebook.com/docs/facebook-business-extension/fbe/get-started/pixel-capi-onboarding/

## Google tag e GA4

Usar para:
- page views;
- eventos;
- conversões;
- origem;
- UTMs;
- importação para Google Ads quando apropriado.

A ação usada para otimização deve representar valor real.

## UTMs

Padrão recomendado:

utm_source = plataforma
utm_medium = paid_social / cpc
utm_campaign = campanha
utm_content = anúncio/criativo
utm_term = palavra-chave ou audiência quando aplicável

Manter nomenclatura consistente.

## Aceite de compra direta e recuperação

1. Confirmar produto, preço final, versão, URL da página e checkout. Abrir o caminho no celular e verificar se a origem permanece quando a página encaminha para o checkout. Reusar a matriz de UTMs e o dossiê da skill de garimpo para produto próprio.
2. Em testes autorizados, registrar visualização, início de checkout e compra aprovada no dataset esperado. Conferir horário, origem navegador/servidor, valor, moeda BRL e pedido de referência. Quando Pixel e CAPI reportam a mesma ação, conferir deduplicação com o mesmo nome e `event_id`. Para Google Ads, conferir ID de transação único por pedido e uma ação principal de compra para lances.
3. Na Cakto, confirmar a configuração do produto. A documentação descreve `InitiateCheckout` na abertura e `Purchase` na aprovação. Para Pix aprovado depois, auditar CAPI. Manter a compra condicionada à aprovação e verificar que abertura, Pix pendente, recarga de página e repetição do webhook não acrescentam compras. Documentar o que foi observado e o que depende de pedido aprovado ou acesso à conta.
4. Conciliar pedidos aprovados e reembolsos com Cakto, Meta/Google e relatório de UTMs por período, atribuição e identificador do pedido. Investigar perda de origem sem somar compras atribuídas em painéis distintos. Usar CPA de compra, receita líquida e margem para decidir continuidade.
5. Para recuperação, tratar checkout abandonado e Pix pendente como estados próprios. Excluir pedidos aprovados e contatos sem permissão. Priorizar canal autorizado e registrar envio, pedido recuperado e motivo de saída. Abrir remarketing de checkout sem compra quando houver público e verba, com criativo de demonstração ou objeção e exclusão de compradores. Reservar oferta complementar para pós-compra.

Fontes
- [Pixel da Meta na Cakto](https://ajuda.cakto.com.br/pt-br/articles/56-como-configurar-o-pixel-do-facebook-na-cakto)
- [ID de transação no Google Ads](https://support.google.com/google-ads/answer/6386790)

## CRM

Lead deve registrar, quando disponível:
- data;
- nome;
- telefone;
- cidade;
- produto/interesse;
- campanha;
- conjunto/grupo;
- anúncio;
- origem;
- status;
- responsável;
- última ação;
- próxima ação;
- venda;
- valor.

## Status de funil

Exemplo:
Novo → Contatado → Respondeu → Qualificado → Negociação → Visita/Reunião → Venda

Saídas:
- Perdido;
- Sem resposta;
- Follow-up;
- Reativar depois.

## Feedback para tráfego

O comercial deve devolver:
- quantidade de leads válidos;
- interesse real;
- motivos de perda;
- visitas;
- propostas;
- vendas;
- ticket;
- margem quando possível.

Sem isso, não existe leitura completa de qualidade.

## Remarketing

Fontes possíveis:
- visualizadores de vídeo;
- engajamento Instagram/Facebook;
- visitantes de site;
- visitantes de página específica;
- abertura de formulário;
- lead;
- lista de clientes;
- carrinho;
- checkout;
- compradores.

## Exclusões

Quando fizer sentido:
- excluir compradores da aquisição;
- excluir leads já convertidos;
- excluir equipe;
- excluir público irrelevante.

## Sequência conceitual

Descoberta → Engajamento/visita → Lead → Qualificação → Negociação → Venda → Pós-venda

A campanha de remarketing deve responder à próxima objeção ou ação, não apenas repetir o anúncio anterior.

## Exemplo genérico

Pessoa viu 50% de vídeo:
- remarketing com case/prova.

Pessoa abriu formulário e não enviou:
- remarketing com benefício, objeção ou urgência.

Lead enviado:
- CRM + atendimento;
- remarketing apenas se não conflitar com abordagem comercial.

Comprador:
- excluir aquisição e mover para retenção/upsell quando aplicável.

## Limitações

Se a conversão ocorre em WhatsApp comum sem integração:
- parte da atribuição pode ficar incompleta;
- registrar origem no CRM;
- usar mensagem pré-preenchida quando útil;
- pedir retorno do comercial.

Se a pessoa vê anúncio e chama depois por outro caminho:
- pode haver influência da mídia sem atribuição direta;
- não afirmar causalidade sem evidência.
