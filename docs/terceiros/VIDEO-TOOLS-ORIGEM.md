# Ferramentas externas do fluxo audiovisual LKT

O LKT orienta a instalação das ferramentas oficiais. O código Wan2.2 é referenciado por submódulo, sem cópia duplicada. Os pesos dos modelos são downloads separados e não são versionados neste repositório.

| Ferramenta | Uso | Origem | Observação |
|---|---|---|---|
| HyperFrames | Composição, motion e render via HTML/CSS/JS | https://github.com/heygen-com/hyperframes | Node.js 22.19+ e FFmpeg |
| FFmpeg | Inspeção, cortes, áudio e exportação | https://ffmpeg.org/ | Licença da build varia conforme configuração |
| Whisper | Transcrição local e legendas | https://github.com/openai/whisper | MIT; requer FFmpeg |
| yt-dlp | Download de referências individuais autorizadas | https://github.com/yt-dlp/yt-dlp | Respeitar termos e direitos |
| rea-video | Desmontagem plano a plano, relatório e VIDEO.md | https://github.com/JuneYaooo/rea-video | Apache-2.0; Python 3.10+ e FFmpeg |
| Apify Instagram Reel Scraper | Coleta opcional de metadados públicos | https://apify.com/apify/instagram-reel-scraper | Serviço externo pago, não é requisito do tutorial |
| Wan2.2 | Geração de vídeo por texto, imagem, áudio e animação de personagem | https://github.com/Wan-Video/Wan2.2 | Submódulo em vendor/wan2.2; código Apache-2.0; pesos separados |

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

## Wan2.2

O repositório oficial é acompanhado como submódulo, fixado no commit upstream 1ea34ff48f87168174e12956e200b1d908b1c5ff:

~~~bash
git submodule update --init vendor/wan2.2
cd vendor/wan2.2
~~~

O código declara Apache-2.0. As páginas oficiais dos checkpoints também indicam Apache-2.0, mas cada download deve ser conferido no respectivo model card. O submódulo não contém os pesos. O TI2V-5B oferece texto-para-vídeo e imagem-para-vídeo em 720p/24 fps e tem referência oficial de 24 GB de VRAM. T2V-A14B, I2V-A14B e S2V-14B têm exemplos oficiais que pedem 80 GB de VRAM. Animate-14B exige pré-processamento e modelos auxiliares.

Links dos pesos: TI2V-5B https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B, T2V-A14B https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B, I2V-A14B https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B, S2V-14B https://huggingface.co/Wan-AI/Wan2.2-S2V-14B, Animate-14B https://huggingface.co/Wan-AI/Wan2.2-Animate-14B.

Não baixe pesos ou instale dependências sem autorização e checagem de GPU, espaço e custo. Não commite checkpoints no Git.

## Privacidade e direitos
Use links e vídeos autorizados. Não contorne login, bloqueios ou limites. Clonagem de voz exige autorização explícita. O LKT não apresenta ferramentas externas como autoria própria.
