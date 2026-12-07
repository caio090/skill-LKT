# Skills de terceiros

Registro de origem e licença de toda skill que não foi escrita pela Lokat.
Cada pasta de skill de terceiros carrega o arquivo `LICENSE` (ou
`LICENSE.txt`) original. Revisado em 2026-12-03 a partir das
skills instaladas no computador de trabalho.

Regra: este repositório é público. Só entra skill com licença que permite
redistribuição (MIT, Apache-2.0). Skill sem licença ou com licença
proprietária fica fora e aparece na última seção, com o jeito certo de
instalar.

## Em `.claude/skills/` (carregadas pelo Claude Code)

| Skill | Repositório de origem | Licença | Área no LKT |
|---|---|---|---|
| `frontend-design` | anthropics/claude-plugins-official | Apache-2.0 | Design, site, landing page |
| `canvas-design` | anthropics/skills | Apache-2.0 | Peças visuais estáticas |
| `theme-factory` | anthropics/skills | Apache-2.0 | Temas visuais |
| `web-artifacts-builder` | anthropics/skills | Apache-2.0 | Páginas e protótipos |
| `skill-creator` | anthropics/skills | Apache-2.0 | Criar e testar skills |
| `emil-design-eng` | emilkowalski/skills | MIT | Design de interface |
| `animation-vocabulary` | emilkowalski/skills | MIT | Animação de interface |
| `review-animations` | emilkowalski/skills | MIT | Revisão de animação |
| `accessibility-review`, `design-critique`, `design-handoff`, `design-system`, `research-synthesis`, `user-research`, `ux-copy` | anthropics/knowledge-work-plugins (plugin `design`) | Apache-2.0 | Padrão de design, pesquisa, UX |
| `brand-review`, `campaign-plan`, `competitive-brief`, `content-creation`, `draft-content`, `email-sequence`, `performance-report`, `seo-audit` | anthropics/knowledge-work-plugins (plugin `marketing`) | Apache-2.0 | Social, digital, estratégia |
| `cowork-plugin-customizer`, `create-cowork-plugin` | anthropics/knowledge-work-plugins (plugin `cowork-plugin-management`) | Apache-2.0 | Meta: plugins |
| `applying-brand-guidelines` | anthropics/claude-cookbooks | MIT | Padrão de marca |
| `creating-financial-models` | anthropics/claude-cookbooks | MIT | Planejamento financeiro |
| `analyzing-financial-statements` | anthropics/claude-cookbooks | MIT | Planejamento financeiro |
| `humanizer` | blader/humanizer (v3.1.0) | MIT | Texto natural (inglês) |
| `humanizer-pt-br` | mackswendhell/humanizer-pt-br | MIT | Texto natural (português) |
| `image-edit` | agentspace-so/runcomfy-agent-skills | MIT | Edição de imagem (exige conta RunComfy) |
| `nano-banana-2` | agentspace-so/runcomfy-agent-skills | MIT | Geração de imagem (exige conta RunComfy) |
| `find-skills` | vercel-labs/skills | MIT | Meta: achar skills novas |
| `reverse-engineer-anything` | morluto/rea | MIT | Engenharia reversa de software |
| `apple-design` | emilkowalski/skills @ c8a7962 | MIT | Movimento e interface (adicionada 2026-11-06) |
| `supabase-postgres-best-practices` | supabase/agent-skills @ c9be0e9 | MIT | Banco de dados (adicionada 2026-11-06) |
| `n8n-workflow-check` | smrht/samautomation-workflows 1.0.0 | MIT | Teste de workflow n8n (promovida de `terceiros/codex`, 2026-11-06) |

`image-edit` e `nano-banana-2`: o repositório `agentspace-so/runcomfy-agent-skills`
foi movido para `prime-skills/runcomfy-agent-skills` (MIT conferido em 2026-11-06).
`nano-banana-2` cita a skill irmã `nano-banana-edit`, que não foi importada.

Estado, versão do upstream e hash de cada skill: [`../registry/skills.json`](../registry/skills.json).
Política de admissão: [`licencas.md`](licencas.md).

As skills dos plugins `marketing` e `design` usam marcadores de conector
(`~~categoria`); o mapeamento está no `CONNECTORS.md` dentro de cada pasta.
Única alteração feita nelas: o link `../../CONNECTORS.md` (raiz do plugin
original) virou `CONNECTORS.md`, porque o arquivo foi copiado para dentro
da pasta de cada skill.

## Skills de motion e edição audiovisual

As cópias abaixo foram selecionadas das fontes MIT listadas em docs/terceiros/REDITAR-ORIGEM.md. Cada pasta contém seu próprio arquivo LICENSE.

