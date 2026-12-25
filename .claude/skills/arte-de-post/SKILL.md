---
name: arte-de-post
description: >
  Cria arte única de venda para feed (tabela de preço, agenda aberta, combo,
  encomendas, pacote de sessões, promoção) no padrão LKT: a IA gera só a foto,
  sem nenhum texto, e a tipografia, os preços e o CTA são compostos em HTML e
  renderizados em PNG 1080x1350. Use quando pedirem "arte de tabela de preço",
  "post de agenda aberta", "arte de combo", "post de encomendas", "arte para o
  nicho X", ou quando uma arte gerada por IA sair com texto torto ou hierarquia
  estranha.
---

# arte-de-post — Arte de venda no padrão LKT

## Quando usar

Post único que precisa vender: preço, agenda, combo, encomenda, pacote,
promoção com data. Vale para cliente, projeto interno e exemplos de produto
(como as artes de nicho do Criador PNG).

## Quando não usar

- Carrossel educativo ou sequência de slides: `carrossel`.
- Peça com a identidade de um cliente que ainda não mandou logo e cores:
  pedir os arquivos antes (regra do padrão LKT, nunca recriar logo).
- Página ou interface: `pagina-e-site` → `design-front-end`.

## Entradas

- Nicho e tipo de post (ver "Layouts" abaixo).
- Dados reais ou fictícios marcados como fictícios: serviços, preços, dias,
  prazo, contato.
- Identidade do negócio, se houver (`_memoria/marca.md` ou a do cliente).
- Referências, se o usuário mandar.

## Dependências

- `_memoria/marca.md` e `_memoria/preferencias.md` (ou as do cliente).
- `knowledge/design/ARTE_DE_POST.md`: as regras e as fontes da pesquisa.
- Node com `playwright-core` (ou `playwright`) e Google Chrome, para
  renderizar. Se não houver, avisar e não instalar sem autorização.
- Gerador de imagem só para a foto (ElevenLabs, OpenAI ou foto real do
  cliente, que é sempre preferível). Geração custa crédito: informar o custo.

---

## O princípio

**A IA de imagem não escreve. Ela só fotografa.** Todo texto (título, preço,
CTA, rodapé) é HTML com fonte de verdade, kerning e alinhamento controlados.
Arte gerada inteira pela IA erra letra, desalinha preço e cria hierarquia
confusa: é isso que deixa a peça "com cara de chat".

## Regras de design (resumo; detalhe em knowledge/design/ARTE_DE_POST.md)

1. **Uma mensagem, um ponto de foco.** Quem olha entende em 2 segundos o que
   é (tabela, agenda, combo) e para quem.
2. **Hierarquia em 4 níveis, nesta ordem de leitura:** gancho/título →
   informação (preços, dias, itens) → CTA → rodapé. Cada nível com tamanho
   e peso claramente diferentes. Nada compete com o título.
3. **Duas fontes no máximo**: uma display (serifa editorial, condensada ou
   sans pesada) e uma de texto (Inter ou equivalente). Título com letras
   juntas (-0.02 a -0.04em); chamada pequena (eyebrow) em caixa alta e
   espaçada (0.24 a 0.32em). Esse contraste é a assinatura do padrão.
4. **Uma cor de destaque** sobre uma base neutra ou tom sobre tom. A cor de
   destaque vai no que vende: preço, CTA, palavra-chave.
5. **Preço:** número grande, algarismos tabulares, sem "R$" quando o
   contexto deixa claro que é preço, sem linha pontilhada. Em pílula
   (beleza, salão) ou coluna alinhada à direita com separador fino
   (barbearia, oficina). Descrição curta embaixo do item, em tamanho menor,
   só se ajudar a decidir.
