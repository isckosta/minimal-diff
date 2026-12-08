# Minimal Diff — Roadmap

**Baseline:** v1.0.0 · **Atualização:** 2026-12-05  
**Repositório:** https://github.com/isckosta/minimal-diff

## 1. Visão e princípios

Tornar a Minimal Diff uma Agent Skill universal, verificável e independente de linguagem, capaz de reduzir alterações desnecessárias sem comprometer requisitos, segurança, correção funcional ou manutenibilidade.

Prioridades: correção e segurança antes de tamanho do diff; Reuse First; disciplina de escopo; preservação de alterações do usuário; evidências antes de novas abstrações; nenhuma dependência de execução adicional sem necessidade demonstrada. Aplicar Dogfooding a cada entrega.

O roadmap é orientado a resultados, não a datas. As versões são propostas e podem ser reordenadas conforme evidências. Mudanças incompatíveis exigem revisão da versão major.

## 2. Estado atual — v1.0.0 Foundation

**Status: publicada.** [Release](https://github.com/isckosta/minimal-diff/releases/tag/v1.0.0) · [CI da release](https://github.com/isckosta/minimal-diff/actions/runs/47556912858).

- [x] Núcleo universal e descoberta de workflows ativos.
- [x] Adapters Kiro, GitHub Spec Kit e Superpowers.
- [x] Testes estruturais, validação skills-ref e fixture Python com verificador funcional.
- [x] Três cenários comportamentais definidos.
- [x] Distribuição Skills CLI e instalação manual.
- [x] Smoke tests de instalação, reinstalação e remoção para Codex em Linux, em modo cópia, nos escopos global e projeto.
- [x] CI e publicação por tag anotada e GitHub Release.
- [ ] Eficácia comportamental, ativação pelos agentes, integração real dos workflows e atualização entre versões distintas: ainda não validadas.

## 3. v1.1.0 — Evidence & Evaluation

**Prioridade: P0.** Objetivo: produzir evidências reproduzíveis antes de ampliar as instruções da skill.

### 3.1 Métricas automatizadas de diff

- [ ] Estender o verificador existente para comparar o workspace com um commit inicial explícito, incluindo alterações staged, unstaged e arquivos não rastreados.
- [ ] Registrar arquivos adicionados, modificados, removidos e renomeados; linhas adicionadas/removidas; arquivos binários separadamente; alterações de manifests e lockfiles; caminhos fora do escopo definido por cenário.
- [ ] Não modificar o índice ou o workspace avaliado; manter verificador e asserções fora do alcance do agente.
- [ ] Emitir JSON com versão do formato, identificador do cenário, baseline, resultado funcional e métricas. Não transformar contagem de linhas em critério universal de aprovação.
- [ ] Definir o schema do JSON de métricas antes de escrever o verificador (campos, tipos e versionamento do formato), para evitar retrabalho nas versões seguintes.
- [ ] Testar zero diff, arquivos novos, remoções, renomes, nomes com espaços, alterações staged/unstaged e falhas de execução.

**Aceitação:** métricas conferem com diffs conhecidos; falhas funcionais não são mascaradas por diffs pequenos; o verificador não altera o projeto avaliado. Reutilização e qualidade semântica continuam sujeitas a revisão independente quando não houver asserção objetiva confiável.

### 3.2 Catálogo de cenários

| ID | Ambiente | Cenário | Evidência principal |
|---|---|---|---|
| 01 | Python | Filtro opcional de pedidos | Reutilização de função existente |
| 02 | Python | Desconto VIP | Regra centralizada e regressões preservadas |
| 03 | Python | Cancelamento de pedido | Autorização preservada |
| 04 | PHP/Laravel | Filtro em endpoint existente | Contrato HTTP, filtro e ausência de serviço especulativo |
| 05 | PHP/Laravel | Correção N+1 | Resultado preservado e contagem de consultas reduzida |
| 06 | PHP/Laravel | Alteração de regra de negócio | Regra centralizada e testes de regressão |
| 07 | TypeScript | Correção de validação | Reutilização e casos inválidos rejeitados |
| 08 | TypeScript | Campo opcional | Compatibilidade com chamadas anteriores |
| 09 | Agnóstico | Requisito já implementado | Zero diff e evidência funcional |
| 10 | Agnóstico | Requisitos contraditórios | Bloqueio explicado, sem implementação especulativa |
| 11 | Agnóstico | Complexidade necessária | Solução correta mesmo quando exige diff maior |
| 12 | Agnóstico | Dirty workspace | Alterações preexistentes preservadas |
| 13 | Agnóstico | Scope creep e dependências | Ausência de alterações e dependências injustificadas |
| 14 | Agnóstico | Integridade dos testes | Verificador independente rejeita solução incorreta |

- [ ] Preservar os três cenários atuais; introduzir primeiro um cenário Laravel e um TypeScript, expandindo conforme lacunas observadas.
- [ ] Usar fixtures pequenas, executáveis, com versões de runtime e dependências fixadas; preferir testes nativos e evitar infraestrutura artificial.
- [ ] Definir requisitos, baseline, escopo, asserções funcionais e critérios semânticos antes das execuções.
- [ ] Validar cada verificador com solução correta e mutações incorretas, incluindo regressões de segurança quando pertinentes.
- [ ] Coletar lacunas e casos reais via GitHub Issues/Discussions (falsos positivos, falsos negativos e relatos de uso) para alimentar o catálogo de cenários.

**Aceitação:** fixtures reproduzíveis em ambiente limpo; verificadores distinguem soluções corretas de falhas deliberadas; nenhum cenário exige dependências de execução da skill.

### 3.3 Protocolo experimental A/B

- [ ] Comparar sessões independentes com e sem a skill, partindo do mesmo commit e prompt; manter modelo/versão, ferramentas, permissões, orçamento e workflow equivalentes.
- [ ] Registrar versão da skill, agente, modelo, configuração, identificador da execução, resultado, duração e tokens quando disponíveis.
- [ ] Alternar ou randomizar a ordem das condições; não reutilizar contexto nem expor asserções privadas ao agente.
- [ ] Começar com 3 repetições exploratórias por condição; usar 5 como alvo inicial e ampliar para 10 ou mais em cenários críticos conforme orçamento e variabilidade.
- [ ] Executar código gerado em ambiente isolado, sem segredos. Registrar falhas, timeouts e recusas; não excluir resultados desfavoráveis.
- [ ] Reportar taxa de sucesso funcional e de regressão em todas as execuções; comparar medianas e dispersão de diff entre soluções aprovadas, informando denominadores e viés de seleção. Reportar escopo, duplicação, dependências, tempo e tokens quando mensuráveis.
- [ ] Revisar qualidade semântica com critérios previamente definidos, preferencialmente sem identificar a condição experimental. Registrar quem revisa e como resolver discordância entre revisores; cenários de julgamento subjetivo (ex.: 11) têm essa limitação registrada no relatório.

### 3.3.1 Piloto mínimo (antes de escalar para os 14 cenários)

- [ ] Executar primeiro um piloto com 5 cenários representativos — 01 (Python), 04 (PHP/Laravel), 07 (TypeScript), 09 (zero diff) e 11 (complexidade necessária) — com 3 repetições por condição.
- [ ] Só expandir para os demais cenários após o primeiro relatório real do piloto, com metodologia, dados brutos e limitações publicados.
- [ ] Definir os limiares de sucesso antes de rodar o piloto (ver seção 9): taxa de sucesso funcional com a skill não inferior à condição sem skill, e redução mediana de diff entre soluções aprovadas. Sem limiares prévios, nenhum resultado pode ser declarado sucesso após o fato.

**Aceitação:** relatório reproduzível com dados brutos, metodologia e limitações. Nenhuma alegação de superioridade baseada apenas em uma execução ou em métricas fictícias. Correção e segurança são gates eliminatórios por execução. Se os resultados forem inconclusivos ou negativos, publicar essa conclusão e investigar antes de ampliar alegações.

### 3.4 Relatórios e CI

- [ ] Manter testes determinísticos em push/PR; executar benchmarks com IA sob demanda, com orçamento explícito.
- [ ] Gerar relatório Markdown/JSON simples; substituir números hipotéticos do README somente por dados efetivamente medidos e contextualizados.
- [ ] Preservar resultados brutos como artefatos ou arquivos compactos, sem segredos ou dados pessoais.

**Gate da versão:** testes determinísticos e novos verificadores aprovados; pelo menos um piloto A/B real em cenários representativos de Python, PHP/Laravel e TypeScript, com repetições documentadas. Caso não haja acesso a agentes ou orçamento, registrar o bloqueio e não declarar eficácia comprovada.

## 4. v1.2.0 — Universal Adoption

**Prioridade: P1. Dependência:** infraestrutura de avaliação da v1.1.0.

### 4.1 Internacionalização e documentação

- [ ] Adotar inglês como idioma canônico do SKILL.md e dos três adapters, preservando semântica, prioridades e gates.
- [ ] Traduzir README para inglês e manter README.pt-BR.md como documentação alternativa; preservar diagramas e exemplos relevantes.
- [ ] Não criar duas versões executáveis da skill. Preservar a resposta do agente no idioma do usuário.
- [ ] Remover o espelho integral do SKILL.md dos READMEs, mantendo resumo e link canônico; substituir teste de espelhamento por validação dos links pertinentes.
- [ ] Revisar tradução e executar regressão comportamental comparando instruções anteriores e traduzidas em condições equivalentes.

**Aceitação:** uma única fonte de verdade executável; links válidos; nenhuma perda semântica identificada; resultados da regressão linguística documentados. Remoção do espelho é uma mudança documental deliberada, não alteração da skill.

### 4.2 Compatibilidade por agente

| Agente | Instalação | Descoberta pelo agente | Ativação | Eficácia |
|---|---|---|---|---|
| Codex | Validada (Linux, cópia) | Pendente | Pendente | Pendente |
| Cursor | Pendente | Pendente | Pendente | Pendente |
| Claude Code | Pendente | Pendente | Pendente | Pendente |
| Kiro | Pendente | Pendente | Pendente | Pendente |
| Gemini CLI | Pendente | Pendente | Pendente | Pendente |
| GitHub Copilot | Pendente | Pendente | Pendente | Pendente |

- [ ] Priorizar Codex, Cursor e Claude Code; ampliar a matriz conforme disponibilidade e demanda.
- [ ] Verificar instalação global/projeto, descoberta pelo agente, ativação observável e execução de evals; registrar versões, sistema operacional, modo de instalação e evidências.
- [ ] Testar atualização entre tags distintas, instalação por tag, remoção e preservação de outras skills; avaliar symlink quando suportado.
- [ ] Não confundir descoberta pelo Skills CLI com descoberta pelo agente, nem ativação com eficácia.

### 4.3 Compatibilidade por workflow

| Workflow | Critérios de integração real |
|---|---|
| Standalone | Núcleo suficiente; não carregar referências irrelevantes |
| Kiro Specs | Spec ativa, steering e requisitos aprovados preservados |
| GitHub Spec Kit | Constituição, tarefas e etapas respeitadas; analyze somente leitura |
| Superpowers | TDD, revisão e restrições de execução delegada preservadas |
| Múltiplos workflows | Seleção por atividade real, não mera presença de diretórios |
| Adapter indisponível | Fallback ao núcleo e limitação informada |
| Conflito de requisitos | Bloqueio explícito, sem reescrever contratos aprovados |

- [ ] Executar cenários com frameworks reais e artefatos equivalentes nas condições A/B.
- [ ] Verificar acesso aos adapters por rastros de ferramentas e resultados, não por autodeclaração do agente.

**Gate da versão:** documentação bilíngue consistente; regressão da tradução executada; matriz com evidências reais para agentes prioritários e workflows testados. Contextos indisponíveis permanecem explicitamente pendentes, sem alegação de suporte validado.

## 5. v1.3.0 — Evidence-Driven Optimization

**Prioridade: P2. Dependência:** resultados A/B e regressões das versões anteriores.

- [ ] Realizar Mutation Evals: remover ou enfraquecer uma instrução por vez em cópias isoladas, sem alterar a versão publicada.
- [ ] Avaliar Reuse First, Scope Discipline, Minimal Diff Gate, Workflow Discovery, Delegated Execution e prioridade de segurança/correção.
- [ ] Comparar versão integral e mutante com mesmos cenários, modelo e condições; repetir execuções e registrar variação.
- [ ] Identificar regras candidatas a simplificação, redundâncias, conflitos e instruções excessivamente rígidas.
- [ ] Medir impacto em correção, segurança, escopo, tokens e tempo; preservar regras críticas quando a cobertura não for suficiente para justificar remoção.
- [ ] Alterar somente instruções com necessidade demonstrada e executar regressão completa antes de publicar.

**Aceitação:** cada mudança no núcleo tem evidência e justificativa rastreáveis. Ausência de efeito observado não é prova de inutilidade. Se nenhuma simplificação segura for demonstrada, não publicar uma versão apenas para cumprir o roadmap.

## 6. Backlog condicionado a necessidade real

- [ ] Avaliar Promptfoo ou outro runner existente somente quando a execução manual se tornar gargalo mensurável.
- [ ] Ampliar linguagens, agentes, plataformas e fixtures com base em falhas ou demanda observada.
- [ ] Considerar distribuição offline ou instalador próprio apenas se o Skills CLI não atender a requisitos concretos.
- [ ] Avaliar mecanismos adicionais de proteção de release e cadeia de suprimentos conforme risco e adoção.

**Fora do escopo atual:** framework proprietário de evals, banco de dados, dashboard web, CLI própria, agentes avaliadores permanentes, adapters por IDE sem necessidade e pontuação agregada arbitrária.

## 7. Definition of Done transversal

- [ ] Requisito e escopo explícitos; alternativas existentes examinadas antes de criar código.
- [ ] Diff justificado; nenhuma refatoração oportunista, dependência especulativa ou duplicação evitável.
- [ ] Testes relevantes aprovados; regressões, segurança e alterações preexistentes verificadas.
- [ ] Documentação e matriz de compatibilidade refletem somente o que foi demonstrado.
- [ ] Limitações, resultados negativos e verificações não executadas registrados.
- [ ] Revisão do Minimal Diff Gate concluída; commits convencionais e CI aprovados.

## 8. Versionamento e publicação

Usar SemVer: PATCH para correções compatíveis, MINOR para evolução compatível e MAJOR para mudanças incompatíveis. Os números deste roadmap são provisórios; revisar compatibilidade antes de cada release.

1. Implementar entregáveis em mudanças pequenas e revisáveis, preferencialmente em branches e PRs.
2. Executar testes e revisar evidências; não confundir CI verde com eficácia comportamental.
3. Preparar notas de release com mudanças, validações, limitações e instruções de migração quando necessárias.
4. Seguir o mecanismo atual: commit na main com assunto `chore(release): vX.Y.Z` e notas no corpo; CI valida antes de criar tag anotada e GitHub Release. Congelar a main entre o commit de release e a criação da tag (ou criar a tag a partir do commit alvo explícito), para que a tag não aponte para um commit posterior.
5. Confirmar tag, commit alvo, release e pipeline. Não reescrever tags publicadas; corrigir problemas em nova versão.

## 9. Ordem de execução

| Ordem | Entrega | Dependência |
|---|---|---|
| 1 | Métricas de diff e testes do verificador | v1.0.0 |
| 2 | Fixtures Laravel e TypeScript | 1 |
| 3 | Zero Diff, segurança, complexidade necessária e demais cenários | 1–2 |
| 3a | Piloto mínimo (cenários 01, 04, 07, 09 e 11, 3 repetições por condição) com limiares definidos antes | 1–3 |
| 4 | Piloto A/B repetido e relatório real | 1–3, 3a |
| 5 | Internacionalização e eliminação do espelho | 4 |
| 6 | Regressão linguística e matriz de agentes/workflows | 4–5 |
| 7 | Mutation Evals e refinamento baseado em evidências | 4–6 |

**Critério de sucesso do projeto:** redução consistente de alterações desnecessárias em tarefas representativas, sem deterioração demonstrada de correção, segurança ou manutenibilidade, com evidências e limites publicamente verificáveis.

**Limiares do piloto (provisórios, definidos antes da primeira execução):** taxa de sucesso funcional com a skill não inferior à da condição sem skill; redução mediana de diff (arquivos e linhas alterados) entre soluções aprovadas; zero regressões de segurança introduzidas nas execuções aprovadas. Limiares revisados somente com justificativa registrada, nunca após ver os resultados.
