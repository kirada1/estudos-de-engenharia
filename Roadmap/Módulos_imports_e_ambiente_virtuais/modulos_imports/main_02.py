# ### 2. Import seletivo
# No mesmo saudacoes.py, muda o main.py pra importar só uma
#  função com from saudacoes import ... e chamar direto, sem o nome do módulo.
#  Comenta no código a diferença entre os dois jeitos de importar.


"""
dessa maneira eu importo somente uma função especifica e chamo direto pela função não pelo modulo
"""
from saudacoes import comprimentar

nome = input("informe seu nome")
print(comprimentar(nome))