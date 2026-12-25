"""
# EXE-04 — Sistema de autenticação
* Desafio

* Nível intermediário
  Você deverá desenvolver um sistema de autenticação com validações, exceções personalizadas e limite de tentativas.

    * Regras:
- Nome de usuário obrigatório.
- Senha com pelo menos 8 caracteres.
- Senha contendo pelo menos um número.
- Máximo de três tentativas.
- Exceções personalizadas.
- Acesso autorizado ou bloqueado."""

import subprocess
# system of login
class Persistencia_login():
    def __init__(self,username:str,password:str) -> None:
        
        pass
# Validations
def validate_user(user:str)-> bool:
    
    # validade if user name and bigger of four characteres 
    minimum_for_characters = len(user.strip()) >= 4
    # validate if user name not this empty
    return bool(user.strip()) and minimum_for_characters

def validate_pass(password:str)-> bool:
    # validate password  with minimum wight charcters
    passw_eight_character = len(password) >= 8

    # validate minimum one number in the passoword
    one_number = any(number.isdigit() for number in password)

    # validade one lowcase
    one_lowercase = any(lowercase.islower() for lowercase in password)

    # validate one uppercase
    one_uppercase = any(uppercase.isupper() for uppercase in password)
   
    return passw_eight_character and one_number and one_lowercase and one_uppercase

def menu():
    print(f"""{15*"="} M E N U {15*"="}
[1] LOGIN
[2] CREATE ACCOUNT
[3] EXIT""")

def menu2():
    print(f"""{15*"="} M E N U {15*"="}
[1] LOGIN
[2] EXIT""")

class loginError(Exception):
    pass

while True:
    subprocess.run("clear")
    menu()
    op = input("choise your option: ")
    match op:
        case 1:
            pass
        case 2:
            try:
                user = input("insert your user name: ")
                password = input("insert your password: ")
                if validate_user and validate_pass:
                    print("now log in".upper())
                else:
                    raise loginError("user or password error")
            except loginError as erro:
                print(f"{erro}")
