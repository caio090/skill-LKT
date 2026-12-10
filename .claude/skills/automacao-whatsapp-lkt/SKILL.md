---
name: automacao-whatsapp-lkt
description: Planejar, configurar e auditar automações de WhatsApp, lembretes, templates Meta, n8n e planilhas. Usar antes de disparos, testes reais, troca de categoria, orçamento mensal, diagnóstico de entrega ou cancelamento de mensagens.
---

# Automação WhatsApp LKT

## Regras obrigatórias

- Usar UTILIDADE por padrão para lembretes legítimos de serviços, documentos e pagamentos existentes. Não disfarçar publicidade como utilidade.
- Bloquear MARKETING por padrão. Liberar somente para campanha expressamente pedida pelo cliente, com texto, público, período, quantidade e teto financeiro aprovados. Consentimento para lembretes não autoriza publicidade.
- Consultar a categoria real de cada template na Meta imediatamente antes do envio. Nome, intenção, texto aprovado e status APPROVED não comprovam categoria UTILITY.
- Bloquear modelo pendente, rejeitado, sem categoria ou com categoria diferente da autorizada. Não usar um modelo de marketing como alternativa automática.
- Preservar os textos já aprovados. Quando necessário, solicitar revisão de categoria ou criar um substituto utilitário equivalente, aguardando APPROVED + UTILITY antes de usá-lo. Não prometer aprovação nem reembolso retroativo.
- Calcular e mostrar o custo mensal antes de ativar produção ou ampliar público, mensagens, reforços ou categorias. Não anunciar uma tarifa fixa sem fonte, moeda, categoria, país e data.
- Separar execução iniciada, solicitação aceita, mensagem enviada, entregue, lida e falha. HTTP 200 ou accepted não significa entrega. Conferir o webhook pelo ID da mensagem.
- Não reenviar lote inteiro para resolver uma dúvida de entrega. Usar destinatários autorizados e deduplicação por telefone canônico, cobrança, competência e tentativa.
- Registrar aprovação do orçamento, inclusive para utilidade, com responsável, data, público, quantidade máxima, períodos e teto de custo. Permissão para receber lembrete não substitui autorização do gasto.
- Ao cancelar, interromper apenas os envios ainda pendentes do escopo pedido. Mensagens já entregues não podem ser desfeitas. Não declarar cancelamento sem conferir filas e execuções.

## Fluxo

1. Identificar cliente, provedor, conta, número remetente, workflow, planilha e responsável. Não trocar contas ou chaves por suposição.
2. Ler autorizações atuais e filtros reais do fluxo. Incluir contatos de teste na produção se essa for a regra expressamente definida, respeitando autorização geral, cobrança e deduplicação.
3. Conferir os textos e modelos de cada período, categoria real, idioma, variáveis, status e custo. Manter dias e calendário definidos pelo cliente.
4. Ler [Categorias, custos e entrega](referencias/categorias-custos-entrega.md). Preparar orçamento por período e cenário, incluindo o custo de testes e apresentações.
5. Usar [a calculadora](scripts/calcular-custos.py) para números auditáveis. Não copiar números de outro cliente ou confundir tentativas com reforços adicionais.
6. Confirmar que o cliente autorizou aquele público e custo. Para marketing, exigir autorização específica, mesmo que o contato permita avisos operacionais.
7. Testar seleção, deduplicação, limites, calendário, categorias e falhas com dados simulados antes do teste real autorizado.
8. Conferir entrega de um teste pelo webhook. Se houver falha financeira ou de conta, diagnosticar o retorno exato antes de pedir pagamento. Não inventar saldo ou causa.
9. Ativar somente o escopo autorizado e registrar IDs, categoria no momento do envio, tarifa/fonte, tentativa e estados posteriores de entrega.
10. Após o lote, reconciliar contatos únicos, aceitações, entregas, falhas e custo aproximado. Preservar o histórico de deduplicação ao limpar os registros visíveis da planilha.

## Saída para o cliente

Apresentar períodos, contatos únicos por período, mensagens no primeiro envio, máximo de tentativas totais, custo Meta, impostos estimados, provedor, gestão e total. Explicar o que é estimativa e o que já foi faturado. Não prometer que todos precisarão de reforço nem que toda tentativa será cobrada.

Manter informações específicas de clientes em memória privada própria. Não gravar telefones, saldos, documentos, chaves ou faturas de clientes na skill pública.

Tratar os números como orçamento potencial quando houver modelo ainda não liberado. Informar a quantidade atualmente apta ao envio separadamente.
