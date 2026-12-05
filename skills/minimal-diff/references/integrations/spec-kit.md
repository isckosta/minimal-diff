# GitHub Spec Kit

Carregue esta referência somente quando Spec Kit conduzir a tarefa. As regras e os controles de `SKILL.md` permanecem aplicáveis.

## Contexto

Identifique a feature ativa pelo comando em execução, pelo contexto fornecido e pelo mecanismo de resolução da versão instalada (por exemplo, `.specify/feature.json` ou `SPECIFY_FEATURE_DIRECTORY`). Consulte a constituição em `.specify/memory/constitution.md` e os artefatos pertinentes da feature, normalmente em `specs/<feature>/`: `spec.md`, `plan.md` e `tasks.md`. Não escolha uma feature pela ordem dos diretórios.

## Aplicação por etapa

| Etapa | Aplicação da Minimal Diff |
| --- | --- |
| Constitution | Respeite os princípios obrigatórios; não altere a constituição para contornar uma restrição. |
| Specify / Clarify | Scope Gate: vincule requisitos à intenção original e resolva ambiguidades materiais no escopo correto. |
| Plan | Complexity Gate: justifique novos componentes, dependências e decisões arquiteturais pelos requisitos reais. |
| Checklist / Tasks | Preserve verificações obrigatórias e rastreie tarefas a requisitos ou necessidades técnicas indispensáveis. |
| Analyze | Identifique excessos e inconsistências no relatório existente; mantenha a análise somente leitura. |
| Implement | Execute as tarefas autorizadas, preserve seus critérios e atualize o progresso conforme o workflow. |
| Converge / revisão, quando aplicável | Compare implementação e artefatos aprovados; aplique o Minimal Diff Gate ao diff da tarefa. |

Use os identificadores de requisitos e tarefas já presentes. Se uma decisão aprovada for excessiva ou conflitante, reporte a divergência e encaminhe a correção à etapa que a originou; não edite a especificação ou o plano durante um comando de análise somente leitura.

## Ativação

Invoque `minimal-diff` junto à etapa ativa ou referencie a skill na orientação existente do projeto. Os nomes dos comandos variam por agente (por exemplo, `/speckit.plan` ou `/speckit-plan`). Não instale extensões, crie hooks ou execute comandos extras apenas para ativar esta integração.

Referência oficial: [Agentic SDD](https://github.github.com/spec-kit/reference/agentic-sdd.html) · [Quickstart](https://github.github.com/spec-kit/quickstart.html).
