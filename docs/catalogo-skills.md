# Catálogo de skills

Lista de todas as skills ativas em `.claude/skills/`. Atualizar sempre que
uma skill for criada, migrada ou removida — ver regra de validação em
[`../CLAUDE.md`](../CLAUDE.md).

| Skill | Descrição | Módulo relacionado | Origem |
|---|---|---|---|
| `vidigal-png` | Processo visual V22 R12: briefing, integridade de ativos, pesquisa visual adaptativa 3x1, direção de arte, tipografia, Brand Scale Lock, Anti-Chat e Quality Control | `modules/conteudo` / design visual | Prompt consolidado Vidigal PNG V22 R12 fornecido pelo usuário |

| `promptificacao-programacao-lkt` | Prompts de programação numerados, contexto, execução, validação e relatório por evidências | `modules/operacional` | Padrão definido pelo usuário |
| `arquitetura-de-servicos-lkt` | Classifica serviços, nomes técnicos e fases; organiza escopo, preço, responsáveis, produção, cadência e handoff | `modules/operacional` / comercial / estratégia | Processo de classificação e entrega definido com a Lokat em 01/12/2026 |
| `automacao-whatsapp-lkt` | Verifica categorias Meta, bloqueia marketing sem autorização, calcula custo mensal por período e reconcilia entrega real | `modules/automacoes` | Regra operacional autorizada pela Lokat em 10/12/2026 |

| `trafego-pago-lkt` | Funil, orçamento, Meta Ads, Google Ads, criativos, tracking, CRM e remarketing | `modules/trafego-pago` | Padrão LKT |
| `garimpo-produtos-e-ofertas-lkt` | Pesquisa, oferta, entregáveis, landing, checkout e dossiê de produtos digitais | Produtos e ofertas | Padrão LKT |

## Skills obrigatórias em cadeia

Para páginas, sites, landing pages, dashboards, portais ou interfaces:

1. `pagina-e-site`
2. `design-front-end`
3. `texto-natural-pt-br`

Para qualquer texto voltado ao público final, aplicar `texto-natural-pt-br`
ao final do fluxo, independente da skill principal usada.
