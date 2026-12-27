from modulos import validar_descricao
import subprocess
import time


while True:
    subprocess.run("clear")
    descricao = input("insert the description of product here: ")
    if validar_descricao(descricao):
        print("description correct:")
        break
    else:
        subprocess.run("clear")
        print("description not correct, minimun 4 characteres maximun 20 characteres")
        time.sleep(3)
