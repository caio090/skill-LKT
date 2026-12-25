# Arte de post de venda: regras, padrão LKT e fontes

Base da skill `arte-de-post`. Última revisão: 24/12/2026. Recomendações
marcadas como "prática" vêm de consenso de mercado, não de estudo controlado.

## 1. Por que separar foto e texto

Gerador de imagem escreve mal: troca letra, desalinha coluna de preço,
inventa ícone e mistura muitas fontes. Isso é o que faz uma arte parecer
"feita no chat". No padrão LKT a IA entrega só a foto, sem texto, e a
tipografia é composta em HTML (fonte real, kerning, números tabulares,
alinhamento exato), renderizada em PNG.

## 2. Formato

- Feed: 4:5, 1080 x 1350 px. A grade do perfil mostra a imagem cortada em
  3:4, então o conteúdo importante fica longe das bordas (margem de 64 a 84
  px). [kodo, synaryverse]
- Stories: 9:16, 1080 x 1920, com 250 px livres em cima e embaixo.

## 3. Hierarquia

- Uma mensagem por peça, um ponto focal. [sprakdesign, designshifu]
- Ordem de leitura: gancho/título → informação → CTA → rodapé. [designshifu]
- Contraste de tamanho entre níveis: o título tem pelo menos 2,5x o corpo;
  o preço é o segundo maior elemento.
- Teste do selo: reduzir a arte a 25% e conferir se título, preço e CTA
  continuam legíveis. [sprakdesign]

## 4. Tipografia

- Duas famílias no máximo; evitar misturar muitos pesos e estilos na mesma
  peça. [infigraphyx]
- Assinatura LKT: título com letras juntas (-0.02 a -0.04em), eyebrow em
  caixa alta espaçada (0.24 a 0.32em). Esse contraste dá o ar editorial.
- Pares que funcionam: serifa editorial (Fraunces, Playfair, Cormorant) +
  Inter; condensada (Anton, Oswald) + Inter para nichos masculinos e
  automotivos.
- Tendência 2026/2027: tipografia como elemento principal; uma palavra ou
  frase curta carrega a peça e o resto fica simples. [Adobe 2027, Kittl]
- Tamanho mínimo em 1080 px: corpo 26, preço 44, rodapé 18.

## 5. Cor e contraste

- Base neutra ou tom sobre tom + uma cor de destaque no que vende.
- Contraste de texto de pelo menos 4,5:1 (WCAG AA). [kodo]
- Texto sobre foto: escurecer ou clarear só a área do texto com degradê,
  nunca a foto toda.

## 6. Preço

- Sem símbolo de moeda quando o contexto já mostra que é preço: em estudo
  da Cornell, cardápios sem "$" tiveram gasto maior (efeito "dor de pagar").
  [Kimes/Cornell, The Daily Meal]
- Sem linha pontilhada ligando item e preço: leva o olho direto para a
  coluna de preço e para o mais barato (prática). [Toast, Rotacloud]
- Em post de Instagram o preço precisa ser claro (o objetivo é responder
  "quanto é?"), então ele fica grande: em pílula ou coluna à direita com
  separador fino, algarismos tabulares.
- Combo e pacote: mostrar quanto sai cada unidade no pacote ajuda a decidir,
  desde que o valor avulso seja real.

## 7. Elementos

- CTA em pílula, verbo concreto e uma ação só.
- Rodapé: horário, prazo ou três palavras separadas por ponto.
- Proibido: emoji decorativo, corações 3D, brilho, degradê arco-íris,
  sombra em texto, "imperdível", texto sobre rosto ou produto.

## 8. Referências

Referência serve para extrair padrão (composição, hierarquia, tipo). O
original fica em `arquivos/entrada/` e nunca é publicado; nunca copiar nome,
@, logo ou rosto. A versão nossa vai para `arquivos/biblioteca/`.

## Fontes

- Sprak Design, Social Media Graphic Design Trends 2026: https://www.sprakdesign.com/designing-for-attention-social-media-graphic-design-tips-for-2026/
- Design Shifu, Instagram-Optimized Graphics 2026: https://www.designshifu.com/blog/instagram-optimized-graphics-what-works-in-2025
- Kodo, Instagram Post Design Guide 2026: https://usekodo.ai/guides/instagram-post-design-guide-2026
- Synaryverse, Social Media Graphic Design specs 2026: https://synaryverse.com/blogs/social-media-graphic-design-specs-best-practices/
- infiGraphyx, Instagram Post Design Tips 2026: https://www.infigraphyx.com/blog/instagram-post-design-tips-business
- Adobe Express, Design trends 2027: https://www.adobe.com/express/learn/blog/design-trends-2027
- Kittl, Graphic design trends 2026: https://www.kittl.com/blogs/graphic-design-trends-2026/
- Creative Bloq, graphic design trends 2026: https://www.creativebloq.com/design/graphic-design/texture-warmth-and-tactile-rebellion-the-big-graphic-design-trends-for-2026
- Kimes et al., Cornell, menu price format: https://ecommons.cornell.edu/bitstream/1813/72131/1/Kimes14_Menu_price.pdf
- The Daily Meal, menus sem cifrão: https://www.thedailymeal.com/1553213/clever-menu-trick-dollar-sign-prices
- Toast, psicologia do cardápio: https://pos.toasttab.com/blog/on-the-line/psychology-of-restaurant-menu-design-infographic
- Rotacloud, psicologia e design de cardápio: https://rotacloud.com/blog/psychology-and-design-supercharge-your-menu/
