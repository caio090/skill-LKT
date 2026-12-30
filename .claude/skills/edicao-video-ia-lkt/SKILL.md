---
name: edicao-video-ia-lkt
description: Prepara e executa edição de vídeos com IA usando Claude Desktop ou Claude Code local, HyperFrames, FFmpeg e Whisper, incluindo cortes, transcrição, legendas, áudio, motion, preview e exportação.
---

# Edição de vídeo com IA no LKT

Oriente uma edição local, revisável e reaproveitável. Preserve o original, edite uma cópia, mostre preview e entregue os arquivos de produção.

## Estrutura base do tutorial
O primeiro vídeo ensina a começar com três pastas principais:

~~~text
Editor de Vídeo/
├── CLAUDE.md
├── estilo.md
├── Vídeo bruto/
├── Referências/
└── Vídeos prontos/
~~~

- **Vídeo bruto:** gravações originais. Nunca modificar ou sobrescrever.
- **Referências:** vídeos aprovados para estudar estilo, ritmo e estrutura. Ativos adicionais podem ficar em subpasta.
- **Vídeos prontos:** roteiros aprovados, previews, SRT, relatórios e exports finais.

Não crie outras pastas principais sem necessidade. O usuário pode escolher outra estrutura, mas ensine primeiro este modelo de três pastas.

## Limite entre geração e edição
Se o pedido for criar cenas inéditas a partir de texto, imagem, áudio ou vídeo de referência, encaminhe para wan-video-generation-lkt. Esta skill cuida da edição e finalização dos materiais já gerados ou gravados.

## Ambiente e ferramentas
Use Claude Desktop ou Claude Code com acesso à pasta local. Escolha o computador local e abra a pasta raiz. Uma sessão Cloud não enxerga automaticamente as pastas locais.

Ferramentas mostradas no tutorial:
- **HyperFrames:** composição e motion em vídeo a partir de HTML, CSS, JavaScript e mídia. Não gera filmagens.
- **FFmpeg:** inspeciona, corta, junta, trata áudio e renderiza mídia.
- **Whisper:** transcreve fala localmente e pode gerar legendas.
- **yt-dlp:** baixa referências individuais quando o usuário tem autorização e o uso respeita os termos da plataforma.

HyperFrames requer Node.js 22.19+ e FFmpeg. Instale as skills oficiais no diretório do projeto:

~~~bash
npx skills add heygen-com/hyperframes
npx hyperframes doctor
npx hyperframes skills update
~~~

No seletor, escolha Core Skills. Confira a documentação oficial se os comandos mudarem. Não diga que a instalação passou sem executar o diagnóstico.

Para Whisper, a implementação oficial OpenAI documenta:

~~~bash
python -m pip install -U openai-whisper
whisper "Vídeo bruto/arquivo.mp4" --language Portuguese --model turbo --output_format srt
~~~

Whisper depende de FFmpeg. Se a instalação local não for compatível com o sistema, explique a limitação e escolha implementação local adequada, sem fingir que foi instalada.

yt-dlp é opcional. Instale apenas se houver necessidade real de obter referências autorizadas. Não contorne login, bloqueios ou limites.

rea-video é extensão opcional para desmontagem técnica plano a plano. Requer Python 3.10+ e FFmpeg; produz relatório e VIDEO.md, não renderiza o vídeo final. Use apenas quando a análise avançada for necessária e aprovada.

## Passo a passo
1. **Montar o ambiente:** abrir a pasta raiz local e conferir as três pastas.
2. **Instalar ferramentas:** HyperFrames, FFmpeg, Whisper e, se necessário, yt-dlp. Validar as instalações.
3. **Travar o estilo:** analisar de 3 a 5 referências aprovadas e criar estilo.md com paleta, tipografia, legenda, enquadramento, ritmo, cortes, zoom, transições, áudio e motion. Aprovar o guia antes de usá-lo como padrão.
4. **Gravar e editar:** copiar a gravação para Vídeo bruto, planejar cortes, transcrever, legendar, montar cenas e motion, gerar preview e revisar.

## Regras de edição
- Inspecione duração, resolução, fps, áudio e orientação.
- Faça cópia de trabalho; nunca modifique o original.
- Detecte pausas com FFmpeg, mas ouça antes de cortar. Preserve pausas intencionais.
- Corte áudio e vídeo juntos. Não remova silêncio apenas do áudio sem reconstruir a mesma linha do tempo na imagem.
- Transcreva depois dos cortes para manter SRT sincronizado.
- Revise nomes, números, marcas e termos técnicos.
- Use legendas curtas, legíveis e dentro das safe zones.
- Use gravação própria ou TTS licenciado. Clonagem de voz exige autorização explícita.
- Use música e efeitos autorizados.
- Use HyperFrames para títulos, cards e motion, seguindo estilo.md.
- Para Reels, Shorts e TikTok, use 9:16 e 1080x1920 quando solicitado e adequado. Não force formato vertical.

## Movimento
Antes de animar ou corrigir animação dura, leia [movimento natural e revisão quadro a quadro](references/movimento-e-revisao.md). Vale para personagem, produto, corrente, cabo e comparação de peças.

## Edição por linguagem natural
Aceite pedidos como "aumente o título do gancho", "suba a legenda para não cobrir meu rosto", "suavize o corte em 00:42" e "reduza a música durante a fala". Faça a alteração na cópia de trabalho, gere novo preview e aguarde aprovação.

## Entregáveis em Vídeos prontos
- video-final.mp4
- legendas.srt
- roteiro-maquina.md
- cortes.md com tempos e motivos
- revisao.md com pendências
- projeto editável, quando aplicável

Não publique nem agende sem autorização explícita.
