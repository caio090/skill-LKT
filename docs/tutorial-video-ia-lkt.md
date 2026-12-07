# Tutorial LKT | Como preparar e editar vídeos com IA

Este tutorial combina os dois vídeos de referência e acrescenta o módulo Wan2.2: o primeiro vídeo ensina o ambiente local e a edição; o segundo mostra a operação de conteúdo, da pesquisa de Reels à aprovação e agenda; Wan2.2 entra para gerar takes com IA quando necessário.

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

## 7. Gerar takes com Wan2.2

Wan2.2 é um modelo de geração de vídeo, não um editor. O código oficial fica como submódulo em vendor/wan2.2; os pesos são downloads separados e não entram no Git.

Comece pelo TI2V-5B quando houver GPU compatível. O repositório oficial documenta geração de texto para vídeo e imagem para vídeo em 720p a 24 fps, com pelo menos 24 GB de VRAM. Os modelos A14B e S2V têm exemplos que exigem 80 GB de VRAM. Não presuma que o computador do cliente consegue executar o modelo.

Para obter o código no clone do LKT:

~~~bash
git submodule update --init vendor/wan2.2
cd vendor/wan2.2
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
~~~

O projeto declara Python 3.10+ e PyTorch 2.4.0+. Instale o PyTorch compatível com a GPU/CUDA antes da inferência. Se flash_attn falhar, instale os demais pacotes primeiro e tente-o por último. Não instale nem baixe pesos sem confirmar GPU, espaço e autorização.

Baixe os pesos TI2V-5B separadamente:

~~~bash
pip install "huggingface_hub[cli]"
huggingface-cli download Wan-AI/Wan2.2-TI2V-5B --local-dir ./Wan2.2-TI2V-5B
~~~

Exemplo oficial de geração:

~~~bash
python generate.py --task ti2v-5B --size 1280*704 --ckpt_dir ./Wan2.2-TI2V-5B --offload_model True --convert_model_dtype --t5_cpu --prompt "A cinematic product shot in a clean studio, warm directional lighting, slow camera push-in."
~~~

Para animar uma imagem, acrescente --image caminho/para/imagem.png. Use o prompt para descrever sujeito, ação, ambiente, composição, câmera, luz e continuidade. Gere takes curtos, compare variações e revise artefatos. Aplique logo, lettering, preço e informações de marca na pós-produção, não dependa do modelo para escrever esses elementos corretamente.

Wan2.2 também oferece Speech-to-Video e Animate. O primeiro combina imagem, áudio e prompt; o segundo anima ou substitui um personagem a partir de vídeo e imagem de referência. O Animate exige pré-processamento e modelos auxiliares. O guia oficial alerta que a máscara simplificada é voltada a vídeos de uma única pessoa e que diferenças de proporção corporal podem causar deformações. Use imagem, rosto, voz e vídeo somente com autorização adequada.

Salve os takes aprovados em Vídeo bruto/gerado-ia/ e encaminhe-os para edicao-video-ia-lkt. O modelo gera material de origem; a edição, trilha, legenda, motion e exportação continuam no fluxo normal.

Consulte docs/terceiros/VIDEO-TOOLS-ORIGEM.md e a skill wan-video-generation-lkt para os modelos, requisitos e limites completos.

## 8. Entrega e aprovação
Em Vídeos prontos, entregue MP4 final, SRT, roteiro-maquina.md, cortes.md com tempos e motivos, revisao.md com pendências e projeto editável quando aplicável.

Gere preview, revise áudio, cortes, legendas e sincronização. Só renderize a versão final depois da aprovação. Não publique nem agende automaticamente.
