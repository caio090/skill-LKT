---
name: garimpo-produtos-e-ofertas-lkt
description: Garimpo e estruturação de produtos e ofertas digitais low ticket da Lokat. Usar para pesquisar concorrentes na Biblioteca de Anúncios da Meta, identificar sinais de escala, analisar preço e esteira, validar hipóteses e estruturar produtos próprios.
---

# Produtos e Ofertas LKT | Garimpo e Estruturação Low Ticket

## Escopo e integração
Complementa a área de produtos e ofertas do REC OS, sem substituir a arquitetura de serviços LKT. Consultar a memória de empresa, estratégia, preferências, produtos e serviços e contexto do projeto antes de executar. Para escopo comercial, preço interno, responsabilidades e handoff, carregar arquitetura-de-servicos-lkt. Encaminhar a execução visual, páginas e tráfego às skills correspondentes quando disponíveis. Não confundir preço observado no concorrente com preço aprovado pela Lokat.

## Parâmetros padrão
Brasil, anúncios ativos, todos os tipos, produtos de R$7 a R$97, 40 ofertas qualificadas, longevidade mínima da oferta de 90 dias e anúncio individual de 30 dias. Nichos: educação infantil, professores, finanças, nutrição, confeitaria, organização, fé, concursos, maternidade, marketing e pequenos negócios. Tipos: planilhas, kits, atividades, guias, e-books, packs, templates, checklists, cardápios, apostilas, mapas mentais, calendários, planners e ferramentas. Permitir ajustes por projeto. Saída: garimpo_lowticket_AAAA-MM-DD/.

## Fase 0 | Ambiente
Verificar terminal, Python, Node, navegador autorizado (Obscura se disponível), yt-dlp, ffmpeg, faster-whisper e OCR em português. Instalar somente de fontes oficiais se o ambiente e permissões permitirem. Testar acesso público à Meta deslogado. Criar pastas criativos, transcricoes, prints, checkouts, landing e dados. Registrar versões, dependências faltantes e erros. Não contornar bloqueios, CAPTCHA, autenticação ou restrições de acesso; parar a coleta afetada e informar. Nunca comprar, preencher checkout, usar conta pessoal ou conta de anúncios. Não alegar acesso ou instalação sem teste.

## Fase 1 | Busca
Biblioteca de Anúncios da Meta: ativos, BR, todos. Não filtrar data na primeira passada.
- Frente A: combinar tipos de produto com “planilha R$”, “kit atividades R$”, “apenas R$ 27”, “por apenas R$ 37”, “R$ 19,90”, “R$ 47”, “acesso imediato”, “baixe agora”, “receba no e-mail”, “pague uma vez”, “acesso vitalício”, “mais de 100 atividades”, “imprimível”, “pronto para imprimir”, “editável”, “PDF”.
- Frente B: buscar menções e destinos Hotmart, Kiwify, Eduzz, Ticto, Cakto, PerfectPay, Greenn, Lastlink, Monetizze, Braip e pay.
- Frente C: páginas concorrentes conhecidas pelo projeto.
Respeitar limites do serviço; pausas de 3–8 segundos e teto indicativo de 200 anúncios por sessão, sem usar pausas para contornar controles. Registrar buscas, vistos e bloqueios.

## Fase 2 | Extração
Por anúncio: ID, página e link, total de anúncios ativos da página, início, dias ativos na data de coleta, quantidade de anúncios que usam o criativo, plataformas, formato, texto principal, título, descrição, CTA, URL final e domínio. Capturar preço anunciado, âncora, parcelas, urgência e preços visíveis em imagens ou vídeo quando disponíveis. Salvar print do card em prints/{id}.png quando permitido. Registrar fonte e data de observação; N/D para campos indisponíveis.

## Fase 3 | Agrupar e qualificar
Agrupar por URL final normalizada sem parâmetros de rastreamento (preservar parâmetros que identificam a oferta); alternativamente nome + preço + produtor com evidência de correspondência. Não agrupar produtos distintos pelo domínio do checkout. Calcular dias do anúncio ativo mais antigo, criativos distintos ativos, páginas anunciantes, formatos. Excluir ofertas abaixo de 90 dias, exceto mais de 15 criativos ativos: classificar ESCALANDO AGORA, como exceção preliminar. Marcar anúncios individuais abaixo de 30 dias; não descartar a oferta antiga por ter criativos novos. Evitar dupla contagem. Anunciantes múltiplos podem indicar afiliados, PLR ou coprodução, mas não comprovam isso nem vendas.

