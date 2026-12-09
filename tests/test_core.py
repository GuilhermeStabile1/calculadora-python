import pytest

from calculadora.core import ErroCalculo, calcular, formatar


@pytest.mark.parametrize("conta, esperado", [
    ("2+3", 5),
    ("10 − 4", 6),
    ("6 × 7", 42),
    ("9 ÷ 2", 4.5),
    ("2 × (3 + 4)", 14),
    ("-5 + 2", -3),
    ("2^10", 1024),
    ("1,5 + 1,5", 3),
])
def test_contas(conta, esperado):
    assert calcular(conta) == esperado


@pytest.mark.parametrize("conta", ["5 ÷ 0", "2 +", "abc", "__import__('os')", "", "9^99999"])
def test_erros(conta):
    with pytest.raises(ErroCalculo):
        calcular(conta)


def test_formatar():
    assert formatar(4.0) == "4"
    assert formatar(4.5) == "4,5"
    assert formatar(1 / 3) == "0,3333333333"
