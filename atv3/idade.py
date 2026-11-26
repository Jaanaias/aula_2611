def maior_de_idade(idade):
    
    if isinstance(idade, bool) or not isinstance(idade, (int, float)):
        return None

 
    if idade < 0:
        return None

    return idade >= 18