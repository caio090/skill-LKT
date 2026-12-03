---
name: edicao-video-ia-lkt
description: Prepara e executa edição de vídeos com IA usando Claude Code local, HyperFrames e FFmpeg, incluindo corte de pausas, legendas, áudio, motion, preview e exportação. Use para editar vídeos gravados, montar um editor local ou corrigir uma edição existente.
---

# Edição de vídeo com IA no LKT

Oriente edição local, revisável e reaproveitável. Preserve o original, edite uma cópia, mostre preview e entregue os arquivos de produção.

HyperFrames renderiza vídeo a partir de HTML, CSS, JavaScript e mídia. Não gera filmagens por IA. FFmpeg trata áudio, vídeo, cortes e exportações.

## Pré-requisitos e segurança
- Claude Code em ambiente Local para acessar pastas do computador. Cloud não enxerga automaticamente arquivos locais.
- Node.js 22.19+ e FFmpeg.
- Permissão Manual no primeiro uso. Explique instalações e peça aprovação.
- Nunca use Bypass Permissions em máquina de trabalho.
- Nunca apague ou sobrescreva Arquivo Bruto.
- Não instale ferramenta sem explicar o que será instalado.

Opcionais: yt-dlp para links individuais aprovados; Python 3.10+ para rea-video; Apify para metadados com autorização e teto de custo. Não instale Remotion por padrão.

## Estrutura
~~~text
Editor de Vídeo/
├── CLAUDE.md
├── estilo.md
├── Arquivo Bruto/
├── Referências/
└── Imagens/
~~~

Arquivo Bruto contém gravações originais. Referências contém vídeos aprovados, análises e transcrições. Imagens contém logos, fotos, B-roll, fontes e músicas licenciadas. Crie Saida para MP4, SRT, lista de cortes e revisão.

## Instalação
Confira:

~~~bash
node --version
ffmpeg -version
~~~

Se Node estiver abaixo de 22.19, explique a atualização e aguarde aprovação.

Instale as skills oficiais do HyperFrames no projeto:

~~~bash
npx skills add heygen-com/hyperframes
npx hyperframes doctor
npx hyperframes skills update
~~~

Escolha Core Skills no seletor. Confirme a documentação oficial se o comando mudar. Não diga que a instalação passou sem executar o diagnóstico.

## Ordem de edição
1. Inspecione duração, resolução, fps, áudio e orientação. Faça cópia de trabalho.
2. Use FFmpeg para detectar silêncios e montar lista de cortes. Valores como -30 dB e pausas de 0,5 a 0,8 s são pontos de partida. Ouça antes de cortar e preserve pausas intencionais.
3. Corte áudio e vídeo juntos. Não remova silêncio apenas do áudio sem reconstruir a mesma linha de tempo na imagem.
4. Transcreva depois dos cortes para manter SRT sincronizado. Revise nomes, números e termos técnicos.
5. Legende em blocos curtos, destaque palavras quando ajudar e respeite safe zones. Entregue SRT separado quando aplicável.
6. Use gravação própria ou TTS licenciado. Clonagem de voz exige autorização explícita. Use somente música e efeitos autorizados.
7. Use HyperFrames para títulos, cards e motion, seguindo estilo.md. Use animation-principles, motion-art-direction, motion-design-craft, audio-mixing, voiceover-tts, beat-sync-editing e captions-subtitles conforme necessário.
8. Para Reels, Shorts e TikTok, use 9:16 e 1080x1920 quando solicitado e adequado. Não force formato vertical.
9. Gere preview, rode check técnico e revise início, meio, fim, áudio, cortes, legendas e sincronização. Peça aprovação antes do render final ou publicação.

## Entregáveis em Saida
- video-final.mp4
- legendas.srt
- cortes.md com tempos e motivos
- revisao.md com pendências
- projeto editável, quando aplicável

Aceite correções como "suba a legenda", "suavize o corte em 00:42" e "reduza a música durante a fala". Mostre novo preview. Atualize estilo.md apenas se a correção virar regra permanente.

Faça teste com vídeo curto antes de lote ou vídeo longo. Não prometa tempo de render ou consumo de plano sem medição. Não publique nem agende sem autorização. Se não houver acesso local, peça upload ou integração autorizada.
