""" exe-01
* Crie um programa que solicite a idade do usuário e converta a entrada para inteiro
    
    Requisitos:
- Tratar entradas que não sejam números inteiros.
resposta = feito colocando o tipo de dado explicito assim a variavel so aceita numeros inteiro, e usando o valueerror
- Impedir idades negativas.
resposta = feito usando o raine com value error
- Impedir idades superiores a 130.
resposta = feito criando meu proprio except para tratar o erro
- Exibir a idade somente quando for válida.
resposta = feito o print so sera executado se todos os criterios forem aceitos  """
class Agemin130(Exception):
    pass
class numbernegative(Exception):
    pass

try:
    age = int(input("info you age: "))
    if age <= 0:
        raise numbernegative("Numeros negativos não são permitidos.")
    elif age > 130:
        raise Agemin130("info age minor what 130.")
    print(f"{age}")
except ValueError as erro:
    print(f"insira somente numeros inteiros :{erro}")
except Agemin130 as erro:
    print(f"{erro}")
except numbernegative as erro:
    print(f"{erro}")



    