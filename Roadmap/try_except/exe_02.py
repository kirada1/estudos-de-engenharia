""" exe-02
* Exercício 02 — Sistema de divisão

    Crie um programa que:
- Solicite dois números ao usuário.
= resposta = feito
- Converta ambos para float.
= resposta =  convertido
- Trate entradas que não sejam numéricas.
resposta = feito
- Impeça divisão por zero.
resposta = feito
- Não permita números negativos.
resposta = feito
- Exiba o resultado somente se todas as condições forem válidas.
respotsa = feito"""

class Negativenumber(Exception):
    pass

try:
    number_one = float(input("insert your number for division: "))
    number_two = float(input("inser other number for continue your division: "))
    if number_one < 0 or number_two < 0:
            raise Negativenumber()
    print(f"{number_one / number_two}")
         
         
    
except ValueError:
    print("insert only numbers numerical")
except ZeroDivisionError:
    print("it cannot zero division")
except Negativenumber:
     print("inser number positive:")