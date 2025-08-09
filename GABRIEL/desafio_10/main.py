from arts import logo, vs
import random
import json

#Carregar o json chamados dados.json e atribuir seu conteudo a uma variável chamada dados_jogo
with open("desafio_10/dados.json", mode="r", encoding="UTF-8") as arquivo:
    dados_jogos = json.load(arquivo)

print(dados_jogos[2]["termo"])
def formatar_dados(lista):
    termo = lista["termo"]
    desc = lista ["descricao"]
    return f"O termo {termo}, {desc}"

#TODO Comparação das escolhas

print(logo)
pontos = 0
executando = True
while executando:
    termo_a = random.choice(dados_jogos)

    termo_b = random.choice(dados_jogos)

    #if ou While
    while termo_a == termo_b:
        termo_b == random.choice(dados_jogos)

    #Exibição dos termos
    print(f"Sua pontuação: {pontos}")
    print(formatar_dados(termo_a))
    print(vs)
    print(formatar_dados(termo_b))

    #Coletar escolha do usuário e comparar qual é o maior
    escolha = ""
    while escolha not in ["a", "b"]:
        escolha = input("Qual termo é mais pesquisado??").lower().strip()
    if termo_a["pesquisas"] > termo_b["pesquisas"] and escolha == "a":
            print("Acertou!")
            pontos += 1
    elif termo_b["pesquisas"] > termo_a ["pesquisas"] and escolha == "b":
            print("Acertou!")
            pontos += 1
    else:
            print(f"Infelizmente voce perdeu, sua pontuação final é {pontos}")
            quit()
    
    #sortear o termo A e o termo B
    #não permitir que os dois termos sejam iguais.
    #dica: random.choice(dados_jogo)
    #dica2: random.randint(0,len(dados_jogo))