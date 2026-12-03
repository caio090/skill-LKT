# Tutorial LKT | Pesquisa, estilo e edição de vídeo com IA

O fluxo reúne três operações que podem ser usadas juntas ou separadamente: pesquisa de Reels, guia visual com referências e edição local com Claude Code, HyperFrames e FFmpeg.

## 1. Preparar o ambiente
A edição local precisa acessar os arquivos do computador. No Claude Code, escolha ambiente Local. Uma sessão Cloud não enxerga automaticamente pastas locais.

Requisitos do HyperFrames: Node.js 22.19+, FFmpeg, Claude Code com acesso local e internet para instalação inicial. rea-video é opcional e exige Python 3.10+ e FFmpeg. yt-dlp é opcional para links individuais. Não instale Remotion por padrão.

~~~bash
node --version
ffmpeg -version
npx skills add heygen-com/hyperframes
npx hyperframes doctor
npx hyperframes skills update
~~~

No seletor, escolha Core Skills. Confirme a documentação oficial se os comandos mudarem. Use permissões Manual no primeiro uso. Aprove cada instalação e comando. Não use Bypass Permissions. Faça primeiro um teste curto.

## 2. Pastas do projeto
~~~text
Editor de Vídeo/
├── CLAUDE.md
├── estilo.md
├── Arquivo Bruto/
├── Referências/
└── Imagens/
~~~

Arquivo Bruto guarda gravações originais e nunca deve ser modificado. Referências guarda vídeos aprovados, análises, relatórios e transcrições. Imagens guarda logos, fotos, B-roll, fontes e músicas autorizadas. Saida é criada para MP4, SRT, lista de cortes e revisão.

~~~bash
mkdir -p "Editor de Vídeo/Arquivo Bruto" "Editor de Vídeo/Referências" "Editor de Vídeo/Imagens"
~~~

Crie CLAUDE.md na raiz com regras de proteção dos originais, destino dos arquivos, idioma, estilo aprovado e exigência de preview.

## 3. Pesquisa e estilo
Use pesquisa-reels-virais-lkt para descobrir referências. O ranking compara plays do Reel com a mediana recente do próprio criador. Antes de coleta paga com Apify, estime custo, defina teto e espere aprovação.

Aprove de 3 a 5 referências antes de baixar ou transcrever. Depois peça:

~~~text
Analise estas referências apenas para aprender a linguagem visual.
Não reutilize imagens, áudio, falas ou elementos proprietários.
Descreva paleta, tipografia, legendas, posição, ritmo dos cortes,
enquadramento, zoom, transições, trilha e efeitos. Crie estilo.md
com regras objetivas e cinco decisões para eu aprovar. Não edite ainda.
~~~

## 4. Primeira edição
Copie uma gravação para Arquivo Bruto. Nunca mova o único original nem o sobrescreva.

~~~text
Edite Arquivo Bruto/[NOME DO ARQUIVO] seguindo estilo.md aprovado.
Primeiro inspecione o vídeo e explique o plano.
Detecte pausas longas e monte uma lista de cortes para revisão.
Corte áudio e vídeo juntos para manter a sincronia.
Transcreva em português somente depois dos cortes.
Revise nomes próprios e números comigo antes das legendas.
Use apenas ativos autorizados da pasta Imagens.
Se não houver música licenciada, não adicione trilha.
Gere preview antes do render final.
Salve em Saida o MP4, o SRT e a lista de cortes.
Não altere Arquivo Bruto.
~~~

Detecção de silêncio é sugestão. Ouça os trechos e preserve pausas intencionais. Não remova silêncio somente do áudio de um vídeo.

## 5. Revisão e entrega
Exemplos: "Suba a legenda para não cobrir meu rosto", "Suavize o corte em 00:42", "Reduza a música durante a fala". Gere novo preview e só renderize a versão final após aprovação.

Saida deve conter MP4, SRT, lista de cortes com tempos e motivos, relatório de revisão e projeto editável quando aplicável. Não publique nem agende automaticamente.

## Ferramentas opcionais
rea-video pode gerar relatório e VIDEO.md para análise plano a plano. Instale apenas quando necessário e aprovado:

~~~text
Install https://github.com/JuneYaooo/rea-video, then break down this video: /caminho/para/video.mp4
~~~

yt-dlp pode baixar links individuais aprovados. Não contorne login, bloqueios ou limites. Rhubarb só é necessário para lip-sync de personagem 2D.

## Limitações
Apify pode gerar custos. A edição local precisa de acesso aos arquivos. O tutorial de referência não comprovou o fluxo completo de ponta a ponta nem compatibilidade integral com Windows; faça piloto curto. Não há garantia de alcance, tempo de render ou consumo de plano.
