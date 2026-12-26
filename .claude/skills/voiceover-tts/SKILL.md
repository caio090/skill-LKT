---
name: voiceover-tts
description: >
  Prepara áudio falado, narração, voz, locução, diálogo e dublagem com perfil de voz e Audio Tags, inclusive fora do ElevenLabs. Use para gravação humana, TTS, voiceover, timing, pronunciation, cleanup, loudness and voice cloning guidance.
---

# Voiceover and TTS

Use a voz escolhida para marcar os tempos do vídeo. Só produza a gravação quando solicitada.

## Perfil de voz e Audio Tags

Aplique por padrão em todo roteiro com fala, inclusive em CONTEÚDO MEU, e em pedidos isolados de áudio falado, locução, dublagem, diálogo ou gravação. Respeite pedidos de apenas texto limpo ou apenas áudio. Não crie voz em peça sem fala, trilha ou efeito isolado.

1. **Perfil de voz.** Descreva em poucas linhas quem fala, com quem e em qual situação. Defina personalidade, proximidade, sotaque, vocabulário, gírias e ritmo por personagem. Respeite a voz escolhida para o projeto. Não force regionalismos nem transfira o locutor de uma marca para outra.
2. **Direção de interpretação.** Identifique a intenção em cada virada. Por exemplo, comece como quem reconhece o esforço de alguém. Baixe a energia diante do silêncio, deixe a pergunta soar como pensamento do dono e retome a conversa com uma solução concreta. Termine com um convite leve.
3. **Narração completa.** Entregue um bloco copiável por voz, na ordem da gravação. Inclua somente as falas e as Audio Tags em inglês entre colchetes imediatamente antes do trecho afetado. Uma tag pode conduzir várias frases. Marque mudanças reais de intenção, ritmo ou pausa. Deixe títulos, personagens, tempos, câmera, textos de tela, música e efeitos fora do bloco. Em diálogo, indique a ordem das entradas por fora.
4. **Copy aprovada.** Ao marcar, trocar a voz ou preparar a gravação, preserve palavras, pontuação, ordem, nomes, preços e chamada final. Só altere o trecho solicitado. Confira a fala sem as tags contra o original, descontando apenas espaços de formatação. Sugira cortes e alternativas separadamente, inclusive se o texto passar do tempo.

Exemplo de interpretação de um trecho, sem substituir a narração integral da entrega.

```text
[conversational] Você preparou o produto, fez o post, colocou o preço…
[disappointed] Mas o pedido não veio.
[thoughtful] E aí bate aquela pergunta:
[confused] Fiz tudo… por que não vendeu?
[serious] Às vezes, a pessoa até viu.
[explaining] Só não achou onde pedir.
```

## Preparação por destino

- **ElevenLabs.** Confirme que o modelo disponível interpreta Audio Tags, como Eleven v3. Envie a versão marcada ao modelo compatível. Evite SSML nesse modo. Use [short pause] ou pontuação natural onde couber. Tags são orientações e o efeito varia por voz.
- **Gravação humana.** Mantenha a versão marcada para direção. Traduza a intenção de cada virada em instruções curtas em português e entregue a cópia limpa para o teleprompter. Ninguém lê os colchetes em voz alta.
- **Outros sintetizadores.** Se o suporte for ausente ou incerto, use apenas a fala limpa na síntese. Guarde as tags como direção e passe as intenções aos controles disponíveis.
- **Geração.** Só gere áudio quando solicitado. Se a geração já foi autorizada e a voz definida, siga direto. Prefira uma tomada contínua para monólogo curto. Ofereça reprodução na conversa quando disponível. Para ouvir de novo, use a tomada existente.
- **Motion e legenda.** Use a fala limpa nas legendas. Meça a tomada escolhida e ajuste os cortes às palavras, pausas e reações reais. Antes da gravação, sinalize que os tempos são estimados. Confira se nenhuma indicação foi narrada antes de aprovar o áudio.

## Repertório para escolher conforme a cena

As tags são instruções em linguagem natural. Esta seleção mistura exemplos documentados e sugestões editoriais. A resposta varia com a voz, o modelo e o contexto. Não há uma lista fechada.

### Conversa e relação

- `[conversational]` Conversar com uma pessoa próxima.
- `[friendly]` Convidar com simpatia.
- `[warmly]` Acolher com calor na voz.
- `[reassuring]` Acalmar quem está em dúvida.
- `[confident]` Falar com firmeza, sem aumentar o volume.
- `[explaining]` Tornar uma ideia fácil de acompanhar.

### Curiosidade, tensão e descoberta

