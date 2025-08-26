import pytest
from juros_composto import calcular_juros_compostos



def test_capital_investido_string():
    with pytest.raises(ValueError, match="O capital investido deve ser um número"):
        calcular_juros_compostos("ola", 20, 2)

def test_capital_investido_negativo():
    with pytest.raises(ValueError, match="O capital investido não pode ser negativo."):
        calcular_juros_compostos(-5, 20, 2)



def test_taxa_juros_string():
    with pytest.raises(ValueError, match="A taxa de juros deve ser um número"):
        calcular_juros_compostos(200, "abc", 2)

def test_taxa_juros_negativa():
    with pytest.raises(ValueError, match="A taxa de juros não pode ser negativa."):
        calcular_juros_compostos(200, -10, 2)



def test_tempo_string():
    with pytest.raises(ValueError, match="O tempo deve ser um número"):
        calcular_juros_compostos(200, 10, "dois")

def test_tempo_negativo():
    with pytest.raises(ValueError, match="O tempo não pode ser negativo."):
        calcular_juros_compostos(200, 10, -3)



def test_calculo_basico():
    juros, montante = calcular_juros_compostos(1000, 10, 2)
    assert round(juros, 2) == 210.0
    assert round(montante, 2) == 1210.0



def test_capital_zero():
    juros, montante = calcular_juros_compostos(0, 10, 5)
    assert juros == 0
    assert montante == 0

def test_taxa_zero():
    juros, montante = calcular_juros_compostos(1000, 0, 5)
    assert juros == 0
    assert montante == 1000

def test_tempo_zero():
    juros, montante = calcular_juros_compostos(1000, 10, 0)
    assert juros == 0
    assert montante == 1000



def test_tempo_decimal():
    juros, montante = calcular_juros_compostos(1000, 10, 0.5)
    assert round(montante, 2) == 1048.81  
