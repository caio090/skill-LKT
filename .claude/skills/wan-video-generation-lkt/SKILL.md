---
name: wan-video-generation-lkt
description: Gera takes e cenas com Wan2.2 a partir de texto, imagem, áudio ou vídeo de referência, orientando modelo, hardware, instalação, prompts, geração e handoff para edição.
---

# Geração de vídeo com Wan2.2

## Papel no ContentOS
Esta skill gera material audiovisual com o modelo Wan2.2. Ela não substitui edição, motion, legendagem ou finalização. O resultado é um take ou cena de origem, que segue para revisão e pós-produção em edicao-video-ia-lkt.

O código oficial fica referenciado como submódulo em vendor/wan2.2. Os pesos dos modelos são downloads separados e não ficam dentro do repositório LKT. A instalação desta skill pelo perfil audiovisual não instala Python, PyTorch, CUDA, dependências nem checkpoints.

## Escolha do modelo

| Modelo | Entrada e saída | Uso recomendado | Referência de hardware |
|---|---|---|---|
| Wan2.2-TI2V-5B | Texto para vídeo ou imagem para vídeo | Primeiro modelo para testar geração de takes | 24 GB de VRAM para a execução 720p documentada |
| Wan2.2-T2V-A14B | Texto para vídeo | Cena criada somente por prompt, 480p ou 720p | 80 GB de VRAM na execução de referência |
| Wan2.2-I2V-A14B | Imagem para vídeo | Dar movimento a uma imagem aprovada | 80 GB de VRAM na execução de referência |
| Wan2.2-S2V-14B | Imagem, áudio e prompt para vídeo | Cena guiada por fala ou música | 80 GB de VRAM na execução de referência |
| Wan2.2-Animate-14B | Vídeo de movimento e imagem de personagem | Animação ou substituição de personagem | Consulte a configuração e os modelos auxiliares; não presuma um mínimo |

**Comece pelo TI2V-5B.** O repositório oficial documenta 720p a 24 fps e execução em uma GPU com pelo menos 24 GB de VRAM, como RTX 4090. A configuração de 720p usa 1280*704 ou 704*1280, não 1280*720. Os modelos A14B e S2V têm exemplos de execução que pedem 80 GB de VRAM.

Não prometa execução local em notebook comum, CPU, Mac ou GPU sem CUDA compatível. O caminho oficial de inferência apresentado pelo repositório é voltado a PyTorch/CUDA. Se o equipamento não atender, proponha uma máquina remota ou serviço que disponibilize o modelo, com custo aprovado antes de iniciar.

## Antes de instalar ou baixar
1. Confirme que a pessoa quer gerar vídeo, não apenas editar uma gravação existente.
2. Defina objetivo do take, marca, formato, proporção, duração desejada, resolução e destino.
3. Verifique GPU, VRAM, espaço em disco, sistema operacional, Python e versão compatível de PyTorch/CUDA.
4. Mostre o tamanho estimado dos downloads, o espaço necessário e eventual custo de GPU remota.
5. Peça aprovação antes de instalar dependências, baixar checkpoints ou iniciar uma geração paga.
6. Mantenha o ambiente Python isolado. Não misture dependências do Wan2.2 com o ambiente do editor.
7. Não salve pesos, tokens, imagens privadas ou vídeos de clientes no Git.

## Instalação local
O submódulo é apenas o código-fonte:

~~~bash
git submodule update --init vendor/wan2.2
cd vendor/wan2.2
~~~

O projeto declara Python >=3.10 e PyTorch >=2.4.0. Crie um ambiente virtual e instale uma versão do PyTorch compatível com a GPU e o CUDA disponíveis. Depois, siga as dependências oficiais:

~~~bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
~~~

Se a instalação de flash_attn falhar, o README oficial orienta instalar primeiro os outros pacotes e tentar flash_attn por último. Não invente uma combinação de CUDA, PyTorch ou wheels: consulte a compatibilidade atual do ambiente.

Para Speech-to-Video com síntese de fala via CosyVoice, o repositório pede também:

~~~bash
pip install -r requirements_s2v.txt
~~~

A instalação é específica do ambiente e pode ser pesada. Execute o diagnóstico antes de iniciar inferência.

## Baixar os pesos
Os checkpoints são publicados separadamente no Hugging Face e ModelScope. Para começar pelo TI2V-5B, o repositório documenta:

~~~bash
pip install "huggingface_hub[cli]"
huggingface-cli download Wan-AI/Wan2.2-TI2V-5B --local-dir ./Wan2.2-TI2V-5B
~~~

Mantenha os pesos fora do repositório LKT e fora da pasta de entregáveis do cliente. Não faça download sem confirmar armazenamento e autorização.

## Primeira geração: texto para vídeo
Exemplo oficial do TI2V-5B:

