import argparse
from . import config
from .generator import generate


def main():
    parser = argparse.ArgumentParser(prog="tecnobabble", description="Gerador simples de Technobabble")
    parser.add_argument("mode", nargs="?", choices=["excuse", "technobabble", "serious"], default="excuse", help="Modo de geração (padrão: excuse)")
    parser.add_argument("--count", "-n", type=int, default=1, help="Número de frases a gerar")
    parser.add_argument("--seed", "-s", type=int, default=None, help="Semente para saída determinística")
    parser.add_argument("--verbosity", "-v", choices=["low", "medium", "high"], default="low", help="Nível de detalhe: low (curto), medium, high")
    args = parser.parse_args()

    results = generate(mode=args.mode, seed=args.seed, count=args.count, verbosity=args.verbosity)
    for line in results:
        print(line)


if __name__ == "__main__":
    main()
