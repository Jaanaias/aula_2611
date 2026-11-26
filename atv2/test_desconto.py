from desconto import calcular_preco


def test_produto_sem_desconto():
    assert calcular_preco(100.0, 0) == 100.0


def test_produto_com_desconto():
    assert calcular_preco(200.0, 15) == 170.0
    assert calcular_preco(49.90, 10) == 44.91


def test_desconto_cem_por_cento():
    assert calcular_preco(150.0, 100) == 0.0


def test_valor_zero():
    assert calcular_preco(0.0, 20) == 0.0