6. **CTA único e concreto** ("Agende pelo WhatsApp", "Encomende pelo
   WhatsApp", "Garanta seu horário"), em pílula com ícone. Uma ação só.
7. **Rodapé discreto**: horário, prazo ou três palavras separadas por ponto,
   em caixa alta espaçada e cor apagada.
8. **Tamanho mínimo em 1080 px** (a arte é vista com ~320 px de largura no
   celular): corpo 26 px ou mais, preço 44 px ou mais, rodapé 18 px ou mais.
   Teste do selo: reduzir a 25% e conferir se título, preço e CTA continuam
   legíveis.
9. **Área segura:** 64 a 84 px de margem lateral. O perfil corta o feed em
   3:4, então nada importante encostado nas bordas.
10. **Respiro:** espaço vazio é intencional. Se sobrar buraco, aumentar a
    informação ou acrescentar um item real, nunca enfeite.
11. **Proibido:** emoji decorativo, corações 3D, brilhos, degradê arco-íris,
    sombra pesada em texto, mais de uma cor de destaque, "imperdível", texto
    em cima de rosto ou do produto.

## Layouts (modelos em `modelos/`)

| Layout | Arquivo | Para |
|---|---|---|
| TABELA-RETRATO | `tabela-retrato.html` | Profissional na foto + cartão com serviços e preço em pílula (manicure, trancista, estética) |
| TABELA-FOTO-TOPO | `tabela-foto-topo.html` | Foto do serviço em cima, lista com preço alinhado embaixo (barbearia, oficina, lava-jato) |
| AGENDA-ABERTA | `agenda-aberta.html` | Foto do ambiente, "AGENDA" espaçado + "ABERTA" enorme, dias com os lotados marcados |
| ENCOMENDA-TAMANHOS | `encomenda-tamanhos.html` | Produto tom sobre tom + 3 cartões de tamanho com preço + prazo (confeitaria, marmita) |
| COMBOS-CARTOES | `combos-cartoes.html` | 2 ou 3 cartões: nome do combo, itens, preço em pílula (salão, delivery) |
| PACOTE-SESSOES | `pacote-sessoes.html` | Foto do atendimento, número de sessões, o que inclui e quanto sai cada sessão |

Os modelos usam `fotos/<nome>.png`. Trocar textos, cores (variáveis no
`<style>`) e foto; manter a estrutura de hierarquia.

## Workflow

1. **Contexto:** ler marca e preferências. Sem marca, usar o padrão LKT
   (base neutra + uma cor de destaque coerente com o nicho).
2. **Referências:** se houver, salvar o original intacto em
   `arquivos/entrada/<projeto>-referencias/<nicho>/` e registrar o que é
   obrigatório e o que é sugestão. Extrair o padrão (composição, hierarquia,
   tipografia); nunca copiar nome, @, logo ou rosto.
3. **Texto primeiro:** escrever título, itens, preços, CTA e rodapé. Passar
   por `texto-natural-pt-br`. Itens curtos (até 3 palavras quando der).
4. **Foto:** usar foto real do cliente quando houver. Se for IA, prompt em
   inglês terminando com "Absolutely no text, no letters, no logos, no
   watermark" e dizendo onde fica o espaço livre para o texto (ex.: "left half
   empty for text", "bottom 40% dark and clean"). Uma geração por foto; não
   repetir chamada para "tentar de novo" sem avisar o custo.
5. **Compor:** copiar o modelo do layout, ajustar textos e cores, apontar a
   foto. Conferir as regras 1 a 11.
6. **Renderizar:** `node render.mjs arte.html` (gera `saida/arte.png`,
   1080x1350). Para web, converter para WebP 720x900 (qualidade ~85).
7. **Revisar com olhos de diretor de arte:** abrir o PNG, fazer o teste do
   selo, procurar texto quebrando linha, buraco, item colado na borda, cor
   brigando. Corrigir e renderizar de novo. Mostrar ao usuário antes de
   publicar.
8. **Guardar:** PNG final em `arquivos/biblioteca/<categoria>/`, fotos sem
   texto em `arquivos/biblioteca/<categoria>/fotos-sem-texto/`, HTML de
   trabalho em `arquivos/processados/`. Registrar em `arquivos/INDICE.md`.

## Saídas

- PNG 1080x1350 por arte (e WebP 720x900 quando for para site).
- HTML editável de cada arte.
- Legenda curta, se for para publicar (`carrossel` tem o formato).

## Regras

- Divisão de pastas: referência de terceiro fica em `entrada/` e nunca é
  publicada; arte nossa vai para `biblioteca/`.
- Exemplo de produto com negócio fictício: sem nome real, sem @, sem logo,
  sem rosto de pessoa real. Preços de exemplo marcados como fictícios na
  documentação.
- Não prometer resultado comercial na peça.
- A sigla LKT não aparece na arte.

## Critérios de qualidade

Leitura do título, do preço e do CTA no teste do selo; no máximo duas fontes
e uma cor de destaque; nenhum texto gerado pela IA de imagem; nenhum item
colado na borda; nenhum buraco sem função.

## Contrato de handoff

- Texto: `texto-natural-pt-br` antes de compor.
- Publicação: `aprovar-post`.
- Série de slides: `carrossel`.
