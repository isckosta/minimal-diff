# Como contribuir

Obrigado pelo interesse no Minimal Diff. Este projeto segue a própria
filosofia: **a menor mudança funcionalmente correta, segura e suficiente**.

## Antes de abrir uma issue

- Verifique se já existe uma issue aberta sobre o mesmo assunto.
- Para relatos de comportamento da skill, inclua: o agente/ferramenta usado,
  a tarefa solicitada, o que a skill fez e o que você esperava.
- Não alegue eficácia ou ineficácia com base em uma única execução; se tiver
  dados de evals, anexe o relatório gerado pela infraestrutura em `evals/`.

## Antes de abrir um pull request

1. Mantenha o diff mínimo: nada de refatoração, formatação ou limpeza fora
   do escopo da mudança.
2. Se alterar `skills/minimal-diff/SKILL.md`, atualize também a cópia
   espelhada no `README.md` (os testes verificam a igualdade).
3. Rode os testes locais:

   ```bash
   python3 -m unittest discover -s tests
   ```

   O teste do cenário Laravel é pulado quando PHP/Illuminate não estão
   disponíveis; declare isso na descrição do PR.
4. Use mensagens de commit com prefixo, por exemplo `feat:`, `fix:`,
   `docs:` ou `test:`.
5. Registre mudanças relevantes na seção `[Unreleased]` do `CHANGELOG.md`.

## Escopo

Mudanças na política da skill precisam de justificativa técnica concreta:
qual problema real elas resolvem e por que a regra atual é insuficiente.
Complexidade adicional sem justificativa será recusada — é literalmente o
propósito do projeto.
