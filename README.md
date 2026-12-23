# mega-sena-trng

Gera jogos da Mega-Sena com números aleatórios de verdade.

Cada jogo é uma permutação nova de 1 a 60, e o programa pega as primeiras dezenas dela.
Assim nenhum número se repete dentro do jogo.

Só usa a biblioteca padrão do Python.

## Fontes

| Fonte | Origem | Internet |
|---|---|---|
| `sistema` (padrão) | gerador do kernel pelo módulo `secrets`, alimentado por entropia de hardware (`RDSEED`, `RDRAND`, tempo de interrupções) | não |
| `random.org` | ruído atmosférico captado por rádio, em [random.org](https://www.random.org) | sim |

As duas fontes dão a mesma chance a cada número.
Nenhuma aumenta a chance de acerto: 1 em 50.063.860 para 6 dezenas.

## Uso

```sh
python megasena.py              # 1 jogo de 6 dezenas
python megasena.py -j 5         # 5 jogos
python megasena.py -j 3 -d 8    # 3 jogos de 8 dezenas
python megasena.py -f random.org  # 1 jogo com ruído atmosférico
```

Com `-f random.org`, o programa confere a cota diária do random.org antes de pedir os números.
Se a cota acabou ou o site não responde, ele sai com erro. Ele nunca troca de fonte sozinho.

## Testes

```sh
uv run pytest
```
