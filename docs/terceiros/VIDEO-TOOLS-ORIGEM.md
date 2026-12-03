# Ferramentas externas do fluxo audiovisual LKT

O código destas ferramentas não foi copiado para este repositório.

| Ferramenta | Uso | Origem | Licença / condição |
|---|---|---|---|
| HyperFrames | Render HTML/CSS/JS e mídia, preview e CLI | https://github.com/heygen-com/hyperframes | Apache-2.0 no repositório oficial |
| rea-video | Análise plano a plano, VIDEO.md e relatório | https://github.com/JuneYaooo/rea-video | Apache-2.0 no repositório oficial |
| FFmpeg | Inspeção, corte, áudio e exportação | https://ffmpeg.org/ | Ferramenta externa; confira licença da build |
| yt-dlp | Download de links individuais aprovados | https://github.com/yt-dlp/yt-dlp | Ferramenta externa; respeite termos da plataforma |
| Apify Instagram Reel Scraper | Metadados públicos para pesquisa | https://apify.com/apify/instagram-reel-scraper | Serviço externo pago, sujeito a termos e custos |

## HyperFrames
A skill LKT não redistribui o código nem o pacote oficial de skills do HyperFrames. Orienta o projeto consumidor a instalar a versão oficial:

~~~bash
npx skills add heygen-com/hyperframes
npx hyperframes doctor
npx hyperframes skills update
~~~

Escolha Core Skills no instalador e confirme os requisitos atuais na documentação oficial.

## rea-video
É ferramenta de análise, não renderizador. Pode ser instalada como CLI ou plugin do Claude Code. Instale ou execute apenas quando o usuário pedir análise plano a plano e aprovar os comandos.

## Apify e privacidade
Antes de coletar, confira preços e add-ons, defina limite máximo, use token em variável de ambiente, colete somente metadados necessários, respeite termos e LGPD e aprove referências antes de baixar vídeos.

## Não instaladas por padrão
Remotion não faz parte do fluxo padrão porque HyperFrames cobre a necessidade principal de render. Rhubarb Lip Sync é opcional para personagem 2D.

O LKT não apresenta ferramentas externas como autoria própria. A instalação é feita da fonte oficial, com aprovação do usuário.
