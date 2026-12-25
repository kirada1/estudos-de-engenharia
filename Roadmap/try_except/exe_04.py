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
- Acesso autorizado ou bloqueado.

"""
import subprocess

# validation password
class Passworderror(Exception):
    pass

def Validete_user(usr:str):
    minimum_usr = len(usr) >= 6
    
def Validation_password(password:str):
    try:

        minimum_character = len(password) >=8
        password_uppercase = any(uppercase.isupper() for uppercase in password)
        password_lowcase = any(lowcase.islower() for lowcase in password)
        minimum_onenumber = any(number.isdigit() for number in password)


        if minimum_character and password_uppercase and password_lowcase and minimum_onenumber:
            subprocess.run("clear")
            print("your user create sucessful")
            return True

        else:
            raise Passworderror()
    
    except Passworderror:
        print("registered passoword error")


subprocess.run("clear")
user_name = input("create your user name: ")
for i in range(3):

    passw = input("create your password: ")

    if Validation_password(passw):
        break

    elif i == 3:
        print("user blocked")

    
        
 
        












# # validations of class 
# class Minimumghterror(Exception):
#     # validation if contains minumun characters in password
#     pass
# class Lowcasecharerror(Exception):
#     # minimum one lowcase characters
#     pass
# class Uppercaseerror(Exception):
#     # minimum one uppercase characters 
#     pass
# class Containsonenumbererror(Exception):
#     # validation if password contains one numbers
#     pass

# def Validation_password():

#     minimum_try = 0

#     while True:

#         if minimum_try >= 3:
#             print("user blocked")
#             break

#         try:

#             password = str(input("inser your password: "))
#             passwords_eight = len(password) >= 8 
#             tiny_char = any(one_tiny.islower() for one_tiny in password)
#             capital_char = any(one_capital.isupper() for one_capital in password)
#             contains_number = any(number.isdigit() for number in password)

            
#             if passwords_eight:
#                 if tiny_char:
#                     if capital_char:
#                         if contains_number:
#                             return True
#                         else:
#                             minimum_try +=1
#                             raise Containsonenumbererror("password minimum one numbers")
#                     else:
#                         minimum_try +=1
#                         raise Uppercaseerror("it must contain a uppercase character")
#                 else:
#                     minimum_try +=1
#                     raise Lowcasecharerror("it must contain a lowercase character")
#             else:
#                 minimum_try +=1
#                 raise Minimumghterror("passwords minimum eight characters:")   

            
#         except Containsonenumbererror as erro:
#             print(erro)
#             continue
#         except Uppercaseerror as erro:
#             print(erro)          
#             continue
#         except Lowcasecharerror as erro:
#             print(erro)
#             continue
#         except Minimumghterror as erro:
#             print(erro)
#             continue

# Validation_password()
 






# while True:
#     password = str(input("insert your password here: "))
#     eight_characters = len(password) >= 8
#     contains = any(i.isdigit() for i in password)
#     tiny = any(one_tiny.islower() for one_tiny in password)
#     capita = any(one_capital.isupper() for one_capital in password)

#     if eight_characters and contains and tiny and capita:
#         print("acess sucessifuly")
#         break
#     else:
#         print("senha com minimo 8 digitos conter 1 letra minucula e maiuscula e numeros")
#         continue