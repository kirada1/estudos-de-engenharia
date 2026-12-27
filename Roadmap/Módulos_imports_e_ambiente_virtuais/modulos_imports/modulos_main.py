from modulos import validar_descricao



descricao = input("insert the description of product here: ")
if validar_descricao(descricao):
    print("description correct:")
