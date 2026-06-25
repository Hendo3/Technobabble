import argparse
from . import config
from .generator import generate


def main():
    parser = argparse.ArgumentParser(prog="tecnobabble", description="Gerador simples de Technobabble")
    parser.add_argument("mode", choices=["excuse", "technobabble", "serious"], help="Modo de geração")
    parser.add_argument("--count", "-n", type=int, default=1, help="Número de frases a gerar")
    parser.add_argument("--seed", type=int, default=None, help="Semente para saída determinística")
    parser.add_argument("--verbosity", "-v", choices=["low", "medium", "high"], default="low", help="Nível de detalhe: low (curto), medium, high")
    args = parser.parse_args()

    results = generate(mode=args.mode, seed=args.seed, count=args.count, verbosity=args.verbosity)
    for line in results:
        print(f"{config.CYAN}{line}{config.NC}")


if __name__ == "__main__":
    main()
