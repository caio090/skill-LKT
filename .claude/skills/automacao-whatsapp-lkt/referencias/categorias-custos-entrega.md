# Categorias, custos e entrega

## Categoria antes do envio

Consultar cada template e registrar name, id, language, status e category. Usar como lembrete somente APPROVED + UTILITY. Se a Meta reclassificar um modelo, interromper seu uso até nova decisão autorizada. A Meta decide a categoria; não alterar o texto apenas para contornar a classificação.

Utilidade: aviso não promocional ligado a transação, obrigação, serviço ou solicitação específica já existente. Marketing: ofertas, divulgação, promoção e outros conteúdos classificados assim pela Meta. Uma mensagem de lembrete pode ter sido cadastrada ou reclassificada como MARKETING; conferir o dado real, não o título.

Uma apresentação institucional isolada não deve ser presumida como utilidade. Conferir a categoria real e a necessidade do envio, sem criar apresentação adicional por padrão.

## Orçamento mensal obrigatório

Definir período como uma obrigação ou tipo de aviso recorrente, e competência como o mês a que se refere. O exemplo considera uma ocorrência de cada obrigação no mês. Para outras frequências, informar `events_per_month`; não chamar um orçamento de mensal sem considerar todas as ocorrências.

1. Ler a base atual e registrar a data da consulta.
2. Aplicar autorização geral e a autorização de cada período separadamente.
3. Validar e deduplicar telefones canônicos por período. Não deduplicar cobranças diferentes entre si. Contar testes autorizados, apresentações e mensagens extras separadamente.
4. Consultar tarifa vigente por país/categoria/moeda e eventual faixa de volume, descontos ou janela gratuita. Não converter centavos de dólar em centavos de real.
5. Registrar fonte e data da tarifa; se usar média histórica, rotular como estimativa e informar que a cobrança futura pode variar.
6. Separar os cenários: um envio por período; cenário provável apenas com taxa histórica real de reforço; e limite máximo de tentativas definido no fluxo.
7. Interpretar 3 tentativas como primeiro envio + 2 reforços, não primeiro envio + 3 reforços.
8. Somar mensagens de cada período. Não multiplicar todos os contatos por todas as obrigações sem conferir as flags.
9. Separar custo Meta, impostos, câmbio quando aplicável, margem do provedor, assinatura da plataforma e gestão da agência. Não apresentar custo Meta como preço total do serviço.
10. Mostrar ao cliente quantidade e valor antes da ativação. Não inventar taxas, mensalidades ou autorização financeira.

Fórmula por cenário: soma(contatos únicos autorizados do período × mensagens por contato no período × tarifa da categoria/país) + cobranças do provedor + impostos aplicáveis + custos fixos identificados.

Não assumir que mensagens não entregues serão cobradas. A quantidade máxima é uma previsão de orçamento, não uma fatura. Após o envio, reconciliar entregas e faturamento real.

## Calculadora

Executar `python3 scripts/calcular-custos.py < orçamento.json` a partir desta pasta de skill. Informar valores decimais como texto e tarifas documentadas. Cada período aceita `contacts` como quantidade já deduplicada ou lista de telefones E.164. A lista é deduplicada internamente sem ser exibida no resultado.

Exemplo genérico, sem relação com qualquer cliente e sem representar tarifa vigente:

```json
{
  "currency": "BRL",
  "tariff_source": "URL ou recibo consultado para esta simulação",
  "tariff_checked_at": "2026-12-10",
  "tax_rate": "0",
  "provider_monthly": "0",
  "provider_per_message": "0",
  "operation_monthly": "0",
  "periods": [
    {"name": "Lembrete A", "country": "BR", "contacts": 100, "attempts": 3, "category": "UTILITY", "unit_price": "0.035"},
    {"name": "Lembrete B", "country": "BR", "contacts": 80, "attempts": 3, "category": "UTILITY", "unit_price": "0.035"}
  ]
}
```

A calculadora aplica `tax_rate` ao subtotal variável (Meta + taxa por mensagem do provedor). Informar zero se a base tributária for desconhecida e calcular impostos separados; não adotar a proporção de uma fatura como lei tributária. Custos fixos são somados sem nova tributação automática. Só informar os fixos como zero quando confirmados, ou marcar a parcela como não incluída no orçamento entregue.

Para marketing, além de `allow_marketing: true`, fornecer `marketing_authorization` com a evidência da aprovação específica do cliente. A calculadora não envia mensagens nem concede autorização operacional.

Informar também `country` em cada período, usando o código do mercado da tarifa (por exemplo, BR). Separar o mesmo aviso em períodos de orçamento diferentes quando os destinatários tiverem países ou tarifas diferentes. A calculadora não consulta Meta, não conhece a tarifa atual e não verifica aprovação real; esses controles precisam ocorrer antes do envio.

Campos de custo ausentes aparecem em `excluded_components`. O total calculado cobre somente as parcelas conhecidas, nunca deve ser apresentado como preço final completo enquanto houver exclusões. Não arredondar a tarifa unitária para dois centavos antes da multiplicação; arredondar apenas os totais monetários.

## Cancelamento e erros

Antes de cancelar, inspecionar execuções em andamento, itens aguardando e filas do provedor. Informar se havia algo cancelável. Preservar histórico e autorizações, salvo pedido específico. Não apagar accepted ou IDs para forçar nova tentativa.

Se 131042 aparecer, ler também a descrição detalhada do evento. Verificar conta, financeiro e configuração de pagamento/crédito antes de afirmar que existe dívida. Um erro financeiro não informa por si só valor ou tarifa; consultar a cobrança real. Não executar pagamentos pelo cliente sem autorização aplicável.

Atualizar STATUS ENTREGA por webhook vinculado ao ID: sent, delivered, read ou failed, com código e descrição resumida. Não trocar o histórico de aceite inicial por uma afirmação de entrega.

Definir tentativa como uma solicitação efetivamente emitida ao provedor, com resultado ou estado incerto registrado. Ler a planilha, selecionar um cliente ou bloquear um modelo antes da chamada não consome tentativa de envio. Uma falha posterior ao aceite pertence à mesma tentativa. Reconciliar estado incerto antes de repetir.

Criar chave de idempotência estável por cliente/conta, telefone canônico, obrigação, competência e ordinal da tentativa. Reservar a chave de forma atômica antes da chamada e persistir resultado e ID do provedor. Reprocessar a mesma execução com a mesma chave, nunca com novo ordinal automático. Tratar concorrência e falha sem ID como estado incerto; consultar provedor/webhook antes de nova chamada. Não confiar apenas em uma leitura anterior da planilha para impedir duas execuções simultâneas.

Limpeza mensal deve remover apenas os registros visíveis autorizados. Manter o histórico de tentativas, IDs e competências necessário à deduplicação. Não reativar bloqueios gerais ou mudar flags sem regra expressa.

## Fontes para conferir em cada operação

- [Preços oficiais da Plataforma WhatsApp](https://whatsappbusiness.com/products/platform-pricing/)
- [Documentação oficial de preços](https://developers.facebook.com/docs/whatsapp/pricing/)
- [Categorias e modelos](https://developers.facebook.com/docs/whatsapp/updates-to-pricing/new-template-guidelines/)
- [Erros da API](https://developers.facebook.com/docs/whatsapp/cloud-api/support/error-codes/)

Conferir também a conta real no Gerenciador do WhatsApp, a fatura e as condições do provedor. Não tratar exemplos ou valores antigos desta skill como tabela de preços atual.
