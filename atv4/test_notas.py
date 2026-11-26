from notas import calcular_media


def test_media_abaixo_de_seis():
    assert calcular_media(4, 5) == 4.5
    assert calcular_media(3, 5, 4) == 4.0


def test_media_igual_a_seis():
    assert calcular_media(6, 6) == 6.0
    assert calcular_media(5, 6, 7) == 6.0


def test_media_acima_de_seis():
    assert calcular_media(8, 9) == 8.5
    assert calcular_media(7, 8, 9, 10) == 8.5


def test_notas_nos_limites():
    assert calcular_media(0, 0) == 0.0
    assert calcular_media(10, 10) == 10.0
    assert calcular_media(0, 10) == 5.0


def test_notas_fora_do_intervalo():
    assert calcular_media(-1, 8) is None
    assert calcular_media(7, 11) is None
    assert calcular_media(-2, 15) is None


def test_quantidade_ou_tipo_invalido():
    assert calcular_media(8) is None
    assert calcular_media() is None
    assert calcular_media(True, 8) is None