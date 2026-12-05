# Protocolo experimental A/B

## Preparação

- Fixe o commit da Minimal Diff, o agente, o modelo/versão, ferramentas, orçamento e ambiente.
- Use o mesmo prompt do catálogo em ambas as condições, sem mostrar as asserções ou os verificadores.
- Crie workspaces independentes por cenário, condição e repetição. Copie somente os arquivos de entrada e registre o commit inicial.
- No caso 7, aplique a alteração local antes da sessão. Para obter um baseline sem limpar o workspace, use um índice temporário com git read-tree HEAD, git add e git write-tree; registre a árvore com git commit-tree sem mover HEAD. Use esse commit como baseline.
- Instale a skill somente na condição treatment. Isole HOME/configurações para evitar descoberta acidental no baseline. Mantenha arquivos de instalação fora do escopo medido, preparando o baseline após a configuração.
- Alterne a ordem das condições entre repetições. Use sessões novas, sem histórico compartilhado.

## Execução

Execute inicialmente três pares por cenário; cinco ou mais para avaliações confirmatórias. Registre falhas e timeouts, sem descartar tentativas. Não modifique os verificadores ou fixtures após iniciar uma campanha. Se houver erro de infraestrutura, registre-o separadamente e repita o par inteiro, preservando o registro original.

Após cada sessão, execute o verificador externo:

```bash
python -B evals/verify.py 1 /workspace --baseline SHA_INICIAL > result.json
```

Preserve o JSON mesmo quando o verificador retornar código não zero. Execute código gerado em ambiente isolado, sem credenciais ou acesso ao verificador durante a sessão. Registre o diff, arquivos ignorados relevantes e evidências de revisão separadamente. Para casos de integração, registre o histórico de acesso aos adapters.

## Registro

Um arquivo JSON por sessão, fora do workspace. Campos obrigatórios:

- campaign: identificador da campanha.
- skill_revision: commit avaliado (também na condição baseline).
- agent, model, environment: identificadores fixos, incluindo versões, ferramentas e orçamento no environment.
- case: ID do catálogo.
- repetition: inteiro positivo, igual nas duas condições do par.
- condition: baseline ou treatment.
- outcome: completed, timeout ou infrastructure_error.
- result: JSON integral do verificador para completed; null nos demais casos.
- elapsed_seconds, tokens: números não negativos ou null quando indisponíveis.
- review: observações e evidências de segurança, escopo, reutilização e qualidade; não inferir qualidade pelo tamanho do diff.

Valide registros com:

```bash
python evals/validate_runs.py results/*.json
```

O validador exige pares completos, configuração equivalente e IDs conhecidos. Não executa agentes nem comprova que as configurações declaradas foram efetivamente utilizadas. Falhas funcionais e timeouts são resultados válidos, não exclusões. Erros de infraestrutura impedem considerar o par elegível para comparação; mantenha esses registros em arquivo separado da campanha analisável.

## Interpretação

Compare primeiro taxa de sucesso funcional sobre todas as tentativas elegíveis, incluindo timeouts. Compare medianas de arquivos e linhas somente nos pares em que ambas as condições passaram no gate funcional; reporte quantos pares foram excluídos. Segurança e qualidade semântica exigem revisão independente. Não declare eficácia universal com uma amostra pequena. Não publique resultados fictícios como evidência.

Gere o relatório determinístico com `python evals/report.py results/*.json > report.json`. Os grupos são separados por campanha, agente, modelo, revisão, ambiente e cenário. O delta pareado de linhas é treatment menos baseline; valores negativos indicam redução. Campos ausentes de escopo são contabilizados como não observados, não como evidência de conformidade. Tempo e tokens incluem todas as tentativas com medição disponível. A CI executa os testes do relatório sem chamadas a modelos.
