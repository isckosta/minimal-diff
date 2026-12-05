# Superpowers

Carregue esta referência somente quando uma skill do Superpowers conduzir a tarefa. As regras e os controles de `SKILL.md` permanecem aplicáveis.

## Contexto

Identifique a skill ativa, a etapa atual e, quando existirem, o design e o plano aprovados pela sessão. Não presuma que Superpowers está ativo apenas por estar instalado. Siga a sequência, as aprovações e as exigências da versão em uso.

## Aplicação por etapa

| Skill ou etapa | Aplicação da Minimal Diff |
| --- | --- |
| `brainstorming` | Scope Gate: limite alternativas e requisitos à intenção real; não dispense exploração ou aprovação obrigatórias. |
| `writing-plans` | Complexity Gate: use o código existente e mantenha passos suficientes para executar e verificar o requisito, sem tarefas especulativas. |
| `test-driven-development` | Preserve RED-GREEN-REFACTOR quando exigido; escreva testes que demonstrem o comportamento e implemente somente o necessário para fazê-los passar. Refatore apenas o que for justificável no escopo. |
| `executing-plans` | Execute as etapas autorizadas; reporte divergências do plano antes de alterá-lo materialmente. |
| `subagent-driven-development` | Aplique a seção de execução delegada do núcleo aos implementadores e revisores; preserve as revisões de conformidade e qualidade. |
| `requesting-code-review` / revisão final | Incorpore a necessidade de cada bloco ao processo de revisão existente, sem suprimir achados legítimos. Aplique o Minimal Diff Gate ao diff integrado. |

Quando houver subagentes, inclua no contexto delegado o trecho relevante do núcleo e os limites da tarefa, sem assumir que o subagente herda skills ou contexto automaticamente. Não crie subagentes adicionais só para minimizar o diff.

## Ativação

Invoque `minimal-diff` junto à skill ativa ou solicite sua aplicação no contexto da sessão. Não altere os arquivos internos do Superpowers, contorne TDD ou substitua suas revisões. Utilize as verificações existentes e revalide somente quando mudanças ou evidências insuficientes exigirem.

Referência oficial: [Superpowers](https://github.com/obra/superpowers) · [Skills](https://github.com/obra/superpowers/tree/main/skills).
