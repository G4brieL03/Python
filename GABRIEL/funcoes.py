# Definição: Bloco de código reutilizável.
# Típicamente possui nome e PRECISA ser "chamada" para ser executada.

def saudacao ():
    print("Olá, pessoa!")
    return True

def saudacao2(pessoa):
    print(f"Olá, {pessoa}")

saudacao()
saudacao()
saudacao2("Tibúrcio")
saudacao2("Pyetro")
# saudacao2() #Aqui teremos erro!

if "teste" == isinstance(int, float):
    print("é número")


def soma(n1, n2):
#    print(n1=n2)
    n1+n2 #tudo após o return não é executado!

# print(soma(10,10))

#🎱BOLA 8
# O cidadão faz uma pergunta e o bola 8 responde a pergunta.

import random
def perguntar():
     respostas_possiveis = ["Não conte com isso", "Talvez... pergunte depois", "Provavelmente sim", "Provavelmente não", "Os sinais dizem que sim", "Os sinais dizem... não"," Não sei."]
     resposta = random.choice(respostas_possiveis)

     return f"A bola 🎱 responde... {resposta}"

# pergunta = input("Digite sua pergunta para a bola 🎱\n")
# print(perguntar())

print("Bem vindo ao ORÁCULO bola 🎱")
executando = True #Sinalizar se o app está rodando True = Está rodando
while executando:
    print("Escolha a opção desejada:")
    print("1 - Perguntar ao bola 🎱")
    print("2 - Consultar outra bola...")
    print("3 - Sair")
    escolha = input("Digite a opção:")
    opcoes_validas = ["1", "2", "3"]
    while escolha not in opcoes_validas:
        print("Escolheu inválido...")
        escolha = input("Digite novamente!")
    if escolha == "1":
        import os
        os.system("cls") # Limpar console para responder a pergunta
        pergunta_usuario = input("Qual é sua pergunta?")
        print(perguntar())
    elif escolha == "2":
        print("Outras bolas não estão disponíveis...")
    elif escolha == "3":
        print("Rolando a bola 8...(sair)")
        quit()
