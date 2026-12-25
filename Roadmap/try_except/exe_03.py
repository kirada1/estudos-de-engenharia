""" EXE-03 — Sistema de cadastro de usuários

* Crie um programa que:
1. Solicite nome, idade e salário.  ----------------- ok
2. Não permita nome vazio. 
3. Não permita idade negativa ou superior a 130.
4. Não permita salário negativo ou igual a zero.
5. Trate entradas numéricas inválidas.
6. Crie exceções personalizadas para as regras de negócio.
7. Exiba os dados somente quando todas as validações forem aprovadas."""

# an ampty value not excepted
class Amptyerror(Exception):
    pass
# the limit age 
class Limitageerror(Exception):
    pass
class Negativeageerror(Exception):
    pass

# limit money
class Limitmoneyerror(Exception):
    pass

try:
    name = str(input("insert your name: ").strip())
    if name == "":
        raise Amptyerror()

    age = int(input("infor your age: "))
    if age <=0:
        raise Negativeageerror()
    elif age > 130:
        raise Limitageerror()
    
    money = float(input("insert your wage: "))
    if money <= 0:
        raise Limitmoneyerror()
    
    print(f"my name if {[name]} my age is {[age]} my wage if {[money]}")

except ValueError:
    print("insert only value valid:")
except Limitageerror:
    print("age limit 130:")  
except Negativeageerror:
    print("inser only number positive: ")
except Amptyerror:
    print("insert only valur not ampty:")
except Limitmoneyerror:
    print("insert limit age bigger zero: ")