## Fase 4 | Checkout e esteira
Abrir landing e checkout públicos apenas para leitura. Salvar HTML e print integral quando permitido. Registrar headline, promessa, formato (curta, VSL, quiz, longa, direto ao checkout), mockups, demonstração, depoimentos, garantia, bônus e entregáveis. Registrar plataforma, produtor, preço final, parcelas, Pix/cartão/boleto, bumps (nome, preço, promessa), cupom, timer e escassez. Upsell/downsell somente se visíveis sem compra. Não simular compra nem preencher dados. Ticket médio estimado = preço + soma(bumps × 30%) + soma(upsells × 10%); taxas editáveis, sem inferir valores ausentes. Separar receita bruta, custos e margem; não confundir estimativa com ticket real.

## Fase 5 | Score de sinais de escala (0–100)
- Longevidade (30): 90–179 dias = 15; 180–364 = 22; 365+ = 30; abaixo de 90 = 0.
- Criativos ativos (25): 1–3 = 5; 4–10 = 15; 11–30 = 20; acima de 30 = 25.
- Anunciantes (15): 1 = 0; 2–3 = 10; 4+ = 15.
- Duplicação (10): regra operacional provisória, 2 pontos por repetição adicional do criativo mais duplicado, teto 10.
- Esteira (10): bump +5; upsell +5.
- Preço e âncora visíveis (5): ambos presentes.
- FB e IG (5): ambos observados.
Campos desconhecidos ficam N/D e não recebem pontos confirmados; indicar cobertura e score parcial, sem tratar ausência de evidência como ausência do recurso. Longevidade e volume são sinais indiretos, não prova de faturamento, lucro, CPA ou ROAS.

## Fase 6 | Criativos
Top 25 ofertas, até 5 criativos por oferta. Quando permitido, baixar mídia pública em resolução disponível em criativos/{oferta}/{id}.*; transcrever em português com faster-whisper em transcricoes/. Extrair frames 0–3s e ler texto com OCR se necessário. Nas imagens, descrever mockups, folhas, planilhas, antes/depois, depoimentos e pessoas usando o produto. Se download não for autorizado ou possível, guardar link e observações verificáveis. Não reutilizar mídia de terceiros em produtos próprios.

## Fase 7 | Desmonte e estruturação própria
Por oferta: produto, formato, quantidade, público e situação de uso, promessa e resultado de curto prazo, papel do preço e comparação, gancho 0–3s (fala, texto, cena, tipo), demonstração, objeções, sequência do anúncio, adequação da esteira, hipótese de escala em duas linhas e adaptação original ao nicho Lokat.
Para cada ideia própria: problema, público, proposta de valor, entregáveis e formato, preço sugerido, justificativa, custo e margem quando conhecidos, bump, upsell, diferenciação, três ganchos e roteiro original de 20–30s. Definir MVP, critérios de validação, canal, verba de teste se autorizada, indicadores (CTR, conversão, CPA, ticket, margem) e decisão de manter, revisar ou abandonar. Separar pesquisa, hipótese, protótipo, validação e aprovação comercial. Não copiar conteúdo, design ou texto literal. Não publicar ou contratar sem autorização aplicável.

## Fase 8 | Entregáveis
1. dados/ofertas.xlsx: Ofertas (uma linha por oferta, score e evidência), Anúncios (ligados à oferta), Esteira (premissas editáveis), Preços (distribuição por nicho).
2. relatorio.md: top 10 com prints, anúncio, checkout, preço, esteira, score e desmonte; mapa R$9–19, R$27, R$37, R$47, R$97; cinco ganchos, três estruturas, três demonstrações recorrentes; nichos com sinais de demanda e espaço competitivo; dez ideias próprias completas.
3. Swipe file por oferta: links, criativos e transcrições permitidos, prints e desmonte; uso interno de pesquisa.
4. Log: buscas, vistos, qualificados, excluídos, bloqueios e limitações.
5. Resumo final de dez linhas: três ofertas com maiores sinais observados, três oportunidades próprias e primeiro teste recomendado. Se evidência insuficiente, indicar explicitamente e entregar parcial.

## Critérios de conclusão
Não inventar dados nem completar metas com ofertas não qualificadas. Registrar data, fonte, cobertura e denominador das frequências. Informar dependências faltantes e o que não foi testado. Manter pesquisa de cada projeto separada da memória geral; registrar decisões aprovadas conforme regras do REC OS. A skill é um procedimento reutilizável, não uma promessa de acesso automático à Meta.
