# Tutorial LKT | Como preparar e editar vídeos com IA

Este tutorial combina o que aparece nos dois vídeos de referência: o primeiro ensina o ambiente local e a edição; o segundo mostra a operação de conteúdo, da pesquisa de Reels à aprovação e agenda.

## 1. Montar o ambiente
Abra Claude Desktop ou Claude Code com acesso local. Escolha o computador local e abra a pasta raiz do projeto.

O tutorial usa três pastas principais:

~~~text
Editor de Vídeo/
├── CLAUDE.md
├── estilo.md
├── Vídeo bruto/
├── Referências/
└── Vídeos prontos/
~~~

- Vídeo bruto: gravações originais.
- Referências: vídeos aprovados para estudar linguagem visual e estrutura.
- Vídeos prontos: roteiros, previews, legendas, relatórios e exports.

Não altere os originais. Mantenha CLAUDE.md e estilo.md na raiz.

## 2. Instalar ferramentas
O primeiro vídeo mostra quatro ferramentas:

| Ferramenta | Função |
|---|---|
| HyperFrames | Composição, motion e renderização via HTML/CSS/JS |
| FFmpeg | Inspeção, cortes, junção e processamento de áudio/vídeo |
| Whisper | Transcrição local de fala e geração de legendas |
| yt-dlp | Obtenção de referências individuais autorizadas |

HyperFrames requer Node.js 22.19+ e FFmpeg. Instale o conjunto oficial de skills:

~~~bash
npx skills add heygen-com/hyperframes
npx hyperframes doctor
npx hyperframes skills update
~~~

Escolha Core Skills no seletor. Execute na pasta do projeto e consulte a documentação oficial se houver mudança.

Whisper oficial:

~~~bash
python -m pip install -U openai-whisper
whisper "Vídeo bruto/arquivo.mp4" --language Portuguese --model turbo --output_format srt
~~~

Whisper depende de FFmpeg. yt-dlp é opcional e só deve ser usado com links individuais autorizados e respeitando os termos da plataforma.

## 3. Travar o estilo
Separe de 3 a 5 referências aprovadas em Referências. Peça ao LKT para analisar paleta, tipografia, legendas, posição, ritmo, cortes, enquadramento, zoom, transições, trilha, efeitos, motion e safe zones.

O LKT cria estilo.md com regras objetivas. Aprove o guia antes de usá-lo como padrão de uma série. Não copie elementos proprietários dos criadores.

## 4. Gravar e editar
Copie uma gravação para Vídeo bruto. Peça ao LKT:

~~~text
Edite o vídeo da pasta Vídeo bruto seguindo o estilo.md aprovado.
Primeiro inspecione o arquivo e explique o plano.
Detecte pausas e monte uma lista de cortes para revisão.
Corte áudio e vídeo juntos para manter a sincronia.
Transcreva em português depois dos cortes.
Revise nomes e números antes de gerar as legendas.
Use somente materiais autorizados.
Gere um preview antes do render final.
Salve MP4, SRT, lista de cortes e revisão em Vídeos prontos.
Não altere o original.
~~~

Detecção de silêncio é sugestão, não ordem. Preserve pausas intencionais. Não remova silêncio somente do áudio.

## 5. Fluxo de conteúdo do segundo vídeo
A demonstração mostra uma operação de ContentOS:
1. Buscar Reels por nicho e criadores.
2. Selecionar uma referência.
3. Transcrever e desmontar o vídeo.
4. Escrever roteiro-maquina.md com GANCHO, ESTRUTURA, CORPO e CHAMADA.
5. Preparar voz, cenas/animação e legendas.
6. Criar variações para Reels de teste.
7. Revisar e aprovar.
8. Colocar na agenda e publicar com autorização.
9. Ler resultados e alimentar as próximas pautas.

A tela mostra exemplos de 3.700 vídeos, 625 criadores e 14 publicações. São números ilustrativos da demonstração, não dados reais do LKT. Também exibe um cartão com 12 regras para o gancho, mas o conteúdo não está legível; não invente essas regras.

A demonstração mostra voz clonada. No LKT, clonagem só pode ocorrer com autorização explícita da pessoa. Agenda e publicação só funcionam quando a integração está conectada e autorizada.

## 6. Desmontagem técnica opcional
rea-video analisa um vídeo plano a plano e gera relatório e VIDEO.md, separando o que é visto do que é inferido. Requer Python 3.10+ e FFmpeg. Instale quando a desmontagem técnica for necessária e aprovada:

~~~text
Install https://github.com/JuneYaooo/rea-video, then break down this video: /caminho/para/video.mp4
~~~

rea-video não renderiza o vídeo final. Use HyperFrames e FFmpeg para edição.

## 7. Entrega e aprovação
Em Vídeos prontos, entregue MP4 final, SRT, roteiro-maquina.md, cortes.md com tempos e motivos, revisao.md com pendências e projeto editável quando aplicável.

Gere preview, revise áudio, cortes, legendas e sincronização. Só renderize a versão final depois da aprovação. Não publique nem agende automaticamente.
