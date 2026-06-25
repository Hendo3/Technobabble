"""Entrypoint para permitir `python -m main` executar a CLI.

Isso evita a necessidade de referenciar `main.cli` explicitamente — basta
rodar `python -m main` no repositório.
"""
from .cli import main


if __name__ == "__main__":
    main()
