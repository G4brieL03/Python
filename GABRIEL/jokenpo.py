# Stack Overflow
# Yahoo resposta
# Reiventae a roda é "ruim"
import random

# dado tem 6 lados
# sortear um número entre 1 a 6
dado = random.randint(1,6)
print(f"O dado foi lançado...\nVocê tirou o d{dado}")

# cara ou coroa
# sortear um número entre 1 a 2
ladosMoeda = ["cara", "coroa"]

num = random.randint(0,1)
print(f"Deu {ladosMoeda[num]}")

# JOKENPO
# sortear um número entre 1 a 3
movimentos = ["Pedra", "Papel", "Tesoura"]
escolha_jogador = int(input("Escolha o seu movimento, 0 - Pedra, 1 - Papel, 2 - Tesoura\n"))
print(movimentos[escolha_jogador]) #Informa a escolha do jogador
escolha_cpu = random.randint(0,2) #Sorteio do movimento do CPU
#Escolha_cpu = randow.choice(movimentos) Sorteio alternativo
print(movimentos[escolha_cpu]) #Indorma a escolha do CPU

if escolha_jogador == 0 and escolha_cpu == 2 or escolha_jogador == 1 and escolha_cpu == 0 or escolha_jogador == 1 and escolha_cpu == 1:
    print("Jogador venceu!")
elif escolha_jogador == escolha_cpu:
    print("Deu empate!")
else:
    print("CPU venceu, que pena...")
