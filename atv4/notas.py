def calcular_media(*notas):
   
    if len(notas) < 2:
        return None

    for nota in notas:
        if isinstance(nota, bool) or not isinstance(nota, (int, float)):
            return None
        if nota < 0 or nota > 10:
            return None

    return round(sum(notas) / len(notas), 2)