- `[curious]` Querer descobrir algo.
- `[thoughtful]` Pensar enquanto fala.
- `[confused]` Fazer uma pergunta genuína.
- `[hesitant]` Mostrar uma hesitação.
- `[serious]` Chamar atenção para um detalhe.
- `[disappointed]` Deixar transparecer frustração.
- `[surprised]` Reagir a uma descoberta.
- `[nervous]` Mostrar tensão.
- `[relieved]` Soltar a tensão depois da resposta.
- `[sad]` Expressar tristeza.
- `[angry]` Expressar indignação.
- `[tired]` Demonstrar cansaço.

### Energia e humor

- `[excited]` Comemorar.
- `[enthusiastic]` Apresentar com entusiasmo.
- `[playful]` Provocar de forma leve.
- `[sarcastic]` Introduzir ironia, com cuidado para não ridicularizar o público.
- `[mischievously]` Dar uma pista com tom de brincadeira.
- `[dramatically]` Aumentar o peso dramático.

### Ritmo, intensidade e pausas

- `[softly]` Suavizar.
- `[whispers]` Sussurrar.
- `[slowly]` Desacelerar para dar clareza.
- `[quickly]` Acelerar um trecho curto.
- `[cautiously]` Escolher as palavras com cuidado.
- `[short pause]` Separar duas ideias.
- `[pause]` Dar espaço para a informação.
- `[long pause]` Abrir espaço para uma reação visual.

A duração das pausas é aproximada. Se o corte exigir precisão, ajuste na edição.

### Reações vocais

- `[sighs]` Suspira.
- `[exhales]` Solta o ar.
- `[chuckles]` Dá uma risada curta.
- `[laughs]` Ri.
- `[gasps]` Puxa o ar de surpresa.
- `[clears throat]` Pigarreia.

Use reações quando fizerem parte da atuação e couberem no tempo da peça.

## Choose an engine

| Engine | Where | Strength | Watch out |
|---|---|---|---|
| ElevenLabs | Cloud API | Best naturalness, voice cloning | Paid; clone only voices you have consent for |
| OpenAI TTS | Cloud API | Simple, consistent | Limited voice choice |
| Kokoro | Local | Free, good quality, offline | Needs Python setup |
| Piper | Local | Fast, runs on CPU | Less expressive |
| Recorded human | Mic | Most authentic | Needs cleanup |

Keep API keys in environment variables or a `.env` file that is git-ignored. Never print or commit them.

## Prepare the script for speech

- Em texto novo, planeje a pronúncia de siglas, nomes e números. Se houver copy aprovada, deixe a pronúncia em uma nota separada.
- Em diálogos ou trechos independentes, use arquivos por entrada quando útil. Em monólogo, preserve a continuidade da tomada e marque as cenas na edição.
- Use a integração disponível. No exemplo abaixo, selecione o modelo compatível com a versão de texto preparada.

## Generate (example, ElevenLabs REST)

```python
import os, requests, pathlib

def tts(text: str, voice_id: str, out: pathlib.Path, *, model_id: str) -> None:
    r = requests.post(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Accept": "audio/mpeg"},
        json={"text": text, "model_id": model_id,
              "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}},
        timeout=120,
    )
    r.raise_for_status()
    out.write_bytes(r.content)
```

Model names and endpoints change. Confirm against the provider's current docs before use.

## Measure and pace

```bash
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 audio/scene-01.mp3
```

- Use a leitura e as pausas para avaliar o ritmo. Se faltar tempo, ajuste a montagem ou proponha um corte à parte. Não reescreva a fala aprovada nem gere outra tomada paga sem autorização.
- Preserve pausas de interpretação ao limpar e montar. O intervalo no exemplo abaixo é opcional e não se aplica à tomada contínua.

## Clean up recorded voice

```bash
# High-pass, gentle noise reduction, compression, loudness
ffmpeg -i raw.wav -af "highpass=f=80,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 clean.wav
```

Trim leading and trailing silence:

```bash
ffmpeg -i in.wav -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" out.wav
```

## Assemble

```bash
# Join scene files with 0.4 s gaps
python - <<'PY'
import subprocess, pathlib
files = sorted(pathlib.Path("audio").glob("scene-*.mp3"))
parts = []
for i, f in enumerate(files):
    parts += ["-i", str(f)]
n = len(files)
filt = "".join(f"[{i}:a]apad=pad_dur=0.4[a{i}];" for i in range(n)) + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[out]"
subprocess.run(["ffmpeg", "-y", *parts, "-filter_complex", filt, "-map", "[out]", "voiceover.mp3"], check=True)
PY
```

Then mix with music in `audio-mixing` and caption using `captions-subtitles`.

## Ethics and rights

- Clone a voice only with the speaker's explicit permission.
- Disclose synthetic voice where platform rules or law require it.
- Check the TTS provider's license for commercial use.
