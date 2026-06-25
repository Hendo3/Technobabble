
# Tecnobabble

Gerador simples de technobabble em Python.

Modos disponíveis:

- `excuse` — cria uma desculpa para erros/falhas (modo padrão).
- `technobabble` — frase técnica que soa plausível mas não tem sentido.
- `serious` — mensagem que parece séria/preocupante.

Execução
-------

Você pode executar o pacote diretamente com `python -m main` (recomendado):

```bash
python -m main [modo] [--count N] [--seed S] [--verbosity low|medium|high]
```

Onde `modo` é opcional (padrão: `excuse`).

Opções mais usadas
------------------

- `--count, -n` : número de itens a gerar (padrão: 1)
- `--seed, -s` : semente para saída determinística
- `--verbosity, -v` : nível de detalhe (`low`, `medium`, `high`) — por padrão `low`

Exemplos
--------

Gerar 3 desculpas determinísticas:

```bash
python -m main --count 3 --seed 42
```

Gerar uma mensagem séria com detalhes:

```bash
python -m main serious -v high
```

Observações
-----------

- As saídas usam códigos ANSI para cor, negrito e dim; certifique-se de que seu terminal suporta ANSI.
- Identificadores e hashes são exibidos com cor para parecerem mais plausíveis.
- O comportamento determinístico usa uma RNG raiz derivada de `--seed, -s` para maior variabilidade reprodutível.



