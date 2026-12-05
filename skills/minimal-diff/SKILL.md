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
