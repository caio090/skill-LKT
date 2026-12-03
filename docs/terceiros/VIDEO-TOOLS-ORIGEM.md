# Ferramentas externas do fluxo audiovisual LKT

O LKT orienta a instalação das ferramentas oficiais. Não redistribui o código delas neste repositório.

| Ferramenta | Uso | Origem | Observação |
|---|---|---|---|
| HyperFrames | Composição, motion e render via HTML/CSS/JS | https://github.com/heygen-com/hyperframes | Node.js 22.19+ e FFmpeg |
| FFmpeg | Inspeção, cortes, áudio e exportação | https://ffmpeg.org/ | Licença da build varia conforme configuração |
| Whisper | Transcrição local e legendas | https://github.com/openai/whisper | MIT; requer FFmpeg |
| yt-dlp | Download de referências individuais autorizadas | https://github.com/yt-dlp/yt-dlp | Respeitar termos e direitos |
| rea-video | Desmontagem plano a plano, relatório e VIDEO.md | https://github.com/JuneYaooo/rea-video | Apache-2.0; Python 3.10+ e FFmpeg |
| Apify Instagram Reel Scraper | Coleta opcional de metadados públicos | https://apify.com/apify/instagram-reel-scraper | Serviço externo pago, não é requisito do tutorial |

## HyperFrames
Instale as skills oficiais na pasta do projeto:

~~~bash
npx skills add heygen-com/hyperframes
npx hyperframes doctor
npx hyperframes skills update
~~~

Escolha Core Skills no seletor. A documentação oficial indica Node.js 22.19+ e FFmpeg. HyperFrames cria composição e motion; não gera filmagens reais por si só.

## Whisper
A instalação oficial documentada é:

~~~bash
python -m pip install -U openai-whisper
~~~

O CLI usa FFmpeg para ler arquivos e pode transcrever em português e gerar SRT. Consulte a documentação oficial para opções e compatibilidade do sistema.

## rea-video
É ferramenta de análise, não renderizador. Gera relatório e VIDEO.md com análise por plano, incluindo câmera, iluminação, texto, edição e áudio. Use como complemento opcional, não como substituto de HyperFrames.

## Privacidade e direitos
Use links e vídeos autorizados. Não contorne login, bloqueios ou limites. Clonagem de voz exige autorização explícita. O LKT não apresenta ferramentas externas como autoria própria.
