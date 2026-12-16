---
name: design-front-end
description: Construir em código o layout aprovado de site ou landing page: tokens, componentes, responsivo, semântica, acessibilidade, desempenho, SEO técnico, formulário testado e publicação. Usar depois do mapa de seções e dos textos aprovados, ou para corrigir site existente.
---

# Design Front-end — LKT

Segunda skill da cadeia: `pagina-e-site` → `design-front-end` → `texto-natural-pt-br`.
Recebe o mapa de seções e os textos aprovados e transforma em página que abre, carrega rápido e funciona no celular.

## Quando usar

- Construir site, landing page, microsite ou portal a partir do conteúdo aprovado.
- Corrigir site existente: layout quebrado, lentidão, formulário que não envia, texto desatualizado.
- Publicar em domínio ou subdomínio.

## Entrada obrigatória

Mapa de seções aprovado, textos aprovados, identidade do cliente (logo em alta, cores com código, fontes, autorização de imagem), acessos de domínio e hospedagem, e quem aprova o preview.

Sem logo e sem texto aprovado não começa. Sem acesso de domínio, publique em endereço provisório e registre a pendência.

## Processo

1. **Base técnica.** Defina a pilha mais simples que resolve: HTML/CSS estático quando a página é só apresentação; framework quando há estado, formulário complexo ou conteúdo dinâmico. Não traga dependência sem motivo.
2. **Estrutura semântica.** Cabeçalho, navegação, `main`, seções com título, rodapé com contato e dados reais. `h1` único por página.
3. **Tokens.** Cores, espaçamento, tipografia e raio em variáveis no topo. Nenhum valor solto repetido pelo arquivo. A identidade é do cliente; o design system do OpenBot vale para o app do OpenBot, não para o site do cliente.
4. **Componentes.** Repita o padrão em vez de recriar seção. Cada componente responde a um bloco do mapa.
5. **Responsivo de verdade.** Construa para 360 px e amplie. Teste em larguras reais, não só no navegador do desktop reduzido.
6. **Acessibilidade.** Contraste legível, foco visível, `alt` descritivo, rótulo em campo de formulário, navegação por teclado, texto que não depende só de cor.
7. **Desempenho.** Imagem comprimida e no tamanho exibido, fonte com poucos pesos, sem script de terceiro que não tenha função. Meça antes de dizer que está rápido.
8. **SEO técnico.** `title` e `description` por página, Open Graph para compartilhamento, `lang`, URL limpa, `sitemap`/`robots` quando o site tiver mais de uma página.
9. **Formulário.** Teste com envio real e confirme o recebimento. Botão de WhatsApp com número correto e mensagem pré-preenchida quando fizer sentido.
10. **Revisão em dispositivo real.** Celular, tablet, desktop. Corrija antes de mostrar.
11. **Publicação.** Domínio, HTTPS, redirecionamento de `www` quando aplicável. Abra o link público e confirme que abre sem senha.
12. **Entrega.** Link, backup no repositório, o que ficou pendente e como atualizar.

## Regras

- Não publique sem ok explícito do Caio.
- Não invente texto para preencher espaço: se falta, deixe pendente e visível.
- Não use imagem de banco genérica no lugar da foto do cliente quando a página promete mostrar o trabalho dele.
- Não altere site de cliente sem pedido registrado.
- Não entregue com `lorem ipsum`, link quebrado, `href="#"` ou placeholder de imagem.
- Não diga "está no ar" sem abrir o link público.

## Saída

Link publicado (ou de preview), arquivos no repositório, checklist técnico conferido e lista do que falta. Texto alterado durante a construção volta por `texto-natural-pt-br` antes de publicar.

## Erros que quebram a entrega

- Layout pronto com conteúdo provisório no ar.
- Formulário que "deve funcionar" e nunca foi testado.
- Página bonita no desktop e ilegível no celular.
- Dependência pesada para resolver efeito simples.
- Publicação sem HTTPS ou com domínio errado.


## Regras visuais específicas para sites LKT

- A primeira dobra começa pelo h1, sem mini título, eyebrow, kicker, overline ou etiqueta acima da headline.
- Não use ícones genéricos como decoração, substituto de fotografia, ilustração ou identidade do cliente, nem para preencher cards. Prefira ativos reais e autorizados da marca. Se não houver ícone ou imagem que faça sentido, não coloque um.
- Ícone funcional só entra quando ajudar a reconhecer uma ação ou informação. Use um conjunto visual consistente, preserve acessibilidade e não dependa apenas do ícone para explicar a função.
- Não use blocos de ícones genéricos para simular personalização. A direção visual deve partir da identidade, do setor e do material real do cliente.
