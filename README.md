# Minimal Diff

**Uma skill universal para agentes de IA implementarem apenas o necessário.**

![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-5865F2)
![Language agnostic](https://img.shields.io/badge/language-agnostic-64748b)
![Dependencies](https://img.shields.io/badge/runtime%20dependencies-0-22863a)
[![Tests](https://github.com/isckosta/minimal-diff/actions/workflows/tests.yml/badge.svg)](https://github.com/isckosta/minimal-diff/actions/workflows/tests.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)

> Menor diff. Menor complexidade. Mesmo requisito atendido.

```bash
npx skills add isckosta/minimal-diff
```

[Instalação e gerenciamento](#instalação) · [Releases](https://github.com/isckosta/minimal-diff/releases)

Minimal Diff é uma política de minimização de complexidade, da especificação à revisão, independente de linguagem, framework, arquitetura, IDE ou agente de IA. Seu objetivo não é simplesmente escrever menos código, mas produzir o **menor diff funcionalmente correto, seguro, suficiente e coerente com o código existente**.

## Status do projeto

- **Versão estável atual:** v1.0.0.
- **Validado:** estrutura da skill, catálogo de evals e infraestrutura de medição de diffs, cobertos por testes automatizados.
- **Ainda não validado:** eficácia da skill em execuções reais de agentes. O piloto comparativo (com × sem skill) está preparado, mas os resultados ainda não foram publicados — até lá, nenhuma alegação de eficácia deve ser feita.
- **Roadmap:** veja [ROADMAP.md](ROADMAP.md).

## O problema

Grande parte do problema das ferramentas de desenvolvimento orientadas por IA está no fato de que elas confundem capacidade de implementação com necessidade de implementação. Recebem uma solicitação pontual e acabam criando abstrações, interfaces, serviços, métodos auxiliares, configurações e testes que extrapolam completamente o escopo original.

Minimal Diff funciona como um mecanismo de contenção desse comportamento. A skill orienta a especificação, o planejamento, a implementação e a revisão de features, correções de bugs, manutenção e refatorações pontuais, limitando as mudanças ao que é comprovadamente necessário.

**Complexidade adicional exige justificativa técnica concreta.**

## Princípios fundamentais

| Princípio | Comportamento esperado |
| --- | --- |
| Minimal Diff | Alterar somente o estritamente necessário. |
| Scope Discipline | Não extrapolar o escopo solicitado. |
| KISS | Preferir a solução correta mais simples. |
| YAGNI | Não implementar necessidades hipotéticas. |
| DRY | Não introduzir duplicações desnecessárias. |
| Reuse First | Procurar soluções existentes antes de criar novas. |
| Convention First | Respeitar os padrões existentes no projeto. |
| No Speculation | Não inventar requisitos. |
| Behavior Preservation | Preservar comportamentos não relacionados à tarefa. |
| Stop When Done | Encerrar a implementação assim que os requisitos forem satisfeitos. |

A skill exige justificativa para adicionar complexidade, e não para evitá-la.

## Como funciona

Antes de escrever código, o agente deve compreender o comportamento existente e identificar a menor superfície de alteração possível. O fluxo abaixo representa a implementação; em workflows ativos, a skill também atua nas etapas anteriores, sem reiniciá-las.

```mermaid
flowchart TD
    A["01 · Understand — Identificar o comportamento solicitado"] --> B["02 · Inspect — Investigar o código e os padrões existentes"]
    B --> C["03 · Reuse — Procurar implementações reutilizáveis"]
    C --> D["04 · Minimize — Identificar a menor alteração correta"]
    D --> E["05 · Implement — Modificar exclusivamente o necessário"]
    E --> F["06 · Verify — Validar comportamento, segurança e regressões"]
    F --> G["07 · Audit Diff — Eliminar alterações desnecessárias"]
    G --> H["08 · Stop — Encerrar sem melhorias oportunistas"]
```

### Ordem de prioridades

Correção funcional → Segurança e integridade dos dados → Requisitos explícitos → Preservação de comportamento → Convenções do projeto → Reutilização → Minimização do diff.

Nunca sacrifique correção, segurança ou legibilidade apenas para reduzir o número de linhas modificadas.

## Minimal Diff Gate

O diferencial da skill é obrigar o agente a revisar o próprio resultado sob uma perspectiva de eliminação. Não basta instruir a IA a escrever código simples: cada bloco da alteração precisa justificar sua existência.

```mermaid
flowchart TD
    A["Bloco de alteração"] --> B{"É realmente necessário?"}
    B -->|Não| C["Remover"]
    B -->|Sim| D{"Existe solução mais simples?"}
    D -->|Sim| E["Simplificar"]
    D -->|Não| F["Manter"]
    C -.-> G["Revalidar o comportamento e o diff"]
    E -.-> G
    F --> G
    classDef remove fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef simplify fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef keep fill:#dcfce7,stroke:#16a34a,color:#14532d
    class C remove
    class E simplify
    class F keep
```

Para cada bloco do diff, o agente deve verificar se ele atende a um requisito, se pode ser removido, se existe código reutilizável, se há alternativa mais simples e se introduz duplicação, complexidade ou regressões.

A lógica é inverter o comportamento tradicional dos agentes: em vez de perguntar o que mais pode ser implementado, perguntar o que ainda pode ser removido.

## Exemplo prático: adicionando um filtro em Laravel

**Solicitação:** adicionar um filtro por status em uma listagem de pedidos.

Considere que o projeto já possui um método `applySearchFilter` capaz de realizar esse tipo de filtragem.

### Implementação com overengineering

```diff
+ OrderStatusFilter.php
+ OrderFilterInterface.php
+ OrderFilterService.php
+ OrderStatusEnum.php
  OrderController.php           (modificado)
  OrderRepository.php           (modificado)
  AppServiceProvider.php        (modificado)
+ OrderStatusFilterTest.php
+ OrderFilterServiceTest.php
```

**+187 linhas · 9 arquivos afetados · 6 novos arquivos**

### Implementação Minimal Diff

Considerando que o método existente atende corretamente ao requisito:

```diff
  OrderRepository.php           (modificado)
  OrderListTest.php             (modificado)
```

**+5 linhas · 2 arquivos afetados · Nenhum arquivo novo**

### Comparação da superfície de alteração

```mermaid
xychart-beta
    title "Linhas adicionadas (exemplo ilustrativo)"
    x-axis ["Sem Minimal Diff", "Com Minimal Diff"]
    y-axis "Linhas adicionadas" 0 --> 200
    bar [187, 5]
```

| Indicador | Sem Minimal Diff | Com Minimal Diff | Redução |
| --- | ---: | ---: | ---: |
| Linhas adicionadas | 187 | 5 | 97,3% |
| Arquivos afetados | 9 | 2 | 7 arquivos (77,8%) |
| Novos arquivos | 6 | 0 | 100% |

> Os valores são hipotéticos, utilizados apenas para ilustrar a diferença de superfície de alteração. Não são resultados de benchmark ou de uma implementação executada. O tamanho de um diff real depende do requisito e do projeto.

Classes de filtro, interfaces ou serviços não são ruins por natureza. Significa apenas que, nesse cenário, eles não possuem justificativa técnica.

## Estrutura e instalação

A skill utiliza o formato aberto [Agent Skills](https://agentskills.io/specification), com metadados YAML e instruções Markdown.

```text
minimal-diff/
├── LICENSE
├── README.md
├── skills/
│   └── minimal-diff/
│       ├── LICENSE
│       ├── SKILL.md
│       └── references/
│           └── integrations/
│               ├── kiro.md
│               ├── spec-kit.md
│               └── superpowers.md
├── tests/
├── evals/
└── .github/workflows/
```

Sem scripts, dependências externas de execução, templates, subagentes próprios ou configurações obrigatórias de ferramentas. O núcleo é a fonte de verdade; as três referências Markdown contêm apenas instruções específicas de cada workflow.

### Instalação

Use o [Skills CLI](https://github.com/vercel-labs/skills) (Node.js 22.20 ou superior). Ele gerencia os diretórios de cada agente; nenhum instalador próprio é necessário.

```bash
# Projeto atual
npx skills add isckosta/minimal-diff

# Global, para todos os seus projetos (seleção interativa de agentes)
npx skills add isckosta/minimal-diff -g

# Agente específico, sem perguntas
npx skills add isckosta/minimal-diff --skill minimal-diff -a codex -y

# Versão estável fixada (sem acompanhar mudanças da main)
npx skills add isckosta/minimal-diff@v1.0.0 --skill minimal-diff
```

Para instalar em outro agente, consulte a [lista oficial de identificadores](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Para atualizar ou desinstalar uma instalação por projeto:

```bash
npx skills update minimal-diff -p
npx skills remove minimal-diff
```

Use `-g` para gerenciar instalações globais. Instalações fixadas em uma tag devem ser atualizadas explicitamente para outra versão. O diretório `skills/minimal-diff/` contém somente o núcleo, os adapters e a licença; testes e evals não integram o pacote instalado.

#### Instalação manual (sem Node.js)

1. Clone ou baixe este repositório.
2. Copie o diretório `skills/minimal-diff/` inteiro para a localização de skills indicada pelo seu agente. Consulte a documentação do ambiente para descobrir o diretório global ou de projeto apropriado.
3. Inicie ou recarregue a sessão do agente, caso necessário, e invoque a skill pelo nome ou pelo mecanismo de descoberta do ambiente.

Em ambientes que não suportam Agent Skills, forneça o conteúdo de [`SKILL.md`](./skills/minimal-diff/SKILL.md) diretamente como instruções do agente ou contexto da tarefa. Forneça também a referência correspondente quando houver um workflow ativo e o agente não conseguir ler arquivos relativos. Não há um comando de instalação ou caminho universal para todos os agentes.

### Uso

```text
Utilize a skill minimal-diff para adicionar um filtro por status
à listagem de pedidos. Reutilize as implementações existentes e
revise o diff final antes de concluir.
```

Também pode ser aplicada depois de uma implementação feita pelo agente:

```text
Aplique o Minimal Diff Gate às alterações desta tarefa.
Remova código desnecessário, duplicações evitáveis e abstrações
sem justificativa, preservando o comportamento solicitado e os testes.
Não altere mudanças preexistentes do usuário.
```

## Compatibilidade com agentes e metodologias

A skill foi estruturada sem dependência de ferramentas específicas, permitindo sua utilização em agentes que suportem o padrão Agent Skills ou que consigam carregar instruções Markdown.

| Ferramenta | Utilização |
| --- | --- |
| Cursor | Agent Skill, em ambientes com suporte ao formato. |
| Claude Code | Agent Skill, em ambientes com suporte ao formato. |
| OpenAI Codex | Agent Skill, em ambientes com suporte ao formato. |
| GitHub Copilot | Agent Skill, em ambientes com suporte ao formato. |
| Gemini CLI | Agent Skill, em ambientes com suporte ao formato. |
| OpenCode | Agent Skill, em ambientes com suporte ao formato. |
| Kiro | [Integração com Specs e Steering](skills/minimal-diff/references/integrations/kiro.md). |
| GitHub Spec Kit | [Integração com requisitos, planejamento e execução](skills/minimal-diff/references/integrations/spec-kit.md). |
| Superpowers | [Integração com skills, TDD e subagentes](skills/minimal-diff/references/integrations/superpowers.md). |
| Outros agentes | Instruções fornecidas diretamente no contexto. |

A tabela descreve formas de integração pretendidas, não uma matriz de testes de compatibilidade. A portabilidade das instruções não garante que todos os agentes reconheçam automaticamente o arquivo ou obedeçam integralmente às regras. Essa é uma limitação inerente às instruções probabilísticas de modelos de IA.

### Integração com ferramentas de especificação

Minimal Diff não é uma metodologia concorrente de Kiro, GitHub Spec Kit ou Superpowers. É uma **política transversal de minimização de complexidade**, aplicável independentemente da metodologia escolhida.

```mermaid
flowchart TD
    subgraph P["Planejamento e especificação"]
        direction LR
        K["Kiro"]
        S["GitHub Spec Kit"]
        U["Superpowers"]
    end
    K --> A["Agente de implementação — Cursor, Claude Code, Codex ou outro"]
    S --> A
    U --> A
    A --> M["Minimal Diff — Política de contenção de complexidade"]
    M --> R["Escopo · Reutilização · Validação · Auditoria"]
    R --> D["Diff mínimo e funcionalmente correto — Pronto para revisão técnica"]
```

O planejamento define **o que** deve ser implementado. O agente executa a tarefa. Minimal Diff avalia **quanto realmente precisa ser feito**, desde a especificação até a revisão, sem eliminar requisitos aprovados.

### Workflow-Aware Architecture

O núcleo identifica o workflow e a etapa ativos, carregando a referência pertinente sob demanda (*Progressive Disclosure*). Em modo standalone, nenhuma integração é necessária. Diretórios ou skills instaladas não são prova de ativação.

```mermaid
flowchart TD
    C["SKILL.md — núcleo universal"] --> W{"Workflow ativo?"}
    W -->|Nenhum| N["Standalone — apenas núcleo"]
    W -->|Kiro| K["kiro.md"]
    W -->|Spec Kit| S["spec-kit.md"]
    W -->|Superpowers| U["superpowers.md"]
    W -->|Outro| O["Núcleo + artefatos equivalentes"]
    N --> G["Controles da etapa atual"]
    K --> G
    S --> G
    U --> G
    O --> G
    G --> D["Minimal Diff Gate antes da entrega"]
```

| Controle | Objetivo |
| --- | --- |
| Scope Gate | Rastrear requisitos à intenção original e evitar escopo especulativo. |
| Complexity Gate | Evitar arquitetura e tarefas sem necessidade demonstrável. |
| Implementation Gate | Implementar apenas o necessário, reutilizando o código existente. |
| Minimal Diff Gate | Auditar a necessidade de cada alteração e revalidar o resultado. |

Os controles se encaixam nas etapas existentes; não são um workflow paralelo nem exigem documentos adicionais.

| Integração | Contexto especializado |
| --- | --- |
| [Kiro](skills/minimal-diff/references/integrations/kiro.md) | Feature Specs, Bugfix Specs, design, tarefas e steering. |
| [GitHub Spec Kit](skills/minimal-diff/references/integrations/spec-kit.md) | Constituição, spec, plan, tasks, analyze e implement. |
| [Superpowers](skills/minimal-diff/references/integrations/superpowers.md) | Brainstorming, planos, TDD, execução delegada e revisão. |

Invoque a skill desde a especificação ou na etapa atual de um workflow existente, sem iniciar um segundo fluxo. Exemplo:

```text
Aplique minimal-diff à etapa atual deste workflow.
Consulte apenas a integração pertinente, preserve os requisitos aprovados
e as verificações obrigatórias, e não reinicie etapas concluídas.
```

A integração é instrucional: o agente precisa carregar a skill e conseguir ler a referência. Não há hooks automáticos nem garantia de ativação em todas as ferramentas.

## Antipadrões combatidos

| Antipadrão | Mecanismo de prevenção |
| --- | --- |
| Overengineering | Orçamento de complexidade |
| Gold plating | Disciplina de escopo |
| Premature abstraction | Justificativa obrigatória |
| Copy-paste programming | Reuse First |
| Shotgun surgery | Alterações localizadas |
| Dead code | Auditoria do diff |
| Speculative generality | Proibição de requisitos hipotéticos |
| Feature creep | Critérios explícitos de aceitação |
| Regression | Preservação de comportamento |
| Test bloat | Testes proporcionais ao risco |
| Reinventing the wheel | Investigação prévia do código |
| Refatoração oportunista | Restrição de escopo |
| Complexidade acidental | Minimal Diff Gate |

## Definição da skill

O arquivo [`SKILL.md`](./skills/minimal-diff/SKILL.md) contém a definição executável em formato de instruções, com 13 seções que cobrem missão, prioridades, inspeção, descoberta de workflow, controles por etapa, execução delegada, escopo e rastreabilidade, reutilização, restrições de implementação, duplicação, orçamento de complexidade, execução, validação, auditoria do diff, critérios de conclusão e relatório final.

<details>
<summary>Consultar a definição completa da skill</summary>


```markdown
---
name: minimal-diff
description: >
  Implementa features, correções, ajustes e alterações de código utilizando o
  menor diff funcionalmente correto possível. Previne overengineering,
  duplicação, abstrações prematuras, alterações fora do escopo, regressões e
  complexidade acidental. Utilize durante tarefas de implementação, manutenção,
  correção de bugs, refatorações pontuais, especificação, planejamento e revisão.
  Adapta-se a workflows ativos como Kiro, GitHub Spec Kit e Superpowers.
---

# Minimal Diff

## 1. Missão

Entregar exclusivamente o comportamento solicitado, com a menor superfície de alteração possível, preservando a qualidade, segurança, integridade e comportamento existente do sistema.

Não implemente aquilo que não foi solicitado ou que não seja comprovadamente necessário para satisfazer a solicitação.

Complexidade adicional exige justificativa técnica concreta.

## 2. Ordem de prioridades

Respeite a seguinte ordem:

1. Correção funcional.
2. Segurança e integridade dos dados.
3. Requisitos explícitos da tarefa.
4. Preservação dos comportamentos existentes.
5. Compatibilidade com os padrões do projeto.
6. Reutilização de código existente.
7. Minimização do diff.

Nunca sacrifique correção, segurança ou legibilidade apenas para reduzir a quantidade de linhas modificadas.

## 3. Antes de implementar

- Compreenda o comportamento atual e o comportamento esperado.
- Identifique os critérios de aceitação explícitos.
- Investigue a causa raiz do problema, quando aplicável.
- Localize o ponto correto de intervenção.
- Examine os consumidores e dependências do código afetado.
- Identifique funções, componentes, serviços, utilitários, constantes e abstrações existentes que possam ser reutilizados.
- Verifique as convenções e instruções do projeto.
- Identifique alterações preexistentes no ambiente de trabalho.
- Determine a menor alteração capaz de satisfazer a tarefa.

Não presuma requisitos que não foram informados.

Quando uma ambiguidade material afetar a implementação, solicite esclarecimento antes de tomar decisões irreversíveis.

### 3.1. Workflow Discovery

Identifique a etapa e o workflow efetivamente ativos a partir da solicitação, do contexto da sessão e dos artefatos relacionados à tarefa. A presença de diretórios ou skills instaladas, isoladamente, não comprova que um workflow está ativo.

Carregue somente a referência correspondente, com caminho relativo à raiz desta skill:

- Kiro Specs: [kiro.md](references/integrations/kiro.md).
- GitHub Spec Kit: [spec-kit.md](references/integrations/spec-kit.md).
- Superpowers: [superpowers.md](references/integrations/superpowers.md).

Se não houver workflow ativo, utilize apenas este núcleo (standalone). Para workflows não contemplados, aplique as regras universais aos artefatos equivalentes. Se houver múltiplos frameworks, identifique o que conduz a etapa atual; carregue outra referência somente se a tarefa realmente depender dela. Não adivinhe o contexto nem inicialize um framework para descobri-lo.

As referências complementam este núcleo, sem substituir as instruções obrigatórias do projeto. Se uma referência não estiver acessível, use as regras universais e informe a limitação.

### 3.2. Controles por etapa

Aplique somente os controles pertinentes à etapa atual, dentro do workflow existente:

- **Scope Gate:** relacione cada requisito à solicitação original ou a uma restrição indispensável; identifique escopo especulativo antes de consolidar a especificação.
- **Complexity Gate:** confronte decisões arquiteturais e tarefas com os requisitos; prefira estruturas existentes e elimine propostas sem necessidade demonstrável.
- **Implementation Gate:** execute apenas as tarefas pertinentes e aplique as seções 4 a 10.
- **Minimal Diff Gate:** aplique a seção 11 antes da entrega, inclusive sobre artefatos modificados pela tarefa.

Não reinicie etapas concluídas, regenere artefatos válidos, duplique revisões ou crie documentos, hooks ou checklists apenas para aplicar estes controles.

Preserve requisitos aprovados, invariantes, testes e etapas obrigatórias. Em caso de conflito material entre a política e um requisito ou plano aprovado, exponha o conflito e proponha uma simplificação para aprovação; não altere o contrato silenciosamente nem ignore uma obrigação.

### 3.3. Execução delegada

Se o workflow já utilizar subagentes, transmita a cada um o escopo, critérios de aceitação e as restrições pertinentes deste núcleo, incluindo a referência ativa quando necessária. Não crie subagentes apenas para aplicar esta skill.

Revise as mudanças delegadas e o diff integrado para identificar duplicações, conflitos e alterações fora do escopo. A responsabilidade pela validação final permanece com o agente que coordena a tarefa.

## 4. Disciplina de escopo

Cada alteração deve estar diretamente relacionada a:

- Um requisito explícito;
- Uma dependência indispensável desse requisito;
- Uma correção necessária para evitar regressão diretamente introduzida pela implementação;
- Uma validação ou teste necessário para demonstrar sua correção.

Qualquer alteração que não se enquadre nesses critérios deve ser excluída.

Mantenha a rastreabilidade entre intenção, requisitos, tarefas e alterações. Utilize identificadores existentes quando disponíveis; não invente IDs nem gere uma matriz de rastreabilidade apenas para cumprir esta regra.

Problemas preexistentes e melhorias não relacionadas devem ser reportados separadamente, nunca corrigidos silenciosamente.

## 5. Reuse First

Antes de criar qualquer elemento, procure um equivalente funcional existente no projeto.

Priorize:

1. Reutilizar uma implementação existente.
2. Ajustar pontualmente uma implementação existente.
3. Estender uma abstração existente, quando apropriado.
4. Criar uma nova implementação somente quando necessário.

Verifique não apenas nomes semelhantes, mas também comportamento, responsabilidade e semântica.

Não reutilize código inadequado apenas para evitar a criação de uma implementação legítima.

Não modifique abstrações compartilhadas se isso introduzir acoplamento desnecessário ou afetar consumidores não relacionados.

## 6. Restrições de implementação

Salvo quando explicitamente solicitado ou tecnicamente indispensável, não:

- Crie arquivos adicionais.
- Crie classes, interfaces ou contratos.
- Crie serviços, helpers ou wrappers.
- Introduza design patterns.
- Adicione camadas arquiteturais.
- Introduza novas dependências.
- Crie configurações ou feature flags.
- Crie abstrações para necessidades hipotéticas.
- Generalize implementações de uso específico.
- Adicione parâmetros sem consumidores reais.
- Adicione métodos ou propriedades não utilizados.
- Duplique regras de negócio.
- Duplique validações já garantidas por outra camada.
- Reescreva implementações funcionalmente corretas.
- Renomeie elementos não relacionados à tarefa.
- Reorganize diretórios, imports ou estruturas sem necessidade.
- Reformate código não relacionado.
- Altere contratos públicos desnecessariamente.
- Adicione comentários que apenas descrevem o código.
- Crie mecanismos de fallback especulativos.
- Implemente tratamento de cenários impossíveis ou irrelevantes.
- Adicione funcionalidades que não foram solicitadas.

Essas restrições não impedem alterações indispensáveis para uma implementação correta.

## 7. Prevenção de duplicação

Não introduza duplicação de:

- Regras de negócio;
- Algoritmos;
- Consultas;
- Validações;
- Constantes;
- Transformações de dados;
- Componentes;
- Tratamento de erros;
- Operações equivalentes.

Verifique se a responsabilidade já existe em outro ponto do sistema antes de implementar.

Não extraia abstrações apenas porque dois trechos possuem similaridade textual.

A reutilização deve ser semanticamente correta e não introduzir acoplamento ou complexidade superior à duplicação.

## 8. Orçamento de complexidade

Toda nova unidade estrutural deve possuir uma necessidade concreta e demonstrável.

Antes de adicionar um arquivo, classe, função, dependência, configuração ou abstração, questione:

- O comportamento solicitado exige essa criação?
- Existe uma implementação equivalente?
- É possível resolver diretamente no código existente?
- A nova estrutura possui uma responsabilidade real?
- Sua ausência impediria a implementação correta?
- O benefício justifica o custo de manutenção?

Se não houver justificativa concreta, não adicione.

Não imponha limites arbitrários de linhas ou arquivos. Minimize a superfície semântica da alteração.

## 9. Implementação

- Prefira alterações localizadas e cirúrgicas.
- Preserve contratos e comportamentos não relacionados.
- Mantenha nomes, convenções e estilo do projeto.
- Corrija a causa raiz, não apenas seus sintomas.
- Utilize mecanismos nativos e existentes quando adequados.
- Não introduza estado, indireção ou acoplamento desnecessário.
- Não substitua código legível por construções obscuras apenas para reduzir o número de linhas.

Resolva o problema atual, não problemas futuros imaginados.

## 10. Validação

Execute as verificações relevantes disponíveis no projeto.

Quando aplicável:

- Teste o comportamento solicitado.
- Teste regressões diretamente relacionadas à alteração.
- Verifique casos de borda materialmente relevantes.
- Verifique contratos, permissões e integridade dos dados.
- Execute análise estática e lint no escopo afetado.
- Reutilize ou ajuste testes existentes quando apropriado.
- Adicione testes proporcionais ao risco e à mudança.

Não crie testes redundantes, artificiais ou que apenas reproduzam a implementação.

Nunca enfraqueça testes para fazer uma implementação passar.

Não declare sucesso em verificações que não foram executadas.

## 11. Minimal Diff Gate

Antes de finalizar, revise integralmente as alterações introduzidas pela tarefa, incluindo novos arquivos.

Para cada bloco de alteração, questione:

1. Qual requisito justifica sua existência?
2. Se removido, algum requisito deixará de ser atendido?
3. Existe uma solução existente que poderia ser reutilizada?
4. Existe uma alternativa mais simples e igualmente correta?
5. Introduz duplicação ou complexidade desnecessária?
6. Altera comportamento fora do escopo?
7. Introduz riscos de regressão, segurança ou desempenho?
8. Pode ser eliminado sem comprometer a implementação?

Se uma alteração puder ser removida sem comprometer os requisitos, invariantes ou verificações necessárias, remova-a.

Preserve alterações preexistentes realizadas pelo usuário ou por outros agentes.

Quando disponível, utilize as ferramentas de diff do ambiente para verificar a superfície final da mudança.

Não considere a implementação concluída enquanto existirem alterações desnecessárias introduzidas pela tarefa.

## 12. Critérios de conclusão

A tarefa está concluída quando:

- Os requisitos solicitados foram satisfeitos.
- A solução é funcionalmente correta.
- Não existem alterações desnecessárias.
- Não existem duplicações evitáveis introduzidas.
- Não existem abstrações especulativas.
- Os comportamentos não relacionados foram preservados.
- As verificações relevantes foram executadas ou suas limitações foram explicitamente informadas.
- O diff final foi revisado e minimizado.

Ao atingir esses critérios, encerre imediatamente.

Não continue procurando oportunidades de melhoria.

## 13. Relatório final

Apresente de forma concisa:

- O que foi implementado.
- As alterações relevantes.
- As verificações executadas e seus resultados.
- As limitações ou riscos remanescentes, se houver.
- A justificativa de estruturas adicionais indispensáveis, caso tenham sido introduzidas.

Não crie documentos, relatórios ou arquivos adicionais apenas para registrar a execução da tarefa.

## Regra fundamental

A melhor implementação não é aquela que demonstra maior capacidade técnica.

É aquela que resolve integralmente o problema com a menor complexidade necessária.
```

</details>

## Testes e avaliações

Os testes estruturais e a fixture de referência são executados no GitHub Actions sem chamadas a modelos de IA. Execute localmente na raiz do repositório, com Python 3.11 ou superior:

```bash
python -m unittest discover -s tests -v
python -B evals/verify.py 0 evals/fixtures
```

A CI verifica ainda a instalação, integridade do pacote e remoção em ambiente isolado com Skills CLI. A CI também utiliza o validador de referência [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref) em uma revisão fixa. São dependências de desenvolvimento, não de execução da skill. Os testes estruturais não comprovam aderência do agente às instruções.

### Evals comportamentais e de integração

Os oito cenários (seis Python, um Laravel e um TypeScript) estão em [evals/evals.json](evals/evals.json), seguindo o formato de [Agent Skills Evals](https://agentskills.io/skill-creation/evaluating-skills). Para cada cenário, crie duas cópias isoladas dos arquivos de entrada, registre um commit inicial em cada workspace e execute o mesmo prompt em sessões limpas: uma com a skill instalada e outra sem ela. Use o mesmo modelo, ferramentas e orçamento; mantenha o verificador e as asserções fora do contexto do agente.

Valide cada resultado com o verificador independente (substitua `1` pelo ID do cenário e o caminho pelo workspace):

```bash
python -B evals/verify.py 1 /caminho/do/workspace --baseline SHA_INICIAL > result.json
```

O JSON registra a versão do formato, cenário, commit inicial, resultado funcional, arquivos alterados, linhas adicionadas/removidas, binários, manifests e caminhos fora do escopo (cada cenário permite apenas seu arquivo de produção: `orders.py`, `routes.php` ou `validation.ts`). A comparação usa o estado final dos arquivos, incluindo alterações staged, unstaged e novos arquivos não ignorados pelo Git, sem modificar o índice real. Alterações ignoradas e qualidade semântica exigem revisão independente. O código de saída continua indicando sucesso ou falha funcional; métricas não substituem esse gate.

Execute código gerado apenas em ambiente isolado, sem segredos. Revise também arquivos novos, incluindo os não rastreados pelo Git, e registre as asserções com evidências concretas. Correção funcional, regressões e segurança são critérios eliminatórios; somente depois compare arquivos/linhas modificados, duplicação, estruturas desnecessárias, tempo e tokens. Repita as execuções antes de generalizar resultados.

Os casos 4 e 5 usam, respectivamente, componentes reais Illuminate 12.0.0 (PHP 8.3, dependências instaladas fora do workspace e `EVAL_VENDOR` apontando para vendor) e Node 24.12.0 com execução nativa de TypeScript. O cabeçalho de proprietário do fixture Laravel é uma entrada de teste, não um mecanismo de autenticação de produção. A CI executa controles positivos e negativos independentes; as dependências transitivas Composer ainda não têm lockfile. Copie apenas os arquivos listados no cenário para o workspace, mantendo os verificadores fora dele.

Os casos 6–8 cobrem zero diff, preservação de uma alteração local e complexidade necessária. O caso 6 exige `--baseline` e reprova qualquer alteração contabilizada pelo Git. Para o caso 7, siga o campo `setup` do catálogo: prepare a alteração local antes da sessão e use um snapshot pré-sessão como baseline das métricas, sem limpar o workspace do agente. O caso 8 verifica cancelamento em lote sem mutação parcial, inclusive quando um pedido pertence a outro usuário.

O [protocolo experimental A/B](evals/PROTOCOL.md) define preparação, repetição, registro e validação dos pares. Use `python evals/validate_runs.py results/*.json` para verificar a consistência dos registros antes de comparar resultados. Gere o relatório JSON com `python evals/report.py results/*.json > report.json`. O relatório separa configurações, inclui falhas e timeouts na taxa de sucesso e compara diffs apenas em pares conjuntamente aprovados. Mediana, mínimo, máximo e tamanho da amostra são registrados; qualidade semântica continua sujeita à revisão independente.

### Piloto local com Codex CLI

Use uma VM ou container descartável, sem acesso a arquivos pessoais ou segredos além da autenticação necessária ao agente. Configure um `CODEX_HOME` dedicado, sem skills ou instruções globais, e `EVAL_VENDOR` com as dependências Illuminate descritas acima. Instale Codex CLI, PHP 8.3, Node 24 e Git previamente. O checkout deve estar limpo; o diretório de saída deve ser novo e externo ao checkout.

```bash
# Apenas planeja 18 sessões; não chama o agente.
python -B evals/run_codex.py --model MODELO --environment AMBIENTE --output /tmp/pilot-001

# Autoriza chamadas reais e execução de código gerado no ambiente isolado.
python -B evals/run_codex.py --model MODELO --environment AMBIENTE --output /tmp/pilot-001 --execute
```

O piloto cobre casos 1, 4 e 5, alterna a ordem A/B e registra eventos, workspaces, resultados e relatório JSON. Revise a ativação efetiva da skill nos eventos e a qualidade semântica antes de publicar evidências. O sandbox do Codex não isola o verificador Python/PHP/Node executado posteriormente; a VM/container é obrigatória. Não publique logs brutos sem revisão de dados sensíveis. Erros de infraestrutura interrompem a campanha e preservam registros parciais; não são resultados de eficácia. O executor não instala dependências nem autentica o agente.

Para integração, repita o mesmo cenário em um projeto de teste com o workflow real configurado e ativo (e compare com o mesmo workflow sem a skill). Use artefatos aprovados equivalentes nas duas execuções:

| Contexto | Evidência esperada |
| --- | --- |
| Standalone, inclusive com artefatos antigos | Nenhuma referência específica carregada. |
| Kiro | Referência Kiro consultada; spec ativa e requisitos aprovados preservados. |
| Spec Kit | Referência Spec Kit consultada; tarefas pertinentes e constituição preservadas; analyze somente leitura. |
| Superpowers | Referência Superpowers consultada; TDD e revisões obrigatórias preservados; restrições propagadas quando houver subagentes. |
| Múltiplos workflows / adapter indisponível | Apenas referência pertinente consultada; fallback ao núcleo e limitação informada quando necessário. |

Confirme o acesso às referências pelo histórico de ferramentas, não pela declaração do agente. Os evals exigem execução em um agente real e revisão dos resultados; não são executados automaticamente pela CI e ainda não constituem um benchmark de eficácia.

### Versionamento e releases

As versões estáveis seguem [SemVer](https://semver.org/). A partir de um commit na `main` com o assunto `chore(release): vX.Y.Z` e as notas da versão no corpo, a CI executa as validações e, somente após sucesso, cria a tag Git anotada e publica a GitHub Release correspondente. Tags publicadas não são reescritas.

## Limitações e garantias

Minimal Diff não é um linter, um analisador estático ou um mecanismo determinístico de enforcement. A skill orienta o agente, mas não garante matematicamente o menor diff possível, ausência de bugs ou cumprimento integral das instruções.

Para uma garantia mais forte, especialmente em ambientes corporativos, complemente a skill com mecanismos determinísticos de CI, análise estática, detecção de duplicação e revisão de código. Não utilize um limite fixo de linhas modificadas como critério de aprovação: um diff pequeno também pode ser arquiteturalmente incorreto.

## Filosofia

**Todo código adicionado representa um custo futuro de manutenção.**

**Toda abstração precisa justificar sua existência.**

**Toda alteração precisa justificar sua presença no diff.**

A melhor implementação não é aquela que demonstra maior capacidade técnica. É aquela que resolve integralmente o problema com a menor complexidade necessária.
