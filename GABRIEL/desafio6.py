import string
# Gerador de senhas simples
# iniciar-mos com 3 perguntas sobre a senha
# 1 - Quantas letras na senha?
# 2 - Quantas números na senha?
# 3 - Quantis símbolos na senha?
# Gerar aleatoriamente uma senha com o número de caracteres escolhidos e informar para o usuário!

todos_numeros = list(string.digits) #Todos os números.
todos_simbolos = list(string.punctuation) #Todos os símbolos.
todas_letras = list(string.ascii_lowercase) #Todas as letras.

print(todas_letras)
print(todos_simbolos)
print(todos_numeros)

# Faça as 3 perguntas e armazena como INT a esccolha do usuáro
qtde_letras = int(input("Quantas letras tem na sua senha?\n"))
qtde_símbolos = int(input("Quantos símbolos tem na sua senha?\n"))
qtde_numeros = int(input("Quantos números tem na sua senha?\n"))

# Crie uma lista vazia chamada senha, e sorteie a quantidade de letras escolhidas pelo usuários, ex: Usuário escolheu 4 letras, a lista senha deve conter ["a", "t", "k", "b"]
# Dica1: Sorteio = random.choice (todas_letras), não esquecer import random
# Dica2: Use um loop FOR com RANGE para sortear o número escolhido de letras.

import random
senha = []

for letra in range (qtde_letras):
    letra_sorteada = random.choice(todas_letras)
    senha.append(letra_sorteada)
for letra in range(qtde_numeros):
    num_sorteados = random.choice(todos_numeros)
    senha.append(num_sorteados)
for num in range(qtde_símbolos):
    sen_sorteada = random.choice(todos_simbolos)
    letra_sorteada = random.choice (todas_letras)
    senha.append(sen_sorteada)

random.shuffle(senha) #Embaralhar os itens na lista
senha ="".join(senha) #Junta todos os itens INDIVIDUAIS da lista em um ÚNICO TEXTO
print(senha)
 