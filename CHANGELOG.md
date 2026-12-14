# Changelog

Todas as mudanças relevantes deste projeto são registradas aqui.
O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
e o versionamento segue [SemVer](https://semver.org/lang/pt-BR/).

## [Unreleased]

### Adicionado

- Infraestrutura de evals: medição de diffs do workspace contra baseline
  explícita, cenários Laravel e TypeScript, e casos de diff zero, workspace
  sujo e complexidade necessária.
- Protocolo reproduzível de avaliação pareada (com × sem skill) e geração de
  relatórios comparativos.
- Runner local opt-in do piloto com Codex.
- Documentação de projeto: `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`
  e templates de issue/PR.

### Removido

- Espelho integral do `SKILL.md` no README e os testes estruturais redundantes
  com o validador oficial `skills-ref`; o README passa a apontar para a fonte
  única da definição. O job de instalação da Skills CLI sai do caminho de cada
  push/PR e passa a rodar manualmente, semanalmente e no release. Controles
  positivo/negativo foram adicionados aos verificadores dos casos 1, 2 e 3.

### Corrigido

- Verificador Laravel: bind do dispatcher chamável, da requisição HTTP atual
  e compartilhamento do container do router.

## [1.0.0] - 2026-12-05

### Adicionado

- Skill Minimal Diff (`skills/minimal-diff/SKILL.md`): política universal de
  minimização de complexidade para agentes de IA, com ordem de prioridades,
  disciplina de escopo, orçamento de complexidade e Minimal Diff Gate.
- Referências de integração com Kiro, GitHub Spec Kit e Superpowers.
- Instalação via `npx skills add isckosta/minimal-diff` e instalação manual.
- Catálogo inicial de evals e testes de estrutura.
