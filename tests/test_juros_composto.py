import pytest
from juros_composto import calcular_juros_compostos

def test_validar_capital_investido_string():
        capital_investido = "ola"
        taxa_juro = 20
        tempo = 2

    
        with pytest.raises(ValueError, match="O capital investido deve ser um número (int ou float)."):
            test_validar_capital_investido_string(capital_investido, taxa_juro, tempo)


def test_validar_capital_investido_negativo():
        capital_investido = -5
        taxa_juro = 20
        tempo = 2

    
        with pytest.raises(ValueError, match="A taxa de juros não pode ser negativa."):
            test_validar_capital_investido_string(capital_investido, taxa_juro,tempo)




def test_validar_taxa_juro_string():
        capital_investido = 200
        taxa_juro = -10
        tempo = 2

    
        with pytest.raises(ValueError, match="A taxa de juros deve ser um número (int ou float)."):
            test_validar_taxa_juro_string(capital_investido,taxa_juro,tempo)

# def test_validar_taxa_juro_negativo():
#         taxa_juro = [-5, 2,5]

    
#         with pytest.raises(ValueError, match="A taxa de juros não pode ser negativa."):
#             test_validar_taxa_juro_negativo(taxa_juro)




# def test_validar_tempo_string():
#         tempo = "20"

    
#         with pytest.raises(ValueError, match="O tempo deve ser um número (int ou float)."):
#             test_validar_taxa_juro_string(tempo)

# def test_validar_tempo_negativo():
#         tempo = -7

    
#         with pytest.raises(ValueError, match="O tempo não pode ser negativo."):
#             test_validar_taxa_juro_negativo(tempo)







def test_valida_tempo_vazio():
    capital_investido= 300
    taxa_juro=30
    tempo=   None

    with pytest.raises(ValueError, match="Preencher o tempo"):
            test_valida_tempo_vazio(capital_investido,taxa_juro,tempo)


def test_valida_taxa_vazio():
    capital_investido= 300
    taxa_juro=None
    tempo=   2

    with pytest.raises(ValueError, match="Preencher a taxa"):
            test_valida_tempo_vazio(capital_investido,taxa_juro,tempo)


def test_valida_capital_vazio():
    capital_investido= None
    taxa_juro=20
    tempo=   2

    with pytest.raises(ValueError, match="Preencher o capital"):
            test_valida_tempo_vazio(capital_investido,taxa_juro,tempo)





def test_valida_tempo_igual_zero():
    capital_investido= 200
    taxa_juro=20
    tempo=   0

    with pytest.raises(ValueError, match="inserir valor maior que 0"):
            test_valida_tempo_vazio(capital_investido,taxa_juro,tempo)


def test_valida_taxa_igual_zero():
    capital_investido= 200
    taxa_juro=0
    tempo=   2

    with pytest.raises(ValueError, match="inserir valor maior que 0"):
            test_valida_tempo_vazio(capital_investido,taxa_juro,tempo)


def test_valida_capital_igual_zero():
    capital_investido= 0
    taxa_juro=20
    tempo=   2

    with pytest.raises(ValueError, match="inserir valor maior que 0"):
            test_valida_tempo_vazio(capital_investido,taxa_juro,tempo)








    