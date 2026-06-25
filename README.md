# Tecnobabble

Gerador simples de technobabble com três modos:

- `excuse` — cria uma desculpa para erros/falhas.
- `technobabble` — frase técnica que soa plausível mas não tem sentido.
- `serious` — mensagem que parece séria/preocupante.

Uso (CLI):

```bash
python -m main.cli technobabble --count 3 --seed 42
```

Implementado em Python puro (stdlib). Testes básicos em `tests/`.
