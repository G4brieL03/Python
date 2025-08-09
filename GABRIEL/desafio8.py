# Criptografia de César
# Deslocar as letras de uma mensagens em "N" casas, ex: a => b, se o deslocamento for = 1, a => c, se o deslocamento for 2...
#1 função para CRIPTOGRAFAR
#2 função para DESCRIPTOGRAFAR
#3 O programa precisa solicitar uma mensagem para ser criptografada ou descriptografada.

import string
alfabeto = list(string.ascii_lowercase)
print(alfabeto)

#Como deslocar as letras?
def criptografar (mensagem,deslocamento):
    nova_mensagem = []
    for letra in mensagem:
        if letra in alfabeto: #Verificar se a letra é de fato uma letra, se não for, mantém a mesma letra na mensagem (espaços, pontuação, números)
            nova_mensagem.append(letra)
        else: #Aqui temos certeza que temos uma letra dpo alfabeto!
            indice_letra = alfabeto.index(letra)
            nova_mensagem.append(alfabeto[(indice_letra+deslocamento) % len(alfabeto)]) #Fechamos o indíce no tamanho do ALFABETO
    #Fora do loop
    nova_mensagem = "".join(nova_mensagem)
    print(f"Sua mensagem criptografada é {nova_mensagem}")

criptografar ("gabriel", 1)
criptografar("carro", 2)
criptografar ("kaiak", 3)

desloque = int(input("Quanto você quer deslocar?\n"))
texto = input("Digite o texto que deseja criptografar\n")

criptografar(texto,desloque)
#Chamar a função com uma mensagem e deslocamento informados pelo USUÁRIO, ou ação, input.
#Não se esquece de CONVERTER o input do deslocamento em INT
