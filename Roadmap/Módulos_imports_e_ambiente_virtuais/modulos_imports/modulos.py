# create one modulo

# modulo create for validation name of product
    # using snake_case
    # using type hints

"""
1 - descrição com no minimo 4 caracteres ===== ok
2 - deacrição no maximo 20 caracteres ===== ok
3 - sem espaçõs em branco no começo e no final da descrição ===== ok

"""
def validar_descricao(descricao:str) -> bool: # function returns logical value
    # validar tamanho atende ao requisitos
    # strip para impedir descrição em branco e espaços vazios no começo e no final 
    tamanho_valido = 3 < len(descricao.strip()) <= 20 
    return tamanho_valido