# mega-sena-trng

Gera jogos da Mega-Sena com números aleatórios de verdade.

Os números vêm do [random.org](https://www.random.org), que usa ruído atmosférico captado por rádio.
Não há semente nem algoritmo pseudoaleatório.
Cada jogo é uma permutação nova de 1 a 60, e o programa pega as primeiras dezenas dela.
Assim nenhum número se repete dentro do jogo.

Só usa a biblioteca padrão do Python. Precisa de internet.

## Uso

```sh
python megasena.py              # 1 jogo de 6 dezenas
python megasena.py -j 5         # 5 jogos
python megasena.py -j 3 -d 8    # 3 jogos de 8 dezenas
```

O programa confere a cota diária do random.org antes de pedir os números.
Se a cota acabou ou o site não responde, ele sai com erro. Ele nunca cai para um gerador local.

## Testes

```sh
uv run pytest
```
