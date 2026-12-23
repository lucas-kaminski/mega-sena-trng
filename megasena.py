"""Jogos da Mega-Sena com números aleatórios de verdade.

Fonte padrão (sistema): o gerador do kernel, via módulo secrets, alimentado
por entropia de hardware (RDSEED/RDRAND, tempo de interrupções). Funciona offline.

Fonte random.org: ruído atmosférico captado por rádio. Precisa de internet.
"""

import argparse
import secrets
import sys
import urllib.error
import urllib.request

MENOR = 1
MAIOR = 60
DEZENAS_MIN = 6
DEZENAS_MAX = 20
USER_AGENT = "mega-sena-trng"
TIMEOUT = 15


class ErroRandomOrg(RuntimeError):
    pass


def _get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.read().decode()
    except urllib.error.HTTPError as e:
        raise ErroRandomOrg(f"random.org respondeu {e.code}: {e.read().decode().strip()}") from e
    except urllib.error.URLError as e:
        raise ErroRandomOrg(f"sem conexão com o random.org: {e.reason}") from e


def cota_restante() -> int:
    return int(_get("https://www.random.org/quota/?format=plain").strip())


def sequencia_sistema() -> list[int]:
    """Uma permutação de 1 a 60 com o gerador de entropia do sistema."""
    numeros = list(range(MENOR, MAIOR + 1))
    secrets.SystemRandom().shuffle(numeros)
    return numeros


def sequencia_random_org() -> list[int]:
    """Uma permutação verdadeiramente aleatória de 1 a 60."""
    url = (
        "https://www.random.org/sequences/"
        f"?min={MENOR}&max={MAIOR}&col=1&format=plain&rnd=new"
    )
    numeros = [int(linha) for linha in _get(url).split()]
    if sorted(numeros) != list(range(MENOR, MAIOR + 1)):
        raise ErroRandomOrg(f"sequência inválida do random.org: {numeros}")
    return numeros


def jogo(dezenas: int, fonte=sequencia_sistema) -> list[int]:
    if not DEZENAS_MIN <= dezenas <= DEZENAS_MAX:
        raise ValueError(f"dezenas deve estar entre {DEZENAS_MIN} e {DEZENAS_MAX}")
    return sorted(fonte()[:dezenas])


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("-j", "--jogos", type=int, default=1, help="quantos jogos (padrão 1)")
    p.add_argument(
        "-d", "--dezenas", type=int, default=DEZENAS_MIN,
        help=f"dezenas por jogo, de {DEZENAS_MIN} a {DEZENAS_MAX} (padrão {DEZENAS_MIN})",
    )
    p.add_argument(
        "-f", "--fonte", choices=["sistema", "random.org"], default="sistema",
        help="sistema: offline, entropia do kernel (padrão); random.org: ruído atmosférico, online",
    )
    args = p.parse_args(argv)
    if args.jogos < 1:
        p.error("jogos deve ser pelo menos 1")
    if not DEZENAS_MIN <= args.dezenas <= DEZENAS_MAX:
        p.error(f"dezenas deve estar entre {DEZENAS_MIN} e {DEZENAS_MAX}")

    try:
        if args.fonte == "random.org":
            if cota_restante() <= 0:
                raise ErroRandomOrg("cota diária do random.org esgotada para este IP; tente amanhã")
            fonte = sequencia_random_org
        else:
            fonte = sequencia_sistema
        for _ in range(args.jogos):
            print(" ".join(f"{n:02d}" for n in jogo(args.dezenas, fonte=fonte)))
    except ErroRandomOrg as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
