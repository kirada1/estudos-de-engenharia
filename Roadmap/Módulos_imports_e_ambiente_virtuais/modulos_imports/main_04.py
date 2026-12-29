# Exercício 04, módulo de validações reutilizável. Cria o arquivo validacoes ponto py com 
# três funções de validação diferentes: primeira, validar a descrição; segunda,
# validar preço maior que zero; terceira, validar quantidade inteira positiva.
# Depois cria o main_04 ponto py importando o módulo
# validacoes e testando as três funções com valores válidos e valores inválidos.
import subprocess
import validacoes
validacoes.menu()
decricao = validacoes.validar_descricao()
preco = validacoes.validar_preco()
quantidade = validacoes.validar_quantidade()
subprocess.run("clear")
validacoes.retornos(decricao[0],preco[0],quantidade[0])
print(f"""\nDescrição: {decricao[1]}\nPreço: {preco[1]}\nQuantidade: {quantidade[1]}""")