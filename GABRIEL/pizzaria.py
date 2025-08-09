# Incrementos/Acumuladores/Variáveis de Controle.
# Simulador de pedidos em uma pizzaria com o nome: "PizzaBunker"
# 3 tamanhos disponíveis = P, M, G
# P = 20, M = 30, G = 45
# Borda recheada = 2
# Catupiry = 9

total = 0
print(f"Bem vindo ao PIZZA BUNKER\nVamos fazer o seu pedido...")
tamanho = input("Qual o tamanho da Pizza? (P, M, G)\n").upper().strip()


if tamanho =="P":
    total += 20
    print("Escolheu tamanho P")
elif tamanho == "M":
    total += 30
elif tamanho == "G":
    total += 45
else:
    #print("Opção inválida o BUNKER estourou")
    total += 20

borda = input("Você deseja borda recheada? S ou N\n").upper().strip()
if borda == "S":
    total += 2

# A pergunta do catupiry
catupiry = input("Você deseja acrescentar catupiry na sua pizza por mais 9 reais? S ou N\n").upper().strip()
if catupiry == "S":
    total += 9
    print(f"Seu pedido deu R${total}")