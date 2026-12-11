# Registro híbrido: projetos trabalhados em mais de uma plataforma

Projetos da Lokat são mexidos por pessoas e por IAs diferentes (Claude Code, ChatGPT/Codex, OpenBot, outra máquina). Para ninguém começar no escuro, todo repositório de projeto tem dois arquivos na raiz e **a leitura deles é obrigatória antes de mexer**.

## Os dois arquivos

| Arquivo | Para quê | Quem atualiza |
|---|---|---|
| `PROJETO.md` | O DNA do projeto: objetivo, cliente, escopo, stack, decisões que não mudam, onde fica cada coisa, branches vivas | Quando muda algo estrutural |
| `ULTIMO-REGISTRO.md` | O que foi feito por último, por quem/qual ferramenta, estado e próximo passo. Entradas novas no topo | **Toda sessão que mexeu no projeto**, antes de encerrar |

Modelos em `templates/projeto-hibrido/`.

## Regras
1. **Ao começar** (qualquer plataforma): ler `PROJETO.md` e as 3 últimas entradas de `ULTIMO-REGISTRO.md`, depois `git log -5` e as branches abertas. Se o registro estiver desatualizado em relação ao Git, dizer isso antes de começar.
2. **Ao terminar**: acrescentar uma entrada no topo de `ULTIMO-REGISTRO.md` (data, quem/ferramenta, branch, o que mudou, o que ficou pela metade, próximo passo, ideias soltas) e fazer commit junto com o trabalho.
3. Uma entrada por sessão, curta. Detalhe técnico fica no commit/PR; o registro diz o porquê e o que falta.
4. Mudou objetivo, escopo, stack ou decisão: atualizar `PROJETO.md` na mesma sessão.
5. Ideia que não vai ser feita agora entra em "Ideias soltas" da entrada (e no cérebro de ideias da Lokat, se houver).
6. Nada de segredo, token ou dado sensível de cliente nesses arquivos (o repositório pode ficar público).
7. O arquivo de instruções do agente no repositório (`CLAUDE.md`, `AGENTS.md`) começa com: "Antes de qualquer tarefa, leia `PROJETO.md` e `ULTIMO-REGISTRO.md`. Ao terminar, registre a sessão em `ULTIMO-REGISTRO.md`."

## Integração com as skills
- `abrir` e `continuar-projeto`: passo 1 é ler os dois arquivos do repositório do projeto ativo.
- `salvar-local` e `fechar-sessao`: antes do resumo, escrever a entrada em `ULTIMO-REGISTRO.md`.
- Repositório sem os arquivos: criar a partir dos modelos e preencher com o que dá para ver no Git e na conversa, marcando o resto como "a confirmar".
