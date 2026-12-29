# Exercício 04, módulo de validações reutilizável. Cria o arquivo validacoes ponto py com 
# três funções de validação diferentes: primeira, validar a descrição; segunda,
# validar preço maior que zero; terceira, validar quantidade inteira positiva.
# Depois cria o main_04 ponto py importando o módulo
# validacoes e testando as três funções com valores válidos e valores inválidos.

# criar um arquivo de validações = ok

# criar uma função para validar descrição, se a descrição inserida e valida

# OQUE VALIDAR
# 1- descrição não pode ser vazia
# 2- descrição não pode ter caracters vazios no começo e no final e tambem não pode conter somente espaços 
# 3- tem que conter mais de 4 caracteres e menos de 20
def menu():
    print(f"{15*"="} Painel de cadastro {15*"="}\n")

def retornos(descrição:bool, preco:bool, quantidade:bool) ->None :
    if descrição and preco and quantidade:
        print(f"CADASTRADOS COM SUCESSO.....")
    else:
        print("PROBLEMAS EM EFETUAR O CADASTRO......")

def validar_descricao() -> list:
    while True:
        
        #  1 - 2
        # variavel que recebe a descrição do produto
        descricao = input("Descrição: ").strip() # usando o strip para retirar espaços vazios no inicio e no final da descrição, e tirando espaços se o usuario tiver inserido somente espaços
        # validando se a descrição esta vazia
        descricao_entre_4e20 = 3 < len(descricao) <20

        if descricao_entre_4e20:
            
            return [True,descricao]
        else:
            print(f"Descrição: [] {descricao} ] não e uma descrição aceita!")
            continue
        

def validar_preco() -> list:
    while True:
        try:
            preco = float(input("Preço:"))
            if preco > 0 :
                return [True,preco]
            else:
                print(f"insira somente numeros positivos [{preco}] não e um preço valido")
                continue
        except ValueError as erro:
            print(f"insira somente numeros, e use o ponto vem vez de virgula {erro}")


def validar_quantidade() -> list:
    while True:
        try:
            quantidade = int(input("Quantidade:"))
            if quantidade > 0:
                return [True,quantidade]
            else:
                print(f"Quantidade: [{quantidade}] não e uma quantidade valida!")
                continue
        except ValueError as erro:
            print(f"insira somente numeros inteiros, não colocar caracteres")