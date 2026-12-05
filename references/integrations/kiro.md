# Kiro Specs

Carregue esta referência somente quando Kiro Specs conduzir a tarefa. As regras e os controles de `SKILL.md` permanecem aplicáveis.

## Contexto

Identifique a spec ativa, normalmente em `.kiro/specs/<spec>/`, a etapa atual e os arquivos de steering pertinentes. Leia somente os artefatos necessários: `requirements.md` (feature), `bugfix.md` (correção), `design.md` e `tasks.md`, quando existirem. Não confunda a presença de specs antigas com uma spec ativa.

## Aplicação por etapa

| Etapa ou artefato | Aplicação da Minimal Diff |
| --- | --- |
| Requisitos | Scope Gate: vincule critérios de aceitação à intenção original e preserve restrições obrigatórias. |
| Bugfix | Preserve o comportamento declarado como inalterado; concentre o diagnóstico e a correção na causa raiz. |
| Design | Complexity Gate: confira componentes, contratos e dependências existentes antes de propor novos. |
| Tarefas | Verifique se cada tarefa atende a um requisito, dependência ou validação necessária. Respeite a ordem e as dependências reais. |
| Execução | Implemente apenas a tarefa selecionada ou o conjunto autorizado; preserve status e verificações do Kiro. |
| Revisão | Aplique o Minimal Diff Gate ao escopo executado e ao diff integrado, inclusive em execução paralela. |

Respeite variantes requirements-first, design-first, bugfix e Quick Spec conforme o fluxo ativo. Não imponha uma sequência adicional. Se um design ou requisito aprovado precisar mudar, proponha a revisão na etapa responsável antes de executar a alteração divergente.

## Ativação

Invoque `minimal-diff` na etapa em curso ou referencie a skill instalada nas instruções de steering existentes. A integração não exige criar steering ou hooks, nem modificar templates internos. Use os mecanismos de ativação disponíveis na versão instalada.

Referência oficial: [Kiro Specs](https://kiro.dev/docs/specs/) · [Steering](https://kiro.dev/docs/steering/).