~~~bash
python generate.py \
  --task ti2v-5B \
  --size 1280*704 \
  --ckpt_dir ./Wan2.2-TI2V-5B \
  --offload_model True \
  --convert_model_dtype \
  --t5_cpu \
  --prompt "A cinematic product shot of a handcrafted leather bag rotating slowly on a clean studio pedestal, warm directional lighting, controlled camera movement."
~~~

Para animar uma imagem aprovada, use o mesmo modelo e acrescente --image caminho/para/imagem.png. A presença de --image muda a tarefa para Image-to-Video.

Comece com um take curto e uma intenção visual clara. Não tente gerar o comercial inteiro em um único prompt.

## Construção do prompt
Descreva a cena em linguagem visual concreta:
- **Sujeito:** o que aparece e quais características precisam permanecer.
- **Ação:** o que acontece durante o take, com movimento simples e legível.
- **Ambiente:** local, fundo, época, objetos e atmosfera.
- **Composição:** plano aberto, médio ou detalhe; posição do sujeito e espaço negativo.
- **Câmera:** movimento desejado, como aproximação lenta, travelling ou câmera fixa.
- **Luz e cor:** direção, contraste, temperatura e paleta coerente com estilo.md.
- **Continuidade:** o que não deve mudar entre o início e o fim do take.

Escreva o prompt principal em inglês quando isso ajudar a consistência do modelo, mas mantenha a intenção e a aprovação em português. Não prometa que o modelo obedecerá perfeitamente a texto, logotipos, mãos, embalagens ou detalhes de marca. Prefira aplicar logo, lettering, preço e informação comercial na pós-produção com HyperFrames.

Gere variações controladas, alterando uma variável por vez. Registre prompt, modelo, checkpoint, resolução, seed quando aplicável e observações de qualidade.

## Speech-to-Video
Wan2.2-S2V-14B combina imagem de referência, áudio e prompt. O comprimento gerado pode acompanhar o áudio de entrada. O fluxo também aceita vídeo de pose para orientar o movimento.

Use somente áudio próprio ou autorizado. Clonagem, reprodução de voz ou imitação identificável exige consentimento explícito. Não use voz de cliente, artista ou pessoa pública sem autorização.

## Animação e substituição de personagem
Wan2.2-Animate-14B possui dois modos:
- **Animation:** uma imagem de personagem recebe o movimento do vídeo de referência.
- **Replacement:** o personagem do vídeo de referência é substituído pela imagem fornecida.

O pré-processamento usa modelos auxiliares. A detecção de pose é necessária; extração de máscara e edição de imagem podem ser usadas conforme o modo. O guia oficial descreve arquivos como YOLOv10, VitPose, SAM2 e FLUX.1-Kontext-dev.

Cuidados do guia oficial:
- Em Animation, o retargeting de pose pode ajudar quando as proporções dos personagens são diferentes. Confira os arquivos intermediários.
- Em Replacement, diferenças grandes de proporção podem gerar deformações.
- A extração de máscara simplificada é indicada para vídeos com uma única pessoa. Não presuma que funciona em cenas com várias pessoas.
- Confira todo o pré-processamento antes da geração final.

Use somente imagem, vídeo, rosto e movimento com direitos e autorização adequados. Não produza substituições enganosas ou que façam alguém parecer ter realizado uma ação sem consentimento.

## Fluxo de produção LKT
1. O briefing e o roteiro definem a função do take.
2. storyboard e lista-de-planos especificam o enquadramento e a ação.
3. wan-video-generation-lkt seleciona o modelo e prepara o prompt.
4. Gere opções e revise movimento, anatomia, continuidade, identidade visual, artefatos e direitos.
5. Salve os takes aprovados em Vídeo bruto/gerado-ia/, mantendo as três pastas principais do editor.
6. Encaminhe os takes para edicao-video-ia-lkt: cortes, montagem, legendas, trilha, áudio, motion e exportação.
7. Salve previews, arquivos de projeto e entregáveis aprovados em Vídeos prontos/.

## Entrega mínima
- Prompt utilizado.
- Modelo e checkpoint.
- Resolução, proporção, fps e seed quando disponível.
- Take gerado e variações aprovadas.
- Observações sobre artefatos, limitações e correções necessárias.
- Status de aprovação e próximo passo de edição.

Nunca declare uma instalação ou geração como concluída sem executar e verificar o processo. Não publique nem envie o resultado ao cliente sem aprovação humana.

## Referências oficiais
- Código: https://github.com/Wan-Video/Wan2.2
- Guia de pré-processamento Animate: https://github.com/Wan-Video/Wan2.2/blob/main/wan/modules/animate/preprocess/UserGuider.md
- TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- S2V-14B: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B
- Animate-14B: https://huggingface.co/Wan-AI/Wan2.2-Animate-14B