| Skill | Repositório de origem | Licença | Área |
|---|---|---|---|
| animation-principles | iart-ai/motion-design-skills | MIT | Princípios de animação |
| beat-sync-editing | iart-ai/motion-design-skills | MIT | Ritmo e edição musical |
| motion-art-direction | iart-ai/motion-design-skills | MIT | Direção de arte para motion |
| shot-composition | iart-ai/motion-design-skills | MIT | Composição e câmera |
| audio-mixing | iamaanahmad/agents-video-editing-skills | MIT | Mixagem de áudio |
| captions-subtitles | iamaanahmad/agents-video-editing-skills | MIT | Transcrição e legendas |
| motion-design-craft | iamaanahmad/agents-video-editing-skills | MIT | Execução de motion |
| vertical-shorts | iamaanahmad/agents-video-editing-skills | MIT | Reels, Shorts e TikTok |
| video-planning | iamaanahmad/agents-video-editing-skills | MIT | Planejamento de vídeo |
| voiceover-tts | iamaanahmad/agents-video-editing-skills | MIT | Narração e voz sintética |

pesquisa-reels-virais-lkt, estilo-video-lkt, edicao-video-ia-lkt e wan-video-generation-lkt são skills autorais do LKT. Wan2.2 é o modelo externo: seu código é referenciado pelo submódulo vendor/wan2.2 sob Apache-2.0; os pesos são downloads separados e não são copiados para o LKT. HyperFrames e rea-video são ferramentas externas instaladas de suas fontes oficiais. Consulte docs/terceiros/VIDEO-TOOLS-ORIGEM.md.

## Em `terceiros/codex/` (biblioteca do Codex, não carregada sozinha)

Ver [`../terceiros/codex/README.md`](../terceiros/codex/README.md).

## Fora do repositório (licença não permite publicar)

| Skill | Origem | Motivo | Como instalar |
|---|---|---|---|
| `docx`, `pptx`, `xlsx`, `pdf` | Anthropic | Proprietária | Já vêm com a conta Claude |
| `deep-research`, `docs`, `google-workspace`, `morning`, `import-memory`, `built-in-browser`, `chrome-browser`, `computer-use` | Anthropic (app) | Sem licença; dependem de ferramentas do app | Já vêm com a conta Claude |
| `instagram-carousel` | marcolang/Marketing-Skills | Repositório sem licença | `npx skills add marcolang/Marketing-Skills` |
| `browser-automation` | extensão CodeGPT | Sem licença | Vem com a extensão |
| `figma-*` (8 skills) | openai/skills | Termos próprios da Figma | Codex: catálogo padrão |
| `notion-*` (4 skills) | openai/skills | Copyright Notion Labs | Codex: catálogo padrão |
| `aspnet-core`, `gh-address-comments`, `linear`, `migrate-to-codex`, `winui-app` | openai/skills | Sem licença | Codex: catálogo padrão |
| Plugins `product-design`, `sites`, `openai-templates`, `template-creator`, `browser`, `chrome`, `work-pets`, `openai-developers`, `plugin-management` | OpenAI (Codex) | Proprietária | Codex: marketplace |

## Deixadas de fora por escolha

| Skill | Motivo |
|---|---|
| `rea-analysis-optimization`, `rea-changelog-update`, `rea-ci-tests-audit`, `rea-tool-design` | Manutenção interna do repositório morluto/rea; não servem fora dele |
| `cookbook-audit`, `managed_agents/*` | Exemplos do claude-cookbooks, não são skills de uso |
| `diagnostico-lokat`, `novo-cliente` (LKT Plus) | Contêm tabela de preços interna da Lokat; o núcleo já cobre com `onboarding-de-cliente` e `diagnostico-completo` |

## Skills do núcleo derivadas do MazyOS (pendência de licença)

O MazyOS (https://github.com/mazzeoia/MazyOS) está vinculado em
`vendor/mazyos` como submódulo. O repositório dele **não tem licença**, o
que significa que o autor mantém todos os direitos.

Comparação feita em 2026-11-22: 11 skills de `.claude/skills/` têm boa
parte do texto igual ao das skills de mesmo nome no MazyOS (porcentagem de
linhas do LKT idênticas às do MazyOS):

| Skill | Linhas iguais |
|---|---|
| `atualizar` | 100% |
| `salvar` | 92% |
| `seo` | 81% |
| `carrossel` | 78% |
| `anuncio-google` | 77% |
| `relatorio-ads` | 69% |
| `responder-avaliacoes` | 67% |
| `publicar-tema` | 66% |
| `analisar-dados` | 64% |
| `email-profissional` | 59% |
| `mapear-rotinas` | 51% |

`instalar`, `abrir`, `novo-projeto` e `aprovar-post` foram reescritas
(1% a 13% de texto igual).

Pendente: obter autorização do autor (licença no repositório dele ou
permissão por escrito) ou reescrever essas 11 skills sem reaproveitar o
texto original. Até lá, a origem delas não é "autoral".
