"""
### 1. Import básico
Cria saudacoes.py com duas funções: uma de cumprimento e uma
 de despedida. Cria main.py importando o módulo inteiro com import
 saudacoes e chama as duas funções pelo nome do módulo.
 """

"""
dessa maneira de importar eu estou importando todo o mudulo
"""
import saudacoes
"""
dessa maneira eu importo somente uma função especifica
"""
from saudacoes import comprimentar

nome = input("qual o seu nome?")

print(saudacoes.comprimentar(nome))
print(saudacoes.despedir(nome))


# ### 2. Import seletivo
# No mesmo saudacoes.py, muda o main.py pra importar só uma
#  função com from saudacoes import ... e chamar direto, sem o nome do módulo.
#  Comenta no código a diferença entre os dois jeitos de importar.
