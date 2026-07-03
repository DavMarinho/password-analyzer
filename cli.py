import getpass
import sys

from analyzer import analyze
from hibp import HIBPError, check_pwned

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass


def main():
    if len(sys.argv) > 1:
        password = sys.argv[1]
    else:
        password = getpass.getpass("Senha (oculta): ")

    if not password:
        print("Nenhuma senha informada.")
        return 1

    r = analyze(password)
    print(f"\nClassificacao : {r.label}")
    print(f"Entropia      : {r.entropy_bits} bits")
    print(f"Tamanho       : {r.length} chars")
    print(f"Charset       : {r.charset_size} simbolos")
    print(f"Quebra offline: {r.crack_time_human}")

    try:
        count = check_pwned(password)
    except HIBPError as exc:
        print(f"\n{exc}")
        return 2

    if count == 0:
        print("\nNao encontrada em vazamentos conhecidos.")
    else:
        print(f"\nVazada {count:,} vezes. Nao use.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
