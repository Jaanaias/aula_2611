from idade import maior_de_idade


def test_menor_de_idade():
    assert maior_de_idade(17) == False


def test_idade_limite_dezoito():
    assert maior_de_idade(18) == True


def test_maior_de_idade():
    assert maior_de_idade(19) == True


def test_idade_zero():
    assert maior_de_idade(0) == False


def test_idade_negativa():
    assert maior_de_idade(-1) is None
    assert maior_de_idade(-10) is None


def test_entradas_invalidas():
    assert maior_de_idade(True) is None
    assert maior_de_idade(False) is None
    assert maior_de_idade("18") is None