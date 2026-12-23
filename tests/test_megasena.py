import pytest

import megasena


def fonte_fixa():
    return [60, 1, 33, 7, 15, 42, 8, 2] + [n for n in range(3, 60) if n not in (7, 8, 15, 33, 42)]


def test_jogo_pega_as_primeiras_dezenas_ordenadas():
    assert megasena.jogo(6, fonte=fonte_fixa) == [1, 7, 15, 33, 42, 60]


def test_jogo_com_mais_dezenas():
    assert megasena.jogo(8, fonte=fonte_fixa) == [1, 2, 7, 8, 15, 33, 42, 60]


@pytest.mark.parametrize("dezenas", [5, 21])
def test_jogo_recusa_dezenas_fora_da_faixa(dezenas):
    with pytest.raises(ValueError):
        megasena.jogo(dezenas, fonte=fonte_fixa)


def test_sequencia_recusa_resposta_incompleta(monkeypatch):
    monkeypatch.setattr(megasena, "_get", lambda url: "1\n2\n3\n")
    with pytest.raises(megasena.ErroRandomOrg):
        megasena.sequencia_random_org()


def test_sequencia_sistema_e_permutacao_de_1_a_60():
    assert sorted(megasena.sequencia_sistema()) == list(range(1, 61))


def test_jogo_padrao_offline_sem_repeticao():
    numeros = megasena.jogo(20)
    assert len(set(numeros)) == 20
    assert all(1 <= n <= 60 for n in numeros)
