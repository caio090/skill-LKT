# Roteamento

Como uma solicitação é direcionada dentro do REC OS: módulo responsável,
skill(s) usada(s) e memória consultada.

| Tipo de pedido | Módulo | Skill(s) | Memória consultada |
|---|---|---|---|
| Classificação de serviço, proposta, escopo e orçamento | `modules/produtos-e-ofertas` + `modules/operacional` | `arquitetura-de-servicos-lkt` | produtos-e-servicos, processos, empresa, cliente, projeto |
| Cadência de produção, responsabilidades, aprovação e handoff | `modules/operacional` | `arquitetura-de-servicos-lkt` → skill executora específica | processos, equipe, cliente, projeto |
| Refresh, redesign, rebranding e aplicações de marca | `modules/posicionamento` / `modules/conteudo` | `arquitetura-de-servicos-lkt` → `vidigal-png` para execução visual | marca, preferencias, cliente, projeto |
| Diagnóstico de negócio/marca | `modules/diagnostico` | _a definir na migração_ | empresa, cliente, produtos-e-servicos |
| Briefing de projeto | `modules/briefing` | _a definir na migração_ | cliente, projeto |
| Plano estratégico | `modules/estrategia` | _a definir na migração_ | estrategia, metricas |
| Posicionamento e comunicação | `modules/posicionamento` | _a definir na migração_ | marca, cliente |
| Produtos, ofertas e modelo de negócio | `modules/produtos-e-ofertas` | _a definir na migração_ | produtos-e-servicos |
| Páginas, sites, landing pages, portais | `modules/paginas-e-sites` | `pagina-e-site` → `design-front-end` → `texto-natural-pt-br` | marca, cliente |
| Design gráfico, identidade, social media, arte, imagens, campanhas visuais e edição | `modules/conteudo` | `vidigal-png` | marca, preferencias, cliente, projeto | 
| Conteúdo, roteiros, campanhas, calendário | `modules/conteudo` | _a definir na migração_ | marca, preferencias, cliente |
| Tráfego pago | `modules/trafego-pago` | `trafego-pago-lkt` | metricas, cliente, projeto |
| Aquisição para produto digital próprio | `modules/trafego-pago` | `garimpo-produtos-e-ofertas-lkt` → `trafego-pago-lkt` | produtos-e-servicos, metricas, projeto |
| CRM, leads, vendas, atendimento | `modules/crm` | _a definir na migração_ | cliente |
| Financeiro (CAC, LTV, ROI, ROAS, margem) | `modules/financeiro` | _a definir na migração_ | metricas |
| Prompts de programação e relatórios de execução | `modules/operacional` | `promptificacao-programacao-lkt` | preferencias, cliente, projeto |
| Operação e processos internos | `modules/operacional` | _a definir na migração_ | processos, equipe |
| Automações e WhatsApp, categorias Meta, custos e entrega | `modules/automacoes` | `arquitetura-de-servicos-lkt` para orçamento → `automacao-whatsapp-lkt` | ferramentas, processos, cliente e projeto |
| Análise de dados e relatórios | `modules/dados-e-relatorios` | _a definir na migração_ | metricas |

As linhas "_a definir na migração_" serão preenchidas conforme skills forem
migradas de `lkt-plus/`/`MazyOS/` ou criadas do zero — ver
[`manifesto.md`](manifesto.md) e [`catalogo-skills.md`](catalogo-skills.md).
